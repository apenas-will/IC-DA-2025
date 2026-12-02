"""Aperiodic (1/f) component of the spectrum with FOOOF (Donoghue et al., 2020).

'fixed' mode: log10 P(f) = offset - exponent * log10 f (+ Gaussian peaks).
Fits with R^2 below `min_r2` are returned as NaN so that a failed fit never
enters a model as a number; missing values are imputed inside each training fold.
"""

from __future__ import annotations

import numpy as np


def aperiodic_params(
    freqs: np.ndarray,
    psd: np.ndarray,
    freq_range,
    max_n_peaks: int,
    peak_width_limits,
    min_peak_height: float,
    min_r2: float,
):
    from fooof import FOOOFGroup

    shape = psd.shape[:-1]
    spectra = psd.reshape(-1, psd.shape[-1])
    fg = FOOOFGroup(
        peak_width_limits=list(peak_width_limits),
        max_n_peaks=max_n_peaks,
        min_peak_height=min_peak_height,
        aperiodic_mode="fixed",
        verbose=False,
    )
    fg.fit(freqs, spectra, list(freq_range))
    params = fg.get_params("aperiodic_params")  # (N, 2): offset, exponent
    r2 = fg.get_params("r_squared")
    offset, exponent = params[:, 0].copy(), params[:, 1].copy()
    poor = ~np.isfinite(r2) | (r2 < min_r2)
    offset[poor] = np.nan
    exponent[poor] = np.nan
    return {
        "ap_offset": offset.reshape(shape),
        "ap_exponent": exponent.reshape(shape),
        "ap_r2": r2.reshape(shape),
    }
