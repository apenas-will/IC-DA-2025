"""Spatial aggregation of per-channel features into the two compared levels.

channel level: `<feature>__<channel>`
region level:  `<feature>__<region>` (mean over the region's channels) and
               `<feature>__asym` (mean over homologous pairs of left minus right)
"""

from __future__ import annotations

import warnings

import numpy as np

FAMILY_PREFIXES = {
    "relpow_": "spectral",
    "ratio_": "spectral",
    "iaf_": "spectral",
    "ap_": "aperiodic",
    "sampen": "complexity",
    "permen": "complexity",
    "lzc": "complexity",
    "hfd": "complexity",
    "aecc_": "connectivity",
    "cov_": "covariance",
}


def family_of(feature: str) -> str:
    for prefix, family in FAMILY_PREFIXES.items():
        if feature.startswith(prefix):
            return family
    raise KeyError(f"no family for feature {feature!r}")


def channel_level(per_channel: dict[str, np.ndarray], channels: list[str]) -> dict[str, np.ndarray]:
    return {
        f"{feat}__{ch}": values[:, i]
        for feat, values in per_channel.items()
        for i, ch in enumerate(channels)
    }


def region_level(
    per_channel: dict[str, np.ndarray],
    channels: list[str],
    regions: dict[str, list[str]],
    pairs: list[list[str]],
    asymmetry_features: list[str],
) -> dict[str, np.ndarray]:
    idx = {c: i for i, c in enumerate(channels)}
    out: dict[str, np.ndarray] = {}
    with warnings.catch_warnings():  # all-NaN region (e.g. every aperiodic fit failed) -> NaN
        warnings.simplefilter("ignore", RuntimeWarning)
        return _region_level(per_channel, idx, regions, pairs, asymmetry_features, out)


def _region_level(per_channel, idx, regions, pairs, asymmetry_features, out):
    for feat, values in per_channel.items():
        for region, chs in regions.items():
            out[f"{feat}__{region}"] = np.nanmean(values[:, [idx[c] for c in chs]], axis=1)
        if feat in asymmetry_features:
            left = values[:, [idx[a] for a, _ in pairs]]
            right = values[:, [idx[b] for _, b in pairs]]
            out[f"{feat}__asym"] = np.nanmean(left - right, axis=1)
    return out
