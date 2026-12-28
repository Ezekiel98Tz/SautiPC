"""Unit tests for package metadata and core logging behaviour."""

from __future__ import annotations

import logging
import re
from pathlib import Path

from app import __version__
from app.core.config import load_config
from app.core.logging import LOGGER_NAME, configure_logging, get_logger


def _close_handlers(logger: logging.Logger) -> None:
    for handler in list(logger.handlers):
        logger.removeHandler(handler)
        handler.close()


def test_package_version_is_semantic() -> None:
    assert re.fullmatch(r"\d+\.\d+\.\d+", __version__)


def test_get_logger_uses_sautipc_hierarchy() -> None:
    assert get_logger("app.database.init").name == "sautipc.database.init"
    assert get_logger("sautipc.speech").name == "sautipc.speech"
    assert get_logger(LOGGER_NAME).name == LOGGER_NAME
    assert get_logger("").name == LOGGER_NAME


def test_configure_logging_writes_to_console_and_file(tmp_path: Path, capsys) -> None:
    config = load_config(data_dir=tmp_path, env={"SAUTIPC_LOG_LEVEL": "DEBUG"})
    logger = configure_logging(config)
    try:
        get_logger("app.core.test").debug("foundation logging check")
        for handler in logger.handlers:
            handler.flush()

        captured = capsys.readouterr()
        log_text = config.log_path.read_text(encoding="utf-8")

        assert "foundation logging check" in captured.err
        assert "foundation logging check" in log_text
        assert "sautipc.core.test" in log_text
    finally:
        _close_handlers(logger)


def test_configure_logging_respects_log_level(tmp_path: Path) -> None:
    config = load_config(data_dir=tmp_path, env={"SAUTIPC_LOG_LEVEL": "WARNING"})
    logger = configure_logging(config, console=False, log_file=True)
    try:
        get_logger("app.core.test").info("hidden info message")
        get_logger("app.core.test").warning("visible warning message")
        for handler in logger.handlers:
            handler.flush()

        log_text = config.log_path.read_text(encoding="utf-8")
        assert "hidden info message" not in log_text
        assert "visible warning message" in log_text
    finally:
        _close_handlers(logger)
