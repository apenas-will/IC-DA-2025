"""task=permutation: subject-level label-permutation test of one pipeline (Ojala & Garriga 2010).

Labels are permuted across subjects (each subject's epochs inherit its permuted label), the
stratified subject folds are regenerated for every permutation, and the full nested pipeline
(inner tuning included) is rerun with 1 repetition x n_splits folds. The statistic is the
pooled out-of-fold subject-level AUC; the observed value comes from the same design on the
real labels (repetition 0 of the main run). p = (b + 1) / (m + 1).

Units are resumable shards under results/permutation/<name>/perm=<i>/, so the m
permutations can be spread over several batches / machines.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from omegaconf import DictConfig
from sklearn.metrics import roc_auc_score

from adeeg.config import resolve_path
from adeeg.data.bids import load_participants
from adeeg.evaluation.runner import Pipeline, run_unit
from adeeg.evaluation.task import load_level, task_labels
from adeeg.features.task import features_dir
from adeeg.io_utils import ensure_dir, write_json
from adeeg.logging_utils import get_logger
from adeeg.preprocess.task import interim_dir
from adeeg.protocol.splits import make_splits
from adeeg.seeding import derive_seed, rng_for
from adeeg.stats.tests import permutation_pvalue

logger = get_logger(__name__)


def pooled_auc(shard_dir: Path) -> float:
    frames = [pd.read_parquet(p) for p in sorted(shard_dir.rglob("*.parquet"))]
    epochs = pd.concat(frames, ignore_index=True)
    subjects = epochs.groupby("subject").agg(label=("label", "first"), score=("score", "mean"))
    return float(roc_auc_score(subjects["label"], subjects["score"]))


def run(cfg: DictConfig, out_dir: Path) -> dict:
    pc = cfg.permutation
    spec = pc.pipeline
    pipe = Pipeline(spec.model, spec.regime, spec.level, spec.get("d"))
    participants = load_participants(cfg.dataset)
    feats = features_dir(cfg, interim_dir(cfg, participants["subject"].tolist()))
    data = load_level(feats, pipe.level)
    real = task_labels(cfg, participants, pc.task)  # protocol.labels must be "real" here
    subjects = sorted(real)
    root = ensure_dir(resolve_path(cfg.paths.results) / "permutation" / pc.name)
    settings = {
        "seed": int(cfg.seed),
        "k": int(cfg.protocol.train_epochs_per_subject),
        "inner_splits": int(cfg.protocol.inner.n_splits),
        "clip": float(cfg.protocol.clip),
        "log_prefixes": list(cfg.protocol.transforms.log10),
        "device": str(cfg.compute.device),
        "labels": "permutation",
    }
    units = []
    for i in range(pc.start, pc.start + pc.n_perm):
        y = rng_for(cfg.seed, "perm", pc.task, i).permutation([real[s] for s in subjects])
        labels = dict(zip(subjects, y.astype(int), strict=True))
        splits = make_splits(
            subjects, y, pc.n_splits, 1, derive_seed(cfg.seed, "perm-split", i), pc.task
        )
        for split in splits["folds"]:
            units.append((i, split, splits["hash"], labels))
    logger.info(
        "%s: %d permutations x %d folds of %s on %s",
        pc.name,
        pc.n_perm,
        pc.n_splits,
        pipe.id,
        pc.task,
    )
    Parallel(n_jobs=cfg.compute.n_jobs, verbose=2)(
        delayed(run_unit)(
            pipe,
            pc.task,
            0,
            split["fold"],
            split,
            split_hash,
            labels,
            data,
            settings,
            root / f"perm={i}",
        )
        for i, split, split_hash, labels in units
    )
    null = []
    for d in sorted(root.glob("perm=*")):
        if len(list(d.rglob("*.parquet"))) == pc.n_splits:
            null.append(pooled_auc(d))
    null = np.array(null)
    result = {
        "name": pc.name,
        "pipeline_id": pipe.id,
        "task": pc.task,
        "n_perm_done": len(null),
        "null_mean": float(null.mean()) if len(null) else None,
        "null_q95": float(np.quantile(null, 0.95)) if len(null) else None,
    }
    observed_path = (
        resolve_path(cfg.paths.results)
        / "benchmark"
        / str(pc.get("observed_run"))
        / "subject_predictions.parquet"
    )
    if pc.get("observed_run") and observed_path.exists():
        sub = pd.read_parquet(observed_path)
        sub = sub[(sub["task"] == pc.task) & (sub["pipeline_id"] == pipe.id) & (sub["rep"] == 0)]
        if len(sub):
            observed = float(roc_auc_score(sub["label"], sub["score"]))
            result |= {"observed_auc": observed, "p": permutation_pvalue(observed, null)}
    write_json(result, root / "result.json")
    write_json(result, out_dir / "result.json")
    logger.info("permutation result: %s", json.dumps(result))
    return result
