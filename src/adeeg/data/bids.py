"""Participants table and recording paths of a BIDS dataset (dataset config driven)."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from omegaconf import DictConfig

from adeeg.config import resolve_path


def dataset_root(ds: DictConfig) -> Path:
    return resolve_path(ds.root)


def load_participants(ds: DictConfig) -> pd.DataFrame:
    """One row per subject: subject, group (AD/FTD/CN), age, sex, mmse.

    MMSE is kept for description and severity sensitivity analyses only; it
    must never be used as a model input (all controls score 30 in ds004504).
    """
    table = pd.read_csv(dataset_root(ds) / ds.participants_file, sep="\t")
    groups = dict(ds.groups)
    out = pd.DataFrame(
        {
            "subject": table["participant_id"].astype(str),
            "group": table[ds.label_column].map(groups),
            "age": pd.to_numeric(table.get("Age"), errors="coerce"),
            "sex": table.get("Gender"),
            "mmse": pd.to_numeric(table.get("MMSE"), errors="coerce"),
        }
    )
    if out["group"].isna().any():
        bad = out.loc[out["group"].isna(), "subject"].tolist()
        raise ValueError(f"unknown {ds.label_column} codes for {bad}")
    return out.sort_values("subject").reset_index(drop=True)


def recording_path(ds: DictConfig, subject: str) -> Path:
    pattern = ds.recordings_glob.replace("sub-*", subject)
    matches = sorted(dataset_root(ds).glob(pattern))
    if len(matches) != 1:
        raise FileNotFoundError(f"expected one recording for {subject} ({pattern}), got {matches}")
    return matches[0]


def select_subjects(participants: pd.DataFrame, max_per_group: int | None) -> pd.DataFrame:
    """All subjects, or the first `max_per_group` of each group (smoke runs).

    Deterministic (sorted by subject id), so a smoke run always uses the same
    subjects on every machine.
    """
    if not max_per_group:
        return participants
    return (
        participants.groupby("group")
        .head(max_per_group)
        .sort_values("subject")
        .reset_index(drop=True)
    )
