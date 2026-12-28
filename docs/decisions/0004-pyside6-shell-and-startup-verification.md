# ADR 0004: PySide6 Shell, Startup Verification and Foundation Tooling

- **Status:** Accepted
- **Date:** 2026-12-28
- **Owner:** Daniel Emmanuel (GUI/testing), reviewed by the team
- **Related plan items:** F0.3, F0.6, F0.7, TD-004, TD-005

## Problem / context

The foundation must provide a real, runnable PySide6 desktop window without implementing voice, ML or automation features. It also needs to be testable in automated runs and on a developer's Windows desktop.

Challenges:

- A normal GUI event loop blocks until a person closes the window, which complicates automated startup checks.
- Automated tests should not open visible windows or require an interactive desktop.
- The foundation shell must not mislead users into thinking voice capture/automation exist.
- GUI and test dependencies must be pinned and easy to install on Windows with Python 3.12.

## Alternatives considered

1. **No automated GUI check; rely on manually opening the app.** Weak evidence; regressions in startup, config, database or window creation would go unnoticed until someone runs the app.
2. **Add `pytest-qt` for GUI testing.** Convenient Qt fixtures and signals helpers, but another dependency not needed for a startup shell; plain `QApplication` and `subprocess` cover current needs.
3. **Tkinter to avoid a GUI dependency.** Not the approved stack; PySide6 is required for the eventual full interface and professional widgets.
4. **PySide6 + offscreen tests + a `--smoke-test` startup flag (selected).**

## Selected approach

- Pin `PySide6==6.12.1` in `requirements.txt`; verified on `.venv` Python 3.12.6.
- Provide a themed `MainWindow` in `app/gui/main_window.py` with styles in `app/gui/styles.py`:
  - displays the real schema version, database path, data directory, log level and log path;
  - clearly states that voice capture, ASR, classification and automation are disabled;
  - shows the planned pipeline as non-interactive information chips;
  - contains no microphone or command-execution controls.
- Add `--smoke-test` to the CLI:
  - opens and shows the window normally;
  - schedules `QTimer.singleShot(350, app.quit)` inside the real Qt event loop;
  - logs startup/shutdown and returns exit code `0`.
  - It is a verification aid, not a user feature.
- Tests in `tests/system/test_gui_startup.py`:
  - set `QT_QPA_PLATFORM=offscreen` before creating `QApplication`;
  - show the window, process events, assert visible labels/values, close it;
  - launch all three entry points (`python -m app`, `python -m app.main`, `python main.py`) as subprocesses with `--smoke-test` and a temporary `SAUTIPC_DATA_DIR`.
- Pin `pytest==9.2.0` in `requirements-dev.txt` (which includes `requirements.txt`); configure `pytest.ini` with `testpaths = tests`, `pythonpath = .`, `addopts = -ra`.

## Reason for selection

- **Real verification:** tests exercise the actual PySide6/Qt platform offscreen, and the smoke flag works on the real Windows display too.
- **Low dependency count:** no `pytest-qt`, no extra test runner.
- **Clear scope:** the window honestly reports only what exists.
- **Traceable dependencies:** runtime and development requirements are separated and pinned.

## Consequences and trade-offs

- Offscreen tests verify logic, widget text and visibility, but they cannot judge visual polish; a real Windows check (and window render inspection) is still done for UI changes.
- `--smoke-test` adds a small verification-only branch to `app/main.py`; it must never be repurposed to bypass normal GUI operation or close a user's window.
- The 350 ms delay is a trade-off: long enough for startup/paint, short enough for tests; slower CI machines might need it adjusted if startup checks become flaky.
- The PySide6 meta-package is relatively large (it pulls Essentials, Addons, WebEngine and Pdf components in 6.12.1). This is accepted for the approved GUI stack; a smaller install variant can be evaluated later if packaging size becomes a problem.
- The shell has no interactive features yet; future GUI controls must go through the orchestrator/validator and never call automation directly.

## Verification / references

- Implemented files: `app/main.py`, `app/gui/main_window.py`, `app/gui/styles.py`, `pytest.ini`, `requirements.txt`, `requirements-dev.txt`.
- Tests: `tests/system/test_gui_startup.py` (4 tests including three entry-point smoke launches).
- Architecture: `ARCHITECTURE.md` sections 4–5 and GUI/entry-point module guides.
- Plan: `PROJECT_PLAN.md` Phase 0 tasks F0.3/F0.6/F0.7, TD-004, TD-005.
