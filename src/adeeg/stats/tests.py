"""Paired comparison of two pipelines evaluated on the same repeated k-fold splits.

All functions take `diffs`: the k*r paired fold-level differences (model A - model B) of a
metric, in a fixed (rep, fold) order.

- corrected_ttest: Bouckaert & Frank (2004) corrected repeated k-fold cv t-test,
  variance factor 1/(k r) + n_test/n_train (Nadeau & Bengio, 2003), df = k r - 1.
- bayesian_correlated_ttest: Benavoli et al. (2017) posterior of the mean difference,
  Student-t(df = n - 1, loc = mean, scale^2 = (1/n + rho/(1 - rho)) s^2), rho = n_test/n.
  It is the same model as the corrected t-test, read as a posterior; with a ROPE it gives
  P(A < B), P(equivalent), P(A > B).
- mde_corrected_ttest: smallest true difference the corrected t-test detects with the
  given power (two-sided alpha).
"""

from __future__ import annotations

import numpy as np
from scipy import stats


def _moments(diffs) -> tuple[float, float, int]:
    d = np.asarray(diffs, dtype=float)
    if d.ndim != 1 or len(d) < 2 or not np.isfinite(d).all():
        raise ValueError("need a 1-D finite vector of at least two paired differences")
    return float(d.mean()), float(d.var(ddof=1)), len(d)


def corrected_ttest(diffs, n_train: float, n_test: float, alpha: float = 0.05) -> dict:
    mean, var, n = _moments(diffs)
    factor = 1 / n + n_test / n_train
    se = np.sqrt(factor * var)
    df = n - 1
    t = mean / se if se > 0 else (np.inf if mean else 0.0)
    p = 2 * stats.t.sf(abs(t), df) if np.isfinite(t) else 0.0
    half = stats.t.ppf(1 - alpha / 2, df) * se
    return {
        "mean": mean,
        "se": float(se),
        "t": float(t),
        "df": df,
        "p": float(p),
        "ci_low": mean - half,
        "ci_high": mean + half,
        "variance_factor": factor,
        "naive_se": float(np.sqrt(var / n)),
    }


def bayesian_correlated_ttest(diffs, rho: float, rope: float) -> dict:
    mean, var, n = _moments(diffs)
    scale = np.sqrt((1 / n + rho / (1 - rho)) * var)
    post = stats.t(df=n - 1, loc=mean, scale=scale) if scale > 0 else None
    if post is None:
        p_left, p_right = float(mean < -rope), float(mean > rope)
    else:
        p_left, p_right = float(post.cdf(-rope)), float(post.sf(rope))
    return {
        "p_left": p_left,
        "p_rope": 1.0 - p_left - p_right,
        "p_right": p_right,
        "mean": mean,
        "scale": float(scale),
        "df": n - 1,
    }


def decision(bayes: dict, threshold: float = 0.95) -> str:
    if bayes["p_rope"] >= threshold:
        return "equivalent"
    if bayes["p_right"] >= threshold:
        return "A better"
    if bayes["p_left"] >= threshold:
        return "B better"
    return "inconclusive"


def mde_corrected_ttest(
    sd_diff: float,
    n_folds_total: int,
    n_train: float,
    n_test: float,
    alpha: float = 0.05,
    power: float = 0.8,
) -> float:
    df = n_folds_total - 1
    factor = 1 / n_folds_total + n_test / n_train
    crit = stats.t.ppf(1 - alpha / 2, df) + stats.t.ppf(power, df)
    return float(crit * np.sqrt(factor) * sd_diff)


def permutation_pvalue(observed: float, null: np.ndarray, greater: bool = True) -> float:
    """(b + 1) / (m + 1) (Phipson & Smyth, 2010): never exactly zero."""
    null = np.asarray(null, dtype=float)
    b = int((null >= observed).sum() if greater else (null <= observed).sum())
    return (b + 1) / (len(null) + 1)


def adjust(pvalues, method: str) -> np.ndarray:
    """Holm ('holm') or Benjamini-Hochberg ('fdr_bh') adjusted p-values."""
    from statsmodels.stats.multitest import multipletests

    return multipletests(np.asarray(pvalues, dtype=float), method=method)[1]
