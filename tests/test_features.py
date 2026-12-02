import numpy as np
import pytest

from adeeg.features.aggregate import channel_level, family_of, region_level
from adeeg.features.aperiodic import aperiodic_params
from adeeg.features.complexity import complexity_features
from adeeg.features.connectivity import aec_c_matrix, summarize
from adeeg.features.spectral import (
    alpha_frequency,
    band_power,
    ratios,
    relative_powers,
    welch_psd,
)

SF = 250.0
T = np.arange(int(4 * SF)) / SF
BANDS = {
    "delta": [1, 4],
    "theta": [4, 8],
    "alpha1": [8, 10.5],
    "alpha2": [10.5, 13],
    "beta1": [13, 20],
    "beta2": [20, 30],
}
rng = np.random.default_rng(0)


def _colored_noise(beta, n, sf, rng):
    """Noise with power ~ 1 / f^beta."""
    freqs = np.fft.rfftfreq(n, 1 / sf)
    spectrum = rng.normal(size=len(freqs)) + 1j * rng.normal(size=len(freqs))
    spectrum[1:] /= freqs[1:] ** (beta / 2)
    spectrum[0] = 0
    return np.fft.irfft(spectrum, n)


def test_alpha_sine_dominates_alpha1_and_iaf():
    x = np.sin(2 * np.pi * 10 * T) + 0.05 * rng.normal(size=T.size)
    epochs = np.tile(x, (2, 3, 1))
    freqs, psd = welch_psd(epochs, SF, 2.0, 0.5)
    rel = relative_powers(freqs, psd, BANDS, [1, 40])
    assert max(rel, key=lambda k: rel[k].mean()) == "relpow_alpha1"
    iaf = alpha_frequency(freqs, psd, 6, 14)
    np.testing.assert_allclose(iaf["iaf_peak"], 10.0)
    np.testing.assert_allclose(iaf["iaf_cog"], 10.0, atol=0.3)


def test_relative_powers_partition_the_total():
    epochs = rng.normal(size=(3, 2, T.size))
    freqs, psd = welch_psd(epochs, SF, 2.0, 0.5)
    rel = relative_powers(freqs, psd, BANDS, [1, 40])
    rest = band_power(freqs, psd, 30, 40) / band_power(freqs, psd, 1, 40)
    np.testing.assert_allclose(sum(rel.values()) + rest, 1.0)


def test_ratio_definition():
    epochs = rng.normal(size=(2, 2, T.size))
    freqs, psd = welch_psd(epochs, SF, 2.0, 0.5)
    r = ratios(freqs, psd, BANDS, {"theta_alpha": [["theta"], ["alpha1", "alpha2"]]})
    expected = band_power(freqs, psd, 4, 8) / (
        band_power(freqs, psd, 8, 10.5) + band_power(freqs, psd, 10.5, 13)
    )
    np.testing.assert_allclose(r["ratio_theta_alpha"], expected)


def test_aperiodic_exponent_recovered_from_1_over_f_noise():
    epochs = np.stack(
        [[_colored_noise(2.0, 4 * int(SF), SF, rng) for _ in range(3)] for _ in range(4)]
    )
    freqs, psd = welch_psd(epochs, SF, 2.0, 0.5)
    ap = aperiodic_params(freqs, psd, [2, 35], 4, [1, 12], 0.1, min_r2=0.5)
    assert np.nanmedian(ap["ap_exponent"]) == pytest.approx(2.0, abs=0.3)
    assert ap["ap_exponent"].shape == (4, 3)


def test_aperiodic_poor_fit_becomes_nan():
    freqs = np.arange(0, 125.5, 0.5)
    psd = np.abs(rng.normal(size=(1, 1, freqs.size))) + 1e-3  # not a 1/f spectrum
    ap = aperiodic_params(freqs, psd, [2, 35], 4, [1, 12], 0.1, min_r2=0.999)
    assert np.isnan(ap["ap_exponent"][0, 0]) and np.isnan(ap["ap_offset"][0, 0])


def test_complexity_orders_noise_above_sine():
    sine = np.sin(2 * np.pi * 10 * T)
    noise = rng.normal(size=T.size)
    feats = complexity_features(np.stack([[sine, noise]]), 2, 3, 10)
    for name in ("sampen", "permen", "lzc", "hfd"):
        assert feats[name][0, 1] > feats[name][0, 0], name
    assert feats["hfd"][0, 1] == pytest.approx(2.0, abs=0.15)


def test_aec_c_removes_zero_lag_copies_and_keeps_true_envelope_coupling():
    from scipy.signal import hilbert

    t = np.arange(int(20 * SF)) / SF
    envelope = 1 + 0.8 * np.sin(2 * np.pi * 0.3 * t)
    carrier = 2 * np.pi * 10 * t
    source = envelope * np.cos(carrier)
    zero_lag_copy = source + 0.05 * rng.normal(size=t.size)  # volume conduction
    lagged = envelope * np.cos(carrier + np.pi / 2) + 0.05 * rng.normal(size=t.size)
    independent = (1 + 0.8 * np.sin(2 * np.pi * 0.17 * t + 1)) * np.cos(carrier + 1.0)
    m = aec_c_matrix(hilbert(np.stack([source, zero_lag_copy, lagged, independent]), axis=-1))
    assert np.isnan(np.diag(m)).all()
    np.testing.assert_allclose(m, m.T, equal_nan=True)
    assert m[0, 2] > 0.8  # same envelope, phase-lagged: genuine coupling survives
    assert abs(m[0, 1]) < 0.3  # zero-lag copy: removed by orthogonalization
    assert abs(m[0, 3]) < 0.3


def test_aggregation_levels():
    channels = ["F3", "F4", "P3", "P4"]
    values = np.array([[1.0, 3.0, 5.0, 9.0]])
    per_channel = {"relpow_theta": values}
    ch = channel_level(per_channel, channels)
    assert ch["relpow_theta__P4"][0] == 9.0
    reg = region_level(
        per_channel,
        channels,
        {"frontal": ["F3", "F4"], "parietal": ["P3", "P4"]},
        [["F3", "F4"], ["P3", "P4"]],
        ["relpow_theta"],
    )
    assert reg["relpow_theta__frontal"][0] == 2.0
    assert reg["relpow_theta__parietal"][0] == 7.0
    assert reg["relpow_theta__asym"][0] == -3.0  # mean of (1-3) and (5-9)
    assert family_of("aecc_alpha__global") == "connectivity"
    assert family_of("ap_exponent__P3") == "aperiodic"


def test_connectivity_summaries():
    channels = ["Fp1", "Fp2", "P3", "P4", "O1", "O2"]
    m = np.full((1, 6, 6), 0.5)
    np.fill_diagonal(m[0], np.nan)
    regions = {"frontal": ["Fp1", "Fp2"], "parietal": ["P3", "P4"], "occipital": ["O1", "O2"]}
    ch, reg = summarize(m, channels, regions, [["Fp1", "Fp2"], ["O1", "O2"]], "aecc_alpha")
    np.testing.assert_allclose(ch["aecc_alpha_strength"], 0.5)
    for key in ("global", "frontal", "posterior", "interhemispheric"):
        np.testing.assert_allclose(reg[f"aecc_alpha__{key}"], 0.5)


def test_scale_free_features_are_invariant_to_a_gain():
    """Every feature kept with scale_free=true is unchanged when the signal is scaled x4
    (BrainLat's patient and control files differ ~4x in amplitude)."""
    from adeeg.features.covariance import covariances

    n = len(T)
    x = np.stack([_colored_noise(1.5, n, SF, rng) + np.sin(2 * np.pi * 9.5 * T) for _ in range(3)])
    epochs = np.stack([x, x[::-1]])  # (2 epochs, 3 channels, T)

    def features(e):
        freqs, psd = welch_psd(e, SF, 2.0, 0.5)
        out = relative_powers(freqs, psd, BANDS, [1, 40])
        out |= ratios(freqs, psd, BANDS, {"theta_alpha": [["theta"], ["alpha1", "alpha2"]]})
        out |= alpha_frequency(freqs, psd, 6.0, 14.0)
        ap = aperiodic_params(freqs, psd, [2.0, 35.0], 4, [1.0, 12.0], 0.1, 0.5)
        out |= {k: v for k, v in ap.items() if k != "ap_offset"}
        out |= complexity_features(e, 2, 3, 10)
        out["cov"] = covariances(e, "trace")
        return out

    a, b = features(epochs), features(4.0 * epochs)
    for key in a:
        np.testing.assert_allclose(a[key], b[key], rtol=1e-6, atol=1e-9, err_msg=key)
    # ... while the offset and the raw covariances do depend on the gain.
    freqs, psd = welch_psd(epochs, SF, 2.0, 0.5)
    off = aperiodic_params(freqs, psd, [2.0, 35.0], 4, [1.0, 12.0], 0.1, 0.5)["ap_offset"]
    psd4 = welch_psd(4.0 * epochs, SF, 2.0, 0.5)[1]
    off4 = aperiodic_params(freqs, psd4, [2.0, 35.0], 4, [1.0, 12.0], 0.1, 0.5)["ap_offset"]
    np.testing.assert_allclose(off4 - off, np.log10(16.0), atol=1e-6)
    assert not np.allclose(covariances(epochs), covariances(4.0 * epochs))
