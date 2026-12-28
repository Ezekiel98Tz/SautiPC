# SautiPC

**Adaptive Bilingual Voice-Controlled Desktop System Using Speech Recognition and Machine Learning.**

SautiPC is a Windows desktop application that lets users control selected computer functions through spoken commands in **English, Swahili and selected mixed-language expressions**. The system captures microphone input, converts speech to text, preprocesses the text, classifies the intended command with NLP and machine learning, validates it against an approved command allowlist, executes only the corresponding Windows operation, and reports the result back to the user. Users will also be able to add alternative command phrases so the system adapts over time. Processing is intended to remain local where practical.

> **Current status:** **Phase 0 — Foundation Setup is COMPLETED** on the `main` branch (initial commit `551ad25`), with team-agreed foundation decisions recorded. **Phases 1–8 are NOT STARTED.** This repository does **not** yet capture audio, recognise speech, classify intents, learn new phrases, or execute desktop commands. See [PROJECT_PLAN.md](PROJECT_PLAN.md) for the authoritative roadmap and status.

## Project objectives

1. Provide push-to-talk voice control of a clearly defined, allowlisted set of Windows desktop functions.
2. Support English, Swahili and selected mixed-language command expressions without assuming Swahili recognition is accurate until it has been tested with representative Tanzanian speakers.
3. Use NLP and machine learning (starting with TF-IDF plus Logistic Regression or Linear SVM) to identify intended commands and their confidence.
4. Enforce a strict safety boundary: recognised speech is never executed directly; every command must pass allowlist and validation checks, confidence thresholds and confirmation rules.
5. Allow users to add alternative phrases for existing approved commands and update the system safely.
6. Provide clear user feedback, local command history and preferences, and an evaluation record covering language accuracy, classification metrics, execution success and response time.

## Technology stack

The approved proposed stack is listed below. Only the foundation dependencies are installed at this stage; large speech models and phase-specific libraries are intentionally not downloaded or installed.

| Component | Approved technology | Foundation status (2026-12-28) |
|---|---|---|
| Programming language | Python | Python **3.12.6** in `.venv` |
| Desktop GUI | PySide6 | **Installed**: `PySide6==6.12.1` |
| Speech recognition | Faster-Whisper / Whisper | Not installed; planned for Phases 3–4 |
| Audio capture | sounddevice | Not installed; planned for Phases 3–4 |
| Machine learning | scikit-learn | Not installed; planned for Phase 5 |
| NLP | Python NLP preprocessing utilities | Not installed; planned for Phase 5 |
| Database | SQLite | **Implemented** with standard-library `sqlite3` |
| Windows automation | pywinauto and subprocess | Not implemented; planned for Phases 3 and 7 |
| Data analysis | pandas and Matplotlib | Not installed; planned for evaluation phases |
| Testing | pytest | **Installed**: `pytest==9.2.0` |
| Version control | Git | Repository on `main`; initial foundation commit `551ad25` plus standards/documentation follow-up |

## Installation

### Prerequisites

- Windows 10 or 11 (the primary target environment)
- Python 3.12 (verified with Python 3.12.6)
- Git

### Virtual environment setup

From the project root in PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

- `requirements.txt` contains the runtime foundation dependency (`PySide6`).
- `requirements-dev.txt` includes `requirements.txt` plus `pytest`.

If `.venv` already exists (as in this workspace), start from the install command. On Unix-like development shells, the equivalent interpreter path is `.venv/bin/python`. To refresh packages in an existing environment later, rerun the `pip install -r requirements-dev.txt` command; recreate `.venv` if the interpreter version itself must change.

## Running the application

Always use the virtual environment interpreter:

```powershell
.\.venv\Scripts\python.exe -m app
```

Equivalent entry points:

```powershell
.\.venv\Scripts\python.exe -m app.main
.\.venv\Scripts\python.exe main.py
```

To verify startup without manually closing the window, use the auto-closing smoke-test flag:

```powershell
.\.venv\Scripts\python.exe -m app --smoke-test
```

The flag opens the main window, processes events briefly, then exits with code `0`. It is intended for startup checks and automated tests, not normal use.

### Runtime configuration

Configuration is centralised in `app/core/config.py`. Defaults can be overridden with environment variables:

| Variable | Purpose | Default |
|---|---|---|
| `SAUTIPC_DATA_DIR` | Directory for the local SQLite database and logs | `%LOCALAPPDATA%\SautiPC` on Windows; `~/.local/share/SautiPC` elsewhere |
| `SAUTIPC_LOG_LEVEL` | Logging level (`CRITICAL`, `ERROR`, `WARNING`, `INFO`, `DEBUG`) | `INFO` |

Default local files:

- Database: `%LOCALAPPDATA%\SautiPC\sautipc.db`
- Log file: `%LOCALAPPDATA%\SautiPC\logs\sautipc.log` (rotating, 1 MiB × 3 backups)

The database starts at schema version 1, which creates `schema_migrations` and a foundation `preferences` table. No personal preferences are written yet.

## Running the tests

```powershell
.\.venv\Scripts\python.exe -m pytest
```

Verbose run with test names and supporting checks:

```powershell
.\.venv\Scripts\python.exe -m compileall -q app tests main.py
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe -m pip check
```

Current verified result (2026-12-28): **24 passed** (final standards/documentation verification run: 3.06 s; all verification runs passed, none skipped). The suite covers configuration, logging, SQLite connections and transactions, idempotent database initialisation/migration, the PySide6 main window in offscreen mode, and subprocess smoke launches of all three entry points (`python -m app`, `python -m app.main`, `python main.py`). Automated GUI tests use Qt's `offscreen` platform, so they do not open visible windows. The default suite does not download models or require network access.

## Project structure

```text
SautiPc/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   └── PULL_REQUEST_TEMPLATE.md
├── AGENTS.md                 # Instructions for future coding agents
├── ARCHITECTURE.md           # Implemented and proposed architecture
├── CONTRIBUTING.md           # Team workflow, standards and review rules
├── PROJECT_PLAN.md           # Authoritative roadmap, tasks and progress tracker
├── README.md
├── requirements.txt          # Runtime foundation dependencies
├── requirements-dev.txt      # Runtime + test dependencies
├── pytest.ini                # pytest paths and options
├── .gitignore
├── main.py                   # Compatibility launcher -> app.main
├── app/
│   ├── __init__.py           # Package metadata (__version__)
│   ├── __main__.py           # `python -m app` entry point
│   ├── main.py               # Application bootstrap and CLI
│   ├── core/                 # Implemented: config.py, logging.py
│   ├── database/             # Implemented: connection, migrations, init
│   ├── gui/                  # Implemented: main_window.py, styles.py
│   ├── audio/                # Placeholder only (Phases 3, 4, 7)
│   ├── speech/               # Placeholder only (Phases 3, 4)
│   ├── nlp/                  # Placeholder only (Phase 5)
│   ├── ml/                   # Placeholder only (Phase 5)
│   ├── automation/           # Placeholder only (Phases 3, 7)
│   ├── adaptive/             # Placeholder only (Phase 6)
│   └── utils/                # Shared helpers (currently none)
├── data/
│   ├── datasets/             # Local/private datasets (contents ignored)
│   └── models/               # Local model artifacts (contents ignored)
├── tests/
│   ├── unit/                 # Config, logging, database connection
│   ├── integration/          # Database initialisation/migrations
│   └── system/               # GUI startup and entry-point smoke tests
├── docs/
│   ├── research/             # Literature review and requirements evidence
│   ├── diagrams/             # Architecture and data-flow diagrams
│   ├── decisions/            # ADRs (0001–0006) and decision-record guide
│   └── reports/              # Evaluation, test and phase reports
└── scripts/                  # Reproducible evaluation/training/utility scripts
```

## Current development status

| Phase | Status |
|---|---|
| Phase 0 — Foundation Setup | **COMPLETED** (foundation committed on `main`; 24 tests and real Windows smoke launch verified) |
| Phase 1 — Requirements and Literature Review | **NOT STARTED** |
| Phase 2 — System Architecture and Design | **NOT STARTED** |
| Phase 3 — Simulation and Proof of Concept | **NOT STARTED** |
| Phase 4 — Speech Recognition and Language Handling | **NOT STARTED** |
| Phase 5 — NLP and Machine Learning | **NOT STARTED** |
| Phase 6 — Adaptive Learning | **NOT STARTED** |
| Phase 7 — Desktop Application and Automation | **NOT STARTED** |
| Phase 8 — Testing, Evaluation and Finalization | **NOT STARTED** |

Implemented in this foundation:

- Central configuration (`app/core/config.py`) and rotating local logging (`app/core/logging.py`).
- SQLite connection/session management, versioned migrations and idempotent initialisation (`app/database/`).
- PySide6 shell window showing live runtime facts (`app/gui/`).
- Entry point, dependency manifests, pytest configuration, initial tests and documentation.
- Mandatory team coding/documentation standards, module teaching guides, ADRs and a clean Git baseline on `main` (`.idea/` and runtime artifacts are untracked).

Deliberately **not** implemented yet: microphone capture, ASR, NLP/ML classification, adaptive learning, Windows automation, and the full application GUI.

## Contributing

All work happens on task branches and reaches `main` through reviewed pull requests; direct pushes to `main` are not allowed. See [CONTRIBUTING.md](CONTRIBUTING.md) for branch types, the pull-request workflow, review responsibilities, coding and testing standards, and main-branch protection expectations. Pull-request and issue templates are in [`.github/`](.github/).

## Documentation

- [PROJECT_PLAN.md](PROJECT_PLAN.md) — single source of truth: requirements, phases, ownership, dependencies, acceptance criteria, progress, risks and decisions.
- [ARCHITECTURE.md](ARCHITECTURE.md) — implemented composition, proposed components, data flows, safety boundary, proposed interfaces and Section 15 module teaching guides.
- [docs/decisions/README.md](docs/decisions/README.md) — ADR guide and index of accepted foundation and workflow decisions.
- [CONTRIBUTING.md](CONTRIBUTING.md) — branching and pull-request workflow, review responsibilities, commit conventions, mandatory coding/documentation standards, testing expectations and documentation updates.
- [AGENTS.md](AGENTS.md) — mandatory operating and code-quality rules for coding agents working in this repository.
