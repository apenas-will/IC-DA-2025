"""Pre-flight check: environment, accelerators, disk and dataset.

Run before every long batch, and as the first step of every server window,
so a missing package, a CPU-only torch build or a full disk is caught in
minutes instead of after a whole afternoon of unsupervised runtime.

Writes `preflight.json` in the run directory and fails (non-zero exit) when a
hard requirement is not met.
"""

from __future__ import annotations

import importlib
import shutil
from pathlib import Path
from typing import Any

from omegaconf import DictConfig

from adeeg.config import resolve_path
from adeeg.io_utils import write_json
from adeeg.logging_utils import get_logger
from adeeg.provenance import git_state, hardware_info

logger = get_logger(__name__)


class PreflightError(RuntimeError):
    """A hard requirement of the pre-flight check is not met."""


def check_modules(names: list[str]) -> dict[str, str | None]:
    """Import each module; map name -> version (or None when missing)."""
    found: dict[str, str | None] = {}
    for name in names:
        try:
            module = importlib.import_module(name)
        except Exception as exc:  # noqa: BLE001 - any import failure is a miss
            logger.error("module %-12s MISSING (%s)", name, exc.__class__.__name__)
            found[name] = None
            continue
        found[name] = str(getattr(module, "__version__", "?"))
    return found


def check_disk(paths: dict[str, Path]) -> dict[str, float]:
    """Free space (GB) on the filesystem holding each path."""
    free: dict[str, float] = {}
    for label, path in paths.items():
        probe = path
        while not probe.exists() and probe != probe.parent:
            probe = probe.parent
        free[label] = round(shutil.disk_usage(probe).free / 1024**3, 1)
    return free


def check_dataset(cfg: DictConfig) -> dict[str, Any]:
    root = resolve_path(cfg.dataset.root)
    recordings = sorted(root.glob(cfg.dataset.recordings_glob)) if root.exists() else []
    return {
        "root": str(root),
        "present": root.exists(),
        "participants_file": (root / cfg.dataset.participants_file).exists(),
        "n_recordings": len(recordings),
        "manifest": (root / "MANIFEST.sha256").exists(),
    }


def run(cfg: DictConfig, out_dir: Path) -> dict[str, Any]:
    pf = cfg.preflight
    report: dict[str, Any] = {
        "git": git_state(),
        "hardware": hardware_info(),
        "modules": check_modules(list(pf.required_modules)),
        "disk_free_gb": check_disk(
            {"data": resolve_path(cfg.paths.data), "results": resolve_path(cfg.paths.results)}
        ),
        "dataset": check_dataset(cfg),
        "compute": {"n_jobs": cfg.compute.n_jobs, "device": cfg.compute.device},
    }
    write_json(report, out_dir / "preflight.json")

    problems: list[str] = []
    missing = [name for name, version in report["modules"].items() if version is None]
    if missing:
        problems.append(f"missing modules: {', '.join(missing)}")
    for label, free in report["disk_free_gb"].items():
        if free < pf.min_free_gb:
            problems.append(f"only {free} GB free under {label} (< {pf.min_free_gb})")
    hw = report["hardware"]
    if pf.require_device == "cuda" and not hw.get("cuda_available"):
        problems.append("CUDA required but torch.cuda.is_available() is False")
    if pf.require_device == "mps" and not hw.get("mps_available"):
        problems.append("MPS required but not available")
    if pf.require_dataset and not report["dataset"]["n_recordings"]:
        problems.append(f"no recordings found under {report['dataset']['root']}")

    logger.info(
        "host cpu=%s ram=%sGB torch=%s cuda=%s gpu=%s mps=%s",
        hw.get("cpu_count"),
        hw.get("ram_gb"),
        hw.get("torch"),
        hw.get("cuda_available"),
        hw.get("gpu"),
        hw.get("mps_available"),
    )
    logger.info("disk free (GB): %s", report["disk_free_gb"])
    logger.info("dataset: %s", report["dataset"])
    if problems:
        for problem in problems:
            logger.error("PREFLIGHT FAILED: %s", problem)
        raise PreflightError("; ".join(problems))
    logger.info("PREFLIGHT OK (%d modules)", len(report["modules"]))
    return report
