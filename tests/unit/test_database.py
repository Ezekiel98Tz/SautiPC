"""Unit tests for the SQLite connection foundation."""

from __future__ import annotations

import pytest

from app.database.connection import Database


def test_connect_creates_parent_directory_and_configures_connection(tmp_path) -> None:
    database = Database(tmp_path / "nested" / "sautipc.db")

    connection = database.connect()
    try:
        assert database.path.is_file()
        assert connection.execute("PRAGMA foreign_keys").fetchone()[0] == 1
        row = connection.execute("SELECT 7 AS answer").fetchone()
        assert row["answer"] == 7
    finally:
        connection.close()


def test_session_commits_changes(tmp_path) -> None:
    database = Database(tmp_path / "sautipc.db")

    with database.session() as connection:
        connection.execute("CREATE TABLE sample (value TEXT NOT NULL)")
        connection.execute("INSERT INTO sample (value) VALUES (?)", ("saved",))

    with database.session() as connection:
        row = connection.execute("SELECT value FROM sample").fetchone()
        assert row["value"] == "saved"


def test_session_rolls_back_on_error(tmp_path) -> None:
    database = Database(tmp_path / "sautipc.db")
    with database.session() as connection:
        connection.execute("CREATE TABLE sample (value TEXT NOT NULL)")

    with pytest.raises(RuntimeError, match="abort transaction"):
        with database.session() as connection:
            connection.execute("INSERT INTO sample (value) VALUES (?)", ("discarded",))
            raise RuntimeError("abort transaction")

    with database.session() as connection:
        count = connection.execute("SELECT COUNT(*) AS count FROM sample").fetchone()["count"]
        assert count == 0
