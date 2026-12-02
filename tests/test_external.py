"""External-test helpers: data concatenation, bootstrap CI, and the real-label lock."""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest
from omegaconf import OmegaConf

from adeeg.evaluation.external import bootstrap_auc, check_unlocked, concat
from adeeg.evaluation.runner import LevelData


def _level(subjects, columns=("a", "b"), key="k"):
    n = len(subjects)
    return LevelData(
        X=np.arange(n * len(columns), dtype=float).reshape(n, len(columns)),
        columns=list(columns),
        subjects=np.array(subjects),
        pool_rank=np.arange(n),
        feature_key=key,
    )


def test_concat_requires_identical_columns():
    out = concat(_level(["s1", "s2"], key="dev"), _level(["e1"], key="ext"))
    assert out.subjects.tolist() == ["s1", "s2", "e1"]
    assert out.feature_key == "dev+ext"
    with pytest.raises(ValueError, match="columns differ"):
        concat(_level(["s1"]), _level(["e1"], columns=("a", "c")))


def test_bootstrap_auc_brackets_the_estimate():
    rng = np.random.default_rng(0)
    rows = []
    for s in range(60):
        y = s % 2
        for rep in range(3):
            rows.append({"subject": f"e{s}", "rep": rep, "label": y, "score": y + rng.normal()})
    frame = pd.DataFrame(rows)
    lo, hi = bootstrap_auc(frame, 300, np.random.default_rng(1))
    from sklearn.metrics import roc_auc_score

    point = np.mean([roc_auc_score(g["label"], g["score"]) for _, g in frame.groupby("rep")])
    assert lo < point < hi
    assert lo > 0.5 and hi <= 1.0


def test_real_labels_are_locked_without_tag_and_unlock():
    external = {"protocol_tag": "no-such-tag", "unlock": True}
    cfg = OmegaConf.create({"protocol": {"labels": "real"}, "external": external})
    with pytest.raises(PermissionError):
        check_unlocked(cfg)
    cfg.protocol.labels = "permuted"
    check_unlocked(cfg)  # permuted labels are always allowed


def test_age_matching_is_one_to_one_within_caliper():
    from adeeg.evaluation.external import age_matched

    meta = pd.DataFrame(
        {
            "subject": ["a1", "a2", "a3", "c1", "c2", "c3", "c4"],
            "age": [80.0, 70.0, 60.0, 79.0, 71.5, 50.0, np.nan],
        }
    )
    labels = {"a1": 1, "a2": 1, "a3": 1, "c1": 0, "c2": 0, "c3": 0, "c4": 0}
    keep = age_matched(meta, labels, caliper=3.0, rng=np.random.default_rng(0))
    assert keep == ["a1", "a2", "c1", "c2"]  # a3 (60) has no control within 3 y
