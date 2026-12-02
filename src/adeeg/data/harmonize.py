"""Harmonization of an external high-density recording (BrainLat, Biosemi 128) to the
19-channel 10-20 layout of ds004504, decided before any external result is seen.

Each 10-20 target is represented by the nearest source electrode on the head sphere
(standard positions; ds004504's old names T3/T4/T5/T6 are T7/T8/P7/P8). Nearest-electrode
selection keeps real signals (no interpolation smoothing); the mapping must be one-to-one.
"""

from __future__ import annotations

import mne
import numpy as np

OLD_TO_NEW = {"T3": "T7", "T4": "T8", "T5": "P7", "T6": "P8"}


def target_positions(channels: list[str]) -> np.ndarray:
    montage = mne.channels.make_standard_montage("standard_1020")
    pos = montage.get_positions()["ch_pos"]
    return np.array([pos[OLD_TO_NEW.get(c, c)] for c in channels])


def nearest_channel_map(
    channels: list[str], source_montage: str = "biosemi128", source_names: list[str] | None = None
) -> dict[str, tuple[str, float]]:
    """Target 10-20 name -> (source electrode, distance in mm), one-to-one."""
    src = mne.channels.make_standard_montage(source_montage).get_positions()["ch_pos"]
    names = [n for n in (source_names or list(src)) if n in src]
    src_xyz = np.array([src[n] for n in names])
    tgt_xyz = target_positions(channels)
    # Directions on the unit sphere: montages differ in head radius, not in layout.
    unit = lambda a: a / np.linalg.norm(a, axis=1, keepdims=True)  # noqa: E731
    dist = np.linalg.norm(unit(tgt_xyz)[:, None, :] - unit(src_xyz)[None, :, :], axis=-1)
    mapping, used = {}, set()
    for i in np.argsort(dist.min(axis=1)):  # assign the best-matched targets first
        for j in np.argsort(dist[i]):
            if names[j] not in used:
                used.add(names[j])
                mapping[channels[i]] = (names[j], float(dist[i, j] * 95.0))  # ~mm on a 95-mm head
                break
    return {c: mapping[c] for c in channels}
