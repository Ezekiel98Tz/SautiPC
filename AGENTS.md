# AGENTS.md — Instructions for Coding Agents

This repository is **SautiPC**, a final-year Computer Engineering project: an adaptive bilingual (English, Swahili and selected mixed-language) voice-controlled Windows desktop system using speech recognition and machine learning.

These instructions are mandatory for any coding agent working in this repository.

## 1. Read before doing anything

Before undertaking any project work, read these files in order:

1. **`PROJECT_PLAN.md`** — the authoritative roadmap, requirements, task ownership, dependencies, acceptance criteria, decisions and status. If anything conflicts, `PROJECT_PLAN.md` wins.
2. **`ARCHITECTURE.md`** — module responsibilities, boundaries, data flows, safety boundary, proposed interfaces and the **Section 15 module guides**. Respect the distinction between **IMPLEMENTED** and **PROPOSED/PLACEHOLDER**.
3. **`AGENTS.md`** — this file.
4. **`docs/decisions/`** — accepted Architecture Decision Records (ADRs) relevant to your task.
5. **`README.md`** and **`CONTRIBUTING.md`** — setup, commands, coding standards and team conventions.

Then inspect the current working tree (`git status`, relevant files, tests) and the Python environment (`.venv`) before changing anything.

## 2. Current state and scope discipline

- **Phase 0 — Foundation Setup is COMPLETED** on the `main` branch. Phases 1–8 are **NOT STARTED** unless `PROJECT_PLAN.md` says otherwise.
- Only configuration, logging, SQLite foundation, a PySide6 startup shell, entry points, initial tests, baseline documentation and ADRs exist.
- Placeholder packages (`audio`, `speech`, `nlp`, `ml`, `automation`, `adaptive`) deliberately contain documentation only. Do not implement them unless the user explicitly requests work for their phase/task.
- **Work only on the explicitly requested task.** If the request does not map to a task in `PROJECT_PLAN.md`, ask for clarification or record the proposed task and scope before writing related code.
- **Do not implement unrelated future phases or opportunistically “improve” adjacent modules.** Keep changes focused and reviewable.
- **Preserve existing functionality and user work.** Inspect files before editing or deleting them. Never overwrite, revert or remove existing work without examining its purpose and obtaining explicit instruction if it is not clearly part of your task.
- **Never mark incomplete work as completed.** Do not mark a phase/task `COMPLETED` merely because files exist. Completion requires actual evidence that acceptance criteria are met; phase-level completion requires the recorded team review/agreement. Report incomplete work, skipped checks and blockers honestly.
- **Avoid unexplained architectural changes.** Do not move modules, change boundaries, introduce new layers or alter data flow without an approved task need and a recorded decision/ADR.

## 3. Environment and dependencies

- Primary target: Windows development environment. Use the existing virtual environment interpreter:

  ```powershell
  .\.venv\Scripts\python.exe
  ```

- Verified foundation environment: Python 3.12.6, PySide6 6.12.1, pytest 9.2.0. Do not switch Python versions or silently upgrade/downgrade pinned packages.
- Approved stack (see `PROJECT_PLAN.md`): Python, PySide6, Faster-Whisper/Whisper, sounddevice, scikit-learn, Python NLP utilities, SQLite, pywinauto/subprocess, pandas/Matplotlib, pytest, Git. TF-IDF with Logistic Regression or Linear SVM is the initial intent-classification candidate.
- **Do not install unrelated tools/packages.** Avoid adding dependencies; prefer the standard library and existing dependencies. If a new dependency is genuinely required, confirm it fits the approved stack/phase, pin it in `requirements*.txt`, document the reason in an ADR and `PROJECT_PLAN.md`, and update `README.md` if setup changes.
- **Do not download large pretrained models, datasets or other large assets** without explicit approval. Never commit model weights, datasets, raw audio, `.venv/`, `.idea/`, runtime databases, logs or secrets.
- Use PowerShell-compatible commands; keep paths relative to the repository where possible. The default Git branch is `main`; `.idea/` is intentionally untracked.
- **Git collaboration:** follow `CONTRIBUTING.md` Sections 3–4 and [ADR 0006](docs/decisions/0006-github-collaboration-workflow.md). `main` is stable and reviewed: never push or commit task work directly to `main`, never force-push or delete `main`, and never rewrite shared history. When the user asks you to commit or push, create/use a short-lived `feature/`, `fix/`, `docs/` or `test/` branch from up-to-date `main`, push the task branch, and prepare/open a PR against `main` when tooling is available. Do not merge a PR without the required teammate approval. Synchronize pushed branches by merging `origin/main`, not by force-pushing.

## 4. Mandatory code quality and teaching standards

SautiPC is a collaborative educational engineering project. **Write readable, educational code that students who are still developing their programming skills can understand and explain.** Prioritise readability, maintainability and clear reasoning over clever or unnecessarily sophisticated implementations.

### 4.1 Python standards

- **Descriptive names:** use clear variable, function, class and module names. Avoid unexplained abbreviations and cryptic single-letter names outside short index/math contexts.
- **Small functions with clear responsibilities:** split long or deeply nested logic into named functions. A reader should be able to explain what each function does from its name and docstring.
- **Simple expressions:** prefer clear `if` statements, loops and helpers over dense one-liners, nested comprehensions or clever tricks.
- **Type hints where practical:** annotate function parameters, return values and public data structures; use `from __future__ import annotations` where it helps clarity.
- **Consistent formatting and naming:** follow PEP 8 (4-space indentation, `snake_case`, `PascalCase`, `UPPER_CASE` constants, imports grouped standard library / third-party / first-party, approximately 100 characters or fewer where practical).
- **Explicit exception handling:** catch specific exceptions, handle them meaningfully or re-raise with context. Never use bare `except:` or silently ignore failures. Keep CLI return-code handling documented (for example in `app/main.py`).
- **Understandable dependencies:** follow the dependency direction in `ARCHITECTURE.md`. Avoid circular imports, hidden global state and unnecessary helper layers that hide important logic.
- **Avoid duplicated logic where practical:** extract shared helpers when logic is genuinely reused, but do not create confusing abstractions for a single trivial use. Never hide safety/validation logic inside an over-general helper.
- **Resources and data:** use `pathlib.Path`, dataclasses for structured config/data, context managers for files/connections, parameterised SQL and lazy hardware/model imports.
- **Logging:** use `app.core.logging.get_logger(__name__)`; do not leave debug `print` calls in library code (CLI stderr errors are the exception).
- **No unused stubs:** do not create empty classes/functions/interfaces for future phases unless the current requested task explicitly requires them.

### 4.2 Comments — explain WHY, not WHAT

Comments must explain the engineering reason behind an implementation or decision, especially when it is not obvious from the code. **Do not fill files with comments that merely repeat the code.**

Example of the expected style:

```python
# Instead of:
# Convert text to lowercase

# Prefer:
# Normalize command text so differences in capitalization do not create
# separate intent-classification inputs.
```

Use comments to explain:

- important design decisions and why alternatives were rejected;
- why a particular algorithm, approach or dependency was selected;
- why validation, confirmation, allowlists or other restrictions are necessary;
- important assumptions, limitations and non-obvious behaviour;
- ordering requirements, platform quirks and integration requirements between modules.

Docstrings are required for public modules, classes and functions. For complicated functions, document purpose, parameters, return values and relevant exceptions (Google-style `Args`/`Returns`/`Raises` sections are welcome). Every ADR and module guide must also explain reasoning, not just list files.

### 4.3 Documentation duties

- **Update relevant documentation alongside implementation**, not as an afterthought.
- For each major module, maintain its teaching guide in `ARCHITECTURE.md` Section 15 covering: responsibility; why it exists; how it works; inputs and outputs; modules it communicates with; important design decisions; how to test it; known limitations. Mark **IMPLEMENTED** versus **PLANNED/PLACEHOLDER** honestly.
- Keep `ARCHITECTURE.md` current whenever boundaries, interfaces, data flow, schema or safety controls change.
- Record significant technical decisions in `docs/decisions/` using the ADR format in `docs/decisions/README.md` (problem, alternatives considered, selected approach, reason, consequences/trade-offs, status/owner/evidence). Update `PROJECT_PLAN.md` Technical Decisions and change history as well.
- Update `README.md` when setup, launch commands, dependencies, structure or current status changes.
- Keep documentation consistent across files. If you find a contradiction, fix it in the same change or record it as a blocker.

### 4.4 Ownership and explainability

Code must let each member understand the components they own:

- Abubakari — complete system architecture, core bootstrap, validation/automation boundaries and integration.
- James — ML pipeline, datasets, feature extraction, classifier, adaptive update logic and evaluation.
- Daniel — GUI, database interactions, command interface/feedback and testing.

Ownership is not isolation: all members still code, test, review and learn. Do not hide critical logic (allowlist checks, confidence thresholds, confirmation rules, evaluation splits) behind unnecessarily complicated abstractions. If logic is important, it must be easy to find, clearly named and explained in documentation.

## 5. Architecture boundaries

- `app/core` — shared configuration, logging and (later) orchestration/validation services.
- `app/database` — connections, migrations and repositories; SQL stays here, not in GUI widgets.
- `app/gui` — PySide6 widgets/controllers only; no Windows automation or direct command execution.
- `app/audio`, `app/speech`, `app/nlp`, `app/ml`, `app/automation`, `app/adaptive` — only their named concerns, as described in the module guides.
- `app/utils` — minimal genuinely shared helpers.
- Qt/PySide6 imports stay in `app/gui` (and entry-point startup). Heavy ASR/ML imports and model loading must be lazy, not at module import time.
- Avoid global side effects at import time; keep configuration injectable/testable; never write runtime data into the repository or a developer's real data directory during tests.
- For non-trivial architecture changes, stop and explain the proposal first; do not silently rearrange modules or dependencies.

## 6. Safety rules — non-negotiable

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

## 7. Testing requirements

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

- For code changes, run a syntax check (`compileall`) and `python -m pip check` when dependencies/environment are affected.
- Mock microphone, ASR, ML models, network and Windows automation in the default suite. Tests must not download large models or require network access. Use `tmp_path` for databases/logs/config; set `QT_QPA_PLATFORM=offscreen` before creating `QApplication` in GUI tests.
- **Never claim tests passed unless you actually executed them and observed the result.** Report exact commands and results, including failures, skipped tests and manual-only checks.
- Add negative/safety tests whenever the change touches command handling, automation, classification thresholds, confirmation, adaptive phrases or persistence of user data.

## 8. Workflow and `PROJECT_PLAN.md` updates

1. Keep the diff scoped to the requested task; check `git status`/diff for accidental files or unrelated edits. Do not commit unless the user asks or the task explicitly requires it. When committing is requested, do it on an approved task branch (never directly on `main`) and follow the PR workflow in `CONTRIBUTING.md` Section 3.
2. Run tests and capture real results; fix failures before declaring success.
3. **Update `PROJECT_PLAN.md` honestly** after work is verified and approved through the normal team process:
   - update task status using only `NOT STARTED`, `IN PROGRESS`, `BLOCKED`, `COMPLETED`;
   - mark a task `COMPLETED` only when its acceptance criteria have real evidence; never mark incomplete work as completed;
   - add brief evidence (test command/result, report, commit reference, manual check);
   - update current progress, completed milestones and blockers/risks as appropriate;
   - record technical decisions and dated change-history entries;
   - do not invent completion dates or future deadlines.
4. Update supporting docs when affected: `ARCHITECTURE.md` (including module guides and implemented vs proposed markers), `docs/decisions/` ADRs, `README.md`, `CONTRIBUTING.md`, `docs/reports/` as appropriate.
5. **Explain why important implementation decisions were made** in code comments/docstrings, ADRs, your final response, or all of these as appropriate.
6. **Record blockers and incomplete tasks honestly.** Do not hide skipped tests, known defects, unverified assumptions or unmet acceptance criteria. State exactly what remains before a task or phase can be marked `COMPLETED`.

## 9. Required final response for agents

Every agent handoff must report:

1. **Summary of modified/created/deleted files and each file's responsibility.**
2. **Important implementation decisions and why they were made** (including alternatives/trade-offs when relevant).
3. **Documentation updated** (module guides, ADRs, README, plan, AGENTS/CONTRIBUTING as relevant).
4. **Tests and checks actually run**, with exact commands and observed results — never invented or assumed results. Mention manual checks, skipped tests and failures honestly.
5. **`PROJECT_PLAN.md` status changes made**, confirming no incomplete work was marked `COMPLETED`.
6. **Remaining tasks, blockers or decisions needed** and anything not verified.
7. **Git branch/commit/PR status** (including that no direct push to `main` occurred) and any GitHub settings that still require manual configuration.

Keep the report clear and concise enough for all three team members to understand.

## 10. Stop and escalate when

- The requested work is outside the current phase or conflicts with `PROJECT_PLAN.md` scope.
- It requires a new dependency, large model download, data collection involving people, network access or a stack change not already approved.
- It appears to require bypassing the allowlist, validation layer, confidence threshold, confirmation rule or push-to-talk model.
- It requires an unexplained architectural change or contradicts an accepted ADR.
- Existing files or uncommitted changes are ambiguous and might be user work.
- Acceptance criteria cannot be verified in the available environment.

Report such situations clearly with options/risks; do not guess silently.

## 11. Quick reference

```powershell
# Install foundation/dev dependencies
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt

# Run the foundation app
.\.venv\Scripts\python.exe -m app

# Startup check without manual close
.\.venv\Scripts\python.exe -m app --smoke-test

# Syntax check
.\.venv\Scripts\python.exe -m compileall -q app tests main.py

# Full test suite
.\.venv\Scripts\python.exe -m pytest -v

# Dependency health
.\.venv\Scripts\python.exe -m pip check
```

Authoritative roadmap and status: `PROJECT_PLAN.md`.

Architecture and module guides: `ARCHITECTURE.md`.

Decision records: `docs/decisions/README.md`.
