"""Signal complexity per epoch and channel (antropy, numba-accelerated).

- sample entropy (order m, tolerance r = 0.2 * SD, Chebyshev distance)
- permutation entropy (normalized to [0, 1])
- Lempel-Ziv complexity of the median-binarized signal (normalized)
- Higuchi fractal dimension
"""

from __future__ import annotations

import antropy as ant
import numpy as np


def complexity_features(
    epochs: np.ndarray, sampen_order: int, permen_order: int, higuchi_kmax: int
) -> dict[str, np.ndarray]:
    n_epochs, n_channels, _ = epochs.shape
    out = {name: np.empty((n_epochs, n_channels)) for name in ("sampen", "permen", "lzc", "hfd")}
    for e in range(n_epochs):
        for c in range(n_channels):
            x = np.ascontiguousarray(epochs[e, c], dtype=np.float64)
            out["sampen"][e, c] = ant.sample_entropy(x, order=sampen_order)
            out["permen"][e, c] = ant.perm_entropy(x, order=permen_order, normalize=True)
            binary = (x > np.median(x)).astype(np.uint8)
            out["lzc"][e, c] = ant.lziv_complexity(binary, normalize=True)
            out["hfd"][e, c] = ant.higuchi_fd(x, kmax=higuchi_kmax)
    out["sampen"][~np.isfinite(out["sampen"])] = np.nan  # no template matches -> undefined
    return out
