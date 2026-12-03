"""Confound analyses: covariate columns and in-fold residualization (synthetic data)."""

from __future__ import annotations

import numpy as np
import pandas as pd

from adeeg.evaluation.confounds import residualize, with_covariates
from adeeg.evaluation.runner import LevelData


def _data():
    subjects = np.repeat(["s1", "s2", "s3", "s4"], 3)
    rng = np.random.default_rng(0)
    participants = pd.DataFrame(
        {"subject": ["s1", "s2", "s3", "s4"], "age": [60.0, 70, 80, 65], "sex": list("FMFM")}
    )
    age = participants.set_index("subject").loc[subjects, "age"].to_numpy()
    X = np.column_stack([2.0 * age + rng.normal(size=12), rng.normal(size=12)])
    data = LevelData(X=X, columns=["f1", "f2"], subjects=subjects, pool_rank=np.arange(12) % 3,
                     feature_key="k")
    return data, participants


def test_covariates_are_appended_per_subject():
    data, participants = _data()
    out = with_covariates(data, participants, ["age", "sex"], eeg=True, key="k+agesex")
    assert out.columns == ["f1", "f2", "covar_age", "covar_sex"]
    assert out.X[:3, 2].tolist() == [60.0, 60.0, 60.0]
    assert out.X[3:6, 3].tolist() == [0.0, 0.0, 0.0]  # s2 is male
    only = with_covariates(data, participants, ["sex"], eeg=False, key="covar-sex")
    assert only.X.shape == (12, 1) and only.columns == ["covar_sex"]


def test_residualization_is_fitted_on_training_subjects_only():
    data, participants = _data()
    train = ["s1", "s2", "s3"]
    a = residualize(data, participants, train)
    # Sentinel: changing a test subject's features must not change the fitted model,
    # so training rows are identical and the test rows change only by the sentinel.
    poked = LevelData(**{**data.__dict__, "X": data.X.copy()})
    poked.X[9:, :] += 1000.0
    b = residualize(poked, participants, train)
    assert np.allclose(a.X[:9], b.X[:9])
    assert np.allclose(b.X[9:] - a.X[9:], 1000.0)
    # The age-driven feature loses its age dependence on the training rows.
    tr = np.isin(data.subjects, train)
    age = participants.set_index("subject").loc[data.subjects, "age"].to_numpy()
    assert abs(np.corrcoef(age[tr], a.X[tr, 0])[0, 1]) < 1e-6
