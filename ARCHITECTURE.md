# SautiPC Architecture

**Project:** SautiPC — Adaptive Bilingual Voice-Controlled Desktop System Using Speech Recognition and Machine Learning.

**Document status:** Foundation baseline. This document distinguishes what is **implemented and tested** from what is **proposed** for later phases. [PROJECT_PLAN.md](PROJECT_PLAN.md) remains the authoritative roadmap and status tracker.

## 1. Status legend

- **IMPLEMENTED** — code exists in this repository and is covered by passing foundation tests.
- **PLACEHOLDER** — package boundary exists with documentation only; no behaviour is implemented.
- **PROPOSED** — design intent to be refined and accepted in Phase 2 before implementation.

Nothing in a **PROPOSED** or **PLACEHOLDER** section should be treated as available functionality.

## 2. Architectural principles

1. **Local-first where practical.** Audio, transcripts, preferences, phrases and history stay on the local machine unless the team explicitly approves a change.
2. **Push-to-talk first.** The initial interaction model records only while the user explicitly holds or activates push-to-talk. Always-listening is out of scope unless the team approves a change.
3. **Spoken text is untrusted input.** Recognised text is data, never code or a shell fragment. It may only lead to a predefined, allowlisted operation after validation.
4. **Single safety boundary.** The command validator is the only component allowed to turn an intent prediction into an approved command; the executor accepts only approved commands.
5. **Layered, testable pipeline.** Audio, speech, NLP, ML, validation, execution, adaptation, persistence and GUI concerns are separated so hardware and models can be mocked.
6. **Confidence-aware decisions.** Low-confidence or unknown predictions are rejected or sent to feedback/clarification, never executed automatically.
7. **Destructive operations require explicit confirmation.** Potentially destructive commands (to be classified in Phase 1) pass through a confirmation step before execution.
8. **Thin GUI, explicit services.** The PySide6 layer displays state and collects input; it does not contain automation logic or bypass the validator.
9. **Incremental persistence.** Database changes are versioned migrations; applied migrations are never edited in place.
10. **No unnecessary dependencies or premature abstractions.** Phase-specific packages and code are added when their phase begins.

## 3. System context and component overview

Solid boxes marked **implemented** exist in the foundation. Dashed/annotated boxes are proposed or placeholders.

```mermaid
flowchart LR
    User((User)) -->|"push-to-talk + phrase"| GUI["PySide6 GUI<br/>IMPLEMENTED shell"]
    User -->|"spoken command"| Audio["Audio capture<br/>PROPOSED"]
    GUI -.->|"start/stop capture"| Audio
    Audio --> Speech["Speech recognition<br/>PROPOSED"]
    Speech --> NLP["Text preprocessing<br/>PROPOSED"]
    NLP --> ML["Intent classifier<br/>PROPOSED"]
    ML --> Validator["Command validator + allowlist<br/>PROPOSED"]
    Validator -->|"approved command + confirmation"| Automation["Windows automation boundary<br/>PROPOSED"]
    Validator -->|"rejected / low confidence"| Feedback["User feedback<br/>PROPOSED"]
    Automation --> Feedback
    Feedback --> GUI
    GUI -.-> Adaptive["Adaptive phrase workflow<br/>PROPOSED"]
    Adaptive --> DB[("SQLite<br/>IMPLEMENTED foundation")]
    Validator --> DB
    Automation --> DB
    Speech -.-> ML
    Main["Entry point, config, logging<br/>IMPLEMENTED"] -.-> GUI
    Main --> DB
```

### Implemented foundation composition (2026-12-28)

```text
app/main.py
  ├─ app/core/config.py        AppConfig, load_config, paths, env overrides
  ├─ app/core/logging.py       sautipc logger, console + rotating file handlers
  ├─ app/database/             Database sessions, migrations, initialize_database
  └─ app/gui/main_window.py    PySide6 window showing bootstrap facts
        └─ app/gui/styles.py   Qt style sheet
```

There is no controller/orchestrator, audio capture, speech engine, classifier, validator, executor or adaptive workflow yet.

## 4. Module responsibilities

| Module / location | Status | Responsibility | Current contents |
|---|---|---|---|
| `app/main.py`, `app/__main__.py`, root `main.py` | **IMPLEMENTED** | Process entry points; bootstrap configuration, logging and database; start Qt event loop; handle `--smoke-test` | `build_parser`, `main`, `SMOKE_TEST_CLOSE_DELAY_MS` |
| `app/core/config.py` | **IMPLEMENTED** | Central immutable configuration, default local data locations, environment overrides, validation, directory creation | `AppConfig`, `load_config`, `default_data_dir`, `ConfigurationError` |
| `app/core/logging.py` | **IMPLEMENTED** | Dedicated `sautipc` logger hierarchy with console and rotating UTF-8 file output | `configure_logging`, `get_logger`, handler constants |
| `app/gui/main_window.py`, `styles.py` | **IMPLEMENTED** | Desktop shell displaying live runtime facts and planned pipeline; no operational voice/automation controls | `MainWindow`, `APP_STYLESHEET` |
| `app/database/connection.py` | **IMPLEMENTED** | SQLite path ownership, configured connections, transaction sessions | `Database.connect`, `Database.session` |
| `app/database/migrations.py` | **IMPLEMENTED** | Ordered schema migrations | Migration 1: `create_preferences` |
| `app/database/init.py` | **IMPLEMENTED** | Idempotent initialisation and migration runner; schema version query | `initialize_database`, `get_schema_version` |
| `app/audio/` | **PLACEHOLDER** | Push-to-talk microphone capture using `sounddevice` | Package docstring only |
| `app/speech/` | **PLACEHOLDER** | ASR integration (Faster-Whisper/Whisper), language handling, model configuration | Package docstring only |
| `app/nlp/` | **PLACEHOLDER** | Text normalisation and preprocessing for English, Swahili and mixed expressions | Package docstring only |
| `app/ml/` | **PLACEHOLDER** | Dataset/feature/classifier training, prediction, evaluation and model artifacts | Package docstring only |
| `app/automation/` | **PLACEHOLDER** | Allowlist-validated Windows command adapters using `subprocess`/`pywinauto` | Package docstring only |
| `app/adaptive/` | **PLACEHOLDER** | Alternative phrase management, safety checks and model-update workflow | Package docstring only |
| `app/utils/` | **PLACEHOLDER** | Shared helpers with clear reuse; kept intentionally small | Package docstring only |
| `data/datasets/`, `data/models/` | **PLACEHOLDER** | Local/private datasets and model artifacts (contents ignored by Git except `.gitkeep`) | `.gitkeep` only; not runtime storage by default |
| `tests/unit`, `tests/integration`, `tests/system` | **IMPLEMENTED** | Automated verification by test level | 24 foundation tests |
| `docs/research`, `docs/decisions`, `docs/reports`, `docs/diagrams` | **PLACEHOLDER** | Phase research, decision records, reports, diagrams | `.gitkeep` only |
| `scripts/` | **PLACEHOLDER** | Reproducible training, evaluation and utility scripts | `.gitkeep` only |

## 5. Implemented startup data flow

The only end-to-end flow implemented today is application startup:

1. `python -m app`, `python -m app.main` or `python main.py` calls `app.main.main()`.
2. `argparse` handles `--smoke-test`.
3. `load_config()` builds `AppConfig`:
   - data directory: explicit argument → `SAUTIPC_DATA_DIR` → default local app data directory;
   - log level: `SAUTIPC_LOG_LEVEL` → `INFO`;
   - invalid log levels raise `ConfigurationError`, and the entry point exits with code `2`.
4. `config.ensure_directories()` creates the data and `logs` directories.
5. `configure_logging(config)` attaches console (stderr) and rotating file handlers to the `sautipc` logger.
6. `initialize_database(config.database_path)`:
   - opens a transactional SQLite session;
   - creates `schema_migrations` if absent;
   - applies pending numbered migrations (currently migration 1, `create_preferences`);
   - returns the current schema version (`1` on a fresh database);
   - failures roll back and cause exit code `1`.
7. A `QApplication` is created/configured and `MainWindow(config, schema_version)` is shown.
8. In normal mode the Qt event loop runs until the window closes. In `--smoke-test` mode a 350 ms timer calls `app.quit()`; the entry point exits with code `0` after logging shutdown.

The main window displays the real database schema version, database path, data directory, log level and log path. It states clearly that voice and automation features are not enabled.

## 6. Proposed command-processing data flow

This is the target pipeline for Phases 3–7. It is **not implemented** and will be refined in Phase 2.

1. **Push-to-talk capture (`app/audio`, `app/gui`)** — the user presses/holds the push-to-talk control; audio is captured from the selected microphone until release or timeout. No background always-listening.
2. **Speech recognition (`app/speech`)** — the audio clip is transcribed by the selected local ASR engine for the chosen language mode. Empty/failed transcriptions produce feedback and no further pipeline action.
3. **Text preprocessing (`app/nlp`)** — normalise case, whitespace, punctuation and language-specific tokens while preserving meaning; support English, Swahili and selected mixed-language phrases.
4. **Intent classification (`app/ml`)** — TF-IDF features feed a trained Logistic Regression or Linear SVM classifier. Output is an intent ID plus a confidence score and normalised text.
5. **Command validation (`app/core` or dedicated validation service)** — the validator checks:
   - confidence is at or above the accepted threshold;
   - the predicted intent maps to a command in the approved allowlist;
   - required parameters (if any) are valid and typed;
   - whether the command is classified as safe or requires confirmation.
6. **Confirmation (GUI/validator)** — potentially destructive operations require explicit user confirmation; decline, timeout or cancellation ends the flow without execution.
7. **Execution (`app/automation`)** — only an `ApprovedCommand` object reaches an adapter for the specific allowlisted operation. Adapters use fixed operations and typed arguments, never free-form spoken text as a shell command.
8. **Feedback and persistence (`app/gui`, `app/database`)** — the user receives success, failure or rejection feedback. Command history records transcript/intent/confidence/action/outcome as designed in Phase 2, subject to privacy and retention rules.

### Failure and rejection paths (proposed)

- **Low confidence or unknown intent:** reject, show feedback, do not call the executor.
- **Intent not in allowlist:** reject and log; never expand permissions from a phrase.
- **Execution failure:** return structured failure, inform the user, record outcome; the application remains usable.
- **Cancelled/declined confirmation:** no execution; record as cancelled.
- **ASR/microphone/database failure:** recoverable error surfaced to the user with diagnostic logging; no partial execution.

## 7. Module communication and boundary rules

These rules apply to current and future code.

| From | To | Allowed interaction |
|---|---|---|
| Entry point / orchestrator | core, database, GUI, pipeline services | Create configuration, initialise services and coordinate the command workflow |
| GUI | Orchestrator/services via signals/slots or a controller interface | Request capture, confirm/cancel, display feedback, manage phrases/history; **must not** import or call Windows automation directly |
| Audio | Speech pipeline | Return an in-memory `AudioClip`; no file persistence unless explicitly designed |
| Speech | NLP/ML pipeline | Return transcript text and metadata; no command execution |
| NLP/ML | Validator | Return a prediction with confidence; cannot produce an executable command directly |
| Validator | Automation | Return an `ApprovedCommand` only for allowlisted, sufficient-confidence, confirmed operations |
| Automation | Validator/feedback/history | Return an `ExecutionResult`; never accept raw transcript text |
| Adaptive workflow | Phrase store + ML updater | Add phrases only for existing allowlisted intents; never modify the allowlist or executor |
| Persistence | Services | Repositories/migrations own SQL; no SQL construction from GUI or spoken text |

Additional rules:

- Dependencies point inward: pipeline services may depend on `core`, `utils` and database abstractions, not on Qt widgets.
- Qt types stay inside `app/gui`; other modules use plain Python data structures.
- Hardware/model/network work must not be triggered at import time; heavy ASR models are loaded lazily.
- Long-running ASR/model work must not block the GUI event loop (worker thread/service to be designed in Phase 7).
- Logging uses `get_logger(__name__)` so messages remain under the `sautipc` hierarchy.
- Errors crossing module boundaries become explicit result states or domain exceptions; no silent `except: pass`.

## 8. Proposed interfaces between modules

> **Proposed only.** The following types and protocols are architectural intent for Phase 2/implementation phases. They do not exist in the foundation code and are not an instruction to create unused stubs now. Final names and fields will be fixed in Phase 2 and recorded in `PROJECT_PLAN.md`.

```python
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Mapping, Protocol, Sequence


class RiskLevel(Enum):
    SAFE = "safe"
    CONFIRM = "confirm"


@dataclass(frozen=True)
class AudioClip:
    samples: Sequence[float]   # mono, normalised float samples
    sample_rate: int
    duration_ms: int


@dataclass(frozen=True)
class Transcript:
    text: str
    language: str | None
    duration_ms: int


@dataclass(frozen=True)
class IntentPrediction:
    intent_id: str | None
    confidence: float          # 0.0 .. 1.0, or None design if model abstains
    normalized_text: str


@dataclass(frozen=True)
class ValidationResult:
    approved: bool
    command_id: str | None
    risk_level: RiskLevel
    requires_confirmation: bool
    reason: str


@dataclass(frozen=True)
class ApprovedCommand:
    command_id: str
    arguments: Mapping[str, str]   # validated, typed through allowlist schema


@dataclass(frozen=True)
class ExecutionResult:
    succeeded: bool
    message: str
    error_code: str | None = None


class AudioCapture(Protocol):
    def start(self) -> None: ...
    def stop(self) -> AudioClip: ...


class SpeechRecognizer(Protocol):
    def transcribe(self, clip: AudioClip) -> Transcript: ...


class TextPreprocessor(Protocol):
    def preprocess(self, text: str) -> str: ...


class IntentClassifier(Protocol):
    def predict(self, text: str) -> IntentPrediction: ...


class CommandValidator(Protocol):
    def validate(self, prediction: IntentPrediction) -> ValidationResult: ...
    def approve(self, result: ValidationResult, *, confirmed: bool = False) -> ApprovedCommand: ...


class CommandExecutor(Protocol):
    def execute(self, command: ApprovedCommand) -> ExecutionResult: ...


class PhraseStore(Protocol):
    def add_phrase(self, intent_id: str, phrase: str) -> int: ...
    def list_phrases(self, intent_id: str | None = None) -> Sequence[str]: ...


class ModelUpdater(Protocol):
    def update(self, intent_id: str, phrases: Sequence[str]) -> str:
        """Return the new model version identifier after an evaluated update."""
        ...
```

Key interface invariants:

- `CommandExecutor.execute` accepts `ApprovedCommand`, not a transcript string.
- `CommandValidator.approve` returns an `ApprovedCommand` only when `approved` is true and confirmation requirements are satisfied.
- `IntentPrediction.intent_id` can be `None` for unknown/out-of-scope input; confidence alone never authorises execution.
- The adaptive layer may add phrases to known `intent_id` values only; no interface accepts a new executable action from a phrase.
- Persistence repositories are proposed separately (e.g. preference, history, phrase repositories) and own parameterised SQL.

## 9. Database responsibilities

### Implemented foundation

- Engine: Python standard-library `sqlite3`; no ORM dependency.
- Location: `AppConfig.database_path` (default `%LOCALAPPDATA%\SautiPC\sautipc.db`; overridable with `SAUTIPC_DATA_DIR`).
- Connections (`Database.connect`):
  - creates parent directories;
  - `timeout=5.0` seconds;
  - `row_factory = sqlite3.Row`;
  - `PRAGMA foreign_keys = ON`;
  - `PRAGMA busy_timeout = 5000`.
- Transactions (`Database.session`): commit on success, rollback on any exception, always close.
- Migrations:
  - `schema_migrations(version PRIMARY KEY, name, applied_at)`;
  - ordered `Migration` records with version, name and SQL statements;
  - each migration and its version record run in the same transaction;
  - already-applied versions are skipped, so `initialize_database` is idempotent and preserves data.
- Schema version 1 (`create_preferences`):
  - `preferences(key TEXT PRIMARY KEY, value TEXT NOT NULL, updated_at TEXT NOT NULL DEFAULT <UTC ISO-8601>)`.
  - This is a foundation key-value table only; no repository or UI writes to it yet.

### Proposed domain persistence (Phase 2 design, later migrations)

| Data | Purpose | Owner | Earliest phase |
|---|---|---|---|
| Preferences repository | User settings such as language mode/device preferences | Daniel (with Abubakari) | Phase 7 (schema Phase 2) |
| Command history | Transcript/intent/confidence/action/outcome/timestamp for feedback and evaluation | Daniel | Phase 7 |
| Alternative phrases | User-added phrases mapped to existing approved intent IDs | Daniel | Phase 6 |
| Model metadata (optional) | Active model version, training/update record for rollback | James/Abubakari | Phase 6 |

Rules: design the schema in Phase 2 (P2.4); add changes as new numbered migrations; never edit an applied migration; parameterise all SQL; store timestamps in UTC ISO-8601; keep raw audio out of the database by default; define retention/clearing for history and phrases; do not commit database files to Git.

## 10. Speech recognition and machine-learning pipeline (proposed)

### Audio and speech (Phases 3–4)

- **Capture:** `sounddevice` with push-to-talk; mono clip resampled to the ASR engine's expected rate. Device selection and clear failure states for missing/busy microphones are required.
- **ASR candidates:** Faster-Whisper (CTranslate2 backend) or Whisper. Selection depends on Phase 4 evaluation of accuracy for English, Swahili and mixed expressions with representative Tanzanian speakers, as well as model size, offline feasibility, latency and packaging complexity.
- **No assumptions:** Swahili accuracy is not assumed; English, Swahili and code-switched utterances are evaluated separately with recorded WER and command-level accuracy per language/speaker group.
- **No foundation model downloads:** model weights and ASR packages are added only when Phase 3/4 begins, with team awareness of size and licensing. Models are stored outside Git (local `data/models/` or user cache) and path-configurable.
- **Audio improvements:** resampling, normalisation/gain, noise mitigation investigation, and optional voice activity detection within push-to-talk only if measurements justify it.

### NLP and ML (Phase 5)

- **Preprocessing:** normalisation suitable for English, Swahili and selected mixed-language phrases; outputs must be deterministic and unit-tested.
- **Features:** TF-IDF (word n-grams initially; character n-grams may be evaluated for code-switching and spelling variation).
- **Initial classifiers:** Logistic Regression and Linear SVM (e.g. `LinearSVC`/calibrated variant). Both are evaluated; the selected model must expose usable confidence scores for thresholding and validation.
- **Evaluation:** speaker-/template-aware held-out data; accuracy, macro precision, recall and F1, per-class metrics, confusion matrix, confidence/threshold analysis and error review. Dataset leakage between train and test is prohibited.
- **Artifacts:** versioned model + vectoriser files loaded lazily by a service; no large binaries committed to Git. Loading failure is handled as a recoverable application error, never as permission to execute.
- **Integration:** the classifier returns an intent prediction only; the validator applies confidence thresholds and allowlist checks.

## 11. Windows automation boundary (proposed)

The automation module is a high-risk boundary and is intentionally left empty until Phases 3 and 7.

- **Allowlist first:** only commands explicitly listed in the team-approved command allowlist (P1.5) get an executor adapter. No generic "run any command/program" operation.
- **Validated input only:** `CommandExecutor` accepts `ApprovedCommand` produced by the validator. It never receives raw recognised text.
- **Fixed adapters:** each adapter has a fixed command ID, fixed executable/operation and a small typed argument schema. Any parameter (e.g. application name) is enumerated/validated, not free-form shell text.
- **Safe process launching:** prefer `subprocess` with argument lists and `shell=False`; no `os.system`, no `eval`/`exec`, no string interpolation of transcript text into shell commands.
- **`pywinauto` scope:** used only where UI-level automation is required for an approved command, with explicit window/control identification, timeouts and failure reporting.
- **Confirmation:** commands classified as potentially destructive require explicit user confirmation (and are re-checked for expiry/cancellation) before execution.
- **Failure handling:** timeouts, missing applications and permission issues produce a structured failure result and user feedback; they must not be retried blindly.
- **Testing:** mocked executor tests for allowlist rejection, malformed arguments, confirmation bypass attempts and injection attempts; manual Windows tests on the target environment. The command allowlist is never writable from spoken input or the adaptive phrase workflow.

## 12. Adaptive-learning workflow (proposed, Phase 6)

1. User selects an **existing, allowlisted intent/command** and enters an alternative phrase (English, Swahili or mixed).
2. The phrase is normalised and validated:
   - non-empty and reasonable length;
   - mapped only to an existing allowlisted `intent_id`;
   - duplicate/conflicting phrase checks;
   - cannot add, rename or modify executable operations or the allowlist.
3. The phrase is stored locally in SQLite (`alternative_phrases`, via a Phase 2-designed migration) with intent ID, original/normalised phrase and timestamps.
4. A model-update/retraining step (owned by James, integrated by Abubakari) rebuilds or incrementally updates the vectoriser/classifier from the base dataset plus approved alternative phrases, producing a new versioned artifact.
5. An **evaluation gate** checks the updated model on a fixed base evaluation set and the new-phrase set. The update is activated only if it does not cause unacceptable regression (thresholds/criteria defined in Phase 6 design) and preserves safety behaviour.
6. The previous model version is retained for rollback; the update result is recorded.
7. Phase 8 reports before/after adaptation metrics. Until the update gate passes, the system continues using the current approved model.

## 13. Security, privacy and safety architecture summary

| Concern | Architectural control | Current status |
|---|---|---|
| Arbitrary command execution | Allowlist + validator + typed `ApprovedCommand` + fixed adapters | Proposed; no executor exists |
| Low-confidence misclassification | Confidence thresholds, rejection/feedback path, no execution without validation | Proposed; foundation has no ML |
| Destructive operations | Risk classification + explicit confirmation | Proposed |
| Always-listening privacy | Push-to-talk interaction model | Committed design; not implemented |
| Local data handling | Local SQLite, local rotating logs, default OS-local data directory | Foundation implemented |
| Raw audio retention | In-memory clip by default; no raw audio database storage | Proposed |
| Dataset privacy/consent | Consent, anonymised IDs, speaker-disjoint splits, no raw audio/datasets in Git | Proposed; data directory ignored |
| Phrase-driven privilege escalation | Phrase store only references existing allowlisted intents | Proposed |
| Dependency/model supply | Pinned direct dependencies, no large models at foundation, evaluate licensing/size before adding | Foundation policy in place |

## 14. What is explicitly not implemented

At foundation handoff (2026-12-28):

- No microphone capture or audio device handling.
- No speech recognition, model download or audio preprocessing.
- No text preprocessing, dataset, features, classifier or model evaluation.
- No allowlist, validator, confirmation flow or Windows automation.
- No adaptive phrase storage, retraining or rollback.
- No preferences repository or command history UI; only the empty foundation `preferences` table exists.
- No always-listening or arbitrary command execution capability.

See [PROJECT_PLAN.md](PROJECT_PLAN.md) for phase tasks, owners, dependencies, deliverables, acceptance criteria and current status.
