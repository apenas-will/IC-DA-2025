import mne
import numpy as np
import pytest

from adeeg.preprocess.epochs import (
    REJECT_ABSOLUTE,
    REJECT_FLAT,
    REJECT_RELATIVE,
    bad_intervals,
    candidate_onsets,
    extract,
    pool_indices,
    reject,
)
from adeeg.preprocess.load import boundary_annotations, prepare_raw, select_nearest

CHANNELS = [
    "Fp1",
    "Fp2",
    "F7",
    "F3",
    "Fz",
    "F4",
    "F8",
    "T3",
    "C3",
    "Cz",
    "C4",
    "T4",
    "T5",
    "P3",
    "Pz",
    "P4",
    "T6",
    "O1",
    "O2",
]


def _raw(seconds=60.0, sfreq=500.0, boundaries=((10.0, 3.0),), seed=0):
    rng = np.random.default_rng(seed)
    info = mne.create_info(CHANNELS[::-1] + ["EXTRA"], sfreq, "eeg")  # shuffled order + extra
    data = rng.normal(0, 20e-6, (len(CHANNELS) + 1, int(seconds * sfreq)))
    raw = mne.io.RawArray(data, info, verbose="error")
    onsets, durations = zip(*boundaries, strict=True) if boundaries else ((), ())
    raw.set_annotations(mne.Annotations(onsets, durations, ["boundary"] * len(onsets)))
    return raw


def test_boundary_becomes_padded_bad_around_onset_only():
    raw = _raw(boundaries=((10.0, 3.0), (0.5, 1.0)))
    ann = boundary_annotations(raw, pad_s=1.0)
    assert set(ann.description) == {"BAD_boundary"}
    spans = sorted((round(a["onset"], 6), round(a["onset"] + a["duration"], 6)) for a in ann)
    # The EEGLAB duration (length of removed data) is ignored; the pad is clipped at 0.
    assert spans == [(0.0, 1.5), (9.0, 11.0)]


def test_prepare_raw_orders_channels_rereferences_and_resamples():
    raw = prepare_raw(_raw(), CHANNELS, sfreq=250.0, reference="average", boundary_pad_s=1.0)
    assert raw.ch_names == CHANNELS
    assert raw.info["sfreq"] == 250.0
    np.testing.assert_allclose(raw.get_data().mean(axis=0), 0.0, atol=1e-12)  # average reference
    assert raw.get_montage() is not None
    assert list(raw.annotations.description) == ["BAD_boundary"]


def test_prepare_raw_common_lowpass_removes_content_above_45_hz():
    sf = 500.0
    t = np.arange(int(60 * sf)) / sf
    raw = _raw(boundaries=())
    tone = np.sin(2 * np.pi * 10 * t) + np.sin(2 * np.pi * 60 * t)
    raw._data[:] = 20e-6 * tone * np.arange(1, len(raw.ch_names) + 1)[:, None]  # non-common
    lowpass = {"h_freq": 40.0, "h_trans_bandwidth": 5.0}

    def spectrum(x):
        x = x[:, 2500:-2500]  # away from the edges
        return np.fft.rfftfreq(x.shape[-1], 1 / 250.0), np.abs(np.fft.rfft(x, axis=-1)).mean(0)

    freqs, plain = spectrum(prepare_raw(raw.copy(), CHANNELS, 250.0, "average").get_data())
    _, low = spectrum(prepare_raw(raw, CHANNELS, 250.0, "average", lowpass=lowpass).get_data())
    at = lambda spec, f: spec[np.argmin(np.abs(freqs - f))]  # noqa: E731
    assert at(low, 60) < 1e-3 * at(plain, 60)  # stopband
    assert abs(at(low, 10) / at(plain, 10) - 1) < 0.01  # passband untouched


def test_select_nearest_maps_biosemi128_to_1020_names():
    montage = mne.channels.make_standard_montage("biosemi128")
    info = mne.create_info(montage.ch_names, 512.0, "eeg")
    data = np.arange(len(montage.ch_names))[:, None] * np.ones((1, 512))
    raw = mne.io.RawArray(data, info, verbose="error").set_montage(montage)
    select_nearest(raw, CHANNELS, "biosemi128")
    assert raw.ch_names == CHANNELS
    # Each kept row is a distinct source electrode (one-to-one mapping).
    assert len(np.unique(raw.get_data()[:, 0])) == len(CHANNELS)
    out = prepare_raw(raw, CHANNELS, 256.0, "average", 1.0)
    assert out.get_montage() is not None


def test_prepare_raw_rejects_missing_channels():
    raw = _raw()
    raw.drop_channels(["O2"])
    with pytest.raises(ValueError, match="missing channels"):
        prepare_raw(raw, CHANNELS, sfreq=250.0)


def test_candidate_onsets_never_touch_bad_and_restart_after_it():
    bad = np.array([[250, 260]])
    onsets = candidate_onsets(n_times=1000, epoch_len=100, bad=bad)
    np.testing.assert_array_equal(onsets, [0, 100, 260, 360, 460, 560, 660, 760, 860])
    for o in onsets:
        assert o + 100 <= 250 or o >= 260


def test_candidate_onsets_with_overlapping_bad_intervals():
    bad = np.array([[50, 120], [100, 300]])
    onsets = candidate_onsets(n_times=500, epoch_len=100, bad=bad)
    np.testing.assert_array_equal(onsets, [300, 400])


def test_bad_intervals_from_annotations():
    raw = prepare_raw(_raw(), CHANNELS, sfreq=250.0, boundary_pad_s=1.0)
    np.testing.assert_array_equal(bad_intervals(raw), [[9 * 250, 11 * 250]])


def test_extract_shapes_and_values():
    data = np.arange(2 * 20).reshape(2, 20).astype(float)
    ep = extract(data, np.array([0, 10]), 5)
    assert ep.shape == (2, 2, 5)
    np.testing.assert_array_equal(ep[1, 0], [10, 11, 12, 13, 14])


def test_reject_relative_absolute_flat():
    rng = np.random.default_rng(1)
    epochs = rng.normal(0, 10, (50, 19, 250))
    epochs[3, 5] *= 8  # relative outlier
    epochs[7, 2, 10] = 900  # absolute ceiling
    epochs[9, 0] = 0.0  # flat channel
    reasons = reject(epochs, k_mad=5.0, abs_ptp_max_uv=500.0, flat_ptp_min_uv=1.0)
    assert reasons[3] == REJECT_RELATIVE
    assert reasons[7] == REJECT_ABSOLUTE
    assert reasons[9] == REJECT_FLAT
    assert (reasons == "").sum() == 47


def test_pool_indices_even_spacing_and_short_subjects():
    np.testing.assert_array_equal(pool_indices(10, 4), [0, 3, 6, 9])
    np.testing.assert_array_equal(pool_indices(3, 5), [0, 1, 2])
    idx = pool_indices(201, 75)
    assert len(idx) == 75 and idx[0] == 0 and idx[-1] == 200 and np.all(np.diff(idx) > 0)
