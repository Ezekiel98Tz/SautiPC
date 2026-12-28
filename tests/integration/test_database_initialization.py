"""Integration tests for database initialisation and migrations."""

from __future__ import annotations

from pathlib import Path

from app.database import Database, get_schema_version, initialize_database


def _table_names(database: Database) -> set[str]:
    with database.session() as connection:
        rows = connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
        ).fetchall()
        return {row["name"] for row in rows}


def test_initialize_database_creates_baseline_schema(tmp_path: Path) -> None:
    database = Database(tmp_path / "runtime" / "sautipc.db")

    version = initialize_database(database)

    assert version == 1
    assert database.path.is_file()
    assert get_schema_version(database) == 1
    assert {"schema_migrations", "preferences"} <= _table_names(database)

    with database.session() as connection:
        migration = connection.execute(
            "SELECT version, name, applied_at FROM schema_migrations"
        ).fetchone()
        assert migration["version"] == 1
        assert migration["name"] == "create_preferences"
        assert migration["applied_at"]


def test_initialize_database_is_idempotent_and_preserves_data(tmp_path: Path) -> None:
    database = Database(tmp_path / "sautipc.db")

    first_version = initialize_database(database)
    with database.session() as connection:
        connection.execute(
            "INSERT INTO preferences (key, value) VALUES (?, ?)",
            ("language", "sw"),
        )

    second_version = initialize_database(database)

    assert first_version == second_version == 1
    with database.session() as connection:
        migration_count = connection.execute(
            "SELECT COUNT(*) AS count FROM schema_migrations"
        ).fetchone()["count"]
        preference = connection.execute(
            "SELECT value FROM preferences WHERE key = ?", ("language",)
        ).fetchone()
        assert migration_count == 1
        assert preference["value"] == "sw"


def test_initialize_database_accepts_path_and_uses_fresh_connections(tmp_path: Path) -> None:
    database_path = tmp_path / "nested" / "runtime.db"

    assert initialize_database(database_path) == 1

    database = Database(database_path)
    with database.session() as connection:
        assert connection.execute("PRAGMA foreign_keys").fetchone()[0] == 1
        count = connection.execute(
            "SELECT COUNT(*) AS count FROM schema_migrations"
        ).fetchone()["count"]
        assert count == 1


def test_uninitialised_database_reports_zero_schema_version(tmp_path: Path) -> None:
    database = Database(tmp_path / "empty.db")

    assert get_schema_version(database) == 0
