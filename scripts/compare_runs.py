"""Compare two consolidated benchmark runs of the same configuration (e.g. Mac vs server).

    python scripts/compare_runs.py results/benchmark/feasibility-permuted \
        results/server-pull/benchmark/feasibility-permuted [--atol 1e-6]

Reports, per pipeline, the max absolute difference of subject scores and whether any
subject-level decision (score > 0) flips. Exit code 1 if any decision flips.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

KEYS = ["task", "pipeline_id", "rep", "fold", "subject"]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("run_a", type=Path)
    parser.add_argument("run_b", type=Path)
    parser.add_argument("--atol", type=float, default=1e-6)
    args = parser.parse_args()
    a = pd.read_parquet(args.run_a / "subject_predictions.parquet")[KEYS + ["score"]]
    b = pd.read_parquet(args.run_b / "subject_predictions.parquet")[KEYS + ["score"]]
    joined = a.merge(b, on=KEYS, suffixes=("_a", "_b"), how="outer", indicator=True)
    missing = joined[joined["_merge"] != "both"]
    both = joined[joined["_merge"] == "both"].copy()
    both["abs_diff"] = (both["score_a"] - both["score_b"]).abs()
    both["flip"] = (both["score_a"] > 0) != (both["score_b"] > 0)
    per_pipe = both.groupby("pipeline_id").agg(
        max_abs_diff=("abs_diff", "max"), flips=("flip", "sum"), n=("flip", "size")
    )
    per_pipe["within_atol"] = per_pipe["max_abs_diff"] <= args.atol
    with pd.option_context("display.width", 200, "display.max_rows", 200):
        print(per_pipe.sort_values("max_abs_diff", ascending=False).to_string())
    print(
        f"\nrows only in one run: {len(missing)}; pipelines beyond atol: "
        f"{int((~per_pipe['within_atol']).sum())}; decision flips: {int(both['flip'].sum())}"
    )
    return 1 if both["flip"].any() or len(missing) else 0


if __name__ == "__main__":
    np.seterr(all="ignore")
    sys.exit(main())
