# AGENTS.md — Instructions for Coding Agents

This repository is **SautiPC**, a final-year Computer Engineering project: an adaptive bilingual (English, Swahili and selected mixed-language) voice-controlled Windows desktop system using speech recognition and machine learning.

These instructions are mandatory for any coding agent working in this repository.

## 1. Read before doing anything

Before undertaking any project work, read these files in order:

1. **`PROJECT_PLAN.md`** — the authoritative roadmap, requirements, task ownership, dependencies, acceptance criteria and status. If anything conflicts, `PROJECT_PLAN.md` wins.
2. **`ARCHITECTURE.md`** — module responsibilities, boundaries, data flows, safety boundary and proposed interfaces. Respect the distinction between **IMPLEMENTED** and **PROPOSED/PLACEHOLDER**.
3. **`AGENTS.md`** — this file.
4. **`README.md`** and **`CONTRIBUTING.md`** — setup, commands and team conventions.

Then inspect the current working tree (`git status`, relevant files, tests) and the Python environment (`.venv`) before changing anything.

## 2. Current state and scope discipline

- The repository is at **Foundation Setup (Phase 0, IN PROGRESS)**. Only configuration, logging, SQLite foundation, a PySide6 startup shell, entry points, initial tests and baseline docs exist.
- Placeholder packages (`audio`, `speech`, `nlp`, `ml`, `automation`, `adaptive`) deliberately contain documentation only. Do not implement them unless the user explicitly requests work for their phase/task.
- **Work only on the explicitly requested task.** If the request does not map to a task in `PROJECT_PLAN.md`, ask for clarification or record the proposed task and scope before writing related code.
- **Do not implement unrelated future phases or opportunistically “improve” adjacent modules.** Keep changes focused and reviewable.
- **Preserve existing functionality and user work.** Inspect files before editing or deleting them. Never overwrite, revert or remove existing work without examining its purpose and obtaining explicit instruction if it is not clearly part of your task.
- Do not mark a phase/task `COMPLETED` merely because files exist. Completion requires actual evidence that acceptance criteria are met; phase-level completion requires team review/approval. Leave Foundation Setup `IN PROGRESS` until the team approves it.

## 3. Environment and dependencies

- Primary target: Windows development environment. Use the existing virtual environment interpreter:

  ```powershell
  .\.venv\Scripts\python.exe
  ```

- Verified foundation environment: Python 3.12.6, PySide6 6.12.1, pytest 9.2.0. Do not switch Python versions or silently upgrade/downgrade pinned packages.
- Approved stack (see `PROJECT_PLAN.md`): Python, PySide6, Faster-Whisper/Whisper, sounddevice, scikit-learn, Python NLP utilities, SQLite, pywinauto/subprocess, pandas/Matplotlib, pytest, Git. TF-IDF with Logistic Regression or Linear SVM is the initial intent-classification candidate.
- **Do not install unrelated tools/packages.** Avoid adding dependencies; prefer the standard library and existing dependencies. If a new dependency is genuinely required, confirm it fits the approved stack/phase, pin it in `requirements*.txt`, document the reason and update `PROJECT_PLAN.md`/decision records.
- **Do not download large pretrained models, datasets or other large assets** during foundation/setup or without explicit approval. Never commit model weights, datasets, raw audio, `.venv/`, `.idea/`, runtime databases, logs or secrets.
- Use PowerShell-compatible commands; keep paths relative to the repository where possible.

## 4. Coding standards

- Write readable, maintainable Python targeting Python 3.12: type hints, dataclasses for structured config/data where appropriate, `pathlib.Path`, context managers for resources, explicit exceptions.
- Include appropriate docstrings for public modules/classes/functions and comments explaining **why** for non-obvious decisions. Do not add noise comments that restate code.
- Keep module boundaries from `ARCHITECTURE.md`:
  - `app/core` — shared configuration, logging and (later) orchestration/validation services.
  - `app/database` — connections, migrations and repositories; SQL stays here, not in GUI widgets.
  - `app/gui` — PySide6 widgets/controllers only; no Windows automation or direct command execution.
  - `app/audio`, `app/speech`, `app/nlp`, `app/ml`, `app/automation`, `app/adaptive` — only their named concerns.
  - `app/utils` — minimal genuinely shared helpers.
- Qt/PySide6 imports stay in `app/gui` (and entry-point startup). Heavy ASR/ML imports and model loading must be lazy, not at module import time.
- Use `get_logger(__name__)` from `app.core.logging` for application logging. No debug `print` calls in library code; entry point may print CLI error messages to stderr.
- Avoid global side effects at import time; keep configuration injectable/testable; never write runtime data into the repository or a developer's real data directory during tests.
- If creating a new abstraction or empty placeholder, it must be justified by the current requested task. Do not create unused stub classes/functions for later phases.

## 5. Safety rules — non-negotiable

SautiPC processes untrusted spoken input and can control a Windows desktop. Every change must preserve these invariants:

1. **Never execute arbitrary spoken commands or pass recognised text to a shell/process.** Spoken text is data, never code, a command line or a shell fragment.
2. **Respect the command allowlist and validation layer.** Only explicitly allowlisted operations may be executed, and only after validation approves them. Never add a generic “run any command/program” path.
3. **Confidence thresholds are mandatory.** Low-confidence or unknown predictions are rejected or sent back for clarification, never automatically executed.
4. **Potentially destructive operations require explicit user confirmation**, including cancellation/timeout handling and no execution after decline/expiry.
5. **The executor receives validated, typed commands only** (e.g. a future `ApprovedCommand` with a fixed command ID), never raw transcripts. Use fixed adapters, argument lists and `shell=False`; no `os.system`, `eval`, `exec` or transcript interpolation.
6. **The GUI must never call Windows automation directly**; it goes through the orchestrator/validator boundary.
7. **Adaptive phrases may only map to existing approved intents.** They must never add, edit or elevate executable operations or modify the allowlist.
8. **Push-to-talk is the initial interaction model.** Do not introduce always-listening, background recording or hidden microphone capture.
9. **Local-first data handling:** process and store data locally where practical; do not add network/telemetry calls without explicit approval. Do not persist raw audio by default. Collect speaker data only with consent and keep it out of Git.
10. **Safety tests are required** for any affected change: unapproved commands, injection attempts, low confidence, confirmation bypass, expiry, rollback and adaptive privilege escalation.

If a requested task appears to conflict with these rules, stop and report the conflict/blocker instead of implementing a workaround.

## 6. Testing requirements

- Create or update appropriate tests for every behaviour change and bug fix:
  - `tests/unit/` for pure/config/component logic;
  - `tests/integration/` for multi-module or database/migration behaviour;
  - `tests/system/` for startup, GUI and end-to-end checks.
- **Run the tests you create or affect**, then run the full suite from the repository root:

  ```powershell
  .\.venv\Scripts\python.exe -m pytest -v
  ```

- For startup/GUI/database/config changes, also run a real startup smoke check:

  ```powershell
  .\.venv\Scripts\python.exe -m app --smoke-test
  ```

- Mock microphone, ASR, ML models, network and Windows automation in the default suite. Tests must not download large models or require network access. Use `tmp_path` for databases/logs/config; set `QT_QPA_PLATFORM=offscreen` before creating `QApplication` in GUI tests.
- **Never claim tests passed unless you actually executed them and observed the result.** Report exact commands and results. Report skipped tests and any manual-only verification honestly.
- Add negative/safety tests whenever the change touches command handling, automation, classification thresholds, confirmation, adaptive phrases or persistence of user data.

## 7. Workflow after making changes

1. Keep the diff scoped to the requested task; check `git status`/diff for accidental files or unrelated edits.
2. Run tests and capture real results; fix failures before declaring success.
3. Update **`PROJECT_PLAN.md`** after work is verified and approved through the normal team process:
   - update task status using only `NOT STARTED`, `IN PROGRESS`, `BLOCKED`, `COMPLETED`;
   - add brief evidence (test command/result, report/commit reference);
   - update current progress, completed milestones and blockers/risks as appropriate;
   - record technical decisions and dated change-history entries;
   - do not invent completion dates or future deadlines.
4. Update supporting docs when affected: `ARCHITECTURE.md` (mark implemented vs proposed), `README.md` (setup/commands/status), ADRs in `docs/decisions/`, reports in `docs/reports/`.
5. **Explain important implementation decisions** and trade-offs in your final response and in the appropriate document.
6. **Record blockers and incomplete tasks honestly.** Do not hide skipped tests, known defects, unverified assumptions or unmet acceptance criteria. State exactly what remains before a task or phase can be marked `COMPLETED`.

## 8. Stop and escalate when

- The requested work is outside the current phase or conflicts with `PROJECT_PLAN.md` scope.
- It requires a new dependency, large model download, data collection involving people, network access or a stack change not already approved.
- It appears to require bypassing the allowlist, validation layer, confidence threshold, confirmation rule or push-to-talk model.
- Existing files or uncommitted changes are ambiguous and might be user work.
- Acceptance criteria cannot be verified in the available environment.

Report such situations clearly with options/risks; do not guess silently.

## 9. Quick reference

```powershell
# Install foundation/dev dependencies
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt

# Run the foundation app
.\.venv\Scripts\python.exe -m app

# Startup check without manual close
.\.venv\Scripts\python.exe -m app --smoke-test

# Full test suite
.\.venv\Scripts\python.exe -m pytest -v

# Dependency health
.\.venv\Scripts\python.exe -m pip check
```

Authoritative roadmap and status: `PROJECT_PLAN.md`.
