"""Load one derivative recording and bring it to the common analysis format.

Steps (all parameters in conf/preprocess):
  1. read the EEGLAB file, keep the 19 scalp channels in the configured order,
     attach the standard 10-20 montage. A high-density recording (BrainLat,
     `source_montage: biosemi128`) is first reduced to the nearest source electrode
     of each 10-20 position (adeeg.data.harmonize), renamed to the 10-20 names;
  2. turn EEGLAB `boundary` events into `BAD_boundary` annotations covering
     onset +/- pad. In EEGLAB a boundary event marks the point where ASR cut
     data out; its `duration` is the length of the *removed* data, which is no
     longer in the recording. So only the neighbourhood of the onset is
     marked, where resampling and later band-pass filters ring across the
     discontinuity;
  3. common average reference (the same for every dataset, so that the
     external BrainLat test is preprocessed identically);
  4. common low-pass (harmonization: both datasets arrive with an effective
     ~45 Hz edge but different noise floors above it, which would shift the
     complexity features; features never use content above 40 Hz);
  5. resample to the target rate.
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


def select_nearest(raw: mne.io.BaseRaw, channels: list[str], source_montage: str) -> None:
    """Keep the nearest source electrode of each 10-20 channel, renamed (in place)."""
    from adeeg.data.harmonize import nearest_channel_map

    mapping = nearest_channel_map(channels, source_montage, source_names=raw.ch_names)
    raw.pick([mapping[c][0] for c in channels])
    raw.rename_channels({mapping[c][0]: c for c in channels})
    raw.set_montage(None)


def load_recording(
    path: str | Path,
    channels: list[str],
    sfreq: float,
    reference: str = "average",
    boundary_pad_s: float = 1.0,
    lowpass: dict | None = None,
    source_montage: str | None = None,
) -> mne.io.BaseRaw:
    raw = mne.io.read_raw_eeglab(path, preload=True, verbose="error")
    if source_montage:
        select_nearest(raw, channels, source_montage)
    return prepare_raw(raw, channels, sfreq, reference, boundary_pad_s, str(path), lowpass)


def prepare_raw(
    raw: mne.io.BaseRaw,
    channels: list[str],
    sfreq: float,
    reference: str = "average",
    boundary_pad_s: float = 1.0,
    source: str = "recording",
    lowpass: dict | None = None,
) -> mne.io.BaseRaw:
    """Steps 1-5 of the module docstring on an already loaded recording."""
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
    if lowpass:
        # Zero-phase FIR; its half-length (~0.33 s at 5 Hz transition) stays inside the
        # +/- boundary_pad_s BAD_boundary margins, so ringing never reaches an epoch.
        raw.filter(
            l_freq=None,
            h_freq=lowpass["h_freq"],
            h_trans_bandwidth=lowpass["h_trans_bandwidth"],
            fir_design="firwin",
            verbose="error",
        )
    if raw.info["sfreq"] != sfreq:
        raw.resample(sfreq, verbose="error")
    return raw
