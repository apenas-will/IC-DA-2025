"""End-to-end check of the CLI: a real `python -m adeeg` process, provenance included."""

import os
import subprocess
import sys

from adeeg.io_utils import read_yaml


def test_preflight_end_to_end_writes_provenance(tmp_path):
    env = {**os.environ, "ADEEG_RESULTS_DIR": str(tmp_path), "ADEEG_DATA_DIR": str(tmp_path)}
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "adeeg",
            "task=preflight",
            "preflight.required_modules=[numpy]",
            "preflight.min_free_gb=0",
        ],
        capture_output=True,
        text=True,
        env=env,
        timeout=300,
    )
    assert result.returncode == 0, result.stdout + result.stderr

    (run_dir,) = (tmp_path / "runs" / "preflight").iterdir()
    info = read_yaml(run_dir / "run_info.yaml")
    assert info["status"] == "finished"
    assert info["task"] == "preflight"
    assert info["dataset"] == {"name": "ds004504", "version": "1.0.9"}
    assert info["hardware"]["cpu_count"] >= 1
    for name in ("resolved_config.yaml", "env_freeze.txt", "preflight.json", "run.log"):
        assert (run_dir / name).exists(), name


def test_failed_task_is_marked_failed(tmp_path):
    env = {**os.environ, "ADEEG_RESULTS_DIR": str(tmp_path), "ADEEG_DATA_DIR": str(tmp_path)}
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "adeeg",
            "task=preflight",
            "preflight.required_modules=[numpy]",
            "preflight.min_free_gb=0",
            "preflight.require_dataset=true",
        ],
        capture_output=True,
        text=True,
        env=env,
        timeout=300,
    )
    assert result.returncode != 0
    (run_dir,) = (tmp_path / "runs" / "preflight").iterdir()
    assert read_yaml(run_dir / "run_info.yaml")["status"] == "failed"
