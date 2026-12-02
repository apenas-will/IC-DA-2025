"""Training epochs per subject, identical for every model.

From each training subject's fixed pool, K_c epochs are drawn, where K_c is
larger for the minority class so that both classes contribute the same number
of training epochs (K_c = round(K * n_max / n_c)). Class balance is therefore
handled the same way for every model, instead of through class weights that
some models (kNN, GNB, VQC) do not support equally.

The draw for subject s in repetition r uses seed derive_seed(base, s, r): it does
not depend on the task, the fold or the model, so every pipeline in a
repetition trains on exactly the same epochs of a given subject.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from adeeg.io_utils import stable_hash
from adeeg.seeding import rng_for


def epochs_per_class(labels_by_subject: dict[str, int], k: int) -> dict[int, int]:
    counts = pd.Series(labels_by_subject).value_counts().to_dict()
    n_max = max(counts.values())
    return {c: int(round(k * n_max / n)) for c, n in counts.items()}


def training_rows(
    pool: pd.DataFrame, labels_by_subject: dict[str, int], k: int, rep: int, base_seed: int
) -> np.ndarray:
    """Row positions (into `pool`) of the training epochs of the given subjects.

    `pool` has one row per pool epoch with columns `subject` and `pool_rank`.
    """
    per_class = epochs_per_class(labels_by_subject, k)
    rows = []
    for subject, label in sorted(labels_by_subject.items()):
        positions = np.flatnonzero(pool["subject"].to_numpy() == subject)
        n = min(per_class[label], len(positions))
        chosen = rng_for(base_seed, "subsample", subject, rep).choice(
            len(positions), n, replace=False
        )
        rows.append(positions[np.sort(chosen)])
    return np.concatenate(rows)


def subsample_hash(rows: np.ndarray) -> str:
    return stable_hash(rows.tolist())
