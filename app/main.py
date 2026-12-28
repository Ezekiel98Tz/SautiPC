"""Application entry point for SautiPC.

Run with ``python -m app`` (or ``python -m app.main``). The foundation build
initialises configuration, logging and SQLite, then opens the PySide6 window.
"""

from __future__ import annotations

import argparse
import sqlite3
import sys
from collections.abc import Sequence

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication

from app.core.config import ConfigurationError, load_config
from app.core.logging import configure_logging
from app.database.init import initialize_database
from app.gui.main_window import MainWindow

# Long enough for the window to appear and process an event-loop turn, but
# short enough that automated startup checks finish quickly.
SMOKE_TEST_CLOSE_DELAY_MS = 350


def build_parser() -> argparse.ArgumentParser:
    """Build and return the command-line parser for the application entry point."""

    parser = argparse.ArgumentParser(
        prog="sautipc",
        description="SautiPC desktop foundation: adaptive bilingual voice control for Windows.",
    )
    parser.add_argument(
        "--smoke-test",
        action="store_true",
        help="Open the main window, process events briefly, then exit automatically.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Start SautiPC and return the process exit code.

    Args:
        argv: Optional command-line arguments excluding the program name. When
            ``None``, ``argparse`` reads them from ``sys.argv``.

    Returns:
        ``0`` for a normal window close or successful smoke test, ``1`` when
        directories/logging/database initialisation fails, and ``2`` when
        configuration is invalid. Returning codes instead of raising keeps the
        failure understandable to both users and subprocess tests.
    """

    args = build_parser().parse_args(argv)

    # Validate configuration before touching the filesystem or configuring
    # logging, because an invalid log level means no usable logger exists yet.
    try:
        config = load_config()
    except ConfigurationError as exc:
        print(f"SautiPC configuration error: {exc}", file=sys.stderr)
        return 2

    # Initialise non-GUI services before creating widgets so a startup failure
    # never leaves a half-built window on screen.
    try:
        config.ensure_directories()
        logger = configure_logging(config)
        schema_version = initialize_database(config.database_path)
    except (OSError, sqlite3.Error) as exc:
        print(f"SautiPC failed to initialise: {exc}", file=sys.stderr)
        return 1

    logger.info(
        "Starting %s v%s (data_dir=%s, schema_version=%d)",
        config.app_name,
        config.app_version,
        config.data_dir,
        schema_version,
    )

    # Reuse an existing QApplication when available (useful for in-process
    # tests); otherwise create one. Qt receives only the executable name because
    # argparse has already handled SautiPC's own flags (such as --smoke-test).
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv[:1])

    app.setApplicationName(config.app_name)
    app.setApplicationDisplayName(config.app_name)
    app.setApplicationVersion(config.app_version)
    app.setOrganizationName(config.app_name)

    window = MainWindow(config, schema_version)
    window.show()

    if args.smoke_test:
        logger.info("Smoke-test mode enabled; closing the window automatically.")
        # The timer runs inside the real Qt event loop, so a smoke run exercises
        # startup and shutdown without waiting for a person to close the window.
        QTimer.singleShot(SMOKE_TEST_CLOSE_DELAY_MS, app.quit)

    exit_code = int(app.exec())
    logger.info("%s exited with code %d", config.app_name, exit_code)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
