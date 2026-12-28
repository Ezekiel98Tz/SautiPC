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

## 3. Git and pull-request workflow

The default branch is **`main`**. `main` holds stable, reviewed project code. Local IDE configuration (`.idea/`) and runtime/environment artifacts are not tracked; see [ADR 0005](docs/decisions/0005-repository-hygiene-and-branching.md) and [ADR 0006](docs/decisions/0006-github-collaboration-workflow.md).

**Team rule:** do not push directly to `main`, force-push `main`, or delete `main`. Every change — feature, fix, documentation, test or experiment — reaches `main` through a reviewed pull request (PR) from a short-lived task branch. This protects stable code and gives every member practice in reviewing and explaining engineering work.

### 3.1 Starting a task branch

1. Pick an unstarted task from `PROJECT_PLAN.md`; confirm the primary owner, supporting members and scope. Move the task to `IN PROGRESS` only when active work begins.
2. Start from an up-to-date `main` and create a branch using the types in Section 4:

   ```powershell
   git switch main
   git pull --ff-only origin main
   git switch -c feature/phase-1-requirements
   ```

   Replace the example branch name with the actual task branch. Never commit task work directly on `main`.

### 3.2 Pull-request workflow

1. **Pull the latest `main`** — `git switch main`, then `git pull --ff-only origin main`.
2. **Create a task-specific branch** from `main` using `feature/`, `fix/`, `docs/` or `test/` (Section 4).
3. **Implement only the assigned task** — keep the branch focused; do not mix unrelated refactoring or future-phase work.
4. **Run relevant tests** (and the full suite when practical), plus the startup smoke test when startup, GUI, configuration or database code changes. Record exact commands and actual results; never report unrun tests as passed.
5. **Update documentation and `PROJECT_PLAN.md`** honestly: task status/evidence, module guides/ADRs/README when affected. Mark `COMPLETED` only when acceptance criteria are evidenced.
6. **Commit using meaningful messages** following Section 5. Keep commits focused and explain the reasoning/decisions in the body.
7. **Push the task branch** (`git push -u origin <branch-name>`). Do not push task commits directly to `main`.
8. **Open a pull request against `main`** using the repository [PR template](.github/PULL_REQUEST_TEMPLATE.md). Complete the summary, related task/phase, implementation details, tests performed, documentation updated and screenshots where relevant. Link the issue/task.
9. **Request review** from at least one teammate other than yourself (see Section 3.4). Reviewers use the checklist in the PR template; authors must not approve or merge their own PR.
10. **Resolve feedback and merge after approval** — push follow-up commits to the same branch, re-run tests, answer/resolve review conversations and request re-review when needed. Merge only when the PR is approved, required checks are green, the branch is up to date and documentation is honest. Delete the merged branch and update local `main`.

### 3.3 Keeping a task branch synchronized with `main`

Fetch regularly and synchronize before requesting final review, especially when `main` has moved:

```powershell
git fetch origin
git switch feature/phase-1-requirements
```

**Safe default for a branch that is already pushed or under review — merge `origin/main` into it:**

```powershell
git merge origin/main
# Resolve conflicts if any, run tests, then commit the merge if Git did not.
git push
```

**Rebase only a local branch that has not been shared or pushed yet:**

```powershell
git rebase origin/main
# Resolve conflicts, run tests, and use `git rebase --continue` if needed.
```

A rebase rewrites commit history. If the branch has already been pushed or someone else is working from it, do **not** rebase and force-push it; merge `origin/main` and push normally instead. Never force-push `main` or any shared branch. After synchronizing, rerun tests and update the PR description if results changed.

### 3.4 Team review responsibilities

| Member | Primary review focus | Contributions and review expectations |
|---|---|---|
| **Abubakari Sued** | Technical Lead: architecture, integration, core boundaries, validation/automation safety and final technical approval | Coordinates technical decisions, reviews architecture and integration, and helps resolve blockers. He is not the only reviewer or the only person expected to understand the code. |
| **James Mwanjotile** | ML and data: datasets, preprocessing, features, classifier, evaluation and adaptive-learning logic | Contributes ML/data work and reviews related PRs for correctness, reproducibility, metrics and limitations. |
| **Daniel Emmanuel** | GUI, application functionality, database/repositories, testing and user feedback | Contributes application/testing work and reviews related PRs for usability, persistence, test coverage and defect risk. |

Review is a shared learning responsibility:

- Every PR needs **at least one approval from a teammate other than the author**. Authors cannot approve their own work.
- Choose the reviewer with the most relevant focus above, but **all members are encouraged and expected to review changes outside their main area** and learn enough to explain what they approve.
- Safety-critical changes (allowlist, validation, confirmation, automation, adaptive updates, migrations) should receive extra scrutiny — ideally two reviewers when available. Abubakari provides final technical approval for architecture/integration, but does not replace review by the other members.
- Reviewers check correctness, readability for students, WHY comments/docstrings, module boundaries, tests and their actual results, safety rules, documentation/module guides/ADRs, `PROJECT_PLAN.md` honesty and absence of secrets/large files.
- If something is unclear, ask the author to explain or simplify it rather than rubber-stamping. Small, focused PRs make review easier for everyone.

### 3.5 Main branch protection on GitHub

`main` is intended to be protected in GitHub repository settings. These settings require repository-owner/admin access, so the team must enable or verify them in the GitHub UI (Settings → Rules → Rulesets, or Settings → Branches):

| Setting for `main` | Required value |
|---|---|
| Require a pull request before merging | On |
| Required approvals | At least **1** |
| Block force pushes | On |
| Restrict deletions | On |

Recommended additions: dismiss stale approvals when new commits are pushed, require review conversations to be resolved, and keep the bypass list empty (or limited to the repository owner for documented emergencies only so it is not used as a shortcut). These settings enforce the workflow technically; do not rely only on convention.

General Git hygiene:

- Never commit `.venv/`, `.idea/`, `.vscode/`, `__pycache__/`, `.pytest_cache/`, runtime databases/logs, secrets, raw audio recordings or large model/dataset files. `.gitignore` covers the common cases.
- Keep commits focused and reviewable. Do not mix refactoring with unrelated feature work.
- Do not force-push shared branches, rewrite other members' work or delete branches with unmerged work.
- Do not commit generated test artifacts or local environment paths.

## 4. Branch naming conventions

Use lowercase kebab-case with one of the approved branch types:

| Branch type | Use for | Example |
|---|---|---|
| `feature/<task-name>` | New features and implementation tasks | `feature/phase-1-requirements`, `feature/intent-classifier` |
| `fix/<task-name>` | Bug or safety/regression fixes | `fix/allowlist-validation` |
| `docs/<task-name>` | Documentation-only changes | `docs/architecture-update` |
| `test/<task-name>` | Testing-only changes and evaluation harnesses | `test/intent-classifier-evaluation` |

- `main` is reserved for stable, reviewed code and is never used as a task branch.
- Branch from up-to-date `main`, keep one task/PR per branch, and delete the branch after merge.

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
docs(workflow): establish GitHub collaboration workflow
chore(setup): pin foundation dependencies
```

- Types: `feat`, `fix`, `test`, `docs`, `refactor`, `chore`, `research`.
- Scopes: module or phase, such as `core`, `database`, `gui`, `audio`, `speech`, `nlp`, `ml`, `automation`, `adaptive`, `workflow`, `plan`, `setup`, `p5`.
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

The full task and PR procedure is in Section 3.2. In short:

- **Contribute practically in every task:** coding, tests, review, documentation and learning are shared responsibilities; documentation-only or theory-only roles are not acceptable.
- **Own your task:** confirm the primary owner and supporting members from `PROJECT_PLAN.md`, understand the acceptance criteria, and keep the change within scope.
- **Work through branches and pull requests:** never push directly to `main`; use the branch types in Section 4 and complete the PR template honestly.
- **Review others regularly:** use the checklist in Section 3.4 and the PR template, including areas outside your main assignment. Ask questions when something is unclear.
- **Keep learning visible:** explain important decisions in comments, docstrings, ADRs, PR descriptions and review discussions so every member can understand the codebase.
- **Report blockers early:** record the blocker, what you tried and what decision or resource is needed in `PROJECT_PLAN.md`; a blocker shared on time is cheaper than a missed dependency.
