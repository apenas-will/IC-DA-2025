"""Single entry point for every pipeline stage (adapted from IC-QTD-2026).

    python -m adeeg task=<task> [key=value ...]
    adeeg task=<task> [key=value ...]          # after pip install -e .

`python -m adeeg --help` lists the tasks and config groups; appending
`--cfg job` prints the composed config without running anything.

Each task is a function `run(cfg, out_dir)` registered in TASKS below.
Adding a task means adding one entry here and one file in conf/task/.
"""

from __future__ import annotations

import importlib
import time
from pathlib import Path

import hydra
from hydra.core.hydra_config import HydraConfig
from omegaconf import DictConfig

from adeeg.config import get_project_root, load_dotenv, register_resolvers
from adeeg.logging_utils import get_logger, setup_logging
from adeeg.provenance import write_provenance
from adeeg.seeding import set_global_seed

logger = get_logger(__name__)

# task name -> "module:function". Imported lazily, so a task never pays for
# importing modules it does not use (torch, mne, ...).
TASKS: dict[str, str] = {
    "preflight": "adeeg.preflight:run",
    "download": "adeeg.data.download:run",
    "preprocess": "adeeg.preprocess.task:run",
    "features": "adeeg.features.task:run",
    "benchmark": "adeeg.evaluation.task:run",
    "external": "adeeg.evaluation.external:run",
    "stats": "adeeg.stats.task:run",
    "permutation": "adeeg.stats.permutation:run",
    "figures": "adeeg.viz.task:run",
    "robustness": "adeeg.models.robustness:run",
}

# Must happen at import time: Hydra resolves `${adeeg_path:...}` and
# `${oc.env:...}` while composing the config, before main() runs.
load_dotenv()
register_resolvers()

_CONFIG_DIR = str(get_project_root() / "conf")


def _resolve_task(name: str):
    if name not in TASKS:
        raise ValueError(f"Unknown task {name!r}. Available: {', '.join(TASKS)}")
    module_name, func_name = TASKS[name].split(":")
    return getattr(importlib.import_module(module_name), func_name)


@hydra.main(version_base="1.3", config_path=_CONFIG_DIR, config_name="config")
def main(cfg: DictConfig) -> int | None:
    task = cfg.task.name
    out_dir = Path(HydraConfig.get().runtime.output_dir)

    setup_logging(cfg.logging.level, log_file=out_dir / "run.log")
    set_global_seed(cfg.seed)
    func = _resolve_task(task)

    write_provenance(cfg, out_dir)
    logger.info("task=%s -> %s", task, out_dir)
    t0 = time.time()
    try:
        func(cfg, out_dir)
    except BaseException:
        write_provenance(
            cfg, out_dir, finished=True, elapsed_seconds=time.time() - t0, status="failed"
        )
        raise
    write_provenance(cfg, out_dir, finished=True, elapsed_seconds=time.time() - t0)
    logger.info("Done in %.1f min. Results in %s", (time.time() - t0) / 60, out_dir)
    return None


if __name__ == "__main__":
    main()
