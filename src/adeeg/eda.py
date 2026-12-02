"""Exploratory data analysis helpers (stage 4). Descriptive only: nothing here selects
features or tunes anything with labels; exclusion/transform decisions use label-free
criteria (missingness, skewness, within-subject stability)."""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

from adeeg.viz.style import GROUP_ORDER

META = ["subject", "group", "epoch", "pool_rank", "onset_s"]


def cohort_table(participants: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for g in GROUP_ORDER:
        sub = participants[participants["group"] == g]
        rows.append(
            {
                "group": g,
                "n": len(sub),
                "age_mean": sub["age"].mean(),
                "age_sd": sub["age"].std(),
                "female_n": int((sub["sex"] == "F").sum()),
                "female_pct": 100 * (sub["sex"] == "F").mean(),
                "mmse_mean": sub["mmse"].mean(),
                "mmse_sd": sub["mmse"].std(),
            }
        )
    table = pd.DataFrame(rows).round(2)
    ages = [participants.loc[participants["group"] == g, "age"] for g in GROUP_ORDER]
    sex = pd.crosstab(participants["group"], participants["sex"])
    table.attrs["age_kruskal_p"] = float(stats.kruskal(*ages).pvalue)
    table.attrs["sex_chi2_p"] = float(stats.chi2_contingency(sex).pvalue)
    ad_cn = sex.loc[["AD", "CN"]]
    table.attrs["sex_chi2_p_AD_CN"] = float(stats.chi2_contingency(ad_cn, correction=False).pvalue)
    return table


def subject_means(table: pd.DataFrame) -> pd.DataFrame:
    cols = [c for c in table.columns if c not in META]
    return table.groupby(["subject", "group"])[cols].mean().reset_index()


def hedges_g(a: np.ndarray, b: np.ndarray) -> float:
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    na, nb = len(a), len(b)
    sp = np.sqrt(((na - 1) * a.var(ddof=1) + (nb - 1) * b.var(ddof=1)) / (na + nb - 2))
    d = (a.mean() - b.mean()) / sp if sp > 0 else 0.0
    return float(d * (1 - 3 / (4 * (na + nb) - 9)))


def cliffs_delta(a: np.ndarray, b: np.ndarray) -> float:
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    return float((np.sign(a[:, None] - b[None, :])).mean())


def univariate_effects(means: pd.DataFrame, pairs=(("AD", "CN"), ("FTD", "CN"), ("AD", "FTD"))):
    """Per feature and contrast: Hedges g, Cliff's delta, Mann-Whitney p, BH-adjusted
    within contrast. Descriptive (never used to choose model inputs)."""
    cols = [c for c in means.columns if c not in ("subject", "group")]
    rows = []
    for pos, neg in pairs:
        a_all = means[means["group"] == pos]
        b_all = means[means["group"] == neg]
        for c in cols:
            a, b = a_all[c].to_numpy(float), b_all[c].to_numpy(float)
            p = stats.mannwhitneyu(a[np.isfinite(a)], b[np.isfinite(b)]).pvalue
            rows.append(
                {
                    "contrast": f"{pos}_vs_{neg}",
                    "feature": c,
                    "hedges_g": hedges_g(a, b),
                    "cliffs_delta": cliffs_delta(a, b),
                    "p": float(p),
                }
            )
    out = pd.DataFrame(rows)
    out["p_fdr"] = out.groupby("contrast")["p"].transform(
        lambda p: multipletests(p, method="fdr_bh")[1]
    )
    return out


def skewness_table(table: pd.DataFrame, prefixes=("relpow_", "ratio_")) -> pd.DataFrame:
    """Skewness of epoch-level values before and after log10 (label-free transform check)."""
    rows = []
    for c in [c for c in table.columns if c.startswith(prefixes)]:
        x = table[c].to_numpy(float)
        x = x[np.isfinite(x) & (x > 0)]
        rows.append(
            {
                "feature": c,
                "skew_raw": float(stats.skew(x)),
                "skew_log10": float(stats.skew(np.log10(x))),
            }
        )
    return pd.DataFrame(rows)


def icc1(table: pd.DataFrame) -> pd.Series:
    """ICC(1) per feature across epochs within subjects (one-way random effects):
    share of epoch-level variance that is between subjects. Label-free stability check."""
    cols = [c for c in table.columns if c not in META]
    out = {}
    for c in cols:
        g = table[["subject", c]].dropna().groupby("subject")[c]
        k = g.size().mean()
        msb = k * g.mean().var(ddof=1)
        msw = g.var(ddof=1).mean()
        out[c] = (msb - msw) / (msb + (k - 1) * msw) if (msb + (k - 1) * msw) > 0 else np.nan
    return pd.Series(out, name="icc1")
