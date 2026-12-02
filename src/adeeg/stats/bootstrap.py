"""Subject-cluster bootstrap of a paired metric difference across repeated CV.

Each replicate resamples subjects (stratified by label, with replacement) and keeps all of
a resampled subject's out-of-fold scores in every repetition. The metric is computed per
repetition on the resampled subjects and averaged over repetitions, separately for the two
pipelines; the replicate statistic is the difference. Scores are never averaged across
repetitions first, which would evaluate an ensemble instead of the pipeline.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
import pandas as pd


def cluster_bootstrap_delta(
    subject_preds: pd.DataFrame,
    pipeline_a: str,
    pipeline_b: str,
    metric: Callable[[np.ndarray, np.ndarray], float],
    n_boot: int = 5000,
    seed: int = 0,
    alpha: float = 0.05,
) -> dict:
    """`subject_preds` columns: pipeline_id, rep, subject, label, score (one task)."""
    rng = np.random.default_rng(seed)
    wide = {}
    for pid in (pipeline_a, pipeline_b):
        sub = subject_preds[subject_preds["pipeline_id"] == pid]
        wide[pid] = sub.pivot_table(index="subject", columns="rep", values="score")
    subjects = wide[pipeline_a].index.intersection(wide[pipeline_b].index)
    labels = (
        subject_preds.drop_duplicates("subject")
        .set_index("subject")
        .loc[subjects, "label"]
        .to_numpy()
    )
    A = wide[pipeline_a].loc[subjects].to_numpy()  # (n_subjects, n_reps)
    B = wide[pipeline_b].loc[subjects].to_numpy()
    strata = [np.flatnonzero(labels == c) for c in np.unique(labels)]

    def stat(idx: np.ndarray) -> float:
        y = labels[idx]
        da = np.mean([metric(y, A[idx, r]) for r in range(A.shape[1])])
        db = np.mean([metric(y, B[idx, r]) for r in range(B.shape[1])])
        return da - db

    observed = stat(np.arange(len(subjects)))
    reps = np.empty(n_boot)
    for i in range(n_boot):
        idx = np.concatenate([rng.choice(s, len(s), replace=True) for s in strata])
        reps[i] = stat(idx)
    lo, hi = np.quantile(reps, [alpha / 2, 1 - alpha / 2])
    return {
        "delta": float(observed),
        "ci_low": float(lo),
        "ci_high": float(hi),
        "n_boot": n_boot,
        "n_subjects": int(len(subjects)),
    }
