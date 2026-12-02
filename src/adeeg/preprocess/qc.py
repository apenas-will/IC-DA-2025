"""Quality-control summaries and figures for the preprocessing stage."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from adeeg.viz.style import GROUP_COLORS, GROUP_ORDER, apply_style, save_figure


def group_summary(qc: pd.DataFrame) -> pd.DataFrame:
    """Per-group distribution of duration, rejection and valid epochs, plus a
    Kruskal-Wallis test of whether rejection differs between groups (it must not:
    group-dependent rejection would leak diagnosis into which data are analysed)."""
    cols = ["duration_min", "bad_s", "n_candidates", "pct_rejected", "n_valid", "n_pool"]
    summary = qc.groupby("group")[cols].agg(["median", "min", "max"]).round(2)
    summary = summary.reindex([g for g in GROUP_ORDER if g in summary.index])
    groups = [g["pct_rejected"].to_numpy() for _, g in qc.groupby("group")]
    if len(groups) > 1 and all(len(g) > 1 for g in groups):
        summary.attrs["kruskal_pct_rejected_p"] = float(stats.kruskal(*groups).pvalue)
    return summary


def plot_group_psd(
    freqs: np.ndarray,
    log_psd: np.ndarray,
    groups: np.ndarray,
    channels: list[str],
    regions: dict[str, list[str]],
    stem: Path,
) -> pd.DataFrame:
    """Small multiples: group-mean log10 PSD per region with 95% CI across subjects.

    Returns the plotted values as a table (written next to the figure)."""
    import matplotlib.pyplot as plt

    apply_style()
    ch_index = {c: i for i, c in enumerate(channels)}
    fig, axes = plt.subplots(1, len(regions), figsize=(2.6 * len(regions), 2.6), sharey=True)
    rows = []
    for ax, (region, chs) in zip(np.atleast_1d(axes), regions.items(), strict=True):
        idx = [ch_index[c] for c in chs]
        region_psd = log_psd[:, idx, :].mean(axis=1)  # (subjects, freqs)
        for group in [g for g in GROUP_ORDER if g in set(groups)]:
            sel = region_psd[groups == group]
            mean = sel.mean(axis=0)
            half = 1.96 * sel.std(axis=0, ddof=1) / np.sqrt(len(sel)) if len(sel) > 1 else 0 * mean
            color = GROUP_COLORS[group]
            ax.fill_between(freqs, mean - half, mean + half, color=color, alpha=0.15, linewidth=0)
            ax.plot(freqs, mean, color=color, label=f"{group} (n={len(sel)})")
            rows.append(
                pd.DataFrame(
                    {
                        "region": region,
                        "group": group,
                        "freq_hz": freqs,
                        "mean_log10_psd": mean,
                        "ci95_half_width": half,
                        "n_subjects": len(sel),
                    }
                )
            )
        ax.set_title(region)
        ax.set_xlabel("frequency (Hz)")
        ax.set_xlim(freqs[0], freqs[-1])
    np.atleast_1d(axes)[0].set_ylabel("log10 power (µV²/Hz)")
    handles, labels = np.atleast_1d(axes)[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=len(labels), bbox_to_anchor=(0.5, 1.08))
    fig.suptitle(
        "Group-mean spectra of valid epochs (shaded: 95% CI across subjects)", y=1.15, fontsize=10
    )
    save_figure(fig, stem)
    table = pd.concat(rows, ignore_index=True)
    table.to_csv(Path(stem).with_suffix(".csv"), index=False)
    return table
