"""Phase 01 environment, structure, config, script, and notebook verification tests."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from src.system_info import collect_system_info
from src.verify_environment import verify_environment

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_required_directories_exist() -> None:
    required = [
        "dataset",
        "notebooks",
        "src",
        "features",
        "models",
        "results",
        "experiments",
        "tests",
        "configs",
        "documentation",
    ]
    for folder in required:
        assert (PROJECT_ROOT / folder).is_dir(), f"Missing directory: {folder}"


def test_required_files_exist() -> None:
    required_files = [
        "README.md",
        "requirements.txt",
        ".gitignore",
        "configs/project_config.yaml",
        "src/__init__.py",
        "src/verify_environment.py",
        "src/system_info.py",
        "notebooks/01_environment_setup.ipynb",
        "results/reports/environment_verification.json",
        "results/reports/system_info.json",
    ]
    for rel_path in required_files:
        path = PROJECT_ROOT / rel_path
        assert path.is_file(), f"Missing file: {rel_path}"
        assert path.stat().st_size > 0, f"Empty file: {rel_path}"


def test_yaml_config_loading() -> None:
    config_path = PROJECT_ROOT / "configs" / "project_config.yaml"
    config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    assert config["project"]["primary_model"] == "RandomForestClassifier"
    assert config["project"]["random_seed"] == 42
    assert config["resources"]["feature_dtype"] == "float32"
    assert config["resources"]["batch_size"] > 0
    assert config["resources"]["n_jobs"] >= 1


def test_verify_environment_function() -> None:
    report = verify_environment()
    assert report["python"]["virtual_env_active"] is True
    assert report["all_imports_ok"] is True
    assert report["pip_check"]["healthy"] is True
    assert len(report["packages"]) >= 16


def test_system_info_function() -> None:
    info = collect_system_info(project_root=PROJECT_ROOT)
    assert info["cpu"]["logical_cores"] >= 1
    assert info["ram"]["total_gb"] > 0
    assert info["ram"]["available_gb"] > 0
    assert info["disk"]["free_gb"] > 0
    assert "available" in info["gpu"]


def test_initial_notebook_valid_and_executed() -> None:
    nb_path = PROJECT_ROOT / "notebooks" / "01_environment_setup.ipynb"
    nb_data = json.loads(nb_path.read_text(encoding="utf-8"))
    assert "cells" in nb_data and len(nb_data["cells"]) >= 10
    code_cells = [c for c in nb_data["cells"] if c.get("cell_type") == "code"]
    assert len(code_cells) >= 5
    for idx, cell in enumerate(code_cells):
        assert cell.get("execution_count") is not None, f"Code cell {idx} was not executed"
        errors = [o for o in cell.get("outputs", []) if o.get("output_type") == "error"]
        assert not errors, f"Code cell {idx} has execution errors: {errors}"
