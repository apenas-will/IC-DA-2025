"""task=external: frozen pipelines trained on all of ds004504, applied unchanged to BrainLat.

For every (task, pipeline, repetition r): the training subsample (K epochs per subject,
seeded by subject and r), the inner 3-fold CV over the 88 development subjects, the input
chain and the refit are exactly those of an outer fold of the benchmark (`run_unit`), with
the whole development cohort as the training set and the external cohort as the test set.
The external recordings are preprocessed and featurized with the development configuration;
only the pool policy changes to `fixed` at the development M (min(M, valid epochs)).

No recalibration: the threshold stays at score 0. Reported per pipeline: subject-level AUC
and BA averaged over repetitions, a stratified subject bootstrap CI (the repetitions are
averaged inside each bootstrap draw), and the internal -> external drop when the internal
benchmark run is given.

Real labels require the protocol tag (`protocol-v1.0`) and `external.unlock=true`: the
external set is used once, after the internal analysis. Permuted labels are always allowed
(mechanics and timing only).
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from omegaconf import DictConfig, OmegaConf

from adeeg.config import get_project_root, resolve_path
from adeeg.data.bids import load_participants
from adeeg.evaluation.consolidate import consolidate
from adeeg.evaluation.runner import LevelData, run_unit
from adeeg.evaluation.task import expand_pipelines, load_level, task_labels
from adeeg.features.task import features_dir
from adeeg.io_utils import ensure_dir, read_json, sha256_of_file, stable_hash, write_json
from adeeg.logging_utils import get_logger
from adeeg.preprocess.task import interim_dir
from adeeg.seeding import rng_for

logger = get_logger(__name__)


def check_unlocked(cfg: DictConfig) -> None:
    if cfg.protocol.labels != "real":
        return
    tag = str(cfg.external.protocol_tag)
    tags = subprocess.run(
        ["git", "tag", "--list", tag], cwd=get_project_root(), capture_output=True, text=True
    ).stdout.split()
    if tag not in tags or not cfg.external.unlock:
        raise PermissionError(
            f"external test with real labels needs the git tag {tag!r} and external.unlock=true"
        )


def external_config(cfg: DictConfig, pool_size: int) -> DictConfig:
    """The development config with the external dataset and the development pool size."""
    ds = OmegaConf.load(get_project_root() / "conf" / "dataset" / f"{cfg.external.dataset}.yaml")
    ext = OmegaConf.create(OmegaConf.to_container(cfg, resolve=False))  # not struct
    ext.dataset = ds
    ext.preprocess.pool = {"policy": "fixed", "target": int(pool_size)}
    return ext


def concat(a: LevelData, b: LevelData) -> LevelData:
    if a.columns != b.columns:
        raise ValueError("development and external feature columns differ")
    return LevelData(
        X=np.vstack([a.X, b.X]),
        columns=a.columns,
        subjects=np.concatenate([a.subjects, b.subjects]),
        pool_rank=np.concatenate([a.pool_rank, b.pool_rank]),
        feature_key=f"{a.feature_key}+{b.feature_key}",
    )


def bootstrap_auc(
    subjects: pd.DataFrame, n_boot: int, rng: np.random.Generator
) -> tuple[float, float]:
    """95% percentile CI of the repetition-averaged subject AUC, resampling subjects
    within each class (the same draw is applied to every repetition)."""
    from sklearn.metrics import roc_auc_score

    wide = subjects.pivot_table(index="subject", columns="rep", values="score")
    labels = subjects.groupby("subject")["label"].first().loc[wide.index].to_numpy()
    pos, neg = np.flatnonzero(labels == 1), np.flatnonzero(labels == 0)
    scores = wide.to_numpy()
    stats = np.empty(n_boot)
    for b in range(n_boot):
        idx = np.concatenate([rng.choice(pos, len(pos)), rng.choice(neg, len(neg))])
        y = labels[idx]
        stats[b] = np.mean([roc_auc_score(y, scores[idx, r]) for r in range(scores.shape[1])])
    lo, hi = np.percentile(stats, [2.5, 97.5])
    return float(lo), float(hi)


def age_matched(
    meta: pd.DataFrame, labels: dict[str, int], caliper: float, rng: np.random.Generator
) -> list[str]:
    """1:1 nearest-neighbour matching on age, without replacement, within `caliper` years.

    Uses metadata only (age and the task label), never scores. Subjects of the smaller class
    are visited in a seeded random order; each takes the closest unmatched subject of the
    other class if it lies within the caliper.
    """
    m = meta.set_index("subject").loc[sorted(labels)]
    m = m[m["age"].notna()]
    y = pd.Series(labels).loc[m.index]
    small = 1 if (y == 1).sum() <= (y == 0).sum() else 0
    pool = m.loc[y != small, "age"].astype(float)
    keep: list[str] = []
    for s in rng.permutation(m.index[y == small].to_numpy()):
        if pool.empty:
            break
        dist = (pool - float(m.loc[s, "age"])).abs()
        j = dist.idxmin()
        if dist[j] <= caliper:
            keep += [s, j]
            pool = pool.drop(j)
    return sorted(keep)


def _mean_auc(g: pd.DataFrame, keep: set[str]) -> float:
    from sklearn.metrics import roc_auc_score

    sel = g[g["subject"].isin(keep)]
    if sel["label"].nunique() < 2:
        return float("nan")
    return float(np.mean([roc_auc_score(r["label"], r["score"]) for _, r in sel.groupby("rep")]))


def run(cfg: DictConfig, out_dir: Path) -> Path:
    from adeeg.features import task as features_task
    from adeeg.preprocess import task as preprocess_task

    check_unlocked(cfg)
    dev_participants = load_participants(cfg.dataset)
    dev_prep = interim_dir(cfg, dev_participants["subject"].tolist())
    dev_feats = features_dir(cfg, dev_prep)
    if not (dev_feats / "COMPLETE").exists():
        raise FileNotFoundError(f"development features missing: {dev_feats}")
    pool_size = int(read_json(dev_prep / "config.json")["pool_size"])

    ext_cfg = external_config(cfg, pool_size)
    ext_participants = load_participants(ext_cfg.dataset)
    ext_prep = interim_dir(ext_cfg, ext_participants["subject"].tolist())
    if not (ext_prep / "COMPLETE").exists():
        preprocess_task.run(ext_cfg, ensure_dir(out_dir / "external_preprocess"))
    ext_feats = features_dir(ext_cfg, ext_prep)
    if not (ext_feats / "COMPLETE").exists():
        features_task.run(ext_cfg, ensure_dir(out_dir / "external_features"))

    pipes = expand_pipelines(cfg)
    levels = sorted({p.level for p in pipes})
    data = {lv: concat(load_level(dev_feats, lv), load_level(ext_feats, lv)) for lv in levels}

    # Minimum clean data per external subject (some BrainLat recordings last 1-3 min).
    n_epochs = pd.Series(load_level(ext_feats, levels[0]).subjects).value_counts()
    min_epochs = int(cfg.external.min_epochs)
    excluded = sorted(n_epochs.index[n_epochs < min_epochs]) + sorted(
        set(ext_participants["subject"]) - set(n_epochs.index)
    )
    if excluded:
        logger.warning(
            "%d external subjects below %d epochs: %s", len(excluded), min_epochs, excluded
        )
    ext_participants = ext_participants[~ext_participants["subject"].isin(excluded)]
    full_pool = set(n_epochs.index[n_epochs >= pool_size])

    run_dir = ensure_dir(resolve_path(cfg.paths.results) / "external" / cfg.external.run_name)
    shards = ensure_dir(run_dir / "shards")
    sites = pd.read_csv(
        resolve_path(ext_cfg.dataset.root) / ext_cfg.dataset.participants_file, sep="\t"
    )[["participant_id", "site"]].rename(columns={"participant_id": "subject"})
    table = ext_participants.merge(sites, on="subject", how="left")
    table["n_epochs"] = table["subject"].map(n_epochs).astype(int)
    table["full_pool"] = table["subject"].isin(full_pool)
    table.to_csv(run_dir / "participants_external.csv", index=False)
    write_json(
        {"min_epochs": min_epochs, "excluded": excluded}, run_dir / "external_exclusions.json"
    )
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
            "development_features": str(dev_feats),
            "external_features": str(ext_feats),
            "feature_sha256": {
                f"{name}:{lv}": sha256_of_file(root / f"{lv}.parquet")
                for name, root in (("development", dev_feats), ("external", ext_feats))
                for lv in levels
            },
            "pool_size": pool_size,
            "external": OmegaConf.to_container(cfg.external, resolve=True),
        },
        run_dir / "manifest.json",
    )

    units = []
    for task_name in cfg.protocol.tasks:
        dev_labels = task_labels(cfg, dev_participants, task_name)
        ext_labels = task_labels(ext_cfg, ext_participants, task_name)
        labels = dev_labels | ext_labels
        for rep in range(int(cfg.external.n_reps)):
            split = {
                "rep": rep,
                "fold": 0,
                "train": sorted(dev_labels),
                "test": sorted(ext_labels),
            }
            split_hash = stable_hash(split)
            for pipe in pipes:
                units.append((pipe, task_name, split, split_hash, labels))
    order = {"quantum": 0, "classical": 1}
    units.sort(key=lambda u: (order[u[0].family], -(u[0].d or 99)))
    logger.info("%d external units with %d workers -> %s", len(units), cfg.compute.n_jobs, run_dir)
    statuses = Parallel(n_jobs=cfg.compute.n_jobs, verbose=5)(
        delayed(run_unit)(
            pipe,
            task_name,
            split["rep"],
            0,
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
    summarize(cfg, run_dir)
    return run_dir


def summarize(cfg: DictConfig, run_dir: Path) -> pd.DataFrame:
    subjects = pd.read_parquet(run_dir / "subject_predictions.parquet")
    folds = pd.read_csv(run_dir / "fold_metrics.csv")
    meta = pd.read_csv(run_dir / "participants_external.csv")
    matched = {}
    for task, g in subjects.groupby("task"):
        labels = g.groupby("subject")["label"].first().to_dict()
        rng = rng_for(cfg.seed, "external-age-match", task)
        matched[task] = set(age_matched(meta, labels, float(cfg.external.age_caliper), rng))
    pd.DataFrame(
        [{"task": t, "subject": s} for t, keep in matched.items() for s in sorted(keep)]
    ).to_csv(run_dir / "age_matched_subjects.csv", index=False)
    site_of = meta.set_index("subject")["site"]
    full = set(meta.loc[meta["full_pool"], "subject"])
    rows = []
    for (task, pid), g in subjects.groupby(["task", "pipeline_id"]):
        rng = rng_for(cfg.seed, "external-bootstrap", task, pid)
        lo, hi = bootstrap_auc(g, int(cfg.external.n_boot), rng)
        f = folds[(folds["task"] == task) & (folds["pipeline_id"] == pid)]
        rows.append(
            {
                "task": task,
                "pipeline_id": pid,
                "model": f["model"].iloc[0],
                "family": f["family"].iloc[0],
                "regime": f["regime"].iloc[0],
                "level": f["level"].iloc[0],
                "d": f["d"].iloc[0],
                "n_reps": len(f),
                "n_subjects": g["subject"].nunique(),
                "external_auc": f["subject_auc"].mean(),
                "external_auc_ci_low": lo,
                "external_auc_ci_high": hi,
                "external_ba": f["subject_balanced_accuracy"].mean(),
                "n_age_matched": len(matched[task]),
                "external_auc_age_matched": _mean_auc(g, matched[task]),
                "n_full_pool": len(full & set(g["subject"])),
                "external_auc_full_pool": _mean_auc(g, full),
            }
            | {
                f"external_auc_site_{site}": _mean_auc(g, set(site_of.index[site_of == site]))
                for site in sorted(site_of.dropna().unique())
            }
        )
    table = pd.DataFrame(rows)
    internal = cfg.external.get("internal_run")
    if internal:
        path = resolve_path(cfg.paths.results) / "benchmark" / internal / "summary.csv"
        ref = pd.read_csv(path)[["task", "pipeline_id", "pooled_auc", "pooled_ba"]]
        ref = ref.rename(columns={"pooled_auc": "internal_auc", "pooled_ba": "internal_ba"})
        table = table.merge(ref, on=["task", "pipeline_id"], how="left")
        table["auc_drop"] = table["internal_auc"] - table["external_auc"]
    table.to_csv(run_dir / "external_summary.csv", index=False)
    with pd.option_context("display.width", 200, "display.max_columns", 20):
        logger.info("external summary:\n%s", table.round(3).to_string(index=False))
    return table
