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

    The foundation uses the standard-library ``sqlite3`` module directly instead
    of an ORM so the database behaviour stays easy to follow and requires no
    extra dependency. Each connection enables foreign-key enforcement and
    returns rows that support access by column name. ``session`` provides
    commit/rollback handling and always closes the connection.
    """

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)

    def connect(self) -> sqlite3.Connection:
        """Open a configured SQLite connection, creating parent directories.

        The caller owns the returned connection and is responsible for closing
        it. Prefer :meth:`session` for transactional work.
        """

        # SQLite only creates the database file, not missing parent directories.
        self.path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(self.path, timeout=CONNECTION_TIMEOUT_SECONDS)
        # Row objects allow callers to read columns by name (row["version"])
        # instead of relying on fragile numeric positions.
        connection.row_factory = sqlite3.Row
        # SQLite disables foreign-key checks per connection by default, so it
        # must be enabled explicitly every time a connection is opened.
        connection.execute("PRAGMA foreign_keys = ON")
        # Wait briefly for another writer rather than failing immediately with
        # "database is locked" during short overlapping writes.
        connection.execute(f"PRAGMA busy_timeout = {BUSY_TIMEOUT_MILLISECONDS}")
        return connection

    @contextmanager
    def session(self) -> Iterator[sqlite3.Connection]:
        """Yield a connection and commit on success or roll back on failure."""

        connection = self.connect()
        try:
            yield connection
            # Commit only after the caller's block succeeds; on any exception we
            # roll back so callers never see a half-finished transaction.
            connection.commit()
        except BaseException:
            connection.rollback()
            raise
        finally:
            connection.close()
