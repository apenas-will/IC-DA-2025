"""task=benchmark: run every (task, pipeline, repetition, fold) unit, then consolidate.

Results go to a stable directory results/benchmark/<run_name>/ (not the timestamped
Hydra run directory), so a relaunched batch resumes where it stopped.

With protocol.labels=permuted (feasibility runs only), subject labels are permuted
within each task before the folds are made: timings and pipeline mechanics are
exercised without ever looking at a real outer-fold result.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from omegaconf import DictConfig, OmegaConf

from adeeg.config import resolve_path
from adeeg.data.bids import load_participants
from adeeg.evaluation.consolidate import consolidate
from adeeg.evaluation.runner import LevelData, Pipeline, run_unit
from adeeg.features.task import META, features_dir
from adeeg.io_utils import ensure_dir, sha256_of_file, write_json
from adeeg.logging_utils import get_logger
from adeeg.models.registry import MODELS
from adeeg.preprocess.task import interim_dir
from adeeg.protocol.splits import load_splits, make_splits, save_splits
from adeeg.protocol.tasks import get_task
from adeeg.seeding import rng_for

logger = get_logger(__name__)


def expand_pipelines(cfg: DictConfig) -> list[Pipeline]:
    pipes = []
    for entry in cfg.benchmark.pipelines:
        levels = list(entry.get("levels", cfg.benchmark.levels))
        for level in levels:
            if entry.regime == "A":
                pipes.append(Pipeline(entry.model, "A", level, None))
            else:
                for d in entry.get("d", cfg.protocol.n_qubits):
                    pipes.append(Pipeline(entry.model, "B", level, int(d)))
    unknown = {p.model for p in pipes} - set(MODELS)
    if unknown:
        raise KeyError(f"unknown models in benchmark.pipelines: {sorted(unknown)}")
    return pipes


def task_labels(cfg: DictConfig, participants: pd.DataFrame, task_name: str) -> dict[str, int]:
    task = get_task(task_name)
    sub = participants[participants["group"].isin(task.groups)].sort_values("subject")
    labels = task.labels(sub["group"])
    if cfg.protocol.labels == "permuted":
        labels = rng_for(cfg.seed, "permute", task_name).permutation(labels)
    elif cfg.protocol.labels != "real":
        raise ValueError(f"protocol.labels must be real|permuted, got {cfg.protocol.labels!r}")
    return dict(zip(sub["subject"], labels.astype(int), strict=True))


def get_splits(cfg: DictConfig, task_name: str, labels: dict[str, int]) -> dict:
    suffix = "" if cfg.protocol.labels == "real" else f"-{cfg.protocol.labels}"
    design = f"{cfg.protocol.outer.n_splits}x{cfg.protocol.outer.n_repeats}"
    path = resolve_path(cfg.paths.results) / "splits" / f"{task_name}{suffix}-{design}.json"
    subjects = sorted(labels)
    y = np.array([labels[s] for s in subjects])
    fresh = make_splits(
        subjects, y, cfg.protocol.outer.n_splits, cfg.protocol.outer.n_repeats, cfg.seed, task_name
    )
    if path.exists():
        saved = load_splits(path)
        if saved["hash"] != fresh["hash"]:
            raise ValueError(
                f"{path} differs from the splits this config generates; "
                "delete it only if the protocol change is intended"
            )
        return saved
    save_splits(fresh, path)
    return fresh


def load_level(target: Path, level: str) -> LevelData:
    table = pd.read_parquet(target / f"{level}.parquet").sort_values(["subject", "pool_rank"])
    columns = [c for c in table.columns if c not in META]
    return LevelData(
        X=table[columns].to_numpy(dtype=np.float64),
        columns=columns,
        subjects=table["subject"].to_numpy(),
        pool_rank=table["pool_rank"].to_numpy(),
        feature_key=target.name,
    )


def run(cfg: DictConfig, out_dir: Path) -> Path:
    participants = load_participants(cfg.dataset)
    prep = interim_dir(cfg, participants["subject"].tolist())
    feats = features_dir(cfg, prep)
    if not (feats / "COMPLETE").exists():
        raise FileNotFoundError(f"feature cache missing: {feats}; run task=features")
    pipes = expand_pipelines(cfg)
    levels = sorted({p.level for p in pipes})
    data = {level: load_level(feats, level) for level in levels}

    run_dir = ensure_dir(resolve_path(cfg.paths.results) / "benchmark" / cfg.benchmark.run_name)
    shards = ensure_dir(run_dir / "shards")
    settings = {
        "seed": int(cfg.seed),
        "k": int(cfg.protocol.train_epochs_per_subject),
        "inner_splits": int(cfg.protocol.inner.n_splits),
        "clip": float(cfg.protocol.clip),
        "log_prefixes": list(cfg.protocol.transforms.log10),
        "device": str(cfg.compute.device),
        "labels": str(cfg.protocol.labels),
    }
    write_json(
        {
            "pipelines": {p.id: p.__dict__ for p in pipes},
            "settings": settings,
            "protocol": OmegaConf.to_container(cfg.protocol, resolve=True),
            "features_dir": str(feats),
            # Content hashes: the aperiodic fits differ slightly across platforms (LAPACK),
            # so the same config key does not guarantee the same bytes on two machines.
            "feature_sha256": {lv: sha256_of_file(feats / f"{lv}.parquet") for lv in levels},
        },
        run_dir / "manifest.json",
    )

    units = []
    for task_name in cfg.protocol.tasks:
        labels = task_labels(cfg, participants, task_name)
        splits = get_splits(cfg, task_name, labels)
        for pipe in pipes:
            for split in splits["folds"]:
                units.append((pipe, task_name, split, splits["hash"], labels))
    # Slowest first, so the long quantum units do not end up alone at the tail.
    order = {"quantum": 0, "classical": 1}
    units.sort(key=lambda u: (order[u[0].family], -(u[0].d or 99)))
    logger.info(
        "%d units (%d pipelines x %d tasks x folds) with %d workers -> %s",
        len(units),
        len(pipes),
        len(cfg.protocol.tasks),
        cfg.compute.n_jobs,
        run_dir,
    )
    statuses = Parallel(n_jobs=cfg.compute.n_jobs, verbose=5)(
        delayed(run_unit)(
            pipe,
            task_name,
            split["rep"],
            split["fold"],
            split,
            split_hash,
            labels,
            data[pipe.level],
            settings,
            shards,
        )
        for pipe, task_name, split, split_hash, labels in units
    )
    logger.info("units: %s", pd.Series(statuses).value_counts().to_dict())
    consolidate(run_dir)
    return run_dir
