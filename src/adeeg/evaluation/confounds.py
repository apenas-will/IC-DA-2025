"""Confound analyses of protocol section 11.6 (implemented post hoc; protocol section 14).

The analyses were pre-specified in the frozen protocol but missing from the frozen code; the
user decided on 2026-12-03 to implement them after the internal results had been seen. This
module only adds files: every frozen module is reused unchanged (`run_unit`, splits, training
subsample, input chain, consolidation, paired statistics).

    python -m adeeg.evaluation.confounds [hydra overrides, e.g. compute.n_jobs=8]

Pipelines are told apart by their `level` string (part of the pipeline id):
  region              EEG features (117 region-level features)
  covar-agesex        age and sex only            covar-sex / covar-age   one covariate
  region+agesex       EEG + age + sex             region+sex / region+age  EEG + one covariate
  region-resid        EEG features residualized on age and sex inside each outer fold
Covariates are per-subject constants repeated on every epoch (sex coded 1 = female).
Residualization fits, per outer fold, an OLS of every feature on [1, age, sex] using the pool
epochs of the training subjects only (covariates, never labels) and subtracts the fitted
part from all epochs. The age-matched FTD x CN subset (1:1, caliper 3 y, metadata only) gets
its own 10 x 5 subject folds.

Paired comparisons (A - B, same splits and training subsample; `adeeg.stats.task.compare`):
  secondary (Holm over the 5 tests, as pre-specified pairs):
    eeg_vs_agesex (3 tasks), eegsex_vs_sex (AD_CN), eegage_vs_age (FTD_CN)
  sensitivity (descriptive): EEG+age+sex vs EEG; residualized vs original for logreg-A,
    SVM-RBF and QSVM-IQP (d = 8); the H1 pair after residualization and in the age-matched
    FTD x CN subset.
"""

from __future__ import annotations

import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from omegaconf import DictConfig

from adeeg.config import compose_config, resolve_path
from adeeg.data.bids import load_participants
from adeeg.evaluation.consolidate import consolidate
from adeeg.evaluation.external import age_matched
from adeeg.evaluation.runner import LevelData, Pipeline, run_unit
from adeeg.evaluation.task import get_splits, load_level, task_labels
from adeeg.features.task import features_dir
from adeeg.io_utils import ensure_dir, write_json
from adeeg.logging_utils import get_logger
from adeeg.preprocess.task import interim_dir
from adeeg.protocol.splits import make_splits
from adeeg.seeding import derive_seed, rng_for
from adeeg.stats.task import compare
from adeeg.stats.tests import adjust

logger = get_logger(__name__)

COVARIATES = {"agesex": ["age", "sex"], "sex": ["sex"], "age": ["age"]}
AGEMATCHED = "FTD_CN_agematched"


def covariate_matrix(data: LevelData, participants: pd.DataFrame, names: list[str]) -> np.ndarray:
    meta = participants.set_index("subject")
    cols = []
    for name in names:
        if name == "sex":
            values = (meta["sex"].astype(str).str.upper() == "F").astype(float)
        else:
            values = meta[name].astype(float)
        cols.append(values.reindex(data.subjects).to_numpy())
    return np.column_stack(cols)


def with_covariates(
    data: LevelData, participants: pd.DataFrame, names: list[str], eeg: bool, key: str
) -> LevelData:
    cov = covariate_matrix(data, participants, names)
    columns = [f"covar_{n}" for n in names]
    if eeg:
        return replace(
            data, X=np.hstack([data.X, cov]), columns=data.columns + columns, feature_key=key
        )
    return replace(data, X=cov, columns=columns, feature_key=key)


def residualize(
    data: LevelData, participants: pd.DataFrame, train_subjects: list[str]
) -> LevelData:
    """Features minus their OLS prediction from [1, age, sex], fitted on training subjects."""
    cov = covariate_matrix(data, participants, ["age", "sex"])
    design = np.column_stack([np.ones(len(cov)), cov])
    train = np.isin(data.subjects, train_subjects)
    X = data.X.copy()
    for j in range(X.shape[1]):
        ok = train & np.isfinite(X[:, j])
        if ok.sum() <= design.shape[1]:
            continue
        beta, *_ = np.linalg.lstsq(design[ok], X[ok, j], rcond=None)
        X[:, j] = X[:, j] - design @ beta  # NaNs stay NaN (imputed in-fold later)
    return replace(data, X=X, feature_key=data.feature_key + "-resid")


def _resid_unit(pipe, task, split, split_hash, labels, base, participants, settings, shards):
    data = residualize(base, participants, list(split["train"]))
    return run_unit(
        pipe, task, split["rep"], split["fold"], split, split_hash, labels, data, settings, shards
    )


def build_units(cfg: DictConfig, participants: pd.DataFrame, region: LevelData) -> list[tuple]:
    logreg = lambda level: Pipeline("logreg", "A", level, None)  # noqa: E731
    rbf = lambda level: Pipeline("svm_rbf", "B", level, 8)  # noqa: E731
    iqp = lambda level: Pipeline("qsvm_iqp", "B", level, 8)  # noqa: E731
    datasets = {"region": region}
    for name, cols in COVARIATES.items():
        datasets[f"covar-{name}"] = with_covariates(
            region, participants, cols, eeg=False, key=f"covar-{name}"
        )
        datasets[f"region+{name}"] = with_covariates(
            region, participants, cols, eeg=True, key=f"{region.feature_key}+{name}"
        )
    per_task = {
        "AD_CN": ["covar-sex", "region+sex"],
        "FTD_CN": ["covar-age", "region+age"],
        "AD_FTD": [],
    }
    units = []  # (kind, pipe, task, split, split_hash, labels, data)
    for task in cfg.protocol.tasks:
        labels = task_labels(cfg, participants, task)
        splits = get_splits(cfg, task, labels)
        plain = [logreg("region"), logreg("covar-agesex"), logreg("region+agesex"), rbf("region"),
                 iqp("region")] + [logreg(lv) for lv in per_task[task]]
        resid = [logreg("region-resid"), rbf("region-resid"), iqp("region-resid")]
        for split in splits["folds"]:
            for pipe in plain:
                units.append(("plain", pipe, task, split, splits["hash"], labels,
                              datasets[pipe.level]))
            for pipe in resid:
                units.append(("resid", pipe, task, split, splits["hash"], labels, region))
    # Age-matched FTD x CN subset with its own folds.
    labels = task_labels(cfg, participants, "FTD_CN")
    meta = participants[["subject", "age"]]
    keep = age_matched(meta, labels, 3.0, rng_for(cfg.seed, "agematch", "FTD_CN"))
    sub = {s: labels[s] for s in keep}
    subjects = sorted(sub)
    splits = make_splits(
        subjects,
        np.array([sub[s] for s in subjects]),
        cfg.protocol.outer.n_splits,
        cfg.protocol.outer.n_repeats,
        derive_seed(cfg.seed, "agematched-splits"),
        AGEMATCHED,
    )
    for split in splits["folds"]:
        for pipe in [logreg("region"), rbf("region"), iqp("region")]:
            units.append(("plain", pipe, AGEMATCHED, split, splits["hash"], sub, region))
    logger.info("age-matched FTD x CN subset: %d subjects (%d FTD)", len(sub), sum(sub.values()))
    return units


COMPARISONS = [
    # (family, name, tasks, a (model, level), b (model, level))
    ("secondary", "eeg_vs_agesex", ["AD_CN", "FTD_CN", "AD_FTD"], ("logreg", "region"),
     ("logreg", "covar-agesex")),
    ("secondary", "eegsex_vs_sex", ["AD_CN"], ("logreg", "region+sex"), ("logreg", "covar-sex")),
    ("secondary", "eegage_vs_age", ["FTD_CN"], ("logreg", "region+age"), ("logreg", "covar-age")),
    ("sensitivity", "eeg_agesex_vs_eeg", ["AD_CN", "FTD_CN", "AD_FTD"],
     ("logreg", "region+agesex"), ("logreg", "region")),
    ("sensitivity", "logreg_resid_vs_orig", ["AD_CN", "FTD_CN", "AD_FTD"],
     ("logreg", "region-resid"), ("logreg", "region")),
    ("sensitivity", "rbf_resid_vs_orig", ["AD_CN", "FTD_CN", "AD_FTD"],
     ("svm_rbf", "region-resid"), ("svm_rbf", "region")),
    ("sensitivity", "iqp_resid_vs_orig", ["AD_CN", "FTD_CN", "AD_FTD"],
     ("qsvm_iqp", "region-resid"), ("qsvm_iqp", "region")),
    ("sensitivity", "iqp_vs_rbf_resid", ["AD_CN", "FTD_CN", "AD_FTD"],
     ("qsvm_iqp", "region-resid"), ("svm_rbf", "region-resid")),
    ("sensitivity", "iqp_vs_rbf_agematched", [AGEMATCHED], ("qsvm_iqp", "region"),
     ("svm_rbf", "region")),
]


def _pid(model: str, level: str) -> str:
    regime, d = ("A", None) if model == "logreg" else ("B", 8)
    return Pipeline(model, regime, level, d).id


def statistics(cfg: DictConfig, run_dir: Path) -> pd.DataFrame:
    subjects = pd.read_parquet(run_dir / "subject_predictions.parquet")
    folds = pd.read_csv(run_dir / "fold_metrics.csv")
    rows = []
    for family, name, tasks, a, b in COMPARISONS:
        for task in tasks:
            res = compare(
                subjects, folds, task, _pid(*a), _pid(*b), cfg.stats.metric,
                float(cfg.stats.rope), int(cfg.stats.n_boot), int(cfg.seed),
            )
            rows.append({"family": family, "comparison": name, "a": _pid(*a), "b": _pid(*b)}
                        | res)
    frame = pd.DataFrame(rows)
    sec = frame["family"] == "secondary"
    frame["p_adjusted"] = np.nan
    frame.loc[sec, "p_adjusted"] = adjust(frame.loc[sec, "p"], "holm")
    frame.to_csv(run_dir / "comparisons.csv", index=False)
    return frame


def run(cfg: DictConfig, run_name: str = "main") -> pd.DataFrame:
    participants = load_participants(cfg.dataset)
    feats = features_dir(cfg, interim_dir(cfg, participants["subject"].tolist()))
    region = load_level(feats, "region")
    run_dir = ensure_dir(resolve_path(cfg.paths.results) / "confounds" / run_name)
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
    units = build_units(cfg, participants, region)
    write_json(
        {"n_units": len(units), "features_dir": str(feats), "settings": settings,
         "note": "post hoc implementation of protocol 11.6 (see protocol section 14)"},
        run_dir / "manifest.json",
    )
    units.sort(key=lambda u: u[1].model != "qsvm_iqp")  # slow units first
    logger.info("%d confound units with %d workers -> %s", len(units), cfg.compute.n_jobs,
                run_dir)

    def job(kind, pipe, task, split, split_hash, labels, data):
        if kind == "resid":
            return delayed(_resid_unit)(pipe, task, split, split_hash, labels, data,
                                        participants, settings, shards)
        return delayed(run_unit)(pipe, task, split["rep"], split["fold"], split, split_hash,
                                 labels, data, settings, shards)

    statuses = Parallel(n_jobs=cfg.compute.n_jobs, verbose=5)(job(*u) for u in units)
    logger.info("units: %s", pd.Series(statuses).value_counts().to_dict())
    consolidate(run_dir)
    result = statistics(cfg, run_dir)
    cols = ["family", "comparison", "task", "metric_a", "metric_b", "delta", "t_ci_low",
            "t_ci_high", "p", "p_adjusted", "p_rope", "decision", "mde"]
    logger.info("confound comparisons:\n%s", result[cols].round(3).to_string(index=False))
    return result


def main(argv: list[str] | None = None) -> None:
    cfg = compose_config(*(sys.argv[1:] if argv is None else argv))
    run(cfg)


if __name__ == "__main__":
    main()
