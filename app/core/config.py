"""Central configuration for SautiPC.

Configuration is deliberately small at the foundation stage: application
directories, database location, log location and log level. Values can be
overridden with environment variables so tests and different machines do not
share local state.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping

from app import __version__

APP_NAME = "SautiPC"
DEFAULT_LOG_LEVEL = "INFO"
LOG_LEVELS = frozenset({"CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"})
DATABASE_FILENAME = "sautipc.db"
LOG_FILENAME = "sautipc.log"

DATA_DIR_ENV_VAR = "SAUTIPC_DATA_DIR"
LOG_LEVEL_ENV_VAR = "SAUTIPC_LOG_LEVEL"


class ConfigurationError(ValueError):
    """Raised when SautiPC configuration values are invalid."""


@dataclass(frozen=True, slots=True)
class AppConfig:
    """Immutable runtime configuration for the SautiPC application.

    Args:
        data_dir: Directory for local runtime data (database and logs).
        log_level: Standard Python logging level name.
        app_name: Human-readable application name.
        app_version: Application version string.
    """

    data_dir: Path
    log_level: str = DEFAULT_LOG_LEVEL
    app_name: str = APP_NAME
    app_version: str = __version__

    def __post_init__(self) -> None:
        # Resolve the data directory once so database and log paths keep pointing
        # to the same place even if the process working directory changes later.
        resolved_data_dir = Path(self.data_dir).expanduser().resolve()
        object.__setattr__(self, "data_dir", resolved_data_dir)

        # Environment variables are often typed in lower case. Normalising here
        # makes validation match Python's upper-case logging level names.
        normalised_level = str(self.log_level).strip().upper()
        if normalised_level not in LOG_LEVELS:
            allowed = ", ".join(sorted(LOG_LEVELS))
            raise ConfigurationError(
                f"Invalid log level {self.log_level!r}. Expected one of: {allowed}."
            )
        object.__setattr__(self, "log_level", normalised_level)

    @property
    def database_path(self) -> Path:
        """Return the SQLite database path inside the application data directory."""

        return self.data_dir / DATABASE_FILENAME

    @property
    def log_dir(self) -> Path:
        """Return the directory that stores application log files."""

        return self.data_dir / "logs"

    @property
    def log_path(self) -> Path:
        """Return the application log file path."""

        return self.log_dir / LOG_FILENAME

    def ensure_directories(self) -> None:
        """Create the configured data and log directories if they do not exist."""

        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.log_dir.mkdir(parents=True, exist_ok=True)


def default_data_dir(env: Mapping[str, str] | None = None) -> Path:
    """Return the platform-appropriate default directory for SautiPC data.

    Windows uses ``%LOCALAPPDATA%\\SautiPC`` when available. Other platforms
    fall back to ``~/.local/share/SautiPC`` so the project remains usable in
    development outside Windows.
    """

    environment = os.environ if env is None else env

    if os.name == "nt":
        local_app_data = environment.get("LOCALAPPDATA") or environment.get("APPDATA")
        if local_app_data:
            return Path(local_app_data) / APP_NAME

    return Path.home() / ".local" / "share" / APP_NAME


def load_config(
    data_dir: str | Path | None = None,
    env: Mapping[str, str] | None = None,
) -> AppConfig:
    """Build an :class:`AppConfig` from explicit values and environment overrides.

    Precedence for the data directory:
    1. The explicit ``data_dir`` argument.
    2. The ``SAUTIPC_DATA_DIR`` environment variable.
    3. :func:`default_data_dir`.

    ``SAUTIPC_LOG_LEVEL`` overrides the default ``INFO`` log level. Invalid
    log levels raise :class:`ConfigurationError`.
    """

    environment = os.environ if env is None else env

    if data_dir is None:
        configured_dir = environment.get(DATA_DIR_ENV_VAR, "").strip()
        if configured_dir:
            data_dir = Path(configured_dir)
        else:
            data_dir = default_data_dir(environment)

    log_level = environment.get(LOG_LEVEL_ENV_VAR, DEFAULT_LOG_LEVEL).strip() or DEFAULT_LOG_LEVEL
    return AppConfig(data_dir=Path(data_dir), log_level=log_level)
