"""Nested cross-validation for one unit of work: (task, pipeline, repetition, outer fold).

For every unit:
  1. training subjects of the fold -> class-balanced training epochs (shared subsample);
  2. inner CV over training subjects: for each inner fold the input chain is fitted
     once on inner-training epochs, then every grid configuration is fitted; the
     configuration with the best pooled inner-OOF subject-level AUC wins (ties ->
     earliest = most regularized);
  3. refit chain + model with that configuration on all training epochs;
  4. score every pool epoch of the test subjects.

The unit writes `<shards>/<task>/<pipeline_id>/rep=<r>_fold=<f>.parquet` (epoch scores)
and a matching `.json` (chosen configuration, inner scores, timings, hashes)
atomically; existing shards are skipped, so an interrupted run is simply relaunched.
"""

from __future__ import annotations

import io
import json
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

from adeeg.io_utils import atomic_write_bytes, stable_hash
from adeeg.models.registry import MODELS, build, scores
from adeeg.protocol.inputs import input_chain
from adeeg.protocol.splits import inner_splits
from adeeg.protocol.subsample import subsample_hash, training_rows
from adeeg.seeding import derive_seed


@dataclass(frozen=True)
class Pipeline:
    model: str
    regime: str  # "A" (full features) or "B" (matched input, d = n_qubits)
    level: str  # "region" or "channel"
    d: int | None

    @property
    def id(self) -> str:
        spec = asdict(self) | {"grid": MODELS[self.model]["grid"]}
        return f"{self.model}-{self.regime}-{self.level}-d{self.d or 'all'}-{stable_hash(spec, 8)}"

    @property
    def family(self) -> str:
        return MODELS[self.model]["family"]


@dataclass
class LevelData:
    X: np.ndarray  # (n_pool_epochs, n_features)
    columns: list[str]
    subjects: np.ndarray  # (n_pool_epochs,)
    pool_rank: np.ndarray
    feature_key: str


def _subject_means(subjects: np.ndarray, values: np.ndarray) -> pd.Series:
    return pd.Series(values).groupby(subjects).mean()


def shard_paths(shards: Path, task: str, pipe: Pipeline, rep: int, fold: int) -> tuple[Path, Path]:
    base = shards / task / pipe.id / f"rep={rep}_fold={fold}"
    return base.with_suffix(".parquet"), base.with_suffix(".json")


def run_unit(
    pipe: Pipeline,
    task: str,
    rep: int,
    fold: int,
    split: dict[str, Any],
    split_hash: str,
    labels: dict[str, int],
    data: LevelData,
    settings: dict[str, Any],
    shards: Path,
) -> str:
    parquet_path, json_path = shard_paths(shards, task, pipe, rep, fold)
    if parquet_path.exists():
        return "skipped"

    from threadpoolctl import threadpool_limits

    try:
        import torch

        torch.set_num_threads(1)
    except ImportError:
        pass

    t_start = time.perf_counter()
    seed = settings["seed"]
    unit_seed = derive_seed(seed, "unit", task, pipe.id, rep, fold)
    log_prefixes = tuple(settings["log_prefixes"])
    grid = MODELS[pipe.model]["grid"]
    with threadpool_limits(1):
        train_subjects = np.array(split["train"])
        test_subjects = np.array(split["test"])
        pool = pd.DataFrame({"subject": data.subjects, "pool_rank": data.pool_rank})
        rows_tr = training_rows(
            pool, {s: labels[s] for s in train_subjects}, settings["k"], rep, seed
        )
        y_epoch = np.array([labels.get(s, -1) for s in data.subjects])

        # ---- inner CV ----------------------------------------------------------------
        y_train_subjects = np.array([labels[s] for s in train_subjects])
        inner = inner_splits(
            list(train_subjects),
            y_train_subjects,
            settings["inner_splits"],
            derive_seed(seed, "inner", task, rep, fold),
        )
        oof = [dict() for _ in grid]
        t_inner = time.perf_counter()
        for itr, iva in inner:
            tr_set, va_set = set(train_subjects[itr]), set(train_subjects[iva])
            r_tr = rows_tr[np.isin(data.subjects[rows_tr], list(tr_set))]
            r_va = rows_tr[np.isin(data.subjects[rows_tr], list(va_set))]
            chain = input_chain(
                data.columns,
                log_prefixes,
                pipe.d,
                settings["clip"],
                unit_seed,
                raw=pipe.level == "cov",
            )
            X_tr = chain.fit_transform(data.X[r_tr])
            X_va = chain.transform(data.X[r_va])
            for ci, params in enumerate(grid):
                model = build(pipe.model, params, unit_seed, settings["device"])
                model.fit(X_tr, y_epoch[r_tr])
                means = _subject_means(data.subjects[r_va], scores(model, X_va))
                oof[ci].update(means.to_dict())
        inner_auc = []
        for ci in range(len(grid)):
            subj = sorted(oof[ci])
            y_s = [labels[s] for s in subj]
            s_s = [oof[ci][s] for s in subj]
            inner_auc.append(float(roc_auc_score(y_s, s_s)) if len(set(y_s)) == 2 else np.nan)
        best = int(np.nanargmax(inner_auc)) if np.isfinite(inner_auc).any() else 0
        t_inner = time.perf_counter() - t_inner

        # ---- refit and test -----------------------------------------------------------
        t_fit = time.perf_counter()
        chain = input_chain(
            data.columns,
            log_prefixes,
            pipe.d,
            settings["clip"],
            unit_seed,
            raw=pipe.level == "cov",
        )
        X_train = chain.fit_transform(data.X[rows_tr])
        model = build(pipe.model, grid[best], unit_seed, settings["device"])
        model.fit(X_train, y_epoch[rows_tr])
        t_fit = time.perf_counter() - t_fit
        rows_te = np.flatnonzero(np.isin(data.subjects, test_subjects))
        t_pred = time.perf_counter()
        test_scores = scores(model, chain.transform(data.X[rows_te]))
        t_pred = time.perf_counter() - t_pred

    frame = pd.DataFrame(
        {
            "task": task,
            "pipeline_id": pipe.id,
            "rep": rep,
            "fold": fold,
            "subject": data.subjects[rows_te],
            "pool_rank": data.pool_rank[rows_te],
            "label": y_epoch[rows_te],
            "score": test_scores,
        }
    )
    info: dict[str, Any] = {
        "task": task,
        "pipeline": asdict(pipe),
        "pipeline_id": pipe.id,
        "family": pipe.family,
        "rep": rep,
        "fold": fold,
        "best_index": best,
        "best_params": grid[best],
        "inner_auc": inner_auc,
        "n_train_epochs": int(len(rows_tr)),
        "n_test_epochs": int(len(rows_te)),
        "n_test_subjects": int(len(test_subjects)),
        "split_hash": split_hash,
        "subsample_hash": subsample_hash(rows_tr),
        "feature_key": data.feature_key,
        "labels": settings["labels"],
        "seconds": {
            "inner": t_inner,
            "refit": t_fit,
            "predict": t_pred,
            "total": time.perf_counter() - t_start,
        },
    }
    for attr in ("anchor_", "param_", "n_parameters_", "final_loss_"):
        if hasattr(model, attr):
            info[attr.rstrip("_")] = float(getattr(model, attr))
    if hasattr(model, "gram_train") and pipe.family == "quantum":
        K = model.gram_train()
        off = K[~np.eye(len(K), dtype=bool)]
        info["kernel_offdiag_mean"] = float(off.mean())
        info["kernel_offdiag_var"] = float(off.var())

    buffer = io.BytesIO()
    frame.to_parquet(buffer, index=False)
    atomic_write_bytes(json.dumps(info, default=str).encode("utf-8"), json_path)
    atomic_write_bytes(buffer.getvalue(), parquet_path)  # written last: marks the unit done
    return "done"
