# ADR 0003: SQLite Connection Foundation and Versioned Migrations

- **Status:** Accepted
- **Date:** 2026-12-28
- **Owner:** Abubakari Sued (foundation), database design later owned by Daniel Emmanuel
- **Related plan items:** F0.5, TD-003; future P2.4, P6.2, P7.6

## Problem / context

SautiPC will store local preferences, command history and alternative phrases. It needs a database foundation that:

- works locally with no server or additional service;
- is easy for students to inspect and understand;
- enforces the same setup rules (foreign keys, row access, timeouts) on every connection;
- can safely create or upgrade a database at application startup without losing existing data;
- does not pre-empt the Phase 2 database design for history and adaptive-phrase tables.

## Alternatives considered

1. **ORM such as SQLAlchemy.** Reduces boilerplate for large schemas and migrations, but adds a dependency and hides SQL/connection behaviour that the foundation is meant to teach. Not needed for the current single-table foundation.
2. **Direct `sqlite3` calls with no migration mechanism.** Quick for a prototype, but every schema change would require manually altering user databases and risks inconsistent local state.
3. **Standard-library `sqlite3` with a `Database` connection/session wrapper and ordered in-code migrations (selected).**

## Selected approach

- Use Python's built-in `sqlite3`; no ORM or migration framework dependency.
- `Database` owns the path and creates configured connections:
  - parent directories are created if missing;
  - `timeout=5.0` seconds and `PRAGMA busy_timeout=5000`;
  - `row_factory = sqlite3.Row` so results can be read by column name;
  - `PRAGMA foreign_keys = ON` on every connection because SQLite disables enforcement by default.
- `Database.session()` is a context manager:
  - commits when the block succeeds;
  - rolls back on any exception (including interruption);
  - always closes the connection.
- `initialize_database()`:
  - creates `schema_migrations(version PRIMARY KEY, name, applied_at)` with `IF NOT EXISTS`;
  - applies pending migrations in ascending version order;
  - inserts each migration version in the same transaction as its SQL statements;
  - is idempotent on repeated startups and preserves existing data.
- Migration 1 (`create_preferences`) creates only `preferences(key, value, updated_at)` as foundation key-value storage.
- Domain tables for command history, alternative phrases and optional model metadata are deliberately deferred to the Phase 2 database design (P2.4) and will be added as new numbered migrations.

## Reason for selection

- **Understandable and local:** standard-library SQLite needs no service and keeps SQL visible.
- **Data safety:** transactions and version tracking make startup initialisation predictable and reversible on failure.
- **Testability:** temporary file databases make unit/integration tests fast and isolated.
- **No premature modelling:** creating domain tables before requirements/architecture review would lock in unreviewed decisions.

## Consequences and trade-offs

- Future schema changes require manual SQL migrations; the rule is to **never edit an applied migration**, only append a new numbered one.
- There is no built-in auto-generation or schema-diff tooling; migration tests must be written carefully.
- `Database.session()` commits at block exit; code that needs finer transaction control must be designed deliberately.
- The foundation `preferences` table is not yet exposed through a repository or UI. No preferences are written by the running shell.
- SQLite is a local single-machine database; concurrent multi-process writes are limited (the busy timeout helps short overlaps, not heavy contention).
- Connection-time PRAGMA settings are repeated per connection by design; this is correct for SQLite and should not be “optimised” into a module-level connection.

## Verification / references

- Implemented files: `app/database/connection.py`, `migrations.py`, `init.py`, `__init__.py`.
- Tests:
  - `tests/unit/test_database.py` — connection configuration, commit, rollback/close (3 tests).
  - `tests/integration/test_database_initialization.py` — baseline schema, idempotent re-run/data preservation, fresh connections, uninitialised version (4 tests).
- Architecture: `ARCHITECTURE.md` Section 9 and database module guide.
- Plan: `PROJECT_PLAN.md` Phase 2 task P2.4, Phase 0 task F0.5, TD-003.
