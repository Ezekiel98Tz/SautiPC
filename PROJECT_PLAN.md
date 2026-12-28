# SautiPC Project Plan

**Single source of truth for SautiPC scope, requirements, team ownership, roadmap, dependencies, deliverables, acceptance criteria and progress.**

| Field | Value |
|---|---|
| Project name | SautiPC |
| Official project title | Adaptive Bilingual Voice-Controlled Desktop System Using Speech Recognition and Machine Learning. |
| Maintained by | All three team members; coordinated by Abubakari Sued (Technical Lead) |
| Last updated | 2026-12-28 |
| Current phase | **Phase 0 — Foundation Setup: COMPLETED (2026-12-28)** on `main`; initial foundation commit `551ad25` plus follow-up standards/documentation commit |
| Next phase | **Phase 1 — Requirements and Literature Review: NOT STARTED** |
| Status vocabulary | `NOT STARTED` · `IN PROGRESS` · `BLOCKED` · `COMPLETED` |

> **How to use this document:** It is authoritative. Supporting detail lives in `ARCHITECTURE.md`, `README.md`, `CONTRIBUTING.md` and `AGENTS.md`. Update task status only with evidence that the task's acceptance criteria are met. Phase-level `COMPLETED` requires team review. Do not mark work complete merely because files exist.
>
> **Dates policy:** Dates in this plan are either recorded historical facts, actual evidence dates, or explicitly approved milestones. No future completion dates are invented here; the team approves deadlines.

---

## 1. Project Overview

SautiPC is a Windows desktop application that allows users to control selected computer functions through spoken commands in **English, Swahili and selected mixed-language expressions**.

The system will:

1. Capture microphone input using push-to-talk (initial interaction model).
2. Convert speech into text using Automatic Speech Recognition (ASR).
3. Preprocess the recognised text.
4. Use NLP and machine learning to identify the intended command.
5. Validate the command against approved operations.
6. Execute the corresponding Windows desktop operation.
7. Provide feedback to the user.
8. Allow users to add alternative command phrases to improve the system's adaptability.

The application is intended to operate locally where practical. Spoken text is untrusted input: no recognised utterance may be executed directly. Only explicitly allowlisted, validated operations may run, and potentially destructive operations require confirmation.

**Current reality:** Only the Phase 0 engineering foundation exists. Voice capture, speech recognition, NLP/ML classification, adaptive learning, Windows automation and the full GUI are **not implemented** and must not be described as working.

---

## 2. Objectives and Scope

### 2.1 Project objectives

- Build a usable Windows desktop application for push-to-talk voice control of a clearly defined set of desktop functions.
- Accurately recognise English, Swahili and selected mixed-language command phrases, testing Swahili with representative Tanzanian speakers rather than assuming accuracy.
- Identify intended commands using NLP/ML, beginning with TF-IDF features and Logistic Regression or Linear SVM.
- Enforce a strict safety architecture: allowlist, validation layer, confidence thresholds, confirmation for potentially destructive operations and no arbitrary execution.
- Add an adaptive workflow that lets users add alternative phrases for existing approved commands and safely updates/retrains the model.
- Evaluate language performance, classification quality (accuracy, precision, recall, F1), execution reliability and response time with reproducible evidence.
- Keep the codebase maintainable, tested, documented and practical for all three members to contribute to.

### 2.2 In scope

- Push-to-talk microphone capture and audio handling.
- Local ASR using Faster-Whisper/Whisper (engine decided by Phase 4 evaluation).
- Text preprocessing for English, Swahili and selected code-switched expressions.
- Intent classification with confidence scores and error analysis.
- Approved command allowlist, validation, confirmation and Windows execution for selected operations.
- User feedback, local preferences and command history, alternative phrase management and adaptive model updates.
- PySide6 desktop GUI, testing at unit/integration/system levels, evaluation reports and final documentation/presentation.

### 2.3 Out of scope (unless the team approves a documented change)

- Always-listening/wake-word operation as the initial interaction model (push-to-talk is the initial model).
- Arbitrary command/shell execution, “run any program” requests or open-ended conversational assistant behaviour.
- Controlling applications/operations outside the approved allowlist.
- Mobile, web or non-Windows deployment as a primary deliverable.
- Languages beyond English, Swahili and the selected mixed-language expressions.
- Speaker authentication/biometrics.
- Downloading or bundling large pretrained models during foundation setup.
- Cloud-dependent processing or telemetry as a default architecture.

### 2.4 Foundation boundary (current phase)

Phase 0 delivers only: central configuration, logging, SQLite connection/migration foundation, a PySide6 startup shell, entry points, dependency manifests, test infrastructure, initial tests and documentation. The foundation window must not imply that voice or automation features work.

---

## 3. Requirements

Requirement statuses describe implementation state as of 2026-12-28. All product requirements below are **PROPOSED / NOT IMPLEMENTED** unless marked otherwise.

### 3.1 Functional requirements

| ID | Requirement | Planned phase(s) | Status |
|---|---|---|---|
| FR-01 | The application shall launch as a Windows desktop application with a main window and clear readiness state. | Phase 0, Phase 7 | **Foundation shell implemented**; full GUI not started |
| FR-02 | The user shall capture a spoken command using push-to-talk; capture shall not run continuously in the background. | Phases 3, 4, 7 | NOT IMPLEMENTED |
| FR-03 | The system shall transcribe captured speech using the selected ASR engine for English, Swahili and selected mixed-language expressions. | Phase 4 | NOT IMPLEMENTED |
| FR-04 | The system shall preprocess recognised text before intent classification. | Phase 5 | NOT IMPLEMENTED |
| FR-05 | The system shall classify text into an intent with a confidence score using the selected ML model. | Phase 5 | NOT IMPLEMENTED |
| FR-06 | The system shall validate the predicted intent against the approved command allowlist and confidence threshold before any execution. | Phases 3, 5, 7 | NOT IMPLEMENTED |
| FR-07 | Potentially destructive commands shall require explicit user confirmation before execution. | Phase 7 | NOT IMPLEMENTED |
| FR-08 | The system shall execute only approved, allowlisted Windows operations through fixed adapters and report success or failure. | Phases 3, 7 | NOT IMPLEMENTED |
| FR-09 | The system shall provide clear visible feedback for listening, processing, low confidence, rejection, confirmation, success and failure states. | Phase 7 | NOT IMPLEMENTED |
| FR-10 | The system shall store preferences and command history locally in SQLite, subject to retention/privacy rules. | Phase 7 | Foundation DB only; feature NOT IMPLEMENTED |
| FR-11 | The user shall be able to add alternative phrases for existing approved commands; the system shall store them and update/retrain the classifier through a safe, evaluated workflow. | Phase 6 | NOT IMPLEMENTED |
| FR-12 | The foundation shall expose configurable local data/log locations and idempotent database initialisation. | Phase 0 | **IMPLEMENTED & TESTED** |

### 3.2 Non-functional requirements

| ID | Requirement | Verification approach | Status |
|---|---|---|---|
| NFR-01 | **Safety:** no arbitrary execution of recognised speech; every executable action is allowlisted, validated, confidence-gated and confirmed where destructive. | Safety design review; mandatory negative tests in Phases 3, 5, 6, 7, 8. | Foundation policy established; controls NOT IMPLEMENTED |
| NFR-02 | **Bilingual quality:** English, Swahili and mixed-language performance are evaluated separately with representative Tanzanian speakers; Swahili accuracy is never assumed. | Phase 4 and Phase 8 language evaluation reports (WER and command-level metrics). | NOT STARTED |
| NFR-03 | **Local-first/privacy:** process and store data locally where practical; no raw audio storage by default; speaker data collected with consent and kept out of Git. | Privacy review of schema/storage/config; dataset handling checks. | Foundation local storage implemented; product controls NOT IMPLEMENTED |
| NFR-04 | **Reliability:** database initialisation is idempotent; failures are handled without silent corruption or partial execution; migrations roll back cleanly. | Unit/integration tests, fault-injection tests, migration tests. | Foundation DB behaviour IMPLEMENTED; pipeline reliability NOT STARTED |
| NFR-05 | **Performance/responsiveness:** the UI remains responsive during capture/ASR/ML work; end-to-end response time is measured by pipeline stage. | Phase 8 benchmark; UI threading tests; targets agreed after baseline measurements. | NOT STARTED |
| NFR-06 | **Maintainability:** modular boundaries, readable typed Python, docstrings/comments, pinned dependencies, no unnecessary libraries. | Code review against `ARCHITECTURE.md`/`CONTRIBUTING.md`; `pip check`; tests. | Foundation baseline IMPLEMENTED; ongoing |
| NFR-07 | **Testability:** automated tests do not require network, microphone hardware or large models; external components are mocked; GUI tests run offscreen. | Default pytest suite; review of test isolation. | Foundation test infrastructure IMPLEMENTED & TESTED; ongoing |
| NFR-08 | **Usability/accessibility:** clear states and errors, explicit confirmation, readable contrast, keyboard-accessible controls. | Offscreen UI tests plus manual Windows UX review; accessibility checklist. | Foundation shell designed; full UX NOT STARTED |
| NFR-09 | **Compatibility:** runs on the Windows development/target environment with pinned Python/PySide6 versions; new stack choices assessed before adoption. | Smoke launch and tests on target Windows environment; compatibility notes for ASR/models. | Foundation verified on Windows, Python 3.12.6, PySide6 6.12.1 |
| NFR-10 | **Observability:** local rotating logs and local command history support diagnosis and evaluation without logging sensitive data unnecessarily. | Logging tests; schema/retention review; sample incident walkthrough. | Logging foundation IMPLEMENTED & TESTED; history NOT STARTED |
| NFR-11 | **Data integrity:** SQL uses parameters, foreign keys enabled, schema changes use ordered migrations, adaptive model updates are versioned and reversible. | DB/repository tests; migration tests; rollback tests; safety review. | Foundation connection/migration IMPLEMENTED; repositories/versioning NOT STARTED |

### 3.3 Requirements traceability

The traceability matrix linking FR/NFR IDs to phase tasks, implementation and test evidence will be completed and maintained from Phase 1/2 onward (P1.3, P1.4, P2.7, P8.9). It will be archived in `docs/reports/`.

---

## 4. Proposed Technology Stack

This is the approved proposed stack. The foundation installs only what is needed to launch the shell and run tests. See `docs/decisions/` and Section 13 for decisions/change control.

| Component | Approved technology | Foundation status (2026-12-28) | Notes / compatibility concerns |
|---|---|---|---|
| Programming language | Python | **Installed in `.venv`: Python 3.12.6** | Another Python (3.13) exists on the machine; always use `.venv`. Verify any interpreter upgrade before adopting. |
| Desktop GUI | PySide6 | **Installed: `PySide6==6.12.1`** (pinned) | Verified with offscreen tests and real Windows smoke launch on Python 3.12.6. |
| Speech recognition | Faster-Whisper / Whisper | NOT INSTALLED | Compare install footprint, offline packaging, latency, licensing and Swahili/Tanzanian accuracy in Phases 3–4. Faster-Whisper uses CTranslate2; Whisper uses PyTorch. No model downloaded. |
| Audio capture | sounddevice | NOT INSTALLED | PortAudio/device availability and microphone permissions must be tested in Phase 3. |
| Machine learning | scikit-learn | NOT INSTALLED | Initial candidates: TF-IDF + Logistic Regression or Linear SVM; compare calibration/confidence usability. |
| NLP | Python NLP preprocessing utilities | NOT INSTALLED | Start with standard library/regex where sufficient; add a minimal approved package only if justified. |
| Database | SQLite | **IMPLEMENTED** via standard-library `sqlite3` | No ORM dependency. Migration 1 creates `schema_migrations` and `preferences`; domain tables designed in Phase 2. |
| Windows automation | pywinauto and subprocess | NOT IMPLEMENTED; `pywinauto` not installed | Prefer `subprocess` with argument lists and `shell=False` for simple launches; use `pywinauto` only for approved UI-level operations. |
| Data analysis | pandas and Matplotlib | NOT INSTALLED | Used in evaluation/reporting phases (4, 5, 6, 8) as needed. |
| Testing | pytest | **Installed: `pytest==9.2.0`** (pinned in `requirements-dev.txt`) | 24 passing foundation tests. |
| Version control | Git | Repository on `main`; initial foundation commit `551ad25` (`chore: establish SautiPC project foundation`) | `.idea/` untracked while preserved locally; `.venv/`, caches, runtime DB/logs, datasets/models ignored; follow-up standards/docs commit on `main`. |

**Dependency policy:** foundation pin files are `requirements.txt` (runtime) and `requirements-dev.txt` (dev/test). Phase-specific packages are added and pinned in the phase that introduces them, with team awareness of size/licensing/offline impact. Do not change stack selections or add unrelated tools without documenting the reason and updating this plan.

---

## 5. System Workflow

### 5.1 Implemented startup workflow (Phase 0)

`entry point → load config (env/defaults) → ensure data/log directories → configure logging → open SQLite session → create/apply migrations → show PySide6 window → event loop → exit code`.

The window displays the actual schema version, database path, data directory, log level and log path. `--smoke-test` auto-closes after a short timer for startup verification.

### 5.2 Planned command workflow (Phases 3–7, not implemented)

1. **Push-to-talk:** user presses/holds or activates the capture control; microphone audio is captured only during that interaction.
2. **Speech-to-text:** ASR transcribes the clip for the selected language mode; empty/failed transcripts go to feedback, not classification/execution.
3. **Text preprocessing:** normalise case, whitespace, punctuation and language-specific tokens while preserving command meaning.
4. **Intent identification:** the classifier predicts an intent ID and confidence from the recognised text.
5. **Validation:** the validator checks confidence threshold, allowlist membership, parameter validity and risk level. Unknown, low-confidence or unlisted intents are rejected.
6. **Confirmation (conditional):** potentially destructive operations require explicit confirmation; decline/timeout/cancel stops the flow.
7. **Execution:** only an approved, typed command (fixed ID and validated arguments) reaches the corresponding Windows adapter. Raw transcripts are never executed.
8. **Feedback and persistence:** the user sees success/failure/rejection; appropriate history/preferences are stored locally according to the Phase 2 design.
9. **Adaptation (optional, Phase 6):** the user adds a phrase for an existing approved command; the phrase is validated, stored and incorporated through an evaluated model-update workflow that cannot expand the allowlist.

Safety gates occur after classification and before execution; the adaptive workflow is separate from, and subordinate to, the allowlist/validation layer.

---

## 6. Team Structure and Ownership

| Member | Role | Primary responsibilities |
|---|---|---|
| **Abubakari Sued** | Technical Lead and Core System Engineer | System architecture and technical decisions; speech recognition pipeline; core application structure; Windows automation and command validation; database foundation and adaptive-learning integration; system integration and technical reviews; resolving cross-module blockers. |
| **James Mwanjotile** | Machine Learning and Data Engineering | Machine-learning research; command dataset preparation and labelling; intent-classification implementation; model training and evaluation; adaptive-learning algorithm contribution; accuracy, precision, recall and F1-score evaluation. |
| **Daniel Emmanuel** | Application Engineering and Testing | PySide6 desktop interface; microphone interaction controls; user feedback components; selected Windows command-execution functions; SQLite operations for preferences and command history; module testing and defect reporting; research and technical documentation contributions. |

### 6.1 Team rules

- **All three members participate in practical engineering, implementation, testing and learning.** Documentation-only or theory-only roles are not allowed.
- Every task has a **primary owner** and, where appropriate, **supporting members**, with clear deliverables and acceptance criteria (Section 8).
- **Abubakari coordinates project-critical dependencies and technical direction but does not automatically take over every difficult task.** Ownership is distributed across phases; Daniel and James lead substantial implementation, evaluation and integration tasks.
- Primary owners are accountable for delivery and evidence. Supporting members contribute, review and test; no member is excluded from reviewing code in another area.
- Safety, architecture, dependency, schema and scope changes require team review and a recorded decision in this plan. All members review each other's work.
- Blockers are recorded honestly in Section 12 and raised early. Work outside the current phase is not started without an explicit plan update.

---

## 7. Development Roadmap

| Phase | Name | Focus | Current status |
|---|---|---|---|
| Phase 0 | Foundation Setup | Repository structure, config, logging, SQLite foundation, runnable PySide6 shell, tests, docs, coding standards, module guides, ADRs, clean Git baseline | **COMPLETED** (2026-12-28; commits on `main`) |
| Phase 1 | Requirements and Literature Review | Existing systems, research gap, functional/non-functional requirements, command scope, research documentation | **NOT STARTED** |
| Phase 2 | System Architecture and Design | Architecture, module/data-flow/database design, technology justification, simulation design | **NOT STARTED** |
| Phase 3 | Simulation and Proof of Concept | Microphone input, speech-to-text, initial command identification, safe Windows execution, initial demo | **NOT STARTED** |
| Phase 4 | Speech Recognition and Language Handling | ASR integration, English/Swahili testing, code-switching investigation, audio improvements | **NOT STARTED** |
| Phase 5 | NLP and Machine Learning | Preprocessing, dataset, features, intent classification, evaluation, integration | **NOT STARTED** |
| Phase 6 | Adaptive Learning | Alternative phrases, storage, model update/retraining, adaptation evaluation | **NOT STARTED** |
| Phase 7 | Desktop Application and Automation | Full GUI, Windows automation, feedback, history, error handling, integration | **NOT STARTED** |
| Phase 8 | Testing, Evaluation and Finalization | Unit/integration/system testing, language/classification/execution/response-time evaluation, packaging, documentation, presentation | **NOT STARTED** |

### 7.1 Historical Phase 2 presentation milestone

- **14 December 2026 — Phase 2 presentation milestone (historical record only).**
- This date was set earlier as the Phase 2 presentation milestone. As of 28 December 2026 it has **passed**, while Phase 2 is still **NOT STARTED**. It is preserved here as historical information and is **not** treated as a future deadline.
- The team must agree a revised schedule when approving the foundation/Phase 2 plan (tracked as R-07). No revised date is invented in this document.

---

## 8. Phase Plans

Task statuses use only `NOT STARTED`, `IN PROGRESS`, `BLOCKED`, `COMPLETED`. `COMPLETED` at task level requires evidence against the listed acceptance criteria; phase completion additionally requires team review/sign-off in Section 15.

---

### Phase 0 — Foundation Setup

- **Objective:** Establish a clean, professional, runnable and documented engineering foundation that all three members can build on, without implementing future phases.
- **Current status:** `COMPLETED` (2026-12-28) — F0.1–F0.11 verified; team agreed the recommended foundation decisions; initial commit `551ad25` created on `main`; standards, module guides and ADRs finalized.
- **Phase dependencies:** None (initial phase).
- **Phase deliverable summary:** project structure; dependency manifests/environment; central config/logging; SQLite connection/initialisation/migrations; PySide6 startup shell and entry points; pytest infrastructure and initial tests; baseline documentation (`README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `AGENTS.md`, `PROJECT_PLAN.md`); mandatory team coding/documentation standards; module teaching guides; ADRs 0001–0005; clean Git baseline on `main`; verified startup and test evidence.
- **Phase exit conditions (met):** all F0 tasks accepted with evidence; team agreement on recommended foundation decisions recorded; `.idea/` untracked while preserved locally; default branch set to `main`; initial commit created and reviewed with no runtime/IDE/venv artifacts; Phase 0 marked `COMPLETED`; Phases 1–8 remain `NOT STARTED`.

**Tasks and ownership**

| ID | Task | Primary owner | Supporting | Depends on | Status |
|---|---|---|---|---|---|
| F0.1 | Inspect existing workspace, Git state and Python environment; record files, conflicts and risks without destructive changes | Abubakari | Daniel, James | — | `COMPLETED` |
| F0.2 | Create the approved directory layout and placeholder module boundaries | Abubakari | James | F0.1 | `COMPLETED` |
| F0.3 | Configure dependency manifests and install only foundation dependencies in `.venv`; verify dependency health | Abubakari | James | F0.2 | `COMPLETED` |
| F0.4 | Implement central configuration and logging foundation | Abubakari | Daniel | F0.2 | `COMPLETED` |
| F0.5 | Implement SQLite connection, transactional sessions, idempotent initialisation and initial migration | Abubakari | Daniel | F0.4 | `COMPLETED` |
| F0.6 | Implement runnable PySide6 startup shell, entry points and startup smoke mode | Daniel | Abubakari | F0.3, F0.4, F0.5 | `COMPLETED` |
| F0.7 | Configure pytest and create initial unit/integration/system tests for config, DB, core and GUI startup | Daniel | James | F0.4, F0.5, F0.6 | `COMPLETED` |
| F0.8 | Create baseline documentation (`README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `AGENTS.md`, `PROJECT_PLAN.md`) | Daniel | Abubakari, James | F0.1–F0.7 | `COMPLETED` |
| F0.9 | Team agreement on recommended foundation decisions and authorization to finalize without waiting for individual administrative approvals | All three (coordinated by Abubakari) | — | F0.8 | `COMPLETED` |
| F0.10 | Set default branch to `main`; untrack `.idea/` while preserving local files; review staged diff; create and verify clean initial Git commit | Abubakari | Daniel | F0.7, F0.8 | `COMPLETED` |
| F0.11 | Establish mandatory team code-quality/documentation standards, module teaching guides, ADRs and updated agent instructions | Daniel | Abubakari, James | F0.8 | `COMPLETED` |

**Deliverables and acceptance criteria**

| Task | Deliverable(s) | Acceptance criteria and verification evidence |
|---|---|---|
| F0.1 | Workspace/environment inspection recorded in Section 11 | Existing files identified (`.idea/`, `.venv/` with only pip, PyCharm sample `main.py`, no commits); no pre-existing work overwritten without examination; Python/venv state recorded. **Evidence:** Section 11. |
| F0.2 | Directory tree per approved layout; `__init__.py` in packages; `.gitkeep` in empty tracked directories | Layout matches the approved structure; future-phase packages contain docstrings only; no future-phase behaviour; structure verified. |
| F0.3 | `requirements.txt`, `requirements-dev.txt`, installed `.venv` | `PySide6==6.12.1` and `pytest==9.2.0` installed/pinned; no unrelated tools or large models installed; `pip check` reports no broken requirements. **Evidence:** Section 11. |
| F0.4 | `app/core/config.py`, `app/core/logging.py`, exports | Config supports explicit path, env overrides, validated log level, directory creation; logging writes console + rotating file under `sautipc` hierarchy; tests pass. **Evidence:** unit tests for config/logging. |
| F0.5 | `app/database/connection.py`, `migrations.py`, `init.py` | File-backed connection with foreign keys, row mapping, busy timeout; session commit/rollback/close; idempotent migration creates `schema_migrations` + `preferences`; data preserved on re-run; tests pass. **Evidence:** DB unit and integration tests. |
| F0.6 | `app/main.py`, `app/__main__.py`, `main.py`, `app/gui/main_window.py`, `styles.py` | App starts via `python -m app`, `python -m app.main`, `python main.py`; window shows actual schema/path/log facts and states voice/automation are disabled; `--smoke-test` exits 0; no voice/automation functionality. **Evidence:** system tests + real Windows smoke launch. |
| F0.7 | `pytest.ini`, `tests/unit`, `tests/integration`, `tests/system` | All initial tests pass covering config, DB connection, DB initialisation, core logging/version, GUI startup and entry-point smoke launches. **Evidence:** Section 11 (24 passed). |
| F0.8 | `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `AGENTS.md`, `PROJECT_PLAN.md` | All required sections present, consistent with implemented code; implemented vs proposed clearly distinguished; no invented deadlines; roadmap Phases 1–8 complete with ownership, dependencies, deliverables, acceptance criteria, testing requirements and status; author consistency check performed. |
| F0.9 | Team agreement and Foundation Approval/Decision Record (Section 15) | Team agreed to proceed with the recommended foundation decisions and authorized finalization without waiting for individual administrative signatures; agreement recorded in Section 15 and change history on 2026-12-28. **Evidence:** team task agreement; no individual signature forged. |
| F0.10 | `.gitignore`, untracked `.idea/`, `main` branch, initial commit | Branch set to `main`; `.idea/` removed from index (`git rm -r --cached -f .idea`) with all six local IDE files preserved; staged/unstaged changes inspected; 42-file staged diff reviewed with no forbidden paths; initial commit `551ad25` created with message `chore: establish SautiPC project foundation`; post-commit `git status` clean, branch `main`, log verified; 24 tests passed (2.82 s) and real smoke launch exit 0. |
| F0.11 | Coding standards, module guides, ADRs and updated documentation | Mandatory standards added to `CONTRIBUTING.md` and `AGENTS.md`; WHY-focused comments/docstrings added to foundation code; `ARCHITECTURE.md` Section 15 module guides cover all major modules (8 required points each); `docs/decisions/` contains ADR index and 0001–0005 (problem, alternatives, decision, reason, consequences); README/PROJECT_PLAN updated. **Evidence:** final verification `compileall` exit 0, 24 tests passed (3.06 s), `pip check` clean, real smoke exit 0. |

**Testing requirements:** `python -m pip check`; `.\.venv\Scripts\python.exe -m compileall -q app tests main.py`; `.\.venv\Scripts\python.exe -m pytest -v`; `.\.venv\Scripts\python.exe -m app --smoke-test` on the real Windows platform; inspect generated DB/log in a temporary data directory; no model downloads/network in tests.

---

### Phase 1 — Requirements and Literature Review

- **Objective:** Establish a well-sourced, testable and safety-aware requirements baseline and command scope for SautiPC.
- **Current status:** `NOT STARTED`
- **Phase dependencies:** Phase 0 completion (F0.9–F0.11; baseline commit `551ad25` on `main`).
- **Phase deliverables:** literature/related-system review, research gap statement, requirements specification (FR/NFR), command scope and allowlist v1, language data collection protocol, Phase 1 report/review record.
- **Phase exit conditions:** all Phase 1 deliverables reviewed; allowlist v1 approved with risk categories; requirements are testable and traceable; data collection and consent approach approved; no unresolved contradictions with scope.

**Tasks and ownership**

| ID | Task | Primary owner | Supporting | Depends on | Status |
|---|---|---|---|---|---|
| P1.1 | Existing-system research: desktop voice control, Windows speech tools, bilingual/code-switched command systems (capabilities, safety, limitations, sources) | Daniel | James, Abubakari | Phase 0 complete | `NOT STARTED` |
| P1.2 | Research gap and problem statement derived from the review and Tanzanian bilingual context | James | Daniel, Abubakari | P1.1 | `NOT STARTED` |
| P1.3 | Functional requirements and user stories with traceable FR IDs | Abubakari | Daniel, James | P1.1, P1.2 | `NOT STARTED` |
| P1.4 | Non-functional requirements: safety, privacy, usability, performance, reliability, maintainability, compatibility | Daniel | James, Abubakari | P1.1, P1.2 | `NOT STARTED` |
| P1.5 | Command scope and allowlist v1: command IDs, English/Swahili/mixed starter phrases, safe vs confirmation-required risk labels, parameter policy | Abubakari | James, Daniel | P1.3 | `NOT STARTED` |
| P1.6 | Language data collection protocol: representative Tanzanian English/Swahili speakers, consent, recording procedure, anonymisation, storage/retention, speaker metadata | James | Daniel, Abubakari | P1.5 | `NOT STARTED` |
| P1.7 | Consolidate Phase 1 research documentation, traceability and review record | Daniel | James, Abubakari | P1.1–P1.6 | `NOT STARTED` |

**Deliverables and acceptance criteria**

| Task | Deliverable(s) | Acceptance criteria |
|---|---|---|
| P1.1 | Related-systems review matrix and reference list in `docs/research/` | Credible sources cited; comparison covers features, languages, operation, safety/privacy, strengths/limitations; relevance to SautiPC stated. |
| P1.2 | Research gap and refined problem statement | Gap logically follows from review; bilingual/code-switching and local Windows focus justified; scope boundaries explicit. |
| P1.3 | Functional requirements/user stories with IDs and priority | Each FR is specific, testable, traceable to workflow/objective; scope excludes unsupported behaviour; reviewed by all. |
| P1.4 | Non-functional requirements specification | NFRs measurable or verifiable; includes safety, privacy, usability/accessibility, responsiveness, local-first constraints; no invented numeric targets without rationale. |
| P1.5 | Command allowlist v1 and risk classification | Each command has unique ID, description, risk label (safe/confirmation required), parameters (if any), EN/SW/mixed starter phrases; destructive operations explicitly flagged; team approves. |
| P1.6 | Consent form, recording protocol and data management plan | Informed consent, representative speaker recruitment, no raw audio in Git, storage/retention/anonymisation rules, speaker-disjoint split plan; ethical/privacy review recorded. |
| P1.7 | Phase 1 report, requirements traceability draft and review record | All deliverables linked; open issues/decisions recorded in this plan; team review completed. |

**Testing requirements:** Requirements review checklist and traceability check (FR/NFR → tasks); safety review of allowlist v1 (no arbitrary command category, destructive operations labelled); source/reference verification; no runtime code tests required, but any scripts added must be tested.

---

### Phase 2 — System Architecture and Design

- **Objective:** Turn approved requirements into a reviewable architecture, module/interface contracts, database design, safety design and PoC/evaluation plan.
- **Current status:** `NOT STARTED`
- **Phase dependencies:** Phase 1 approval (requirements, allowlist v1, data protocol); Phase 0 architecture baseline.
- **Phase deliverables:** architecture and data-flow diagrams, module/interface specification, state/failure design, database schema/migration plan, technology assessment/ADRs, safety/validation design, simulation/PoC plan, design review pack and revised schedule.
- **Phase exit conditions:** design pack reviewed and signed off by team; interfaces, state transitions, database schema and safety rules accepted; Phase 3 plan has testable acceptance criteria; revised schedule approved; historical 14 Dec 2026 milestone handled as historical record.

**Tasks and ownership**

| ID | Task | Primary owner | Supporting | Depends on | Status |
|---|---|---|---|---|---|
| P2.1 | Architecture diagram and component boundary specification (update `ARCHITECTURE.md`/`docs/diagrams/`) | Abubakari | Daniel, James | P1.3, P1.4, P1.5 | `NOT STARTED` |
| P2.2 | Module interface and data-contract design (typed pipeline objects, error contracts, repository boundaries) | Abubakari | James, Daniel | P2.1 | `NOT STARTED` |
| P2.3 | End-to-end data-flow and interaction state design (idle, listening, processing, confirmation, rejected, success, failure, cancel) | James | Abubakari, Daniel | P2.1 | `NOT STARTED` |
| P2.4 | Database design: schema, constraints, indexes, retention and migration plan for preferences, history, phrases and model metadata | Daniel | Abubakari | P1.3, P1.5, P2.2 | `NOT STARTED` |
| P2.5 | Technology justification and compatibility assessment for each stack component (Faster-Whisper vs Whisper, sounddevice, scikit-learn, pywinauto/subprocess, NLP utilities) | Abubakari | James, Daniel | P2.1 | `NOT STARTED` |
| P2.6 | Safety and validation design: allowlist policy, confidence threshold policy, confirmation flow, audit/logging and privacy rules | Abubakari | Daniel, James | P1.5, P2.1 | `NOT STARTED` |
| P2.7 | Simulation/PoC design and evaluation/test plan with acceptance scenarios | Daniel | James, Abubakari | P2.3, P2.6 | `NOT STARTED` |
| P2.8 | Phase 2 design review, presentation pack and revised schedule approval | Daniel | James, Abubakari | P2.1–P2.7 | `NOT STARTED` |

**Deliverables and acceptance criteria**

| Task | Deliverable(s) | Acceptance criteria |
|---|---|---|
| P2.1 | Architecture diagram(s) and updated `ARCHITECTURE.md` | All components and boundaries (audio, speech, NLP, ML, validation, automation, adaptive, DB, GUI) covered; implemented vs proposed marked; reviewed. |
| P2.2 | Interface specification / ADR for module contracts | Typed inputs/outputs for pipeline, validation, execution, persistence and adaptation; error/failure states defined; GUI/automation isolation maintained; no raw-transcript execution path. |
| P2.3 | Data-flow and state diagrams | Covers success, low confidence, unknown intent, rejection, confirmation accept/decline/timeout, execution failure, microphone/ASR errors; push-to-talk only. |
| P2.4 | ERD/schema spec and migration plan | Supports FR-10/FR-11, constraints/uniqueness, timestamps, retention/clearing and privacy; migration path from schema v1 defined; tested via migration dry-run/plan. |
| P2.5 | Technology assessment and ADRs in `docs/decisions/` | Each stack choice justified with alternatives, compatibility, size/offline/licensing implications; any change from approved stack explicitly proposed. |
| P2.6 | Safety and validation design | Allowlist single source of truth, threshold/abstain policy, confirmation requirements, audit requirements, negative-case catalogue; approved by team. |
| P2.7 | PoC plan and test matrix | Phase 3 scenarios and measurable pass/fail criteria; mocks vs real components identified; Windows target environment listed. |
| P2.8 | Design review minutes, presentation pack, approved revised deadlines | Team sign-off on design and schedule; historical 14 Dec 2026 milestone recorded, not treated as future deadline; open issues assigned. |

**Testing requirements:** Design traceability check (FR/NFR → components → planned tests); safety review checklist; database migration dry-run/review; peer walkthrough of failure paths; verify every planned interface has a test strategy and no unsupported claims.

---

### Phase 3 — Simulation and Proof of Concept

- **Objective:** Prove the complete safe path with a minimal simulation: microphone input → speech-to-text → initial command identification → validated safe Windows execution → feedback.
- **Current status:** `NOT STARTED`
- **Phase dependencies:** Phase 2 approval; allowlist v1 (P1.5); data protocol as needed for sample clips (P1.6); approval for any Phase 3 model/package download.
- **Phase deliverables:** push-to-talk capture spike, ASR spike, baseline command mapper, safe allowlisted executor prototype, end-to-end PoC harness/demo, PoC evaluation report.
- **Phase exit conditions:** at least one complete push-to-talk demonstration works safely on Windows; unapproved/unknown inputs are rejected by tests; PoC results and go/no-go for Phases 4/5 recorded and reviewed.

**Tasks and ownership**

| ID | Task | Primary owner | Supporting | Depends on | Status |
|---|---|---|---|---|---|
| P3.1 | Microphone capture spike: list/select device, push-to-talk start/stop, timeout and error handling using `sounddevice` | Daniel | Abubakari | P2.7 | `NOT STARTED` |
| P3.2 | ASR spike: integrate selected candidate (Faster-Whisper or Whisper) on short sample clips with lazy model loading/configurable model path | Abubakari | James | P2.5, P2.7 | `NOT STARTED` |
| P3.3 | Initial command identification baseline: normalisation + deterministic mapping/keyword matching for allowlist demo commands | James | Abubakari | P1.5, P2.2 | `NOT STARTED` |
| P3.4 | Safe Windows executor prototype for a tiny allowlisted demo action set; validator gate before execution | Abubakari | Daniel | P1.5, P2.6 | `NOT STARTED` |
| P3.5 | End-to-end PoC harness/demo script (console-level, not full GUI) and demonstration record | Daniel | James | P3.1–P3.4 | `NOT STARTED` |
| P3.6 | PoC evaluation and review: results, failure modes, latency observations, go/no-go for Phase 4/5 | James | Abubakari, Daniel | P3.5 | `NOT STARTED` |

**Deliverables and acceptance criteria**

| Task | Deliverable(s) | Acceptance criteria |
|---|---|---|
| P3.1 | `app/audio` capture prototype, device/error handling tests, documented manual microphone test | Push-to-talk captures a clip only while active; handles missing/busy/permission-denied device and timeout gracefully; no always-listening; mocked unit tests + manual check. |
| P3.2 | ASR adapter prototype, small-model configuration, sample transcript output, test doubles | Transcribes approved short English and Swahili sample clips; model loaded lazily from configurable local path; failures handled; mock tests; no large model committed. |
| P3.3 | Baseline command mapper + unit tests | Maps allowlisted demo phrases (EN/SW/mixed) to intent IDs; unknown phrases are not mapped to executable commands; tests cover variants and unknowns. |
| P3.4 | `app/automation` executor prototype + allowlist gate tests | Only approved demo command IDs execute via fixed adapters (`shell=False`, argument list); unapproved/injected/malformed input rejected; negative and manual Windows tests recorded. |
| P3.5 | PoC harness/script and demo record | One push-to-talk run completes transcript → identification → validation → safe action → feedback; reproducible steps and logs; mocks used for automated integration tests. |
| P3.6 | PoC report and go/no-go review notes | Results, latency observations, failure modes and limitations recorded; recommendations for Phases 4/5 accepted by team. |

**Testing requirements:** unit tests for capture mocks, mapper, validator and executor rejection paths; integration test of the PoC pipeline with fake ASR/executor; manual Windows demonstration limited to approved demo commands; no live execution without validator approval; record exact commands/results.

---

### Phase 4 — Speech Recognition and Language Handling

- **Objective:** Integrate and evaluate ASR for English, Swahili and code-switched command phrases, with representative Tanzanian speakers and measured limitations.
- **Current status:** `NOT STARTED`
- **Phase dependencies:** Phase 3 PoC review; Phase 2 data protocol/technology decisions; P3.1/P3.2 prototypes.
- **Phase deliverables:** production-shaped ASR service, English evaluation, Swahili evaluation with representative speakers, code-switching investigation, audio-processing improvements and measurements, consolidated ASR report/decision.
- **Phase exit conditions:** English, Swahili and mixed-expression performance measured and documented; ASR/audio decisions recorded; no unverified accuracy claims; limitations and recommended language-handling behaviour accepted.

**Tasks and ownership**

| ID | Task | Primary owner | Supporting | Depends on | Status |
|---|---|---|---|---|---|
| P4.1 | ASR service integration: configurable engine/model, language option, lazy loading, timeouts/errors, no model loading at import | Abubakari | James | P3.6 | `NOT STARTED` |
| P4.2 | English recognition evaluation: protocol, representative command clips, WER and command-level accuracy | James | Daniel | P1.6, P4.1 | `NOT STARTED` |
| P4.3 | Swahili recognition testing with representative Tanzanian speakers: protocol, clips, WER/command accuracy, accent/noise analysis | James | Daniel, Abubakari | P1.6, P4.1 | `NOT STARTED` |
| P4.4 | Code-switching investigation: mixed English/Swahili command patterns, error analysis, preprocessing implications | James | Abubakari, Daniel | P4.2, P4.3 | `NOT STARTED` |
| P4.5 | Audio-processing improvements: resampling, gain/normalisation, noise mitigation investigation, optional push-to-talk VAD; measure effect | Abubakari | Daniel | P3.1, P4.1 | `NOT STARTED` |
| P4.6 | Consolidated ASR evaluation report and model/language-setting decision | Daniel | James, Abubakari | P4.2–P4.5 | `NOT STARTED` |

**Deliverables and acceptance criteria**

| Task | Deliverable(s) | Acceptance criteria |
|---|---|---|
| P4.1 | `app/speech` service, config additions, mocked-backend tests | Engine/model/language configurable without code edits; model loads lazily; errors/timeouts surfaced; no heavy import at startup; tests pass without model download. |
| P4.2 | English evaluation protocol, dataset manifest and report | Representative English command set with consent; WER and command accuracy computed by reproducible script; speaker/split details documented. |
| P4.3 | Swahili evaluation dataset/report with representative Tanzanian speakers | Speaker recruitment/consent documented; accuracy/WER reported per speaker group/conditions; no assumption of accuracy; limitations explicit. |
| P4.4 | Code-switching analysis and recommendations | Mixed-expression categories, observed ASR errors, impact on normalisation/classification, recommended scope documented. |
| P4.5 | `app/audio` processing utilities + measurements + unit tests | Deterministic resampling/normalisation behaviour tested; before/after effect measured or investigation conclusion documented. |
| P4.6 | ASR evaluation report and decision record (ADR) | Consolidated metrics, selected settings/model, constraints and risks; team review recorded. |

**Testing requirements:** unit tests for audio processing/ASR wrapper with fake engine; reproducible evaluation scripts and metric calculations (including WER unit test); dataset manifest/hash; no raw audio/datasets committed; manual spot checks documented; no network in default suite.

---

### Phase 5 — NLP and Machine Learning

- **Objective:** Build and evaluate a text preprocessing, feature-extraction and intent-classification pipeline that safely predicts allowlisted intents with confidence.
- **Current status:** `NOT STARTED`
- **Phase dependencies:** Phase 3 baseline mapper; Phase 4 code-switching findings; Phase 2 interface/safety design; Phase 1 allowlist/command scope; Phase 0 foundation.
- **Phase deliverables:** preprocessing pipeline, labelled command dataset, TF-IDF feature pipeline, Logistic Regression/Linear SVM candidates and selected model, evaluation report/error analysis, integrated classifier with confidence handling, regression tests, model card.
- **Phase exit conditions:** classifier meets agreed evaluation expectations on clean held-out data across languages/categories; confidence/threshold policy tested end-to-end into validation; artifacts/versioning documented; no data leakage; team review.

**Tasks and ownership**

| ID | Task | Primary owner | Supporting | Depends on | Status |
|---|---|---|---|---|---|
| P5.1 | Text preprocessing pipeline for English, Swahili and selected mixed expressions | James | Abubakari | P2.2, P3.3, P4.4 | `NOT STARTED` |
| P5.2 | Command dataset preparation and labelling: intents, variants, splits, datasheet, quality/duplicate checks | James | Daniel, Abubakari | P1.5, P1.6, P4.4 | `NOT STARTED` |
| P5.3 | Feature extraction: TF-IDF word and candidate character n-gram configurations; fit-on-train only; artifact persistence | James | Abubakari | P5.1, P5.2 | `NOT STARTED` |
| P5.4 | Intent classifier implementation: Logistic Regression and Linear SVM candidates; training/prediction/save/load | James | Abubakari | P5.3 | `NOT STARTED` |
| P5.5 | Model evaluation and error analysis: accuracy, macro precision/recall/F1, confusion matrix, per-language results, confidence/threshold analysis | James | Daniel | P5.4 | `NOT STARTED` |
| P5.6 | ML integration: classifier service, model artifact loading, confidence/abstain handling and validator handoff | Abubakari | James, Daniel | P2.6, P5.4, P5.5 | `NOT STARTED` |
| P5.7 | Classification regression tests and model-artifact checks | Daniel | James | P5.4, P5.6 | `NOT STARTED` |
| P5.8 | Model card, evaluation report and selection decision record | James | Daniel, Abubakari | P5.5 | `NOT STARTED` |

**Deliverables and acceptance criteria**

| Task | Deliverable(s) | Acceptance criteria |
|---|---|---|
| P5.1 | `app/nlp` preprocessing module + unit tests | Normalisation rules documented and tested for English/Swahili/mixed text; deterministic; does not corrupt command-relevant tokens. |
| P5.2 | Versioned labelled dataset (local/controlled storage) + datasheet | Intent/label schema, coverage of allowlist intents and variants, duplicate handling, speaker/template-aware train/validation/test splits; consent/privacy followed. |
| P5.3 | Feature pipeline code + tests + persisted vectoriser config | Vectoriser fits only on training data; deterministic configuration; transform/save/load tested; no train/test leakage. |
| P5.4 | Training/evaluation scripts, candidate models, reproducibility info | Both candidates trained and compared; random seeds fixed; save/load/predict works; tests pass with small fixtures. |
| P5.5 | Evaluation report, charts, confusion/error analysis | Accuracy, precision, recall, F1 (macro and per-class), per-language/mixed breakdown, confidence distribution; split integrity verified; errors categorised. |
| P5.6 | Integrated classifier service in `app/ml` + confidence policy integration | Loads approved model lazily; returns intent/confidence/abstain; low confidence/unknown routed to rejection; load failure recoverable; tests cover thresholds and failure. |
| P5.7 | Regression test suite + artifact check script | Fixed fixtures detect label mapping/precision/threshold regressions; artifact metadata/checksum/version validated; runs offline. |
| P5.8 | Model card and selection ADR | Documents data, intended use, metrics, limitations, bias/language considerations, threshold rationale and chosen model; reviewed. |

**Testing requirements:** unit tests for preprocessing/features/metrics; reproducibility with fixed seeds; explicit leakage/duplicate checks; classifier save/load and artifact validation; confidence/threshold/abstain negative tests; no network/large downloads in default suite; datasets/model files outside Git.

---

### Phase 6 — Adaptive Learning

- **Objective:** Allow users to add alternative phrases for existing approved commands and safely update/retrain the classifier with evaluation, versioning and rollback.
- **Current status:** `NOT STARTED`
- **Phase dependencies:** Phase 5 classifier/pipeline and confidence integration; Phase 2 database design/interfaces; P1.5 allowlist; Phase 7 integration touchpoints as coordinated.
- **Phase deliverables:** phrase workflow/UX spec, SQLite phrase storage/repository, safety guard, versioned retraining/update pipeline with rollback, adaptation evaluation report, integrated workflow with audit trail.
- **Phase exit conditions:** phrase addition cannot expand allowlist/privileges; retraining is reproducible, evaluated and reversible; adaptation before/after metrics recorded; end-to-end tests pass; team review.

**Tasks and ownership**

| ID | Task | Primary owner | Supporting | Depends on | Status |
|---|---|---|---|---|---|
| P6.1 | Alternative phrase workflow, API and UX design (existing allowed intent only) | Daniel | James, Abubakari | P2.2, P5.6 | `NOT STARTED` |
| P6.2 | Phrase storage: numbered migration + repository for alternative phrases | Daniel | Abubakari | P2.4, P6.1 | `NOT STARTED` |
| P6.3 | Phrase safety validation guard (no new commands, length/duplicate/conflict rules, allowlist immutability) | Abubakari | Daniel, James | P1.5, P6.1 | `NOT STARTED` |
| P6.4 | Model update/retraining pipeline with versioned artifacts, evaluation gate and rollback | James | Abubakari | P5.4, P5.6, P6.2 | `NOT STARTED` |
| P6.5 | Adaptation evaluation: before/after metrics on base held-out and new-phrase sets, base regression check | James | Daniel, Abubakari | P6.2–P6.4 | `NOT STARTED` |
| P6.6 | Integrate adaptive workflow with audit trail/logging and failure-safe rollback behaviour | Abubakari | Daniel, James | P6.2–P6.5 | `NOT STARTED` |

**Deliverables and acceptance criteria**

| Task | Deliverable(s) | Acceptance criteria |
|---|---|---|
| P6.1 | Workflow/API/UX specification | User selects existing approved command and adds phrase; duplicate/quality feedback defined; no UI path to create operations/change allowlist; reviewed. |
| P6.2 | Migration `alternative_phrases` + repository + tests | CRUD works with parameterised SQL; uniqueness on intent/normalised phrase; timestamps; migration idempotent/rollback tested; data survives restart. |
| P6.3 | Safety guard module + negative tests | Phrases can only reference existing allowlisted intent IDs; cannot change action, risk level or allowlist; empty/overlong/duplicate/conflicting phrases rejected. |
| P6.4 | Retraining/update scripts/services + version metadata + rollback tests | Rebuilds model from base data + approved phrases; evaluation gate decides activation; previous artifact retained; rollback verified; deterministic with seed/config. |
| P6.5 | Adaptation evaluation report | Before/after accuracy/F1 on base held-out and new-phrase sets; per-language and base-regression analysis; unacceptable regression blocks activation; limitations documented. |
| P6.6 | Integrated adaptive service/hooks + audit log + fault-injection tests | Phrase add → store → validate → update gate → active model → recognition works; failed update leaves previous model active; tests offline. |

**Testing requirements:** temporary SQLite migration/repository tests; guard negative tests (privilege escalation attempts); retraining reproducibility and rollback tests; regression gate tests with synthetic/fixture data; no base-model degradation accepted without documented team decision; no network in tests.

---

### Phase 7 — Desktop Application and Automation

- **Objective:** Deliver the complete PySide6 desktop application with push-to-talk interaction, feedback, history/preferences, safe allowlisted Windows automation and robust error handling.
- **Current status:** `NOT STARTED`
- **Phase dependencies:** Phases 3–6 components/interfaces (GUI groundwork may begin after Phase 2 where coordinated, but final integration requires validated pipeline, classifier, adaptive workflow and automation design).
- **Phase deliverables:** completed GUI, microphone controls, Windows automation adapters, validation/confirmation flow, feedback components, preferences/history repositories/UI, error handling/logging, integrated Windows application and smoke checklist.
- **Phase exit conditions:** complete command workflow works end-to-end on Windows for allowlisted commands; safety negative tests pass; error states handled; no arbitrary execution path; UI tests and manual Windows test evidence recorded; docs updated.

**Tasks and ownership**

| ID | Task | Primary owner | Supporting | Depends on | Status |
|---|---|---|---|---|---|
| P7.1 | Complete PySide6 GUI: push-to-talk control, transcript/intent/confidence display, settings, history view, phrase manager | Daniel | Abubakari | P2.7, P5.6, P6.1 | `NOT STARTED` |
| P7.2 | Microphone controls/device handling integrated into UI (device selection, errors, push-to-talk state) | Daniel | Abubakari | P3.1, P4.5, P7.1 | `NOT STARTED` |
| P7.3 | Windows automation adapters for every allowlist v1 command using subprocess/pywinauto with safe typed parameters | Abubakari | Daniel | P1.5, P2.6, P3.4 | `NOT STARTED` |
| P7.4 | Integrate validation, allowlist, confidence threshold and destructive-operation confirmation flow | Abubakari | Daniel, James | P2.6, P5.5, P5.6, P7.3 | `NOT STARTED` |
| P7.5 | User feedback components: listening, processing, low confidence, rejection, confirmation, success/failure, accessible labels | Daniel | Abubakari | P7.1 | `NOT STARTED` |
| P7.6 | Preferences and command-history SQLite repositories + UI integration with retention rules | Daniel | Abubakari | P2.4, P6.2, P7.4 | `NOT STARTED` |
| P7.7 | Error handling, logging and recovery across microphone/ASR/model/DB/executor failures | Abubakari | Daniel, James | P7.2–P7.6 | `NOT STARTED` |
| P7.8 | End-to-end integration, UI polish and Windows smoke-test checklist | Daniel | Abubakari, James | P7.1–P7.7 | `NOT STARTED` |

**Deliverables and acceptance criteria**

| Task | Deliverable(s) | Acceptance criteria |
|---|---|---|
| P7.1 | Complete GUI screens/widgets + offscreen UI tests | All workflow states and settings reachable; accessible names/keyboard operation; GUI contains no direct automation or SQL logic; manual UX check recorded. |
| P7.2 | Integrated capture controls + mocked/manual tests | User can select device and push-to-talk; missing/busy/permission errors shown; capture only while active; no always-listening. |
| P7.3 | `app/automation` adapters + unit tests | Each allowlisted command has fixed adapter, typed args, timeout/error mapping; uses argument lists/`shell=False`; no raw transcript or arbitrary command path; manual Windows checks per command. |
| P7.4 | Validator/confirmation integration + mandatory negative tests | Only allowlisted, confidence-qualified predictions can become approved commands; destructive commands require fresh explicit confirmation; decline/timeout/cancel never executes; audit logged. |
| P7.5 | Feedback UI components/state model + tests | Every pipeline state has clear user-visible feedback; rejection and low confidence explain next step; no misleading success. |
| P7.6 | Repositories/migrations + UI integration + temp-DB tests | Preferences persist across restart; history records required fields locally; retention/clear action works; parameterised SQL; no raw audio stored by default. |
| P7.7 | Error taxonomy/handlers + fault-injection tests + logs | Microphone/ASR/model/DB/executor failures produce safe user messages, are logged, and leave app usable without partial execution. |
| P7.8 | Integrated app, test checklist and manual evidence | Full 8-step workflow passes on target Windows environment for allowlisted commands; system/smoke tests pass; setup/demo instructions updated; team review. |

**Testing requirements:** UI offscreen tests; mocked hardware/ASR/executor; SQLite repository tests with `tmp_path`; mandatory safety negative tests; manual Windows system checklist; verify no arbitrary execution path; responsive UI check (no blocking event loop); logging/privacy check.

---

### Phase 8 — Testing, Evaluation and Finalization

- **Objective:** Verify the complete system, produce reproducible evaluation evidence, package it cleanly and finalize documentation and presentation.
- **Current status:** `NOT STARTED`
- **Phase dependencies:** Phases 3–7 complete or feature-complete per plan; Phase 2 evaluation plan; all acceptance evidence available.
- **Phase deliverables:** completed test suites and reports, language evaluation, classification evaluation, execution/safety evaluation, response-time/resource evaluation, reproducible packaging, final documentation/dissertation evidence/presentation, final acceptance record.
- **Phase exit conditions:** all phase exit criteria met; full test suite passes from a clean environment; final system demonstration succeeds on target Windows; all evaluation reports reviewed; limitations/open defects documented and accepted by team; final sign-off recorded.

**Tasks and ownership**

| ID | Task | Primary owner | Supporting | Depends on | Status |
|---|---|---|---|---|---|
| P8.1 | Unit test suite completion, coverage/gap review and cleanup | Daniel | James, Abubakari | Phases 3–7 implementation | `NOT STARTED` |
| P8.2 | Integration testing across module boundaries, database/migrations and failure paths | Abubakari | Daniel, James | P8.1 (or feature-complete modules) | `NOT STARTED` |
| P8.3 | System testing on the target Windows environment with defect tracking | Daniel | Abubakari | P7.8, P8.2 | `NOT STARTED` |
| P8.4 | Final language evaluation for English, Swahili and mixed expressions with representative speakers | James | Daniel, Abubakari | Phase 4, P7.8 | `NOT STARTED` |
| P8.5 | Final classification evaluation: accuracy, precision, recall, F1, confusion, confidence/threshold impact | James | Daniel | Phase 5, P8.1 | `NOT STARTED` |
| P8.6 | Execution success and safety evaluation: allowed-command success, rejection of unsafe/unknown commands, confirmation checks | Abubakari | Daniel | P7.4, P7.8 | `NOT STARTED` |
| P8.7 | Response-time and resource evaluation from capture through feedback; bottlenecks documented | Abubakari | James | P7.8 | `NOT STARTED` |
| P8.8 | Final packaging and reproducible setup: pinned requirements, clean-environment install/run check, launch scripts/instructions | Abubakari | Daniel | P8.3, dependencies frozen | `NOT STARTED` |
| P8.9 | Final documentation, dissertation evidence, demo script and presentation | Daniel | James, Abubakari | P8.1–P8.8 | `NOT STARTED` |
| P8.10 | Final acceptance review and team sign-off | Abubakari (all three members) | James, Daniel | P8.1–P8.9 | `NOT STARTED` |

**Deliverables and acceptance criteria**

| Task | Deliverable(s) | Acceptance criteria |
|---|---|---|
| P8.1 | Full unit suite + coverage/gap report | All unit tests pass; critical modules covered; gaps justified; no unexplained skips. |
| P8.2 | Integration suite + report | Cross-module flows, DB migrations/repositories, safety rejection and fault paths tested and passing. |
| P8.3 | System test matrix/results and defect log | Clean install launch and scenario tests pass on target Windows; defects fixed or formally accepted with impact. |
| P8.4 | Final language evaluation report | WER and command accuracy per language and speaker group with representative Tanzanian speakers; methodology, consent, limitations, raw-data handling documented. |
| P8.5 | Final ML evaluation report | Accuracy, macro precision/recall/F1, confusion/error analysis and threshold impact on clean held-out data; reproducible scripts. |
| P8.6 | Execution/safety evaluation report | Allowlist success rate, unknown/unsafe rejection results, confirmation bypass/expiry tests, denial of arbitrary execution; evidence attached. |
| P8.7 | Response-time/resource benchmark report | Stage-by-stage timing (capture, ASR, preprocessing, classification, validation, execution, feedback), cold/warm conditions, sample size and bottlenecks documented. |
| P8.8 | Reproducible requirements/package, setup instructions, clean-environment verification | Fresh Python 3.12 venv installs from requirements, runs tests and smoke launch; no secrets/raw data/large models committed; setup tested. |
| P8.9 | Final report/dissertation evidence, README, demo script, presentation | FR/NFR traceability to evidence; setup/usage/troubleshooting; demo rehearsed; limitations stated; team review. |
| P8.10 | Final acceptance record and updated plan statuses | All exit criteria evidenced; open items accepted; all three members sign off; phase statuses updated honestly. |

**Testing requirements:** full pytest suite in a clean venv; system/manual matrix on Windows; safety negative suite; reproducible evaluation runs with documented datasets/splits/scripts; metric sanity checks; package/install test; final demonstration dry run.

---

## 9. Dependencies Between Tasks

### 9.1 Phase-level dependency chain

- **Phase 0 → Phase 1:** Phase 0 completion and the clean Git baseline (`551ad25` on `main`) are the starting point for Phase 1 (which remains `NOT STARTED`).
- **Phase 1 → Phase 2:** requirements, allowlist v1 (P1.5) and data protocol (P1.6) are inputs to architecture, safety and database design.
- **Phase 2 → Phase 3:** approved interfaces, safety design and PoC plan gate implementation spikes.
- **Phase 3 → Phases 4 and 5:** the PoC proves capture, ASR, mapping, validation/executor and end-to-end path. Phase 4 (ASR/language) and Phase 5 (NLP/ML) can proceed partly in parallel once their Phase 2 interfaces and Phase 3 baseline exist; Phase 5 preprocessing consumes Phase 4 code-switching findings (P4.4).
- **Phases 4/5 → Phase 6:** adaptive retraining needs the Phase 5 classifier/evaluation pipeline and Phase 4 language insights.
- **Phase 2/3 → Phase 7 (early groundwork):** GUI and automation adapters may begin against approved interfaces after Phase 2/Phase 3, but final integration (P7.8) waits for validated classifier (P5.6), confirmation/validation design (P2.6), and adaptive workflow touchpoints (P6.x) where applicable.
- **Phases 3–7 → Phase 8:** final testing/evaluation/packaging requires feature-complete modules and evidence.

### 9.2 Critical-path dependencies

`Phase 0 complete (F0.9–F0.11, commit 551ad25) → P1.3/P1.5 → P2.2/P2.4/P2.6 → P3.1–P3.5 → P5.1–P5.6 → P6.2–P6.4 → P7.3/P7.4/P7.6 → P7.8 → P8.2/P8.3/P8.6/P8.10`

### 9.3 Shared dependency gates

| Dependency | Blocks | Owner |
|---|---|---|
| Foundation completion (F0.9–F0.11) and Git baseline (F0.10) — **completed 2026-12-28** | All Phase 1 work (gate now open; Phase 1 still `NOT STARTED`) | All / Abubakari |
| Command allowlist v1 (P1.5) | P3.3, P3.4, P6.3, P7.3, P7.4 | Abubakari with team approval |
| Data collection/consent protocol (P1.6) | P4.2, P4.3, P5.2 (and any representative speaker data) | James with Daniel |
| Interface contracts (P2.2) and safety design (P2.6) | Phase 3 onward; automation/validation/adaptive work | Abubakari |
| Database design (P2.4) | P6.2, P7.6, any history/phrase persistence | Daniel |
| ML integration and confidence policy (P5.5/P5.6) | P6.4, P7.4, Phase 8 classification/system evaluation | James / Abubakari |
| Adaptive phrase storage/guard/retraining (P6.2–P6.4) | P6.6, P7.8 | Daniel / Abubakari / James |

If a dependency is blocked, the owner records it in Section 12, states what is needed, and coordinates with Abubakari. Dependent work is not started with an unsafe or scope-expanding workaround.

---

## 10. Testing Requirements

### 10.1 Test levels and locations

| Level | Location | Scope |
|---|---|---|
| Unit | `tests/unit/` | Configuration, logging, pure logic, preprocessing, metrics, validation rules, individual adapters with mocks |
| Integration | `tests/integration/` | Database initialisation/migrations, repositories, pipeline slices with fake ASR/executor, adaptive update/rollback |
| System | `tests/system/` | Entry-point launches, GUI startup/interaction offscreen, end-to-end workflow with controlled fixtures, Windows smoke checks |

### 10.2 Global quality gates

- Every behaviour change and bug fix includes tests appropriate to its level.
- The default suite runs offline on Windows using `.venv`; no microphone hardware, large model download, live automation or network access is required.
- Hardware, ASR, ML artifacts, network and automation are mocked in unit/integration tests unless a dedicated manual/real-component check is explicitly documented.
- GUI tests set `QT_QPA_PLATFORM=offscreen` before creating `QApplication`; tests close windows and restore/remove log handlers where needed.
- Tests use `tmp_path` for databases, logs and config; no test writes to the repository data directory or real `%LOCALAPPDATA%\SautiPC`.
- External resources/models are lazy-loaded and path-configurable; failure to load a model is an error state, never execution permission.
- **Safety negative tests are mandatory** for allowlist rejection, low confidence, unknown intents, malformed/injected arguments, confirmation decline/timeout/bypass, adaptive phrase privilege escalation, and rollback.
- Evaluation code must document dataset, split/consent, exact command/script and metric definitions; train/test leakage is prohibited. Metrics are computed by code, not estimated by hand.
- No test may be marked passing without executing it. Skipped tests, manual-only checks and known gaps are recorded honestly in this plan/report.
- Evidence to record per task/phase: command(s) run, result summary, report/commit path, reviewer. Phase-level completion requires team review.

### 10.3 Foundation test evidence (actual, 2026-12-28)

Command:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Result: **24 passed** on every verification run on Python 3.12.6, pytest 9.2.0, win32 (initial 3.16 s; final foundation run 4.01 s; post-initial-commit run 2.82 s; final standards/documentation verification 3.06 s).

| Area | Tests | Result |
|---|---|---|
| Config (`tests/unit/test_config.py`) | 9 | PASS |
| Core/logging/version (`tests/unit/test_core.py`) | 4 | PASS |
| DB connection/transactions (`tests/unit/test_database.py`) | 3 | PASS |
| DB initialisation/migrations (`tests/integration/test_database_initialization.py`) | 4 | PASS |
| GUI startup + 3 entry-point smoke launches (`tests/system/test_gui_startup.py`) | 4 | PASS |

Additional final verification (2026-12-28): `.\.venv\Scripts\python.exe -m compileall -q app tests main.py` → exit code 0; `pip check` → "No broken requirements found."; `.\.venv\Scripts\python.exe -m app --smoke-test` on the real Windows platform → exit code 0 with migration 1 applied and DB/log created under a temporary data directory. No test was skipped and no future-phase code was added. A real-window render check during foundation setup confirmed the layout renders correctly.

---

## 11. Current Progress

**As of:** 2026-12-28.

### 11.1 Status definitions

| Status | Meaning |
|---|---|
| `NOT STARTED` | No approved implementation work has begun. |
| `IN PROGRESS` | Work is active or evidence is being gathered; acceptance criteria are not yet fully met and/or approval is pending. |
| `BLOCKED` | Work cannot proceed until a recorded dependency/decision is resolved. |
| `COMPLETED` | Acceptance criteria are met with evidence; phase-level completion also has team review/sign-off. |

### 11.2 Phase tracker

| Phase | Status | Evidence / completed work | Remaining before phase can be `COMPLETED` |
|---|---|---|---|
| Phase 0 — Foundation Setup | **COMPLETED** (2026-12-28) | F0.1–F0.11 complete with evidence: structure, deps, config, logging, DB, GUI shell, 24 tests, real smoke launch, docs, coding standards, module guides, ADRs, `main` branch, `.idea/` untracked, initial commit `551ad25` | None — Phase 0 complete. Phase 1 is `NOT STARTED` and awaits team kickoff. |
| Phase 1 — Requirements and Literature Review | `NOT STARTED` | None | All Phase 1 tasks |
| Phase 2 — System Architecture and Design | `NOT STARTED` | None | All Phase 2 tasks; revised schedule approval |
| Phase 3 — Simulation and Proof of Concept | `NOT STARTED` | None | All Phase 3 tasks |
| Phase 4 — Speech Recognition and Language Handling | `NOT STARTED` | None | All Phase 4 tasks |
| Phase 5 — NLP and Machine Learning | `NOT STARTED` | None | All Phase 5 tasks |
| Phase 6 — Adaptive Learning | `NOT STARTED` | None | All Phase 6 tasks |
| Phase 7 — Desktop Application and Automation | `NOT STARTED` | None | All Phase 7 tasks |
| Phase 8 — Testing, Evaluation and Finalization | `NOT STARTED` | None | All Phase 8 tasks |

### 11.3 Phase 0 task evidence

| Task | Status | Evidence |
|---|---|---|
| F0.1 Workspace/environment inspection | `COMPLETED` | Initial workspace had `.idea/` (pre-existing IDE metadata, staged), `.venv/` (Python 3.12.6, `pip` only), root `main.py` (auto-generated PyCharm sample), no commits on `master`. Inspected before changes; no existing user work discarded. Global Python 3.13 also present; `.venv` uses 3.12.6. |
| F0.2 Directory structure | `COMPLETED` | Approved app/data/tests/docs/scripts structure created; placeholder `__init__.py` docstrings plus `.gitkeep` in empty tracked directories; verified via filesystem listing. |
| F0.3 Dependencies/environment | `COMPLETED` | `requirements.txt` pins `PySide6==6.12.1`; `requirements-dev.txt` adds `pytest==9.2.0`; both installed in `.venv`; `pip check` clean; no ASR/ML packages or models installed/downloaded. |
| F0.4 Config/logging | `COMPLETED` | `AppConfig`/`load_config`/`default_data_dir`/`ConfigurationError` and rotating `sautipc` logging implemented; 13 unit tests across config/logging/version pass. |
| F0.5 SQLite foundation | `COMPLETED` | `Database` sessions, migration 1 (`create_preferences`), idempotent `initialize_database`, `get_schema_version`; 7 DB unit/integration tests pass. |
| F0.6 Runnable PySide6 shell | `COMPLETED` | `app/main.py`, `app/__main__.py`, root `main.py` compatibility launcher, `MainWindow`/styles; system tests cover GUI and entry points; real Windows smoke exit 0. |
| F0.7 Test infrastructure | `COMPLETED` | `pytest.ini`, 24 tests across unit/integration/system; full runs **24 passed** on 2026-12-28 (3.16 s initial; 4.01 s final foundation verification; 3.06 s final standards verification). |
| F0.8 Baseline docs | `COMPLETED` | `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `AGENTS.md`, `PROJECT_PLAN.md` written with required sections and implemented-vs-proposed clarity; accepted under team agreement 2026-12-28. |
| F0.9 Team agreement & approval | `COMPLETED` | Team agreed to proceed with the recommended foundation decisions and authorized finalization without waiting for individual administrative approvals; recorded in Section 15 and change history on 2026-12-28. |
| F0.10 Git baseline | `COMPLETED` | Branch `main`; `.idea/` removed from index while all local files preserved; staged diff reviewed (42 files, no forbidden paths); initial commit `551ad25` — `chore: establish SautiPC project foundation`; post-commit status clean, 24 tests passed (2.82 s), real smoke exit 0. |
| F0.11 Standards, module guides & ADRs | `COMPLETED` | Mandatory standards in `CONTRIBUTING.md` §6 and `AGENTS.md`; WHY comments/docstrings in code; `ARCHITECTURE.md` §15 teaching guides for all major modules; `docs/decisions/` index + ADRs 0001–0005; README/plan updated. Final verification: `compileall` exit 0, 24 passed (3.06 s), `pip check` clean, real smoke exit 0. |

### 11.4 What is implemented vs deliberately absent

- **Implemented and tested:** central config/env overrides; rotating local logging; SQLite connection/session/migrations; PySide6 window showing real runtime facts; three entry points; `--smoke-test`; initial pytest suite; foundation docs; mandatory coding/documentation standards; module teaching guides; ADRs 0001–0005; clean Git baseline on `main` with `.idea/` untracked/preserved locally.
- **Deliberately absent (do not claim as working):** microphone capture, ASR, audio processing, NLP preprocessing, dataset/ML training/classification, adaptive phrases/retraining, command allowlist/validator/confirmation, Windows automation, preferences/history features, full GUI. `app/audio`, `app/speech`, `app/nlp`, `app/ml`, `app/automation`, `app/adaptive` contain docstrings only.

### 11.5 Phase 0 completion record

Phase 0 — Foundation Setup was completed on **2026-12-28**. Evidence:

1. **F0.9:** Team agreed to the recommended foundation decisions and authorized finalization; agreement recorded in Section 15 (no individual signature was forged).
2. **F0.10:** Default branch set to `main`; `.idea/` excluded from Git tracking while all local IDE files were preserved; staged diff reviewed; initial commit `551ad25` (`chore: establish SautiPC project foundation`) created and verified; post-commit tests/smoke passed.
3. **F0.11:** Mandatory readable/educational code standards, WHY-comment guidance, module teaching guides and ADRs added; final `compileall`, 24-test pytest run, `pip check` and real Windows smoke test passed.
4. **Next steps:** Phase 1 — Requirements and Literature Review is **NOT STARTED**. When the team begins it, select the Phase 1 tasks, update their status from `NOT STARTED`, and follow the approved workflow. No future-phase functionality was implemented during Phase 0 finalization.

---

## 12. Blockers and Risks

| ID | Type | Description | Impact | Mitigation / owner | Status |
|---|---|---|---|---|---|
| B-01 | Blocker | Foundation review/approval (F0.9) not yet completed | Phase 0 cannot be marked `COMPLETED`; Phase 1 gate waits on approval | **Resolved 2026-12-28:** team agreed to recommended foundation decisions and authorized finalization; recorded in Section 15; All / Abubakari | RESOLVED |
| B-02 | Blocker | Git baseline decisions pending: pre-existing `.idea/` files are staged, branch is `master` with no commits | No clean initial history; risk of accidentally tracking IDE files; F0.10 blocked | **Resolved 2026-12-28:** branch set to `main`, `.idea/` untracked while preserved locally, `.gitignore` verified, staged diff reviewed, initial commit `551ad25` created and verified; Abubakari / Daniel | RESOLVED |
| R-01 | Risk (High) | Swahili/Tanzanian accent and code-switched ASR accuracy is unproven | Misrecognition, poor usability, wrong command candidates | Do not assume accuracy; representative-speaker evaluation (P4.2–P4.4); confidence thresholds/rejection; feedback; James/Abubakari | OPEN |
| R-02 | Risk (High) | Misclassification or unsafe execution / false triggers | Unintended desktop actions | Allowlist, validator, confidence thresholds, confirmations, fixed adapters, push-to-talk, mandatory negative tests; Abubakari/Daniel | OPEN (controls designed; not implemented) |
| R-03 | Risk (High) | ASR model size, download, licensing and offline packaging constraints | Slow setup, large artifacts, demo failure without network | Compare Faster-Whisper/Whisper in Phase 4; lazy loading; local configurable model path; no downloads at foundation; explicit approval; Abubakari/James | OPEN |
| R-04 | Risk (Medium) | Windows automation fragility (focus, permissions, display scaling, app versions) | Command failures or inconsistent behaviour | Restrict allowlist; fixed adapters with timeouts/clear errors; test on target environment; prefer safe subprocess; Abubakari/Daniel | OPEN |
| R-05 | Risk (Medium) | Microphone availability, permissions, device selection and background noise | Capture failures or poor ASR accuracy | Push-to-talk, device selection, error states/retry, Phase 4 audio improvements; Daniel/Abubakari | OPEN |
| R-06 | Risk (Medium) | Dataset bias, small/limited speaker sample, privacy/consent | Metrics not representative; ethical/privacy issues | Representative recruitment, informed consent, anonymisation, speaker-disjoint splits, no raw data in Git, documented limitations; James/Daniel | OPEN |
| R-07 | Risk (Medium) | Schedule gap: historical Phase 2 presentation date (14 Dec 2026) has passed while Phase 2 is NOT STARTED | Pressure to skip design/evidence or invent deadlines | Treat 14 Dec 2026 as historical only; foundation team agreement recorded 2026-12-28; revised Phase 2 schedule still to be approved at P2.8; track honestly; All/Abubakari | OPEN |
| R-08 | Risk (Medium) | Limited member availability / scope creep | Delays, unfinished tasks, inconsistent quality | Phase gates, explicit task ownership, small branches, MVP scope, proactive blocker reporting; Abubakari coordinates | OPEN |
| R-09 | Risk (Low) | Python/tooling drift (Python 3.13 also installed; future PySide6/pytest updates) | Environment mismatch or hidden breakage | Always use `.venv` Python 3.12.6; pinned requirements; re-verify upgrades; document changes; Abubakari | OPEN |
| R-10 | Risk (Low) | Accidental tracking of IDE/venv/runtime data/models | Bloated or unclean repository | **Mitigated 2026-12-28:** `.gitignore` covers IDE/venv/cache/DB/log/dataset/model artifacts; `.idea/` untracked and verified absent from index; staged diff reviewed; continue checking before commits; Daniel/Abubakari | RESOLVED (monitor on future commits) |
| R-11 | Risk (Medium) | Readability/documentation drift as speech, ML, GUI and automation code grows more complex | Future students/team members struggle to understand or safely modify critical logic | Mandatory standards in `CONTRIBUTING.md` §6 and `AGENTS.md`; WHY comments/docstrings; `ARCHITECTURE.md` §15 module guides; ADRs in `docs/decisions/`; review checklist; All (Daniel documentation lead) | OPEN |

---

## 13. Technical Decisions and Change History

### 13.1 Technical decisions

| ID | Date | Decision | Rationale and alternatives considered | Status / approval | Owner |
|---|---|---|---|---|---|
| TD-001 | 2026-12-28 | Adopt approved package layout (`app/` domain packages, tiered `tests/`, `docs/`, `scripts/`, `data/` placeholders) | Matches required scalable structure and separates concerns; a flatter single-file layout was rejected for maintainability. Placeholder packages carry docstrings only. | Accepted (team agreement 2026-12-28); implemented & tested; [ADR 0001](docs/decisions/0001-layered-foundation-and-entry-points.md) | Abubakari |
| TD-002 | 2026-12-28 | Immutable `AppConfig` with env overrides (`SAUTIPC_DATA_DIR`, `SAUTIPC_LOG_LEVEL`); default Windows `%LOCALAPPDATA%\SautiPC`, fallback `~/.local/share/SautiPC` | Testable central config without adding `platformdirs`; local-first default; invalid log levels rejected early. | Accepted (team agreement 2026-12-28); implemented & tested; [ADR 0002](docs/decisions/0002-configuration-and-logging.md) | Abubakari |
| TD-003 | 2026-12-28 | SQLite via standard-library `sqlite3`: `Database.session`, foreign keys on, busy timeout 5 s, ordered migrations; migration 1 creates `preferences` only | No ORM dependency; transactional/idempotent initialisation; domain schema deliberately deferred to Phase 2 database design (P2.4) so later features are not pre-empted. | Accepted (team agreement 2026-12-28); implemented & tested; domain schema remains Phase 2 P2.4; [ADR 0003](docs/decisions/0003-sqlite-connection-and-migrations.md) | Abubakari |
| TD-004 | 2026-12-28 | Pin `PySide6==6.12.1` on Python 3.12.6 | Current available version at setup; verified offscreen tests and real Windows startup; pinning avoids unreviewed upgrades. Any upgrade requires re-verification. | Accepted (team agreement 2026-12-28); implemented & verified; [ADR 0004](docs/decisions/0004-pyside6-shell-and-startup-verification.md) | Daniel |
| TD-005 | 2026-12-28 | Use `pytest==9.2.0` in `requirements-dev.txt`; `pytest.ini` with `pythonpath = .`; offscreen GUI test plus `--smoke-test` entry-point subprocess tests | Keeps runtime requirements clean; enables repeatable headless GUI checks and real startup verification without adding `pytest-qt`. | Accepted (team agreement 2026-12-28); implemented & verified; [ADR 0004](docs/decisions/0004-pyside6-shell-and-startup-verification.md) | Daniel |
| TD-006 | 2026-12-28 | Logging via standard library under `sautipc` hierarchy; stderr console + rotating UTF-8 file (1 MiB × 3 backups) | Adequate local diagnostics without external logging dependency; dedicated logger avoids third-party noise and is cleanly reconfigurable in tests. | Accepted (team agreement 2026-12-28); implemented & tested; [ADR 0002](docs/decisions/0002-configuration-and-logging.md) | Abubakari |
| TD-007 | 2026-12-28 | Keep approved technology stack unchanged; install only foundation dependencies; TF-IDF + Logistic Regression/Linear SVM remain initial classifier candidates | Avoids large downloads/unrelated tools at foundation; ASR engine and ML specifics are evaluated in Phases 4–5 with compatibility notes. | Accepted as approved stack baseline; phase-specific selections pending | All / Abubakari |
| TD-008 | 2026-12-28 | Replace root PyCharm sample `main.py` with thin compatibility launcher calling `app.main.main` | Original file identified as auto-generated sample with no project behaviour; keeps `python main.py` working alongside `python -m app` without duplicating bootstrap logic. | Accepted (team agreement 2026-12-28); implemented; [ADR 0001](docs/decisions/0001-layered-foundation-and-entry-points.md) | Daniel |
| TD-009 | 2026-12-28 | `.gitignore` excludes `.venv/`, `.idea/`, runtime DB/journal/log files, caches, and contents of `data/datasets`/`data/models` while keeping `.gitkeep` placeholders | Protects repository from local/large artifacts and keeps local runtime data outside Git. `.idea/` was untracked with `--cached` so local IDE files were preserved. | Accepted & applied (team agreement 2026-12-28); `.idea/` untracked, no forbidden paths tracked; [ADR 0005](docs/decisions/0005-repository-hygiene-and-branching.md) | Abubakari |
| TD-010 | 2026-12-28 | Default branch is `main`; `.idea/` untracked while local files preserved; initial commit `551ad25` with message `chore: establish SautiPC project foundation` created after staged-diff review; follow-up standards/documentation commit on `main` | Clean, shareable starting history without machine-specific IDE files; satisfies F0.10 and avoids delaying progress for administrative approvals. | Accepted & implemented (2026-12-28); branch/commit/status verified; [ADR 0005](docs/decisions/0005-repository-hygiene-and-branching.md) | Abubakari / All |
| TD-011 | 2026-12-28 | Push-to-talk is the initial interaction model; no always-listening | Limits accidental capture, privacy exposure and false triggers; aligns with safety requirements. | Approved design constraint; implementation pending | All |
| TD-012 | 2026-12-28 | Adopt mandatory educational code-quality and documentation standards: readable Python, WHY comments/docstrings, 8-point module guides in `ARCHITECTURE.md` §15, ADRs in `docs/decisions/`, honest `PROJECT_PLAN.md` status updates, and required agent handoff summaries with actual test results | SautiPC is a collaborative educational project; team members must understand and review their own and adjacent components. Informal style guidance or documentation-only checklists were rejected as too easy to ignore; standards are embedded in `CONTRIBUTING.md`, `AGENTS.md`, module guides and ADRs and enforced through review. | Accepted & implemented (team agreement 2026-12-28); reviewed via F0.11 evidence | All (Daniel documentation lead; Abubakari review) |
| TD-013 | 2026-12-28 | Establish a GitHub pull-request collaboration workflow: `main` for stable reviewed code; `feature/`, `fix/`, `docs/`, `test/` task branches; reviewed PRs with at least one teammate approval; PR/issue templates; branch synchronization by merging `origin/main` without force-pushing shared history; role-based review responsibilities | Protects stable code and teaches review/ownership across the whole team. Direct pushes to `main` were rejected because they bypass review and risk safety-critical regressions; full GitFlow branches were rejected as excessive overhead for a three-member academic project. GitHub main-branch protection requires manual repository-owner configuration because GitHub CLI/auth was not available in the setup environment. | Accepted via team task direction 2026-12-28; docs/templates/ADR 0006 implemented; GitHub branch protection pending manual configuration | All (Abubakari coordination) |

### 13.2 Change history

| Date | Change | Reason / evidence | Approval status |
|---|---|---|---|
| 2026-12-28 | Inspected workspace: pre-existing `.idea/`, `.venv/` (only pip), PyCharm sample root `main.py`, Git branch `master` with no commits | Establish baseline and avoid overwriting existing work | Recorded |
| 2026-12-28 | Created approved directory skeleton, package placeholders and `.gitkeep` files | Foundation structure (F0.2) | Implemented |
| 2026-12-28 | Added `requirements.txt`, `requirements-dev.txt`; installed PySide6 6.12.1 and pytest 9.2.0 in `.venv` | Minimal runnable GUI + test foundation; no large models (F0.3) | Verified (`pip check` clean) |
| 2026-12-28 | Added `app/core/config.py`, `app/core/logging.py` | Central config/logging (F0.4) | Verified by tests |
| 2026-12-28 | Added SQLite `Database`, migration 1 `create_preferences`, `initialize_database` | DB foundation (F0.5) | Verified by unit/integration tests |
| 2026-12-28 | Added PySide6 shell, styles, `app/main.py`, `app/__main__.py`, root launcher | Runnable foundation (F0.6) | Verified by tests + real smoke launch |
| 2026-12-28 | Added `pytest.ini` and 24 tests; replaced sample root `main.py` with launcher | Test infrastructure + entry points (F0.6/F0.7) | Verified: 24 passed (3.16 s initial; 4.01 s final) |
| 2026-12-28 | Added `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `AGENTS.md`, `PROJECT_PLAN.md` | Documentation baseline and single source of truth (F0.8) | Author check complete; accepted under team agreement 2026-12-28 |
| 2026-12-28 | Team agreed to recommended foundation decisions and authorized finalization without waiting for individual administrative approvals | F0.9; recorded in Section 15; no administrative delay | Accepted |
| 2026-12-28 | Set branch to `main`; untracked `.idea/` preserving local files; reviewed staged diff (42 files, no forbidden paths); created initial commit `551ad25` — `chore: establish SautiPC project foundation` | Clean Git baseline (F0.10); [ADR 0005](docs/decisions/0005-repository-hygiene-and-branching.md) | Verified: branch `main`, commit `551ad25`, clean post-commit status, 24 tests passed (2.82 s), real smoke exit 0 |
| 2026-12-28 | Added mandatory code-quality/documentation standards, WHY comments/docstrings, `ARCHITECTURE.md` §15 module guides, ADR index + ADRs 0001–0005, updated README/AGENTS/CONTRIBUTING | Team-wide readability, teaching and ownership standards (F0.11); TD-012; ADRs 0001–0005 | Verified: `compileall` exit 0, 24 tests passed (3.06 s), `pip check` clean, real smoke exit 0 |
| 2026-12-28 | Marked Phase 0 `COMPLETED` and F0.9–F0.11 complete; Phases 1–8 remain `NOT STARTED` | Foundation exit conditions evidenced; team agreement recorded in Section 15; milestone recorded in Section 14 | Completed |
| 2026-12-28 | Established GitHub collaboration workflow: branching/PR workflow, review responsibilities, PR and issue templates, `main` protection expectations, ADR 0006, and README/AGENTS/CONTRIBUTING updates | Team collaboration standards (TD-013); no application code or implementation phase status changed; Phases 1–8 remain `NOT STARTED` | Documented on `docs/github-collaboration-workflow`; GitHub branch protection manual configuration pending |

---

## 14. Completed Milestones

**Phase 0 — Foundation Setup is formally `COMPLETED` (2026-12-28).** Phases 1–8 remain `NOT STARTED`.

| Milestone | Date | Evidence | Status |
|---|---|---|---|
| Workspace and environment baseline inspection | 2026-12-28 | Section 11.3 (F0.1); Section 13.2 | COMPLETED foundation work item |
| Foundation implementation and automated verification | 2026-12-28 | 24 tests passed across initial/final runs; `compileall` exit 0; `pip check` clean; real Windows `--smoke-test` exit 0; DB/log created; F0.1–F0.8 evidenced | COMPLETED |
| Foundation Setup phase completion | 2026-12-28 | F0.9 team agreement recorded (Section 15); F0.10 branch `main`, `.idea/` untracked with local files preserved, staged diff reviewed, initial commit `551ad25` — `chore: establish SautiPC project foundation`; F0.11 standards/module guides/ADRs; final verification: `compileall` exit 0, 24 passed (3.06 s), `pip check` clean, real smoke exit 0 | **COMPLETED** |
| Team code-quality/documentation standards baseline | 2026-12-28 | `CONTRIBUTING.md` §6, `AGENTS.md`, `ARCHITECTURE.md` §15 module guides, `docs/decisions/README.md` + ADRs 0001–0005, README updated; WHY comments/docstrings in foundation code | COMPLETED (part of F0.11) |
| Phase 2 presentation milestone | **2026-12-14 (historical)** | Pre-existing schedule reference; preserved as historical information | Historical record only — date has passed as of 2026-12-28; Phase 2 is `NOT STARTED`; not a future deadline; completion unconfirmed; team to agree revised schedule at P2.8 (R-07) |

---

## 15. Foundation Approval and Decision Record

**Recorded team agreement (2026-12-28):** The team agreed to proceed with the recommended foundation decisions and authorized finalization without waiting for individual administrative approvals. This record reflects that team decision; no handwritten signature was forged. Members may add a personal confirmation later without changing the accepted decisions.

| Member | Role | Agreement recorded | Personal confirmation (optional) |
|---|---|---|---|
| Abubakari Sued | Technical Lead and Core System Engineer | Team agreement 2026-12-28: proceed with recommended foundation decisions and finalize foundation | |
| James Mwanjotile | Machine Learning and Data Engineering | Team agreement 2026-12-28: proceed with recommended foundation decisions and finalize foundation | |
| Daniel Emmanuel | Application Engineering and Testing | Team agreement 2026-12-28: proceed with recommended foundation decisions and finalize foundation | |

**Foundation decisions accepted (team agreement 2026-12-28):**

- Layered package structure, thin entry points, the GUI/validator/automation safety boundary, and push-to-talk as the initial interaction model (TD-001, TD-008, TD-011; ADR 0001).
- Local configuration defaults/env overrides and standard-library rotating logging (TD-002, TD-006; ADR 0002).
- Standard-library SQLite connection/session/migration foundation; domain schema deferred to Phase 2 (TD-003; ADR 0003).
- Pinned `PySide6==6.12.1`, `pytest==9.2.0`, offscreen GUI tests and `--smoke-test` (TD-004, TD-005; ADR 0004).
- Mandatory educational code-quality/documentation standards, module guides and ADRs (TD-012).
- Repository hygiene and `main` branch baseline (TD-009, TD-010; ADR 0005).

**Git baseline decision (F0.10):**

- Track `.idea/`? **No** — removed from Git index with `git rm -r --cached -f .idea`; all six local IDE files remain on disk.
- Default branch: **`main`**.
- Initial commit: **`551ad25`** — `chore: establish SautiPC project foundation` (42 files reviewed; no `.idea/`, `.venv/`, caches, databases, logs, datasets or models staged).
- Follow-up commit: standards/documentation update on `main` (code-quality standards, module guides, ADRs, plan closure).

**Foundation status:** **COMPLETED** on 2026-12-28 (F0.1–F0.11). Phase 1 — Requirements and Literature Review remains **NOT STARTED**.
