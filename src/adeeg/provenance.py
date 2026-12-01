"""What gets written next to every run so it can be traced and rerun
(adapted from IC-QTD-2026).

Hydra already drops `.hydra/config.yaml` (composed config, interpolations
unresolved) and `.hydra/overrides.yaml` (what was typed on the command line)
into each run directory. On top of that:

  resolved_config.yaml  every value as actually used
  run_info.yaml         git commit (and whether the tree was dirty), host,
                        hardware, platform, dataset version, start/end time
  env_freeze.txt        exact package versions (conda list / pip freeze)

Runs happen on two machines (a Mac for development, a GPU server for the
long batches), so the hardware block is what tells their results apart.
"""

from __future__ import annotations

import datetime as dt
import os
import platform
import shutil
import socket
import subprocess
import sys
from pathlib import Path
from typing import Any

from omegaconf import DictConfig, OmegaConf

from adeeg.config import get_project_root
from adeeg.io_utils import read_yaml, write_yaml


def _run(command: list[str], timeout: int = 10) -> str | None:
    try:
        result = subprocess.run(
            command,
            cwd=get_project_root(),
            capture_output=True,
            text=True,
            check=False,
            timeout=timeout,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return result.stdout.strip() if result.returncode == 0 else None


def git_state() -> dict[str, Any]:
    """Current commit and whether the working tree differs from it.

    A dirty tree is recorded rather than refused: exploratory runs on
    uncommitted code are normal, but their results should not be mistaken
    for something the commit alone reproduces.
    """
    status = _run(["git", "status", "--porcelain"])
    return {
        "commit": _run(["git", "rev-parse", "HEAD"]),
        "branch": _run(["git", "rev-parse", "--abbrev-ref", "HEAD"]),
        "dirty": bool(status) if status is not None else None,
    }


def hardware_info() -> dict[str, Any]:
    """CPU, memory and accelerator of the current machine (best effort)."""
    info: dict[str, Any] = {
        "machine": platform.machine(),
        "processor": platform.processor() or None,
        "cpu_count": os.cpu_count(),
    }
    try:
        page_size = os.sysconf("SC_PAGE_SIZE")
        pages = os.sysconf("SC_PHYS_PAGES")
        info["ram_gb"] = round(page_size * pages / 1024**3, 1)
    except (ValueError, OSError, AttributeError):
        info["ram_gb"] = None

    try:
        import torch

        info["torch"] = str(torch.__version__)
        info["cuda_available"] = torch.cuda.is_available()
        if torch.cuda.is_available():
            info["gpu"] = torch.cuda.get_device_name(0)
            info["cuda_version"] = str(torch.version.cuda)
        mps = getattr(torch.backends, "mps", None)
        info["mps_available"] = bool(mps and mps.is_available())
    except ImportError:
        info["torch"] = None
    return info


def capture_environment(path: Path) -> None:
    """Write `conda list` (or `pip freeze` as a fallback) to `path`."""
    conda = shutil.which("conda")
    commands = ([[conda, "list"]] if conda else []) + [[sys.executable, "-m", "pip", "freeze"]]
    for command in commands:
        result = subprocess.run(command, capture_output=True, text=True, check=False)
        if result.returncode == 0 and result.stdout.strip():
            path.write_text(result.stdout, encoding="utf-8")
            return


def write_provenance(
    cfg: DictConfig,
    out_dir: Path,
    finished: bool = False,
    elapsed_seconds: float | None = None,
    status: str | None = None,
) -> None:
    """Record config, code version, machine and environment for a run.

    Called once when the run starts (so a crashed run still says what it was
    attempting) and again when it ends, to stamp the end time and status.
    """
    info_path = out_dir / "run_info.yaml"

    if not finished:
        write_yaml(OmegaConf.to_container(cfg, resolve=True), out_dir / "resolved_config.yaml")
        capture_environment(out_dir / "env_freeze.txt")
        dataset = cfg.get("dataset") or {}
        write_yaml(
            {
                "task": cfg.task.name,
                "dataset": {"name": dataset.get("name"), "version": dataset.get("version")},
                "started_at": dt.datetime.now().isoformat(timespec="seconds"),
                "finished_at": None,
                "status": "running",
                "git": git_state(),
                "host": socket.gethostname(),
                "platform": platform.platform(),
                "python": sys.version.split()[0],
                "hardware": hardware_info(),
            },
            info_path,
        )
        return

    info = read_yaml(info_path) if info_path.exists() else {}
    info["finished_at"] = dt.datetime.now().isoformat(timespec="seconds")
    info["status"] = status or "finished"
    if elapsed_seconds is not None:
        info["elapsed_minutes"] = round(elapsed_seconds / 60, 2)
    write_yaml(info, info_path)
