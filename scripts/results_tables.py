"""Markdown tables for docs/results.md from the outputs of one benchmark run.

    python scripts/results_tables.py results/server/remote --run main > /tmp/tables.md

Reads, under the given results root: benchmark/<run>/summary.csv, stats/<run>/comparisons.csv,
permutation/*/result.json and robustness/<run>/robustness_summary.csv (each section is
skipped when its file is missing). Pure reporting: no statistic is recomputed here.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

# Subject-independent literature references and majority baselines (protocol section 10).
REFERENCE_BA = {"AD_CN": 0.877, "FTD_CN": 0.827, "AD_FTD": 0.780}
MAJORITY = {"AD_CN": 0.554, "FTD_CN": 0.558, "AD_FTD": 0.610}


def fmt(value, digits: int = 3) -> str:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return ""
    if isinstance(value, float):
        return f"{value:.{digits}f}"
    return str(value)


def markdown(frame: pd.DataFrame) -> str:
    header = "| " + " | ".join(frame.columns) + " |"
    rule = "|" + "|".join("---" for _ in frame.columns) + "|"
    rows = ["| " + " | ".join(fmt(v) for v in row) + " |" for row in frame.itertuples(False)]
    return "\n".join([header, rule, *rows])


def summary_section(path: Path, top: int) -> list[str]:
    summary = pd.read_csv(path)
    out = ["## Pipelines (pooled out-of-fold, subject level)", ""]
    for task, sub in summary.groupby("task", sort=False):
        sub = sub.sort_values("pooled_auc", ascending=False).head(top)
        ref, majority = REFERENCE_BA.get(task, float("nan")), MAJORITY.get(task, float("nan"))
        title = f"### {task} (top {len(sub)}; literature BA {ref:.3f}, majority {majority:.3f})"
        out += [title, ""]
        table = pd.DataFrame(
            {
                "pipeline": sub["pipeline_id"],
                "family": sub["family"],
                "fold AUC": [
                    f"{m:.3f} ± {s:.3f}"
                    for m, s in zip(sub["fold_auc_mean"], sub["fold_auc_sd"], strict=True)
                ],
                "pooled AUC": sub["pooled_auc"],
                "pooled BA": sub["pooled_ba"],
                "fold BA": sub["fold_ba_mean"],
                "epoch AUC": sub["epoch_auc_mean"],
                "s/fold": sub["seconds_per_fold"].round(1),
            }
        )
        out += [markdown(table), ""]
    return out


def comparisons_section(path: Path) -> list[str]:
    comp = pd.read_csv(path)
    out = ["## Pre-specified comparisons (A - B, fold subject AUC)", ""]
    for family, sub in comp.groupby("family", sort=False):
        table = pd.DataFrame(
            {
                "comparison": sub["comparison"],
                "task": sub["task"],
                "A": sub["metric_a"],
                "B": sub["metric_b"],
                "delta [corrected t 95% CI]": [
                    f"{d:+.3f} [{lo:+.3f}, {hi:+.3f}]"
                    for d, lo, hi in zip(
                        sub["delta"], sub["t_ci_low"], sub["t_ci_high"], strict=True
                    )
                ],
                "p": sub["p"],
                "p adj": sub["p_adjusted"],
                "P(B>A) / ROPE / P(A>B)": [
                    f"{left:.2f} / {rope:.2f} / {right:.2f}"
                    for left, rope, right in zip(
                        sub["p_left"], sub["p_rope"], sub["p_right"], strict=True
                    )
                ],
                "decision": sub["decision"],
                "boot delta pooled AUC [95% CI]": [
                    f"{d:+.3f} [{lo:+.3f}, {hi:+.3f}]"
                    for d, lo, hi in zip(
                        sub["boot_delta_pooled_auc"],
                        sub["boot_ci_low"],
                        sub["boot_ci_high"],
                        strict=True,
                    )
                ],
                "MDE": sub["mde"],
            }
        )
        out += [f"### {family}", "", markdown(table), ""]
    return out


def permutation_section(root: Path) -> list[str]:
    rows = [json.loads(p.read_text()) for p in sorted(root.glob("*/result.json"))]
    if not rows:
        return []
    table = pd.DataFrame(rows)
    wanted = ["task", "pipeline_id", "n_perm_done", "observed_auc", "null_mean", "null_q95", "p"]
    cols = [c for c in wanted if c in table]
    return ["## Permutation tests (1 x 5 folds, repetition 0)", "", markdown(table[cols]), ""]


def robustness_section(path: Path) -> list[str]:
    table = pd.read_csv(path)
    return ["## Robustness of the primary quantum configuration", "", markdown(table), ""]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("results", type=Path, help="results root (e.g. results/server/remote)")
    parser.add_argument("--run", default="main")
    parser.add_argument("--top", type=int, default=15, help="pipelines per task")
    args = parser.parse_args()
    sections: list[str] = [f"<!-- generated by scripts/results_tables.py, run {args.run} -->", ""]
    summary = args.results / "benchmark" / args.run / "summary.csv"
    comparisons = args.results / "stats" / args.run / "comparisons.csv"
    robustness = args.results / "robustness" / args.run / "robustness_summary.csv"
    if summary.exists():
        sections += summary_section(summary, args.top)
    if comparisons.exists():
        sections += comparisons_section(comparisons)
    sections += permutation_section(args.results / "permutation")
    if robustness.exists():
        sections += robustness_section(robustness)
    print("\n".join(sections))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
