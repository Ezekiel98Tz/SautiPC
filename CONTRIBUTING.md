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

The default branch is **`main`**. Local IDE configuration (`.idea/`) and runtime/environment artifacts are not tracked; see [ADR 0005](docs/decisions/0005-repository-hygiene-and-branching.md).

Recommended flow:

1. Pick an unstarted task from `PROJECT_PLAN.md`; confirm the primary owner and move status to `IN PROGRESS` with the date.
2. Create a short-lived branch from the up-to-date default branch.
3. Implement only that task, with tests and the required documentation updates.
4. Run the relevant tests and the full suite locally.
5. Open a pull request / merge request describing the task ID, what changed, how it was tested and any limitations. Link the task ID.
6. At least one other member reviews. The reviewer checks correctness, readability for learners, WHY-comments/docstrings, architecture boundaries, tests, safety implications, module guides/ADRs and status honesty.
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

## 6. Mandatory code quality, documentation and learning standards

SautiPC is a collaborative educational engineering project. Code must be understandable to students who are still developing their programming skills. **Prioritise readability, maintainability and clear explanations over unnecessarily sophisticated implementations.** These standards apply to every member and every coding agent.

### 6.1 Module organisation

Follow the established structure in `ARCHITECTURE.md`:

- `app/core/` — shared config, logging, orchestration/validation services when introduced.
- `app/audio/`, `app/speech/`, `app/nlp/`, `app/ml/`, `app/automation/`, `app/adaptive/` — their named concerns only.
- `app/database/` — connection, migrations and later repositories.
- `app/gui/` — PySide6 widgets, views and controllers/signals. No SQL or Windows automation logic in widgets.
- `app/utils/` — only genuinely shared helpers; do not create dumping-ground utilities.
- `tests/unit`, `tests/integration`, `tests/system` — tests by scope.
- `docs/research`, `docs/diagrams`, `docs/decisions`, `docs/reports` — supporting evidence, decisions and reports.
- `scripts/` — reproducible training, data preparation, evaluation and utility scripts.

### 6.2 Python coding standards

- **Names:** use descriptive variable, function, class and module names. Avoid unexplained abbreviations and single-letter names outside short mathematical/index contexts. A reader should know what `transcript_text` or `confidence_threshold` means without tracing its definition.
- **Small functions:** give each function one clear responsibility. Split long or deeply nested logic into named helpers rather than adding clever comments to explain complexity.
- **Simple expressions:** prefer straightforward `if`/loops/helpers over dense one-liners, nested comprehensions or clever tricks. Optimise for the next student reading the code, not for the shortest possible line.
- **Type hints:** add type hints where practical, especially for function parameters, return values and public data structures. Use `from __future__ import annotations` where it improves clarity.
- **Formatting and naming:** follow PEP 8 conventions — 4-space indentation, `snake_case` functions/variables, `PascalCase` classes, `UPPER_CASE` constants, 100 characters or fewer where practical, imports grouped standard library / third-party / first-party.
- **Explicit exceptions:** catch specific exceptions and either handle them meaningfully or let them propagate with context. Never use bare `except:` or silently ignore an error. Distinguish user-facing failures, validation rejections and programming errors. Return codes are acceptable at the CLI boundary where documented (e.g. `app/main.py`).
- **Understandable dependencies:** keep module dependencies pointing in the direction described in `ARCHITECTURE.md`. Avoid circular imports, hidden global state and deeply layered helper chains that hide where important logic lives.
- **Avoid duplication:** extract shared logic when it is genuinely reused, but do not create an abstraction for a single trivial use. Duplication is preferable to a confusing abstraction that hides safety logic.
- **Resources and data:** use `pathlib.Path`, dataclasses for structured config/data where appropriate, context managers for files/connections and parameterised SQL. Keep hardware/model imports lazy inside services so tests and startup do not load large resources.
- **Logging and output:** use `app.core.logging.get_logger(__name__)` for application logging; no debug `print` calls in library code (CLI error output to stderr is the documented exception).
- **Dependencies:** do not add a package casually. Prefer the standard library; confirm any new package fits the approved stack/phase, pin it in the correct requirements file, document why, and update `PROJECT_PLAN.md`.
- **Secrets and privacy:** never put secrets, credentials, API keys, raw audio or personal data in source, tests, logs or Git.

### 6.3 Comments and docstrings — explain WHY

Comments must explain **why** an implementation or decision exists, especially when the reason is not obvious from the code itself. Do not fill files with comments that merely repeat the next line.

| Avoid (repeats code) | Prefer (explains reasoning) |
|---|---|
| `# Convert text to lowercase` | `# Normalize command text so differences in capitalization do not create separate intent-classification inputs.` |
| `# Set foreign keys ON` | `# SQLite disables foreign-key checks per connection by default, so enable them every time a connection is opened.` |
| `# Commit the transaction` | `# Commit only after the caller's block succeeds; on failure roll back so callers never see a half-written transaction.` |

Use comments to explain:

- important design decisions and why an alternative was rejected;
- why a particular algorithm, library or approach was selected;
- why validation, confirmation or another restriction is necessary for safety;
- assumptions and known limitations;
- non-obvious behaviour, ordering requirements or platform quirks;
- integration requirements between modules.

Docstrings are required for public modules, classes and functions. For complicated functions, describe the purpose, parameters, return values and relevant exceptions (Google-style `Args`/`Returns`/`Raises` sections are welcome). Simple private helpers still need a short purpose statement when their name alone is not enough.

### 6.4 Mandatory module documentation

Documentation must teach the team how the entire application works. For **each major module**, `ARCHITECTURE.md` (Section 15, Module Guides) must explain:

1. its responsibility;
2. why it exists;
3. how it works;
4. its inputs and outputs;
5. which modules it communicates with;
6. important design decisions;
7. how to test it;
8. known limitations.

Update the relevant module guide whenever its behaviour, interface, data flow or limitations change. Mark **IMPLEMENTED** versus **PLANNED/PLACEHOLDER** honestly so readers never mistake a planned boundary for working functionality. Keep `ARCHITECTURE.md` updated whenever architecture changes.

### 6.5 Architecture Decision Records (ADRs)

Significant technical decisions belong in `docs/decisions/` following the index and template in [`docs/decisions/README.md`](docs/decisions/README.md). Each ADR must include:

- the problem being addressed;
- alternatives considered;
- the selected approach;
- the reason for selection;
- consequences and trade-offs;
- status, owner and related verification/references.

Write a new ADR (or supersede an old one with a linked new record) for changes to architecture boundaries, dependencies, database/migrations, ASR/ML selection, thresholds/confirmation policy, adaptive update rules or repository/tooling conventions. Record the summary in `PROJECT_PLAN.md` Technical Decisions and change history. Never silently rewrite an accepted decision.

### 6.6 Code ownership and team learning

Code must be structured so each member can understand the components they own:

- **Abubakari** should be able to understand and review the complete system architecture, core bootstrap, database/validation boundaries and cross-module integration.
- **James** should be able to understand the ML pipeline, datasets, feature extraction, classifier, adaptive update logic and evaluation process.
- **Daniel** should be able to understand the GUI, database repositories/interactions, command interface/feedback and testing process.

Ownership does **not** mean isolation: everyone still writes practical code, runs tests, reviews other areas and learns enough to explain their own work. Avoid hiding important logic (especially validation, safety decisions or ML evaluation) inside unnecessarily abstract or complicated helper layers. If a piece of logic is critical, it should be easy to find, named clearly and explained in the module guide.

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
7. Update `ARCHITECTURE.md` whenever implemented boundaries, interfaces, data flow, schema or safety controls change. Update the relevant module guide in Section 15 using the eight required points (responsibility, why, how, inputs/outputs, communication, decisions, testing, limitations). Clearly mark proposed versus implemented.
8. Update `README.md` when setup, commands, dependencies, structure or current status changes.
9. Add an ADR in `docs/decisions/` for significant technical decisions (for example ASR engine choice, classifier selection, database schema, safety threshold policy, dependency or repository convention) covering the problem, alternatives, selected approach, reason, consequences/trade-offs and status; link it from `PROJECT_PLAN.md` Technical Decisions.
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
