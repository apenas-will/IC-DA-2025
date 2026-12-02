"""One visual system for every figure (static matplotlib output for papers and QC).

Palette: the first three slots of the reference categorical palette, the only
three that pass the all-pairs colorblind checks (validated with the dataviz
skill's validate_palette.js: worst all-pairs CVD dE 12.6, normal-vision dE 23.0).
Contrast vs white is below 3:1 for orange and aqua, so every figure carries a
legend or direct labels and its data are also written as a CSV table.
Group colors follow the entity (never the rank) and are fixed across figures.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

GROUP_ORDER = ["CN", "AD", "FTD"]
GROUP_COLORS = {"CN": "#257de0", "AD": "#f47230", "FTD": "#00b894"}
INK = "#191919"
INK_SECONDARY = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"


def apply_style() -> None:
    plt.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": AXIS,
            "axes.labelcolor": INK_SECONDARY,
            "axes.titlecolor": INK,
            "axes.titlesize": 10,
            "axes.labelsize": 9,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.color": GRID,
            "grid.linewidth": 0.6,
            "xtick.color": INK_SECONDARY,
            "ytick.color": INK_SECONDARY,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "legend.frameon": False,
            "legend.fontsize": 8,
            "lines.linewidth": 1.5,
            "font.size": 9,
            "savefig.dpi": 200,
            "savefig.bbox": "tight",
        }
    )


def save_figure(fig: plt.Figure, stem: str | Path) -> list[Path]:
    """Save as PNG (quick look) and PDF (vector, for the paper)."""
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    paths = [stem.with_suffix(".png"), stem.with_suffix(".pdf")]
    for path in paths:
        fig.savefig(path)
    plt.close(fig)
    return paths
