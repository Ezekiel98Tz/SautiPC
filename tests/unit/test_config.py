"""Unit tests for central application configuration."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from app.core.config import (
    APP_NAME,
    ConfigurationError,
    AppConfig,
    default_data_dir,
    load_config,
)


def test_load_config_uses_explicit_data_dir(tmp_path: Path) -> None:
    config = load_config(data_dir=tmp_path, env={})

    assert config.data_dir == tmp_path.resolve()
    assert config.database_path == tmp_path.resolve() / "sautipc.db"
    assert config.log_dir == tmp_path.resolve() / "logs"
    assert config.log_path == tmp_path.resolve() / "logs" / "sautipc.log"
    assert config.log_level == "INFO"


def test_load_config_reads_environment_overrides(tmp_path: Path) -> None:
    runtime_dir = tmp_path / "runtime"
    config = load_config(
        env={
            "SAUTIPC_DATA_DIR": str(runtime_dir),
            "SAUTIPC_LOG_LEVEL": "debug",
        }
    )

    assert config.data_dir == runtime_dir.resolve()
    assert config.log_level == "DEBUG"


def test_explicit_data_dir_beats_environment(tmp_path: Path) -> None:
    explicit_dir = tmp_path / "explicit"
    config = load_config(
        data_dir=explicit_dir,
        env={"SAUTIPC_DATA_DIR": str(tmp_path / "environment")},
    )

    assert config.data_dir == explicit_dir.resolve()


def test_blank_environment_values_are_ignored(tmp_path: Path) -> None:
    environment = {
        "SAUTIPC_DATA_DIR": "  ",
        "SAUTIPC_LOG_LEVEL": " ",
        "LOCALAPPDATA": str(tmp_path),
    }
    config = load_config(env=environment)

    assert config.data_dir == default_data_dir(environment).resolve()
    assert config.log_level == "INFO"


def test_load_config_rejects_invalid_log_level(tmp_path: Path) -> None:
    with pytest.raises(ConfigurationError, match="Invalid log level"):
        load_config(data_dir=tmp_path, env={"SAUTIPC_LOG_LEVEL": "verbose"})


def test_app_config_normalises_values(tmp_path: Path) -> None:
    config = AppConfig(data_dir=tmp_path, log_level="warning")

    assert config.log_level == "WARNING"
    assert config.app_name == APP_NAME
    assert config.app_version == "0.1.0"


def test_ensure_directories_creates_data_and_log_dirs(tmp_path: Path) -> None:
    config = load_config(data_dir=tmp_path / "nested" / "appdata", env={})

    config.ensure_directories()

    assert config.data_dir.is_dir()
    assert config.log_dir.is_dir()


def test_default_data_dir_falls_back_without_platform_app_data() -> None:
    assert default_data_dir({}) == Path.home() / ".local" / "share" / APP_NAME


@pytest.mark.skipif(os.name != "nt", reason="Windows-specific LOCALAPPDATA default")
def test_default_data_dir_uses_local_app_data_on_windows(tmp_path: Path) -> None:
    assert default_data_dir({"LOCALAPPDATA": str(tmp_path)}) == tmp_path / APP_NAME
