"""Shards -> epoch predictions, subject predictions, per-fold metrics and a summary.

subject_predictions.parquet is the single source of truth for the statistics: one row
per (task, pipeline, rep, fold, subject) with the subject score (mean of its epoch
scores) and the label, plus the split / subsample hashes the statistics use to refuse
pairing results produced under different conditions.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from adeeg.evaluation.metrics import binary_metrics
from adeeg.logging_utils import get_logger

logger = get_logger(__name__)


def consolidate(run_dir: Path) -> pd.DataFrame:
    shards = run_dir / "shards"
    parts = sorted(shards.rglob("*.parquet"))
    if not parts:
        raise FileNotFoundError(f"no shards under {shards}")
    epochs = pd.concat([pd.read_parquet(p) for p in parts], ignore_index=True)
    infos = pd.DataFrame([json.loads(p.with_suffix(".json").read_text()) for p in parts])
    meta = infos[
        [
            "task",
            "pipeline_id",
            "rep",
            "fold",
            "family",
            "split_hash",
            "subsample_hash",
            "feature_key",
            "labels",
            "best_index",
        ]
    ].copy()
    spec = pd.json_normalize(infos["pipeline"]).add_prefix("")
    meta = pd.concat([meta, spec], axis=1)
    meta["seconds_total"] = infos["seconds"].map(lambda s: s["total"])

    keys = ["task", "pipeline_id", "rep", "fold"]
    subjects = epochs.groupby(keys + ["subject"], as_index=False).agg(
        label=("label", "first"), score=("score", "mean"), n_epochs=("score", "size")
    )
    subjects = subjects.merge(meta, on=keys, how="left")
    epochs.to_parquet(run_dir / "epoch_predictions.parquet", index=False)
    subjects.to_parquet(run_dir / "subject_predictions.parquet", index=False)

    rows = []
    for key, g in subjects.groupby(keys):
        rows.append(
            dict(zip(keys, key, strict=True))
            | {f"subject_{k}": v for k, v in binary_metrics(g["label"], g["score"]).items()}
        )
    for key, g in epochs.groupby(keys):
        rows_idx = next(i for i, r in enumerate(rows) if tuple(r[k] for k in keys) == key)
        rows[rows_idx] |= {
            f"epoch_{k}": v for k, v in binary_metrics(g["label"], g["score"]).items()
        }
    folds = pd.DataFrame(rows).merge(meta, on=keys, how="left")
    folds.to_csv(run_dir / "fold_metrics.csv", index=False)

    pooled = []  # metrics on out-of-fold predictions pooled within each repetition
    for (task, pid, rep), g in subjects.groupby(["task", "pipeline_id", "rep"]):
        pooled.append(
            {"task": task, "pipeline_id": pid, "rep": rep}
            | {f"pooled_{k}": v for k, v in binary_metrics(g["label"], g["score"]).items()}
        )
    pooled = pd.DataFrame(pooled)
    summary = (
        folds.groupby(
            ["task", "pipeline_id", "model", "family", "regime", "level", "d"], dropna=False
        )
        .agg(
            n_folds=("fold", "size"),
            fold_auc_mean=("subject_auc", "mean"),
            fold_auc_sd=("subject_auc", "std"),
            fold_ba_mean=("subject_balanced_accuracy", "mean"),
            epoch_auc_mean=("epoch_auc", "mean"),
            seconds_per_fold=("seconds_total", "mean"),
        )
        .reset_index()
        .merge(
            pooled.groupby(["task", "pipeline_id"])
            .agg(pooled_auc=("pooled_auc", "mean"), pooled_ba=("pooled_balanced_accuracy", "mean"))
            .reset_index(),
            on=["task", "pipeline_id"],
        )
        .sort_values(["task", "family", "model", "level", "d"])
    )
    summary.to_csv(run_dir / "summary.csv", index=False)
    logger.info("consolidated %d shards: %d subject predictions", len(parts), len(subjects))
    with pd.option_context("display.width", 200, "display.max_columns", 20):
        cols = [
            "task",
            "model",
            "regime",
            "level",
            "d",
            "n_folds",
            "fold_auc_mean",
            "pooled_auc",
            "pooled_ba",
            "seconds_per_fold",
        ]
        logger.info("summary:\n%s", summary[cols].round(3).to_string(index=False))
    return summary


def check_pairing(subjects: pd.DataFrame, a: str, b: str) -> None:
    """Raise unless pipelines a and b share split and subsample hashes in every unit."""
    keys = ["task", "rep", "fold"]
    left = subjects[subjects["pipeline_id"] == a].drop_duplicates(keys).set_index(keys)
    right = subjects[subjects["pipeline_id"] == b].drop_duplicates(keys).set_index(keys)
    joined = left[["split_hash", "subsample_hash"]].join(
        right[["split_hash", "subsample_hash"]], rsuffix="_b", how="inner"
    )
    bad = (joined["split_hash"] != joined["split_hash_b"]) | (
        joined["subsample_hash"] != joined["subsample_hash_b"]
    )
    if bad.any() or len(joined) == 0:
        raise ValueError(f"{a} and {b} are not paired on identical splits/subsamples")
    if not np.isfinite(joined.index.get_level_values("rep")).all():
        raise ValueError("invalid repetition index")
