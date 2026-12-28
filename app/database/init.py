"""Database initialisation and migration runner for SautiPC."""

from __future__ import annotations

from pathlib import Path

from app.core.logging import get_logger
from app.database.connection import Database
from app.database.migrations import MIGRATIONS

logger = get_logger(__name__)

_SCHEMA_MIGRATIONS_SQL = """
CREATE TABLE IF NOT EXISTS schema_migrations (
    version INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    applied_at TEXT NOT NULL
        DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
)
"""


def _as_database(database: Database | str | Path) -> Database:
    return database if isinstance(database, Database) else Database(database)


def get_schema_version(database: Database | str | Path) -> int:
    """Return the highest applied migration version, or ``0`` if uninitialised."""

    db = _as_database(database)
    with db.session() as connection:
        table_exists = connection.execute(
            "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'schema_migrations'"
        ).fetchone()
        if table_exists is None:
            return 0

        row = connection.execute(
            "SELECT COALESCE(MAX(version), 0) AS version FROM schema_migrations"
        ).fetchone()
        return int(row["version"])


def initialize_database(database: Database | str | Path) -> int:
    """Create or migrate the SQLite database and return its schema version.

    Initialisation is idempotent: already-applied migrations are skipped and
    existing data is preserved. Each migration runs inside the session
    transaction, so a failure rolls back the migration and its version record.
    """

    db = _as_database(database)
    with db.session() as connection:
        # The tracking table is created with IF NOT EXISTS so initialisation is
        # safe to run on every application startup.
        connection.execute(_SCHEMA_MIGRATIONS_SQL)
        applied_versions = {
            int(row["version"])
            for row in connection.execute("SELECT version FROM schema_migrations").fetchall()
        }

        # Sort explicitly so a newly added migration always builds on the
        # previous schema version, regardless of declaration order in the file.
        for migration in sorted(MIGRATIONS, key=lambda item: item.version):
            if migration.version in applied_versions:
                continue

            logger.info("Applying database migration %d (%s)", migration.version, migration.name)
            for statement in migration.statements:
                connection.execute(statement)
            connection.execute(
                "INSERT INTO schema_migrations (version, name) VALUES (?, ?)",
                (migration.version, migration.name),
            )

        row = connection.execute(
            "SELECT COALESCE(MAX(version), 0) AS version FROM schema_migrations"
        ).fetchone()
        return int(row["version"])
