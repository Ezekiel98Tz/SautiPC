# ADR 0005: Repository Hygiene, Default Branch and `.idea/` Handling

- **Status:** Accepted
- **Date:** 2026-12-28
- **Owner:** Abubakari Sued with Daniel Emmanuel, agreed by the team
- **Related plan items:** F0.10, TD-009, TD-010

## Problem / context

When the project was inspected, the Git repository had:

- no commits yet, with the initial branch named `master`;
- five `.idea/` IDE metadata files already staged in the index (with two also modified in the working tree);
- a `.venv/` virtual environment, local IDE settings and no `.gitignore`.

Committing this state would track machine-specific IDE files and start the project on an unagreed branch name. Deleting `.idea/` would remove the team's local PyCharm configuration, while simply adding a `.gitignore` entry would not remove already-staged files from the index.

## Alternatives considered

1. **Track `.idea/` in Git.** Shared IDE settings can help consistency, but `workspace.xml`, module paths and SDK names change per machine and create noisy merge conflicts.
2. **Delete `.idea/` from disk.** Cleans the working folder, but destroys local IDE configuration unnecessarily and violates the principle of not deleting existing project files during setup.
3. **Keep `.idea/` staged while adding it to `.gitignore`.** Confusing: tracked files ignore `.gitignore`, so IDE files would still be committed and continue changing.
4. **Use `main`, untrack `.idea/` from the index while preserving local files, and ignore machine/runtime artifacts (selected).**

## Selected approach

- Default branch: **`main`**.
- Remove `.idea/` from Git tracking with `git rm -r --cached -f .idea`; the local IDE files remain on disk unchanged.
- `.gitignore` excludes:
  - Python caches/packaging output (`__pycache__/`, `*.pyc`, build/dist, egg-info);
  - virtual environments (`.venv/`, `venv/`, `env/`);
  - test/tool caches (`.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/`, coverage output);
  - IDE/editor files (`.idea/`, `.vscode/`, swap files);
  - OS files (`.DS_Store`, `Thumbs.db`, `Desktop.ini`);
  - runtime database files and journals (`*.db`, `*.db-journal`, `*.db-wal`, `*.db-shm`), logs (`*.log`);
  - contents of `data/datasets/` and `data/models/`, keeping their `.gitkeep` placeholders only.
- Stage and review the complete foundation diff, check that no forbidden paths are tracked, then create the initial commit:
  - `chore: establish SautiPC project foundation` (commit `551ad25`).
- Follow-up documentation, standards and module guides are committed separately on `main` so the initial foundation commit stays a clear baseline.
- Commit messages follow Conventional Commits; branches follow the scheme in `CONTRIBUTING.md`.

## Reason for selection

- **Clean shareable history:** teammates and markers see source, tests and docs, not one developer's machine configuration.
- **Safety:** `--cached` removes only the index entries; local PyCharm setup is preserved.
- **Correctness:** removing the index entries is necessary because `.gitignore` alone does not untrack files.
- **Clear starting point:** `main` is the agreed modern default and the first commit is easy to identify and verify.

## Consequences and trade-offs

- New clones start without `.idea/`; each member's IDE generates its own local configuration.
- If the team later decides to share specific IDE files (for example a curated code style), those files must be un-ignored and added deliberately through a new decision.
- Large datasets/models and runtime databases must be shared via separate, approved storage, never committed directly.
- History is two commits rather than one so foundation code and later standards/documentation changes can be reviewed separately.
- `.gitignore` does not protect against secrets pasted into source or docs; members still review diffs before committing.

## Verification / references

- Git checks performed after finalization:
  - `git branch --show-current` → `main`;
  - `git log --oneline -1` → initial foundation commit subject;
  - `git ls-files .idea` → empty (not tracked);
  - `.idea/` files still present on disk;
  - no `.venv/`, caches, database/log files, datasets or models staged/tracked;
  - `git status` clean after final commit.
- Policy files: `.gitignore`, `CONTRIBUTING.md` (Git workflow/branch/commit conventions).
- Plan: `PROJECT_PLAN.md` F0.10, TD-009, TD-010.
