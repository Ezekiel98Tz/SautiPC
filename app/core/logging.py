"""Logging configuration for SautiPC.

All application loggers live under the ``sautipc`` logger hierarchy. This keeps
application logs separate from third-party libraries and makes it possible to
replace handlers cleanly when the application is reconfigured (for example in
tests).
"""

from __future__ import annotations

import logging
import sys
from logging.handlers import RotatingFileHandler

from app.core.config import AppConfig

LOGGER_NAME = "sautipc"
LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
MAX_LOG_BYTES = 1_048_576
LOG_BACKUP_COUNT = 3


def configure_logging(
    config: AppConfig,
    *,
    console: bool = True,
    log_file: bool = True,
) -> logging.Logger:
    """Configure the ``sautipc`` logger hierarchy for the running application.

    Existing handlers on the ``sautipc`` logger are closed and replaced so the
    function is safe to call again after a configuration change. Console
    output goes to stderr; file output uses a rotating UTF-8 log file.
    """

    config.ensure_directories()
    logger = logging.getLogger(LOGGER_NAME)
    logger.setLevel(getattr(logging, config.log_level))
    logger.propagate = False

    # Replace handlers rather than adding to them. Reconfiguring with old
    # handlers still attached would duplicate log lines and could keep an old
    # log file locked on Windows (for example between tests).
    for existing_handler in list(logger.handlers):
        logger.removeHandler(existing_handler)
        existing_handler.close()

    formatter = logging.Formatter(LOG_FORMAT, datefmt=LOG_DATE_FORMAT)

    if console:
        # Console logs go to stderr so stdout remains available for explicit
        # command-line output from tools and scripts.
        stream_handler = logging.StreamHandler(sys.stderr)
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)

    if log_file:
        # Rotate at 1 MiB with three backups so diagnostics stay useful without
        # allowing log files to grow without bound on a student laptop.
        file_handler = RotatingFileHandler(
            config.log_path,
            maxBytes=MAX_LOG_BYTES,
            backupCount=LOG_BACKUP_COUNT,
            encoding="utf-8",
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    if not logger.handlers:
        logger.addHandler(logging.NullHandler())

    return logger


def get_logger(name: str) -> logging.Logger:
    """Return a logger inside the SautiPC hierarchy for ``name``.

    Module loggers call ``get_logger(__name__)``. For example,
    ``get_logger("app.database.init")`` returns ``sautipc.database.init``.
    """

    if not name or name == LOGGER_NAME:
        return logging.getLogger(LOGGER_NAME)

    if name.startswith(f"{LOGGER_NAME}."):
        return logging.getLogger(name)

    # Module names such as "app.database.init" are mapped under the dedicated
    # "sautipc" logger so all application output shares the same handlers.
    suffix = name.removeprefix("app.").lstrip(".")
    return logging.getLogger(f"{LOGGER_NAME}.{suffix}" if suffix else LOGGER_NAME)
