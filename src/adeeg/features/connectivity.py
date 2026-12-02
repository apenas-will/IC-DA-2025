"""Orthogonalized amplitude-envelope correlation (AEC-c; Hipp et al., 2012).

For analytic signals X_i, X_j of one band, the part of X_j that is not
instantaneously (zero-lag) coupled to X_i is
    X_j_orth(t) = Im( X_j(t) * conj(X_i(t)) / |X_i(t)| ),
which removes volume-conducted / common-reference copies. AEC-c(i, j) is the
Pearson correlation between |X_i| and |X_j_orth| over the epoch, symmetrized
as the mean of both orthogonalization directions.

Band filtering and the Hilbert transform are applied to the continuous
recording *before* epoching (in the task), so epochs carry no filter edge
effects; ASR discontinuities are kept at least `boundary_pad_s` away from any
epoch by the preprocessing.
"""

from __future__ import annotations

import numpy as np


def _pearson_rows(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Correlation of vector `a` (T,) with every row of `b` (C, T)."""
    a = a - a.mean()
    b = b - b.mean(axis=-1, keepdims=True)
    denom = np.sqrt((a**2).sum()) * np.sqrt((b**2).sum(axis=-1))
    with np.errstate(invalid="ignore", divide="ignore"):
        return (b @ a) / denom


def aec_c_matrix(analytic: np.ndarray) -> np.ndarray:
    """(C, T) complex analytic signals of one epoch -> (C, C) symmetric AEC-c, NaN diagonal."""
    n = analytic.shape[0]
    env = np.abs(analytic)
    directed = np.empty((n, n))
    for i in range(n):
        ref = analytic[i] / np.where(env[i] > 0, env[i], np.finfo(float).tiny)
        orth = np.abs(np.imag(analytic * np.conj(ref)))  # (C, T): every j orthogonalized to i
        directed[i] = _pearson_rows(env[i], orth)
    sym = (directed + directed.T) / 2
    np.fill_diagonal(sym, np.nan)
    return sym


def aec_c_epochs(analytic_epochs: np.ndarray) -> np.ndarray:
    """(E, C, T) -> (E, C, C)."""
    return np.stack([aec_c_matrix(ep) for ep in analytic_epochs])


def summarize(
    matrices: np.ndarray,
    channels: list[str],
    regions: dict[str, list[str]],
    pairs: list[list[str]],
    prefix: str,
) -> tuple[dict, dict]:
    """Channel-level node strength and region-level summaries of (E, C, C) matrices.

    Region level: global mean, within-frontal mean, within-posterior
    (parietal + occipital) mean, and mean over homologous (interhemispheric) pairs.
    """
    idx = {c: i for i, c in enumerate(channels)}
    strength = np.nanmean(matrices, axis=-1)  # (E, C)
    channel = {f"{prefix}_strength": strength}

    def block_mean(names: list[str]) -> np.ndarray:
        sel = [idx[c] for c in names]
        sub = matrices[:, sel][:, :, sel]
        return np.nanmean(sub.reshape(len(matrices), -1), axis=-1)

    posterior = list(regions["parietal"]) + list(regions["occipital"])
    region = {
        f"{prefix}__global": np.nanmean(matrices.reshape(len(matrices), -1), axis=-1),
        f"{prefix}__frontal": block_mean(list(regions["frontal"])),
        f"{prefix}__posterior": block_mean(posterior),
        f"{prefix}__interhemispheric": np.mean(
            [matrices[:, idx[a], idx[b]] for a, b in pairs], axis=0
        ),
    }
    return channel, region
