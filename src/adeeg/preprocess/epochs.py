"""Epoch candidates, artifact rejection and the fixed per-subject epoch pool.

All functions work on plain arrays so they are testable without MNE.
"""

from __future__ import annotations

import mne
import numpy as np

REJECT_OK = ""
REJECT_RELATIVE = "ptp_relative"
REJECT_ABSOLUTE = "ptp_absolute"
REJECT_FLAT = "flat"


def bad_intervals(raw: mne.io.BaseRaw) -> np.ndarray:
    """(n, 2) sample intervals [start, stop) of every `BAD*` annotation."""
    sf = raw.info["sfreq"]
    out = []
    for ann in raw.annotations:
        if ann["description"].upper().startswith("BAD"):
            start = (ann["onset"] - raw.first_time) * sf
            out.append((int(np.floor(start)), int(np.ceil(start + ann["duration"] * sf))))
    return np.array(sorted(out), dtype=np.int64).reshape(-1, 2)


def candidate_onsets(n_times: int, epoch_len: int, bad: np.ndarray) -> np.ndarray:
    """Non-overlapping epoch onsets that never touch a bad interval.

    Greedy packing: walk forward from sample 0; when the next window would
    overlap a bad interval, restart right after that interval. This keeps every
    clean stretch of the recording, unlike a fixed grid that would lose up to one
    epoch of clean signal next to each bad segment.
    """
    onsets: list[int] = []
    start = 0
    bad = bad[np.argsort(bad[:, 0])] if len(bad) else bad
    while start + epoch_len <= n_times:
        stop = start + epoch_len
        overlap = bad[(bad[:, 0] < stop) & (bad[:, 1] > start)] if len(bad) else bad
        if len(overlap):
            start = int(overlap[:, 1].max())
            continue
        onsets.append(start)
        start = stop
    return np.asarray(onsets, dtype=np.int64)


def extract(data: np.ndarray, onsets: np.ndarray, epoch_len: int) -> np.ndarray:
    """(n_channels, n_times) -> (n_epochs, n_channels, epoch_len) without copying per epoch."""
    idx = onsets[:, None] + np.arange(epoch_len)[None, :]
    return np.ascontiguousarray(np.moveaxis(data[:, idx], 1, 0))


def reject(
    epochs_uv: np.ndarray, k_mad: float, abs_ptp_max_uv: float, flat_ptp_min_uv: float
) -> np.ndarray:
    """Rejection reason per epoch ("" = kept).

    Relative criterion per channel: peak-to-peak above median + k * MAD of that
    channel's peak-to-peak across the subject's candidate epochs (MAD scaled to
    the SD of a normal distribution), so a subject with globally larger
    amplitudes is not penalized. Absolute ceiling and flat-channel floor catch
    what the relative rule cannot.
    """
    ptp = epochs_uv.max(axis=-1) - epochs_uv.min(axis=-1)  # (E, C)
    median = np.median(ptp, axis=0)
    mad = 1.4826 * np.median(np.abs(ptp - median), axis=0)
    reasons = np.full(len(ptp), REJECT_OK, dtype=object)
    reasons[(ptp > median + k_mad * mad).any(axis=1)] = REJECT_RELATIVE
    reasons[(ptp > abs_ptp_max_uv).any(axis=1)] = REJECT_ABSOLUTE
    reasons[(ptp < flat_ptp_min_uv).any(axis=1)] = REJECT_FLAT
    return reasons


def pool_indices(n_valid: int, size: int) -> np.ndarray:
    """`size` positions evenly spread over `n_valid` valid epochs (all if fewer).

    Even spacing in time (rather than a random draw) makes the pool identical on
    every run and machine and covers the whole recording, so early and late
    vigilance states are equally represented.
    """
    if n_valid <= size:
        return np.arange(n_valid)
    idx = np.unique(np.round(np.linspace(0, n_valid - 1, size)).astype(int))
    assert len(idx) == size
    return idx
