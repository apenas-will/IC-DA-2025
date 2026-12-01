import pytest

from adeeg.config import compose_config
from adeeg.preflight import PreflightError, check_modules, run


def test_check_modules_reports_missing():
    found = check_modules(["json", "a_module_that_does_not_exist"])
    assert found["json"] is not None
    assert found["a_module_that_does_not_exist"] is None


def test_preflight_passes_with_minimal_requirements(tmp_path, monkeypatch):
    monkeypatch.setenv("ADEEG_DATA_DIR", str(tmp_path / "data"))
    cfg = compose_config("preflight.required_modules=[numpy]", "preflight.min_free_gb=0")
    report = run(cfg, tmp_path)
    assert (tmp_path / "preflight.json").exists()
    assert report["dataset"]["present"] is False


def test_preflight_fails_on_missing_dataset_when_required(tmp_path, monkeypatch):
    monkeypatch.setenv("ADEEG_DATA_DIR", str(tmp_path / "data"))
    cfg = compose_config(
        "preflight.required_modules=[numpy]",
        "preflight.min_free_gb=0",
        "preflight.require_dataset=true",
    )
    with pytest.raises(PreflightError):
        run(cfg, tmp_path)
