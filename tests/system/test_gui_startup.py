"""System tests for the PySide6 startup shell and entry points."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

# Must be set before PySide6 creates a QApplication in this test process.
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PySide6.QtWidgets import QApplication, QLabel

from app.core.config import load_config
from app.database import initialize_database
from app.gui.main_window import MainWindow

PROJECT_ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def qapp():
    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    yield app


def test_main_window_shows_foundation_state(qapp, tmp_path: Path) -> None:
    config = load_config(data_dir=tmp_path / "gui-data", env={})
    schema_version = initialize_database(config.database_path)

    window = MainWindow(config, schema_version)
    try:
        window.show()
        qapp.processEvents()

        assert window.isVisible()
        assert window.windowTitle() == "SautiPC — Foundation"
        assert window.schema_version == 1
        assert window.findChild(QLabel, "appTitle").text() == "SautiPC"
        headline = window.findChild(QLabel, "statusHeadline").text()
        assert headline == "Foundation shell is operational"
        assert window.findChild(QLabel, "subtitle").text().startswith(
            "Adaptive Bilingual Voice-Controlled Desktop System"
        )
        assert "Schema v1" in window.findChild(QLabel, "databaseValueLabel").text()
        assert str(config.database_path) in window.findChild(QLabel, "databaseDetailLabel").text()
        assert str(config.data_dir) in window.findChild(QLabel, "dataDirDetailLabel").text()
        assert str(config.log_path) in window.findChild(QLabel, "loggingDetailLabel").text()
    finally:
        window.close()
        qapp.processEvents()


@pytest.mark.parametrize(
    "entrypoint",
    [
        ["-m", "app"],
        ["-m", "app.main"],
        ["main.py"],
    ],
)
def test_entrypoint_smoke_launch(tmp_path: Path, entrypoint: list[str]) -> None:
    data_dir = tmp_path / "data"
    env = os.environ.copy()
    env["SAUTIPC_DATA_DIR"] = str(data_dir)
    env["QT_QPA_PLATFORM"] = "offscreen"

    result = subprocess.run(
        [sys.executable, *entrypoint, "--smoke-test"],
        cwd=PROJECT_ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )

    assert result.returncode == 0, f"stderr:\n{result.stderr}\nstdout:\n{result.stdout}"
    assert (data_dir / "sautipc.db").is_file()
    assert (data_dir / "logs" / "sautipc.log").is_file()

    log_text = (data_dir / "logs" / "sautipc.log").read_text(encoding="utf-8")
    assert "Starting SautiPC" in log_text
    assert "Smoke-test mode enabled" in log_text
    assert "exited with code 0" in log_text
