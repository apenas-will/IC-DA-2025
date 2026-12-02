"""task=stats: the pre-specified comparisons, computed only from consolidated predictions.

For every comparison (A - B) and task:
  - paired fold-level differences of the metric, aligned on (rep, fold), after checking
    that both pipelines used identical splits and training subsamples;
  - Bouckaert-Frank corrected t-test (n_test/n_train from the actual fold sizes);
  - the same model as a Bayesian posterior with a ROPE, and its decision;
  - subject-cluster bootstrap CI of the difference in pooled-per-repetition AUC;
  - minimum detectable effect from the observed SD of the paired differences.
Multiplicity is corrected within each family as configured (Holm / BH / none).
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from omegaconf import DictConfig
from sklearn.metrics import roc_auc_score

from adeeg.config import resolve_path
from adeeg.evaluation.consolidate import check_pairing
from adeeg.io_utils import ensure_dir
from adeeg.logging_utils import get_logger
from adeeg.stats.bootstrap import cluster_bootstrap_delta
from adeeg.stats.tests import (
    adjust,
    bayesian_correlated_ttest,
    corrected_ttest,
    decision,
    mde_corrected_ttest,
)

logger = get_logger(__name__)


def resolve_pipeline(manifest: dict, spec: DictConfig) -> str | None:
    for pid, p in manifest["pipelines"].items():
        if (p["model"], p["regime"], p["level"], p["d"]) == (
            spec.model,
            spec.regime,
            spec.level,
            spec.get("d"),
        ):
            return pid
    return None


def compare(
    subjects: pd.DataFrame,
    folds: pd.DataFrame,
    task: str,
    a: str,
    b: str,
    metric: str,
    rope: float,
    n_boot: int,
    seed: int,
) -> dict:
    sub = subjects[subjects["task"] == task]
    check_pairing(sub, a, b)
    fa = folds[(folds["task"] == task) & (folds["pipeline_id"] == a)].set_index(["rep", "fold"])
    fb = folds[(folds["task"] == task) & (folds["pipeline_id"] == b)].set_index(["rep", "fold"])
    joined = fa[[metric]].join(fb[[metric]], rsuffix="_b", how="inner").sort_index()
    diffs = (joined[metric] - joined[f"{metric}_b"]).to_numpy()
    n_subjects = sub.loc[sub["pipeline_id"] == a].groupby(["rep"])["subject"].nunique().max()
    n_test = sub.loc[sub["pipeline_id"] == a].groupby(["rep", "fold"])["subject"].nunique().mean()
    n_train = n_subjects - n_test
    t = corrected_ttest(diffs, n_train=n_train, n_test=n_test)
    bayes = bayesian_correlated_ttest(diffs, rho=n_test / n_subjects, rope=rope)
    boot = cluster_bootstrap_delta(
        sub[sub["pipeline_id"].isin([a, b])], a, b, roc_auc_score, n_boot=n_boot, seed=seed
    )
    return {
        "task": task,
        "n_folds": len(diffs),
        "metric_a": float(joined[metric].mean()),
        "metric_b": float(joined[f"{metric}_b"].mean()),
        "delta": t["mean"],
        "t_ci_low": t["ci_low"],
        "t_ci_high": t["ci_high"],
        "t": t["t"],
        "df": t["df"],
        "p": t["p"],
        "p_left": bayes["p_left"],
        "p_rope": bayes["p_rope"],
        "p_right": bayes["p_right"],
        "decision": decision(bayes),
        "boot_delta_pooled_auc": boot["delta"],
        "boot_ci_low": boot["ci_low"],
        "boot_ci_high": boot["ci_high"],
        "mde": mde_corrected_ttest(float(np.std(diffs, ddof=1)), len(diffs), n_train, n_test),
    }


def run(cfg: DictConfig, out_dir: Path) -> pd.DataFrame:
    sc = cfg.stats
    run_dir = resolve_path(cfg.paths.results) / "benchmark" / sc.run_name
    subjects = pd.read_parquet(run_dir / "subject_predictions.parquet")
    folds = pd.read_csv(run_dir / "fold_metrics.csv")
    manifest = json.loads((run_dir / "manifest.json").read_text())
    tasks = sorted(subjects["task"].unique())
    rows = []
    for family, fam in sc.families.items():
        fam_rows = []
        for comp in fam.comparisons:
            a, b = resolve_pipeline(manifest, comp.a), resolve_pipeline(manifest, comp.b)
            if a is None or b is None:
                logger.warning("skip %s/%s: pipeline not in this run", family, comp.name)
                continue
            for task in tasks:
                res = compare(
                    subjects, folds, task, a, b, sc.metric, sc.rope, sc.n_boot, int(cfg.seed)
                )
                fam_rows.append({"family": family, "comparison": comp.name, "a": a, "b": b} | res)
        if not fam_rows:
            continue
        frame = pd.DataFrame(fam_rows)
        if fam.correction == "none":
            frame["p_adjusted"] = np.nan
        elif family == "exploratory":
            method = str(fam.correction)
            frame["p_adjusted"] = frame.groupby("task")["p"].transform(
                lambda p, method=method: adjust(p, method)
            )
        else:
            frame["p_adjusted"] = adjust(frame["p"], fam.correction)
        rows.append(frame)
    result = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
    dest = ensure_dir(resolve_path(cfg.paths.results) / "stats" / sc.run_name)
    for path in (dest / "comparisons.csv", out_dir / "comparisons.csv"):
        result.to_csv(path, index=False)
    if len(result):
        cols = [
            "family",
            "comparison",
            "task",
            "n_folds",
            "metric_a",
            "metric_b",
            "delta",
            "t_ci_low",
            "t_ci_high",
            "p",
            "p_adjusted",
            "p_rope",
            "decision",
            "mde",
        ]
        with pd.option_context("display.width", 220, "display.max_columns", 20):
            logger.info("comparisons (A - B):\n%s", result[cols].round(3).to_string(index=False))
    return result
