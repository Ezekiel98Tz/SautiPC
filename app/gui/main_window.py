"""Main window for the SautiPC foundation build.

The window reports real bootstrap state only. It intentionally contains no
microphone, speech recognition, classification or command-execution controls;
those arrive in later phases with their own safety and validation layers.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from app.core.config import AppConfig
from app.gui.styles import APP_STYLESHEET

_PIPELINE_STEPS: tuple[tuple[str, str], ...] = (
    ("01", "Microphone"),
    ("02", "Speech-to-text"),
    ("03", "Text preprocessing"),
    ("04", "Intent classifier"),
    ("05", "Safety validation"),
    ("06", "Windows action"),
)


class MainWindow(QMainWindow):
    """Desktop shell for SautiPC."""

    def __init__(
        self,
        config: AppConfig,
        schema_version: int,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self._config = config
        self._schema_version = schema_version

        self.setObjectName("mainWindow")
        self.setWindowTitle(f"{config.app_name} — Foundation")
        self.resize(1040, 720)
        self.setMinimumSize(900, 640)

        self._build_ui()
        self.setStyleSheet(APP_STYLESHEET)

    @property
    def config(self) -> AppConfig:
        """Return the configuration displayed by the window."""

        return self._config

    @property
    def schema_version(self) -> int:
        """Return the database schema version displayed by the window."""

        return self._schema_version

    def _build_ui(self) -> None:
        root = QWidget(self)
        root.setObjectName("appRoot")

        layout = QVBoxLayout(root)
        layout.setContentsMargins(36, 32, 36, 24)
        layout.setSpacing(18)

        layout.addLayout(self._build_header())
        layout.addWidget(self._build_status_card())
        layout.addWidget(self._build_environment_card())
        layout.addWidget(self._build_pipeline_section())
        layout.addStretch(1)
        layout.addWidget(self._build_footer())

        self.setCentralWidget(root)

    def _build_header(self) -> QVBoxLayout:
        header = QVBoxLayout()
        header.setSpacing(4)

        eyebrow = QLabel("FINAL-YEAR COMPUTER ENGINEERING PROJECT")
        eyebrow.setObjectName("eyebrow")

        title = QLabel(self._config.app_name)
        title.setObjectName("appTitle")

        subtitle = QLabel(
            "Adaptive Bilingual Voice-Controlled Desktop System Using "
            "Speech Recognition and Machine Learning."
        )
        subtitle.setObjectName("subtitle")
        subtitle.setWordWrap(True)

        header.addWidget(eyebrow)
        header.addWidget(title)
        header.addWidget(subtitle)
        return header

    def _build_status_card(self) -> QFrame:
        card = QFrame()
        card.setObjectName("statusCard")

        layout = QHBoxLayout(card)
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(20)

        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)

        badge = QLabel("BOOTSTRAP OK")
        badge.setObjectName("statusBadge")

        headline = QLabel("Foundation shell is operational")
        headline.setObjectName("statusHeadline")

        body = QLabel(
            "Configuration, logging and the SQLite baseline loaded successfully. "
            "Voice capture, speech recognition, intent classification and Windows "
            "automation are intentionally not enabled in this build."
        )
        body.setObjectName("statusBody")
        body.setWordWrap(True)

        text_layout.addWidget(badge)
        text_layout.addWidget(headline)
        text_layout.addWidget(body)

        version = QLabel(f"v{self._config.app_version}")
        version.setObjectName("statusVersion")
        version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        version.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)

        layout.addLayout(text_layout, 1)
        layout.addWidget(version, 0, Qt.AlignmentFlag.AlignTop)
        return card

    def _build_environment_card(self) -> QFrame:
        card = QFrame()
        card.setObjectName("card")

        layout = QVBoxLayout(card)
        layout.setContentsMargins(24, 20, 24, 22)
        layout.setSpacing(14)

        heading = QLabel("Runtime environment")
        heading.setObjectName("sectionTitle")

        # Display real bootstrap values instead of placeholder text so the
        # foundation shell also works as a quick diagnostics view.
        facts = QGridLayout()
        facts.setHorizontalSpacing(24)
        facts.setVerticalSpacing(6)

        self._add_fact(
            facts,
            column=0,
            title="DATABASE",
            value=f"Schema v{self._schema_version} ready",
            detail=str(self._config.database_path),
            value_object_name="databaseValueLabel",
            detail_object_name="databaseDetailLabel",
        )
        self._add_fact(
            facts,
            column=1,
            title="DATA DIRECTORY",
            value="Local application data",
            detail=str(self._config.data_dir),
            value_object_name="dataDirValueLabel",
            detail_object_name="dataDirDetailLabel",
        )
        self._add_fact(
            facts,
            column=2,
            title="LOGGING",
            value=f"{self._config.log_level} · rotating file",
            detail=str(self._config.log_path),
            value_object_name="loggingValueLabel",
            detail_object_name="loggingDetailLabel",
        )

        for column in range(3):
            facts.setColumnStretch(column, 1)

        layout.addWidget(heading)
        layout.addLayout(facts)
        return card

    @staticmethod
    def _add_fact(
        grid: QGridLayout,
        *,
        column: int,
        title: str,
        value: str,
        detail: str,
        value_object_name: str,
        detail_object_name: str,
    ) -> None:
        """Add one title, value and detail column to the runtime facts grid."""

        title_label = QLabel(title)
        title_label.setObjectName("cardLabel")

        value_label = QLabel(value)
        value_label.setObjectName(value_object_name)
        value_label.setProperty("class", "cardValue")
        value_label.setWordWrap(True)

        detail_label = QLabel(detail)
        detail_label.setObjectName(detail_object_name)
        detail_label.setProperty("class", "cardDetail")
        detail_label.setWordWrap(True)
        detail_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)

        grid.addWidget(title_label, 0, column, Qt.AlignmentFlag.AlignTop)
        grid.addWidget(value_label, 1, column, Qt.AlignmentFlag.AlignTop)
        grid.addWidget(detail_label, 2, column, Qt.AlignmentFlag.AlignTop)

    def _build_pipeline_section(self) -> QFrame:
        card = QFrame()
        card.setObjectName("card")

        layout = QVBoxLayout(card)
        layout.setContentsMargins(24, 20, 24, 22)
        layout.setSpacing(8)

        heading = QLabel("Planned command pipeline")
        heading.setObjectName("sectionTitle")

        caption = QLabel(
            "Proposed flow from Phase 2 onward. Push-to-talk only: no recognised "
            "text may be executed without passing the command allowlist and "
            "validation layer."
        )
        caption.setObjectName("muted")
        caption.setWordWrap(True)

        steps = QHBoxLayout()
        steps.setSpacing(10)
        for number, label in _PIPELINE_STEPS:
            steps.addWidget(self._build_step_chip(number, label), 1)

        layout.addWidget(heading)
        layout.addWidget(caption)
        layout.addSpacing(4)
        layout.addLayout(steps)
        return card

    @staticmethod
    def _build_step_chip(number: str, label: str) -> QFrame:
        """Build a non-interactive chip describing one planned pipeline step."""

        chip = QFrame()
        chip.setObjectName("stepChip")

        layout = QVBoxLayout(chip)
        layout.setContentsMargins(12, 10, 12, 10)
        layout.setSpacing(4)

        number_label = QLabel(number)
        number_label.setObjectName("stepNumber")

        text_label = QLabel(label)
        text_label.setObjectName("stepText")
        text_label.setWordWrap(True)

        layout.addWidget(number_label)
        layout.addWidget(text_label)
        layout.addStretch(1)
        return chip

    def _build_footer(self) -> QWidget:
        footer = QWidget()
        layout = QHBoxLayout(footer)
        layout.setContentsMargins(2, 0, 2, 0)
        layout.setSpacing(12)

        principles = QLabel("Local-first · Push-to-talk · Allowlist-validated automation")
        principles.setObjectName("footer")

        next_phase = QLabel("Next: Phase 1 — Requirements and Literature Review")
        next_phase.setObjectName("footer")
        next_phase.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        layout.addWidget(principles)
        layout.addStretch(1)
        layout.addWidget(next_phase)
        return footer
