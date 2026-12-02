"""Spectral features from per-epoch Welch spectra.

Shapes: epochs (E, C, T) -> psd (E, C, F); every feature returns (E, C).
Band power is the rectangle sum over bins in [low, high), so adjacent bands
neither overlap nor leave gaps and relative powers add up exactly.
"""

from __future__ import annotations

import numpy as np
from scipy.signal import welch


def welch_psd(epochs: np.ndarray, sfreq: float, seg_s: float, overlap: float):
    nperseg = int(round(seg_s * sfreq))
    freqs, psd = welch(
        epochs,
        fs=sfreq,
        window="hann",
        nperseg=nperseg,
        noverlap=int(round(nperseg * overlap)),
        axis=-1,
    )
    return freqs, psd


def band_power(freqs: np.ndarray, psd: np.ndarray, low: float, high: float) -> np.ndarray:
    mask = (freqs >= low) & (freqs < high)
    if not mask.any():
        raise ValueError(f"no frequency bins in [{low}, {high})")
    return psd[..., mask].sum(axis=-1) * (freqs[1] - freqs[0])


def relative_powers(freqs, psd, bands: dict[str, list[float]], total: list[float]):
    total_power = band_power(freqs, psd, *total)
    return {
        f"relpow_{name}": band_power(freqs, psd, lo, hi) / total_power
        for name, (lo, hi) in bands.items()
    }


def ratios(freqs, psd, bands: dict[str, list[float]], spec: dict[str, list[list[str]]]):
    powers = {name: band_power(freqs, psd, lo, hi) for name, (lo, hi) in bands.items()}
    out = {}
    for name, (num, den) in spec.items():
        out[f"ratio_{name}"] = sum(powers[b] for b in num) / sum(powers[b] for b in den)
    return out


def alpha_frequency(freqs, psd, low: float, high: float):
    """Peak frequency and centre of gravity of the spectrum within [low, high]."""
    mask = (freqs >= low) & (freqs <= high)
    f, p = freqs[mask], psd[..., mask]
    return {
        "iaf_peak": f[np.argmax(p, axis=-1)],
        "iaf_cog": (p * f).sum(axis=-1) / p.sum(axis=-1),
    }
