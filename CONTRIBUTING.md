# Contributing to SautiPC

SautiPC is a three-member final-year Computer Engineering project. Every member contributes practical engineering work — implementation, testing, review and learning. Documentation-only or theory-only roles are not acceptable. This guide explains how the team collaborates, codes, tests and keeps project documentation accurate.

The authoritative task list, ownership, dependencies, acceptance criteria and status live in [PROJECT_PLAN.md](PROJECT_PLAN.md). Read it before starting any work. For system design, read [ARCHITECTURE.md](ARCHITECTURE.md).

## 1. Team working agreement

- Every task has one **primary owner** (accountable for delivery) and named **supporting members** (review, pairing, testing, documentation). Ownership is recorded in `PROJECT_PLAN.md`.
- Abubakari Sued coordinates project-critical dependencies and technical direction, but difficult or cross-cutting tasks are shared according to the ownership table rather than automatically taken over by one person.
- Everyone writes and runs code and tests. Everyone also reviews at least one other member's work regularly.
- Safety-related changes (allowlist, validation, confidence thresholds, confirmation, automation, SQL migrations, adaptive updates) require explicit tests, review by at least one other member and a `PROJECT_PLAN.md` change-history entry.
- Blockers are raised early and recorded honestly in `PROJECT_PLAN.md`; they are not hidden or bypassed by implementing unsafe shortcuts.
- Do not claim work is complete without evidence (tests, reports, manual verification or review notes) that meets the task's acceptance criteria.

## 2. First-time setup

From the project root in PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest
```

If `.venv` already exists, skip the creation step. Confirm the environment is healthy with:

```powershell
.\.venv\Scripts\python.exe -m pip check
```

## 3. Git workflow

The repository is currently on branch `master` with no commits yet. The team should agree whether to use `main` or `master` as the default branch before the first commit (tracked as F0.10 in `PROJECT_PLAN.md`).

Recommended flow once the default branch exists:

1. Pick an unstarted task from `PROJECT_PLAN.md`; confirm the primary owner and move status to `IN PROGRESS` with the date.
2. Create a short-lived branch from the up-to-date default branch.
3. Implement only that task, with tests and the required documentation updates.
4. Run the relevant tests and the full suite locally.
5. Open a pull request / merge request describing the task ID, what changed, how it was tested and any limitations. Link the task ID.
6. At least one other member reviews. The reviewer checks correctness, architecture boundaries, tests, safety implications and documentation status.
7. Merge after approval; update `PROJECT_PLAN.md` status only if the acceptance criteria are met. Mark phase-level completion only after team review.
8. Delete the merged feature branch.

General Git hygiene:

- Never commit `.venv/`, `.idea/`, `.vscode/`, `__pycache__/`, `.pytest_cache/`, runtime databases/logs, secrets, raw audio recordings or large model files. `.gitignore` already covers the common cases.
- Pull/rebase before starting and before opening a pull request; resolve conflicts locally and rerun tests.
- Keep commits focused and reviewable. Do not mix refactoring with unrelated feature work.
- Do not force-push shared branches or rewrite other members' work.
- Do not commit generated test artifacts or local environment paths.

## 4. Branch naming conventions

Use lowercase kebab-case with a type and, where applicable, phase/task ID:

```text
feature/p5-intent-classifier
feature/p7-push-to-talk-ui
fix/p7-allowlist-validation
test/p5-evaluation-metrics
docs/p1-literature-review
research/p4-swahili-wer
chore/f0-foundation-docs
```

- `feature/` — new functionality.
- `fix/` — bug, safety or regression fix.
- `test/` — test-only additions or evaluation harnesses.
- `docs/` — documentation and reports.
- `research/` — experiments/evaluation that do not change runtime behaviour.
- `chore/` — setup, tooling or maintenance.

## 5. Commit conventions

Use Conventional Commits in the imperative mood:

```text
<type>(<scope>): <short summary>
```

Examples:

```text
feat(speech): add configurable ASR adapter
fix(automation): reject unapproved command identifiers
test(ml): add classifier confidence threshold tests
docs(plan): record Phase 3 verification evidence
chore(setup): pin foundation dependencies
```

- Types: `feat`, `fix`, `test`, `docs`, `refactor`, `chore`, `research`.
- Scopes: module or phase, such as `core`, `database`, `gui`, `audio`, `speech`, `nlp`, `ml`, `automation`, `adaptive`, `plan`, `setup`, `p5`.
- Keep the summary short (about 72 characters or fewer), lowercase after the colon unless a proper noun, no trailing period.
- Use the body to explain **why**, important design decisions, trade-offs and test evidence. Mention the task ID (e.g. `Refs: P5.4`).
- One logical change per commit.

## 6. Code organisation and standards

Follow the established structure in `ARCHITECTURE.md`:

- `app/core/` — shared config, logging, orchestration/validation services when introduced.
- `app/audio/`, `app/speech/`, `app/nlp/`, `app/ml/`, `app/automation/`, `app/adaptive/` — their named concerns only.
- `app/database/` — connection, migrations and later repositories.
- `app/gui/` — PySide6 widgets, views and controllers/signals. No SQL or Windows automation logic in widgets.
- `app/utils/` — only genuinely shared helpers; do not create dumping-ground utilities.
- `tests/unit`, `tests/integration`, `tests/system` — tests by scope.
- `docs/research`, `docs/diagrams`, `docs/decisions`, `docs/reports` — supporting evidence and reports.
- `scripts/` — reproducible training, data preparation, evaluation and utility scripts.

Coding expectations:

- Target Python 3.12; use modern type hints and `from __future__ import annotations` where it improves clarity.
- Use `pathlib.Path`, dataclasses for config/data objects, explicit exception types and context managers for resources.
- Keep functions and modules focused; prefer clear names over clever abstractions. Do not create empty interfaces/stubs for future phases unless the task explicitly requires them.
- Write docstrings for public modules, classes and functions; comment **why** for non-obvious decisions, not what the next line does.
- Use `app.core.logging.get_logger(__name__)` for application logging; do not leave debug `print` calls in library code (CLI error output is the exception).
- Keep Qt imports inside `app/gui`; keep hardware/model imports lazy so tests and startup do not load large resources.
- Formatting: 4-space indentation, readable line lengths (approximately 100 characters or fewer where practical), imports grouped standard library / third-party / first-party.
- No secrets, credentials, API keys or personal data in source or tests.
- Do not add a dependency casually. Prefer the standard library; if a new package is necessary, confirm it belongs to the approved stack (or record a proposed change), pin it in the appropriate requirements file and update `PROJECT_PLAN.md`.

## 7. Testing expectations

- Every behaviour change needs tests, and every bug fix needs a regression test.
- Put pure/component tests in `tests/unit/`, multi-module or database/init tests in `tests/integration/`, and launch/end-to-end GUI/system checks in `tests/system/`.
- Mock hardware (microphone), ASR engines, ML models, network and Windows automation in the default suite. Tests must not download large models or require network access.
- Use temporary directories/`tmp_path` for databases, logs and config; never write tests into the repository's runtime data or a developer's real data directory.
- GUI tests must set `QT_QPA_PLATFORM=offscreen` before creating `QApplication` and must close windows/clean up resources.
- Safety negative tests are mandatory whenever relevant: unapproved intents, low-confidence predictions, malformed or injected arguments, confirmation bypass, unconfirmed destructive operations, adaptive phrases attempting to add commands.
- Evaluation code (WER, accuracy, precision, recall, F1, latency) needs a documented dataset/split/protocol and reproducible scripts; do not report metrics from non-representative or leaking splits.
- Run the full suite before handing off:

  ```powershell
  .\.venv\Scripts\python.exe -m pytest -v
  ```

- Also run `python -m app --smoke-test` when changing startup, configuration, database initialisation or the main window.
- Never report that tests passed unless you actually ran them. Record skipped tests and manual checks honestly; explain why any test is skipped.
- On Windows, GUI tests run offscreen automatically; important UI changes should also be manually checked on the real Windows display.

## 8. Safety-critical contribution rules

These rules are non-negotiable for every member:

1. Never implement or approve a path that executes raw recognised speech or passes transcript text to a shell/process.
2. Only operations in the team-approved allowlist may be executed, and only after validator approval and confidence checks.
3. Potentially destructive operations require explicit user confirmation with cancellation/timeout handling.
4. The adaptive phrase workflow may only add alternative phrases to existing approved intents; it can never add, edit or elevate an executable operation.
5. Push-to-talk remains the initial capture model; do not introduce always-listening without an approved plan change and safety review.
6. Use parameterised SQL and safe subprocess calls (`shell=False`, argument lists, fixed operations).
7. Keep user data local where practical; collect audio/datasets only with informed consent and do not commit them to Git.

If a task appears to require violating these rules, stop and raise it in `PROJECT_PLAN.md` as a blocker/decision rather than implementing a workaround.

## 9. Updating project documentation

`PROJECT_PLAN.md` is the single source of truth for roadmap, ownership and status. Other documents provide supporting detail.

When you complete or change work:

1. Update the relevant task row(s) in `PROJECT_PLAN.md`, including the four allowed statuses: `NOT STARTED`, `IN PROGRESS`, `BLOCKED`, `COMPLETED`.
2. Mark `COMPLETED` only when the task's acceptance criteria are met with evidence (tests, reports, review). Phase completion also requires team review; do not self-approve a phase milestone.
3. Record verification evidence briefly (command/result, report path, manual check performed) in the task or phase notes/current progress section.
4. Add a dated entry to the change history for scope, architecture, dependency or milestone changes; add or update a technical decision when a meaningful design choice is made.
5. Record new blockers/risks and remove or close resolved ones honestly.
6. Do not invent completion dates or deadlines. Use actual evidence dates; the team approves deadlines.
7. Update `ARCHITECTURE.md` whenever implemented boundaries, interfaces, data flow, schema or safety controls change. Clearly mark proposed versus implemented.
8. Update `README.md` when setup, commands, dependencies, structure or current status changes.
9. Add an ADR in `docs/decisions/` for significant technical decisions (e.g. ASR engine choice, classifier selection, database schema, safety threshold policy) and reference it from `PROJECT_PLAN.md`.
10. Keep documentation consistent across files; if you find a contradiction, fix it in the same change or raise it as a blocker.

## 10. How to contribute as a team member

A practical task cycle:

1. **Choose/confirm a task** from `PROJECT_PLAN.md`; agree primary owner and supporting member(s).
2. **Read** `ARCHITECTURE.md`, the task acceptance criteria and related decisions before coding.
3. **Branch** using the naming convention. Move the task to `IN PROGRESS` when active work begins.
4. **Implement** within the correct module boundary with tests, docstrings and logging/config updates as needed.
5. **Verify** with focused tests, then the full test suite and a real smoke run if startup/GUI/DB changed.
6. **Document** evidence and update `PROJECT_PLAN.md`; add reports/ADRs where applicable.
7. **Review**: ask another member to review the diff, tests and safety implications; address comments before merge.
8. **Merge and close** the task only when acceptance criteria are evidenced. Support the next dependent task.

If you are blocked, record the blocker, what you tried and what decision or resource is needed. Ask for help early; a blocker shared on time is cheaper than a missed dependency.
