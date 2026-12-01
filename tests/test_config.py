from pathlib import Path

from adeeg.config import compose_config, get_project_root, resolve_path


def test_project_root_has_pyproject():
    assert (get_project_root() / "pyproject.toml").exists()


def test_resolve_path_relative_and_absolute(tmp_path):
    assert resolve_path("data") == get_project_root() / "data"
    assert resolve_path(tmp_path) == tmp_path


def test_compose_default_config():
    cfg = compose_config()
    assert cfg.task.name == "preflight"
    assert cfg.dataset.name == "ds004504"
    assert cfg.dataset.version == "1.0.9"
    assert len(cfg.dataset.channels) == 19
    assert isinstance(cfg.compute.n_jobs, int)


def test_env_var_redirects_data_dir(monkeypatch, tmp_path):
    monkeypatch.setenv("ADEEG_DATA_DIR", str(tmp_path))
    cfg = compose_config()
    assert Path(cfg.paths.raw) == tmp_path / "raw"


def test_smoke_experiment_composes():
    cfg = compose_config("experiment=smoke")
    assert cfg.experiment.name == "smoke"
