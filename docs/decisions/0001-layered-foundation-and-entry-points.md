# ADR 0001: Layered Foundation and Thin Entry Points

- **Status:** Accepted
- **Date:** 2026-12-28
- **Owner:** Abubakari Sued (Technical Lead), reviewed by the team
- **Related plan items:** F0.2, F0.6, TD-001, TD-008, TD-011

## Problem / context

SautiPC is starting as a team project that will grow from a simple desktop shell into a system with audio capture, speech recognition, NLP/ML classification, safety validation, Windows automation, adaptive learning and persistence. The foundation must:

- give each concern a clear home so three members can work without stepping on each other;
- keep lesson-friendly code that students can read and explain;
- make a future safety boundary between the GUI, model predictions and Windows execution obvious;
- avoid implementing future-phase features before their requirements and design are approved.

The repository also contained an auto-generated PyCharm sample `main.py`, which had no project purpose.

## Alternatives considered

1. **Single-file or flat script application.** Put startup, database and GUI code in one `main.py` and split later.
   - Simple at first, but becomes hard to test and review, and encourages mixing GUI code with persistence/automation logic.
2. **Full controller/service architecture now.** Build controllers, dependency-injection containers and interfaces for every future component immediately.
   - More structure than the foundation needs and creates empty abstractions that are hard for beginners to follow.
3. **Layered domain packages with a thin entry point (selected).** Use a small `app/` package tree, implement only foundation services, and leave future modules as documented placeholders.

## Selected approach

- Create the approved package layout: `app/core`, `app/database`, `app/gui`, `app/audio`, `app/speech`, `app/nlp`, `app/ml`, `app/automation`, `app/adaptive`, `app/utils`.
- Keep entry points thin:
  - `app/__main__.py` supports `python -m app`.
  - `app/main.py` contains bootstrap and CLI handling.
  - root `main.py` is a compatibility launcher that calls `app.main.main`.
- Implement only foundation services: configuration, logging, SQLite connection/migrations and the PySide6 startup window.
- Future-phase packages contain a short docstring stating their planned responsibility and explicitly say no behaviour is implemented yet.
- Record the safety boundary in `ARCHITECTURE.md`: the GUI never executes Windows operations directly; a future validator is the only component allowed to produce an approved command for the executor.
- Keep push-to-talk as the stated initial interaction model so audio capture is never designed as always-listening.

## Reason for selection

- **Readability and ownership:** each package has one understandable purpose, matching the team roles (core/architecture, ML/data, GUI/testing).
- **Safety:** separation makes it harder to accidentally connect a GUI button or raw transcript directly to Windows automation.
- **Testability:** config, database and GUI can be tested independently without loading future speech/ML dependencies.
- **Restraint:** implementing only proven foundation pieces avoids speculative abstractions and respects the phase plan.

## Consequences and trade-offs

- There are several small packages/files rather than one simple script; navigation requires the module guides in `ARCHITECTURE.md`.
- Placeholder packages may look “empty”; their docstrings and the architecture status legend explain that this is intentional.
- A future orchestrator/controller layer will still be needed (Phase 2/7). The current structure leaves room for it in `app/core` or a dedicated service module without committing to details yet.
- Replacing the root sample `main.py` keeps `python main.py` working while avoiding duplicated bootstrap logic. The original auto-generated sample behaviour was intentionally discarded after inspection.
- Reviewers must enforce the boundary rules as features are added; the architecture alone cannot prevent a direct GUI-to-automation call.

## Verification / references

- Implemented files: `app/main.py`, `app/__main__.py`, root `main.py`, `app/gui/main_window.py`.
- Architecture: `ARCHITECTURE.md` sections 2–8 and module guides.
- Tests: `tests/system/test_gui_startup.py` covers all three entry points.
- Plan: `PROJECT_PLAN.md` Phase 0 tasks F0.2/F0.6 and Section 13.
