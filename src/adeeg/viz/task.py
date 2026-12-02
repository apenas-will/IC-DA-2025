"""task=figures: every result figure of a benchmark run (+ its statistics, if computed)."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from omegaconf import DictConfig

from adeeg.config import resolve_path
from adeeg.io_utils import ensure_dir
from adeeg.logging_utils import get_logger
from adeeg.stats.task import resolve_pipeline
from adeeg.viz import results

logger = get_logger(__name__)


def run(cfg: DictConfig, out_dir: Path) -> Path:
    import json

    name = cfg.benchmark.run_name
    run_dir = resolve_path(cfg.paths.results) / "benchmark" / name
    dest = ensure_dir(resolve_path(cfg.paths.results) / "figures" / name)
    folds = pd.read_csv(run_dir / "fold_metrics.csv")
    summary = pd.read_csv(run_dir / "summary.csv")
    subjects = pd.read_parquet(run_dir / "subject_predictions.parquet")
    manifest = json.loads((run_dir / "manifest.json").read_text())
    comparisons = resolve_path(cfg.paths.results) / "stats" / name / "comparisons.csv"
    if comparisons.exists():
        results.forest(pd.read_csv(comparisons), float(cfg.stats.rope), dest / "forest_comparisons")
    h1 = cfg.stats.families.H1.comparisons[0]
    pair = {
        "quantum: " + h1.a.model: resolve_pipeline(manifest, h1.a),
        "classical: " + h1.b.model: resolve_pipeline(manifest, h1.b),
    }
    for task in sorted(folds["task"].unique()):
        results.fold_auc_strip(folds, task, dest / f"fold_auc_{task}")
        if all(pair.values()):
            results.roc_pair(subjects, task, pair, dest / f"roc_h1_{task}")
        for level in sorted(summary["level"].unique()):
            if ((summary["regime"] == "B") & (summary["level"] == level)).any():
                results.auc_vs_qubits(summary, task, level, dest / f"auc_vs_qubits_{task}_{level}")
    results.kernel_concentration(run_dir / "shards", dest / "kernel_concentration")
    logger.info("figures in %s", dest)
    return dest
