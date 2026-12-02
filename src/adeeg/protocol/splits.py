"""Subject-level outer folds, generated once per task and shared by every model.

Labels are constant within a subject, so stratified K-fold over subjects is the
subject-grouped split. Each repetition reshuffles with its own derived seed.
The folds are written to JSON with a hash; every result row carries that hash
and the statistics refuse to pair rows whose hashes differ.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from sklearn.model_selection import StratifiedKFold

from adeeg.io_utils import read_json, stable_hash, write_json
from adeeg.seeding import derive_seed


def make_splits(
    subjects: list[str],
    labels: np.ndarray,
    n_splits: int,
    n_repeats: int,
    base_seed: int,
    task: str,
) -> dict:
    subjects = list(subjects)
    folds = []
    for rep in range(n_repeats):
        skf = StratifiedKFold(
            n_splits=n_splits, shuffle=True, random_state=derive_seed(base_seed, "outer", task, rep)
        )
        for fold, (train, test) in enumerate(skf.split(np.zeros(len(subjects)), labels)):
            folds.append(
                {
                    "rep": rep,
                    "fold": fold,
                    "train": sorted(subjects[i] for i in train),
                    "test": sorted(subjects[i] for i in test),
                }
            )
    partitions = {
        rep: frozenset(frozenset(f["test"]) for f in folds if f["rep"] == rep)
        for rep in range(n_repeats)
    }
    if len(set(partitions.values())) != n_repeats:
        raise RuntimeError(f"{task}: repetitions produced identical partitions")
    body = {
        "task": task,
        "n_splits": n_splits,
        "n_repeats": n_repeats,
        "base_seed": base_seed,
        "subjects": subjects,
        "labels": [int(x) for x in labels],
        "folds": folds,
    }
    return body | {"hash": stable_hash(body)}


def save_splits(splits: dict, path: Path) -> None:
    write_json(splits, path)


def load_splits(path: Path) -> dict:
    splits = read_json(path)
    body = {k: v for k, v in splits.items() if k != "hash"}
    if stable_hash(body) != splits["hash"]:
        raise ValueError(f"{path}: split hash mismatch (file edited?)")
    return splits


def inner_splits(
    train_subjects: list[str], labels: np.ndarray, n_splits: int, seed: int
) -> list[tuple[np.ndarray, np.ndarray]]:
    """Subject-level inner folds (indices into `train_subjects`)."""
    skf = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=seed)
    return list(skf.split(np.zeros(len(train_subjects)), labels))
