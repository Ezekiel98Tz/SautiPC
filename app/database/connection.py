"""SQLite connection management for SautiPC."""

from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

CONNECTION_TIMEOUT_SECONDS = 5.0
BUSY_TIMEOUT_MILLISECONDS = 5000


class Database:
    """Own the SQLite database location and create configured connections.

    The foundation uses the standard-library ``sqlite3`` module directly. Each
    connection enables foreign-key enforcement and returns rows that support
    access by column name. ``session`` provides commit/rollback handling and
    always closes the connection.
    """

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)

    def connect(self) -> sqlite3.Connection:
        """Open a configured SQLite connection, creating parent directories.

        The caller owns the returned connection and is responsible for closing
        it. Prefer :meth:`session` for transactional work.
        """

        self.path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(self.path, timeout=CONNECTION_TIMEOUT_SECONDS)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute(f"PRAGMA busy_timeout = {BUSY_TIMEOUT_MILLISECONDS}")
        return connection

    @contextmanager
    def session(self) -> Iterator[sqlite3.Connection]:
        """Yield a connection and commit on success or roll back on failure."""

        connection = self.connect()
        try:
            yield connection
            connection.commit()
        except BaseException:
            connection.rollback()
            raise
        finally:
            connection.close()
