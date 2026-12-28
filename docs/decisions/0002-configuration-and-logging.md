# ADR 0002: Local Configuration and Standard-Library Logging

- **Status:** Accepted
- **Date:** 2026-12-28
- **Owner:** Abubakari Sued, reviewed by the team
- **Related plan items:** F0.3, F0.4, TD-002, TD-006

## Problem / context

SautiPC needs predictable local locations for its SQLite database and logs, while still allowing developers and automated tests to run without touching the user's real application data. The foundation also needs useful diagnostics for later microphone, speech, ML and automation failures, without adding avoidable dependencies.

Specific concerns:

- Windows default data location should be under the user's local application data, not inside the repository.
- Tests must be able to redirect data to a temporary directory.
- Invalid settings should fail early with a clear message rather than causing confusing behaviour later.
- Repeated logging configuration (especially in tests) must not duplicate lines or leave old log files locked on Windows.

## Alternatives considered

1. **Hard-coded paths and `print()` statements.** Simplest, but not testable, pollutes stdout, and gives no persistent diagnostics.
2. **Third-party configuration/logging libraries** (for example `pydantic-settings`, `python-dotenv`, `loguru`, `platformdirs`). Useful in larger projects, but adds packages before the team needs them and hides behaviour students would otherwise learn from the standard library.
3. **Immutable `AppConfig` + environment overrides + standard-library `logging` (selected).**

## Selected approach

### Configuration (`app/core/config.py`)

- `AppConfig` is a frozen dataclass holding the data directory and normalised log level.
- Paths are derived consistently:
  - database: `<data_dir>/sautipc.db`
  - logs: `<data_dir>/logs/sautipc.log`
- `load_config()` precedence:
  1. explicit `data_dir` argument (used by tests and embedding code);
  2. `SAUTIPC_DATA_DIR` environment variable;
  3. default: `%LOCALAPPDATA%\SautiPC` on Windows when available, otherwise `~/.local/share/SautiPC`.
- `SAUTIPC_LOG_LEVEL` overrides the default `INFO`; accepted levels are `CRITICAL`, `ERROR`, `WARNING`, `INFO`, `DEBUG`. Invalid values raise `ConfigurationError`.
- `ensure_directories()` creates the data and log directories explicitly.

### Logging (`app/core/logging.py`)

- All application loggers live under the dedicated `sautipc` logger hierarchy via `get_logger(__name__)`.
- `configure_logging()`:
  - sets the configured level;
  - disables propagation to the root logger so third-party logging setup does not duplicate application lines;
  - closes and replaces previous `sautipc` handlers before adding new ones;
  - writes formatted messages to `stderr` (console) and a rotating UTF-8 file (`1 MiB`, three backups).
- Console output uses `stderr` so scripts can use `stdout` for explicit output.

## Reason for selection

- **No extra dependencies:** the standard library covers the foundation's needs.
- **Test isolation:** passing an environment mapping or `tmp_path` gives deterministic tests without modifying a developer's real data.
- **User-local defaults:** the application avoids writing runtime state into the repository.
- **Clear failure:** invalid log levels are rejected before a logger or database is created.
- **Readable logs:** rotating files bound disk usage and stderr output keeps stdout clean.

## Consequences and trade-offs

- Configuration validation and formatting are maintained by the project rather than a library; there are few settings so this is manageable.
- The default location logic is small but platform-specific; tests cover both the Windows `LOCALAPPDATA` path and the fallback.
- Changing log level requires reading configuration at startup (`SAUTIPC_LOG_LEVEL`); runtime settings UI is not implemented yet.
- Rotating handlers keep at most one active file plus three backups; older diagnostic history is intentionally discarded.
- `configure_logging()` deliberately owns the `sautipc` logger handlers. Other libraries' loggers are not configured by it.

## Verification / references

- Implemented files: `app/core/config.py`, `app/core/logging.py`.
- Tests: `tests/unit/test_config.py` (9 tests), `tests/unit/test_core.py` (4 tests).
- Architecture: `ARCHITECTURE.md` sections 5 and module guides.
- Plan: `PROJECT_PLAN.md` Section 13 (TD-002, TD-006).
