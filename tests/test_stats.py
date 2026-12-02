import numpy as np
import pandas as pd
import pytest
from baycomp import two_on_single
from sklearn.metrics import roc_auc_score

from adeeg.stats.bootstrap import cluster_bootstrap_delta
from adeeg.stats.tests import (
    adjust,
    bayesian_correlated_ttest,
    corrected_ttest,
    decision,
    mde_corrected_ttest,
    permutation_pvalue,
)

rng = np.random.default_rng(0)


def test_corrected_ttest_matches_formula():
    d = rng.normal(0.02, 0.08, 50)
    res = corrected_ttest(d, n_train=4, n_test=1)
    se = np.sqrt((1 / 50 + 1 / 4) * d.var(ddof=1))
    assert res["se"] == pytest.approx(se)
    assert res["t"] == pytest.approx(d.mean() / se)
    assert res["df"] == 49
    assert res["variance_factor"] == pytest.approx(0.27)
    assert res["se"] / res["naive_se"] == pytest.approx(np.sqrt(0.27 * 50))  # ~3.7x wider


def test_bayesian_matches_baycomp():
    a = rng.normal(0.80, 0.05, 50)
    b = a + rng.normal(0.01, 0.04, 50)
    ours = bayesian_correlated_ttest(b - a, rho=1 / 5, rope=0.05)  # 5 folds -> rho = 1/5
    left, rope, right = two_on_single(a, b, rope=0.05, runs=10)
    assert ours["p_left"] == pytest.approx(left, abs=1e-9)
    assert ours["p_rope"] == pytest.approx(rope, abs=1e-9)
    assert ours["p_right"] == pytest.approx(right, abs=1e-9)


def test_decision_rule():
    assert decision({"p_left": 0.0, "p_rope": 0.97, "p_right": 0.03}) == "equivalent"
    assert decision({"p_left": 0.01, "p_rope": 0.5, "p_right": 0.49}) == "inconclusive"


def test_mde_for_5x10_design():
    # 1.49 * sd for 50 folds, n_test/n_train = 1/4, alpha .05, power .8
    assert mde_corrected_ttest(1.0, 50, 4, 1) == pytest.approx(1.49, abs=0.01)


def test_permutation_pvalue_never_zero():
    assert permutation_pvalue(1.0, np.zeros(999)) == pytest.approx(1 / 1000)
    assert permutation_pvalue(0.0, np.zeros(9)) == pytest.approx(1.0)


def test_holm_and_bh():
    p = [0.01, 0.04, 0.03]
    np.testing.assert_allclose(adjust(p, "holm"), [0.03, 0.06, 0.06])
    np.testing.assert_allclose(adjust(p, "fdr_bh"), [0.03, 0.04, 0.04])


def test_cluster_bootstrap_identical_pipelines_and_true_difference():
    n, reps = 40, 3
    labels = np.r_[np.zeros(20), np.ones(20)]
    rows = []
    for r in range(reps):
        good = labels + rng.normal(0, 0.8, n)
        noise = rng.normal(0, 1, n)
        for i in range(n):
            rows += [
                {
                    "pipeline_id": "good",
                    "rep": r,
                    "subject": f"s{i}",
                    "label": labels[i],
                    "score": good[i],
                },
                {
                    "pipeline_id": "copy",
                    "rep": r,
                    "subject": f"s{i}",
                    "label": labels[i],
                    "score": good[i],
                },
                {
                    "pipeline_id": "noise",
                    "rep": r,
                    "subject": f"s{i}",
                    "label": labels[i],
                    "score": noise[i],
                },
            ]
    preds = pd.DataFrame(rows)
    same = cluster_bootstrap_delta(preds, "good", "copy", roc_auc_score, n_boot=200, seed=1)
    assert same["delta"] == 0 and same["ci_low"] == 0 and same["ci_high"] == 0
    diff = cluster_bootstrap_delta(preds, "good", "noise", roc_auc_score, n_boot=300, seed=1)
    assert diff["ci_low"] > 0
