"""Load one derivative recording and bring it to the common analysis format.

Steps (all parameters in conf/preprocess):
  1. read the EEGLAB file, keep the 19 scalp channels in the configured order,
     attach the standard 10-20 montage;
  2. turn EEGLAB `boundary` events into `BAD_boundary` annotations covering
     onset +/- pad. In EEGLAB a boundary event marks the point where ASR cut
     data out; its `duration` is the length of the *removed* data, which is no
     longer in the recording. So only the neighbourhood of the onset is
     marked, where resampling and later band-pass filters ring across the
     discontinuity;
  3. common average reference (the same for every dataset, so that the
     external BrainLat test is preprocessed identically);
  4. resample to the target rate.
"""

from __future__ import annotations

from pathlib import Path

import mne
import numpy as np


def boundary_annotations(raw: mne.io.BaseRaw, pad_s: float) -> mne.Annotations:
    """Replace `boundary` annotations by padded `BAD_boundary` ones."""
    ann = raw.annotations
    is_boundary = np.array([d.lower() == "boundary" for d in ann.description], dtype=bool)
    keep = ann[~is_boundary] if len(ann) else ann
    onsets = np.asarray(ann.onset)[is_boundary] - raw.first_time
    starts = np.clip(onsets - pad_s, 0.0, None)
    ends = np.clip(onsets + pad_s, None, raw.times[-1])
    bad = mne.Annotations(
        onset=starts + raw.first_time,
        duration=ends - starts,
        description=["BAD_boundary"] * len(starts),
        orig_time=ann.orig_time,
    )
    return keep + bad if len(keep) else bad


def load_recording(
    path: str | Path,
    channels: list[str],
    sfreq: float,
    reference: str = "average",
    boundary_pad_s: float = 1.0,
) -> mne.io.BaseRaw:
    raw = mne.io.read_raw_eeglab(path, preload=True, verbose="error")
    return prepare_raw(raw, channels, sfreq, reference, boundary_pad_s, source=str(path))


def prepare_raw(
    raw: mne.io.BaseRaw,
    channels: list[str],
    sfreq: float,
    reference: str = "average",
    boundary_pad_s: float = 1.0,
    source: str = "recording",
) -> mne.io.BaseRaw:
    """Steps 1-4 of the module docstring on an already loaded recording."""
    path = source
    missing = sorted(set(channels) - set(raw.ch_names))
    if missing:
        raise ValueError(f"{path}: missing channels {missing}")
    raw.pick(channels)
    raw.reorder_channels(channels)
    raw.set_montage("standard_1020", on_missing="raise", verbose="error")
    raw.set_annotations(boundary_annotations(raw, boundary_pad_s))
    if reference == "average":
        raw.set_eeg_reference("average", projection=False, verbose="error")
    elif reference != "none":
        raise ValueError(f"unsupported reference {reference!r}")
    if raw.info["sfreq"] != sfreq:
        raw.resample(sfreq, verbose="error")
    return raw
