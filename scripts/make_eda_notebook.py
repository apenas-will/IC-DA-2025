"""Generate notebooks/01_eda.ipynb (stage 4 EDA). Execute it with:

    jupyter nbconvert --to notebook --execute --inplace notebooks/01_eda.ipynb

The notebook only reads the cached preprocessing/feature outputs and writes figures and
tables to results/eda/. All analysis code lives in adeeg.eda / adeeg.viz.
"""

from pathlib import Path

import nbformat as nbf

CELLS = [
    (
        "md",
        """# Stage 4: exploratory data analysis (ds004504 v1.0.9)

Descriptive only. Nothing here selects features or tunes models with labels; transform and
exclusion decisions use label-free criteria (skewness, missingness, within-subject
stability). Outputs: `results/eda/`.""",
    ),
    (
        "code",
        """import warnings
warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd, matplotlib.pyplot as plt, mne
from adeeg.config import compose_config, resolve_path
from adeeg.data.bids import load_participants
from adeeg.preprocess.task import interim_dir
from adeeg.features.task import features_dir
from adeeg import eda
from adeeg.viz.style import apply_style, save_figure, GROUP_COLORS, GROUP_ORDER
apply_style()
cfg = compose_config()
participants = load_participants(cfg.dataset)
prep = interim_dir(cfg, participants["subject"].tolist())
feats = features_dir(cfg, prep)
out = resolve_path(cfg.paths.results) / "eda"; out.mkdir(parents=True, exist_ok=True)
region = pd.read_parquet(feats / "region.parquet"); channel = pd.read_parquet(feats / "channel.parquet")
print(prep.name, feats.name, region.shape, channel.shape)""",
    ),
    ("md", "## 1. Cohort"),
    (
        "code",
        """cohort = eda.cohort_table(participants)
cohort.to_csv(out / "cohort.csv", index=False)
display(cohort)
print({k: round(v, 4) for k, v in cohort.attrs.items()})""",
    ),
    ("md", "## 2. Recording length and epochs (QC)"),
    (
        "code",
        """qc = pd.read_csv(prep / "qc_subjects.csv")
display(qc.groupby("group")[["duration_min", "n_candidates", "pct_rejected", "n_valid", "n_pool"]].median())""",
    ),
    ("md", "## 3. Topographies of subject-mean features"),
    (
        "code",
        """means_ch = eda.subject_means(channel)
channels = list(cfg.dataset.channels)
info = mne.create_info(channels, cfg.preprocess.sfreq, "eeg"); info.set_montage("standard_1020")
features = ["relpow_theta", "relpow_alpha2", "iaf_peak", "ap_exponent", "sampen", "aecc_alpha_strength"]
fig, axes = plt.subplots(len(features), 3, figsize=(6.5, 2.0 * len(features)))
for i, f in enumerate(features):
    cols = [f"{f}__{c}" for c in channels]
    vals = {g: means_ch.loc[means_ch.group == g, cols].mean().to_numpy() for g in GROUP_ORDER}
    vmin, vmax = np.nanmin(np.r_[tuple(vals.values())]), np.nanmax(np.r_[tuple(vals.values())])
    for j, g in enumerate(GROUP_ORDER):
        im, _ = mne.viz.plot_topomap(vals[g], info, axes=axes[i, j], show=False, vlim=(vmin, vmax),
                                     cmap="viridis", contours=0)
        if i == 0: axes[i, j].set_title(g)
    axes[i, 0].set_ylabel(f, rotation=0, ha="right", va="center", fontsize=8)
    fig.colorbar(im, ax=axes[i, :].tolist(), shrink=0.8)
save_figure(fig, out / "topomaps_by_group")""",
    ),
    ("md", "## 4. Univariate group differences (subject means, region level; descriptive)"),
    (
        "code",
        """means = eda.subject_means(region)
effects = eda.univariate_effects(means)
effects.to_csv(out / "univariate_effects_region.csv", index=False)
for contrast, g in effects.groupby("contrast"):
    top = g.reindex(g["hedges_g"].abs().sort_values(ascending=False).index).head(8)
    print(contrast, "| features with p_fdr < .05:", int((g.p_fdr < .05).sum()), "of", len(g))
    display(top[["feature", "hedges_g", "cliffs_delta", "p_fdr"]].round(3))""",
    ),
    ("md", "## 5. Skewness: is log10 warranted for relative powers and ratios? (label-free)"),
    (
        "code",
        """skew = eda.skewness_table(region)
skew.to_csv(out / "skewness_relpow_ratio.csv", index=False)
print("median |skew| raw:", skew.skew_raw.abs().median().round(2), "| log10:", skew.skew_log10.abs().median().round(2))
print("features where log10 reduces |skew|:", int((skew.skew_log10.abs() < skew.skew_raw.abs()).sum()), "of", len(skew))""",
    ),
    ("md", "## 6. Redundancy and within-subject stability (label-free)"),
    (
        "code",
        """cols = [c for c in means.columns if c not in ("subject", "group")]
corr = means[cols].corr(method="spearman")
print("pairs with |rho| > 0.9:", int(((corr.abs() > 0.9).values.sum() - len(cols)) / 2))
icc = eda.icc1(region)
icc.to_csv(out / "icc1_region.csv")
print("ICC(1) quantiles:", icc.quantile([0.05, 0.25, 0.5, 0.75, 0.95]).round(2).to_dict())
display(icc.sort_values().head(10).round(3))""",
    ),
    ("md", "## 7. Two-dimensional view of subjects (visual only)"),
    (
        "code",
        """import umap
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
Z = StandardScaler().fit_transform(SimpleImputer(strategy="median").fit_transform(means[cols]))
emb = umap.UMAP(random_state=0, n_neighbors=15).fit_transform(Z)
fig, ax = plt.subplots(figsize=(4, 3.5))
for g in GROUP_ORDER:
    sel = means.group.to_numpy() == g
    ax.scatter(emb[sel, 0], emb[sel, 1], s=18, color=GROUP_COLORS[g], label=f"{g} (n={sel.sum()})",
               edgecolor="white", linewidth=0.5)
ax.legend(); ax.set_xticks([]); ax.set_yticks([]); ax.set_title("UMAP of subject-mean region features")
save_figure(fig, out / "umap_subjects")""",
    ),
    (
        "md",
        """## Decisions this EDA supports (to confirm at the protocol freeze)

See the printed values above: cohort confounds (sex in AD vs CN, age in FTD), log10 for
relative powers and ratios if it reduces skewness, any feature with very low ICC(1) or
high missingness flagged (not dropped automatically).""",
    ),
]


def main() -> None:
    nb = nbf.v4.new_notebook()
    nb.cells = [
        nbf.v4.new_markdown_cell(src) if kind == "md" else nbf.v4.new_code_cell(src)
        for kind, src in CELLS
    ]
    nb.metadata["kernelspec"] = {
        "name": "python3",
        "display_name": "Python 3",
        "language": "python",
    }
    path = Path(__file__).resolve().parents[1] / "notebooks" / "01_eda.ipynb"
    path.parent.mkdir(parents=True, exist_ok=True)
    nbf.write(nb, path)
    print(path)


if __name__ == "__main__":
    main()
