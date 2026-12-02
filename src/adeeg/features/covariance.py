"""Spatial covariance per epoch for the Riemannian tangent-space baseline.

Shrinkage (OAS) keeps the matrices positive definite despite the rank deficiency left by
the common average reference and the authors' ICA cleaning. Matrices are stored as their
upper triangle (incl. diagonal) in a separate `cov` table; the tangent-space projection
itself depends on the training data and is fitted inside each fold (models.riemann).
"""

from __future__ import annotations

import numpy as np


def covariances(epochs: np.ndarray) -> np.ndarray:
    """(E, C, T) -> (E, C, C) OAS-shrunk covariance matrices."""
    from pyriemann.estimation import Covariances

    return Covariances("oas").fit_transform(np.asarray(epochs, dtype=np.float64))


def upper_triangle(matrices: np.ndarray, prefix: str, channels: list[str]) -> dict[str, np.ndarray]:
    iu = np.triu_indices(len(channels))
    return {
        f"{prefix}__{channels[i]}_{channels[j]}": matrices[:, i, j]
        for i, j in zip(*iu, strict=True)
    }


def from_upper_triangle(values: np.ndarray, n_channels: int) -> np.ndarray:
    """(N, n(n+1)/2) -> (N, n, n) symmetric matrices."""
    iu = np.triu_indices(n_channels)
    out = np.zeros((len(values), n_channels, n_channels))
    out[:, iu[0], iu[1]] = values
    out[:, iu[1], iu[0]] = values
    return out
