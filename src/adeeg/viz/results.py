"""Result figures (stage 8), generated only from consolidated outputs. Each figure is written
as PNG + PDF together with the CSV of the plotted values (table view)."""

from __future__ import annotations

import json
from itertools import cycle
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import roc_curve

from adeeg.viz.style import INK, INK_SECONDARY, apply_style, save_figure

FAMILY_COLORS = {"classical": "#257de0", "quantum": "#f47230"}  # validated slots 1-2


def forest(comparisons: pd.DataFrame, rope: float, stem: Path) -> None:
    apply_style()
    rows = comparisons.sort_values(["family", "comparison", "task"]).reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(6.5, 0.32 * len(rows) + 1.2))
    y = np.arange(len(rows))[::-1]
    ax.axvspan(-rope, rope, color="#e7e7e7", zorder=0, label=f"ROPE ±{rope}")
    ax.axvline(0, color="#c2c2c2", linewidth=1)
    ax.hlines(y, rows["t_ci_low"], rows["t_ci_high"], color=INK_SECONDARY, linewidth=1.5)
    ax.plot(rows["delta"], y, "o", color=INK, markersize=5)
    labels = [f"{r.family} · {r.comparison} · {r.task}" for r in rows.itertuples()]
    ax.set_yticks(y, labels, fontsize=7)
    for yi, r in zip(y, rows.itertuples(), strict=True):
        ax.text(
            1.02,
            yi,
            r.decision,
            transform=ax.get_yaxis_transform(),
            fontsize=7,
            color=INK_SECONDARY,
            va="center",
        )
    ax.set_xlabel("Δ subject-level AUC (A − B), corrected t 95% CI")
    ax.grid(axis="y", visible=False)
    ax.legend(loc="lower left", fontsize=7)
    save_figure(fig, stem)
    rows.to_csv(Path(stem).with_suffix(".csv"), index=False)


def fold_auc_strip(folds: pd.DataFrame, task: str, stem: Path) -> None:
    apply_style()
    sel = folds[folds["task"] == task].copy()
    sel["label"] = sel.apply(
        lambda r: (
            f"{r.model} {r.regime}" + ("" if pd.isna(r.d) else f" d{int(r.d)}") + f" {r.level}"
        ),
        axis=1,
    )
    order = sel.groupby("label")["subject_auc"].mean().sort_values().index
    fig, ax = plt.subplots(figsize=(6.5, 0.22 * len(order) + 1))
    rng = np.random.default_rng(0)
    for i, label in enumerate(order):
        g = sel[sel["label"] == label]
        color = FAMILY_COLORS[g["family"].iloc[0]]
        ax.plot(
            g["subject_auc"],
            i + rng.uniform(-0.15, 0.15, len(g)),
            "o",
            color=color,
            markersize=3,
            alpha=0.6,
        )
        ax.plot(g["subject_auc"].mean(), i, "|", color=INK, markersize=10, mew=2)
    ax.axvline(0.5, color="#c2c2c2", linewidth=1)
    ax.set_yticks(range(len(order)), order, fontsize=6)
    ax.set_xlabel(f"fold-level subject AUC ({task}); bar = mean")
    handles = [
        plt.Line2D([], [], marker="o", linestyle="", color=c, label=f)
        for f, c in FAMILY_COLORS.items()
    ]
    ax.legend(handles=handles, loc="lower right", fontsize=7)
    save_figure(fig, stem)
    sel.to_csv(Path(stem).with_suffix(".csv"), index=False)


def roc_pair(subjects: pd.DataFrame, task: str, pipelines: dict[str, str], stem: Path) -> None:
    """Subject-level ROC per repetition (thin) and pooled over repetitions (thick)."""
    apply_style()
    fig, ax = plt.subplots(figsize=(3.6, 3.4))
    rows = []
    for (label, pid), color in zip(pipelines.items(), FAMILY_COLORS.values(), strict=False):
        sub = subjects[(subjects["task"] == task) & (subjects["pipeline_id"] == pid)]
        for _, g in sub.groupby("rep"):
            fpr, tpr, _ = roc_curve(g["label"], g["score"])
            ax.plot(fpr, tpr, color=color, alpha=0.15, linewidth=0.8)
        fpr, tpr, _ = roc_curve(sub["label"], sub["score"])
        ax.plot(fpr, tpr, color=color, linewidth=2, label=label)
        rows.append(pd.DataFrame({"pipeline": label, "fpr": fpr, "tpr": tpr}))
    ax.plot([0, 1], [0, 1], color="#c2c2c2", linewidth=1)
    ax.set_xlabel("1 − specificity")
    ax.set_ylabel("sensitivity")
    ax.set_title(f"{task}: subject-level ROC", fontsize=9)
    ax.legend(fontsize=7, loc="lower right")
    save_figure(fig, stem)
    pd.concat(rows).to_csv(Path(stem).with_suffix(".csv"), index=False)


def auc_vs_qubits(summary: pd.DataFrame, task: str, level: str, stem: Path) -> None:
    apply_style()
    sel = summary[
        (summary["task"] == task) & (summary["regime"] == "B") & (summary["level"] == level)
    ].copy()
    fig, ax = plt.subplots(figsize=(4.4, 3.2))
    markers = cycle("osD^vP*X")
    for model, g in sel.groupby("model"):
        g = g.sort_values("d")
        color = FAMILY_COLORS[g["family"].iloc[0]]
        ax.plot(g["d"], g["pooled_auc"], marker=next(markers), color=color, label=model)
    ax.axhline(0.5, color="#c2c2c2", linewidth=1)
    ax.set_xlabel("d = number of qubits / PCA components")
    ax.set_ylabel("pooled subject AUC")
    ax.set_title(f"{task}, {level} level", fontsize=9)
    ax.legend(fontsize=6, ncol=2)
    save_figure(fig, stem)
    sel.to_csv(Path(stem).with_suffix(".csv"), index=False)


def kernel_concentration(shards: Path, stem: Path) -> None:
    apply_style()
    rows = []
    for p in shards.rglob("*.json"):
        info = json.loads(p.read_text())
        if info.get("kernel_offdiag_var") is not None:
            rows.append(
                {
                    "model": info["pipeline"]["model"],
                    "d": info["pipeline"]["d"],
                    "level": info["pipeline"]["level"],
                    "var": info["kernel_offdiag_var"],
                    "mean": info["kernel_offdiag_mean"],
                }
            )
    if not rows:
        return
    table = pd.DataFrame(rows)
    agg = table.groupby(["model", "d"])["var"].median().reset_index()
    fig, ax = plt.subplots(figsize=(4.2, 3.0))
    for model, g in agg.groupby("model"):
        ax.plot(g["d"], g["var"], marker="o", label=model)
    ax.set_yscale("log")
    ax.set_xlabel("qubits")
    ax.set_ylabel("off-diagonal kernel variance (tuned bandwidth)")
    ax.legend(fontsize=7)
    save_figure(fig, stem)
    table.to_csv(Path(stem).with_suffix(".csv"), index=False)
