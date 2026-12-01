"""Project root, path resolution and environment setup (adapted from IC-QTD-2026).

Experiment parameters live in the Hydra config tree under `conf/` (see
`adeeg.cli`). This module only covers what must exist before that config is
composed: locating the project root, loading machine-specific settings from
a `.env` file, and the `adeeg_path` resolver the configs use to turn relative
paths into absolute ones.
"""

from __future__ import annotations

import functools
import os
from pathlib import Path

from omegaconf import OmegaConf


@functools.lru_cache(maxsize=1)
def get_project_root() -> Path:
    """Return the project root (the directory containing pyproject.toml)."""
    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / "pyproject.toml").exists():
            return parent
    raise FileNotFoundError("Could not locate the project root (pyproject.toml).")


def resolve_path(path: str | Path) -> Path:
    """Resolve `path` against the project root; absolute paths pass through.

    Config paths are relative to the project root rather than to the current
    directory, so `python -m adeeg` behaves the same wherever it is launched.
    """
    p = Path(path).expanduser()
    return p if p.is_absolute() else get_project_root() / p


def load_dotenv(path: str | Path | None = None) -> dict[str, str]:
    """Load KEY=VALUE lines from a .env file into os.environ.

    Variables already set in the environment win, so a one-off
    `ADEEG_DEVICE=cpu python -m adeeg ...` still overrides the file. Returns
    what was loaded.
    """
    path = Path(path) if path is not None else get_project_root() / ".env"
    if not path.exists():
        return {}

    loaded: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip().strip("'\"")
        if key and key not in os.environ:
            os.environ[key] = value
            loaded[key] = value
    return loaded


def register_resolvers() -> None:
    """Register the OmegaConf resolvers used by conf/*.yaml. Idempotent."""
    OmegaConf.register_new_resolver(
        "adeeg_path", lambda path: str(resolve_path(path)), replace=True
    )


def compose_config(*overrides: str):
    """The config `python -m adeeg <overrides>` would run with, for use outside
    a Hydra job (notebooks, tests, analyses).

    The `hydra` node is left out: parts of it only exist inside a running job.
    """
    from hydra import compose, initialize_config_dir

    load_dotenv()
    register_resolvers()
    with initialize_config_dir(config_dir=str(get_project_root() / "conf"), version_base="1.3"):
        return compose(config_name="config", overrides=list(overrides))
