"""Versioned SQLite migrations for SautiPC.

Only foundation-level schema is defined here. Command history, alternative
phrases and other domain tables will be added as numbered migrations after the
Phase 2 database design is reviewed.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Migration:
    """A single, ordered database migration."""

    version: int
    name: str
    statements: tuple[str, ...]


# Never edit a migration after it has been applied to a database. Add a new
# numbered Migration instead so existing local databases can upgrade in order.
MIGRATIONS: tuple[Migration, ...] = (
    Migration(
        version=1,
        name="create_preferences",
        statements=(
            """
            CREATE TABLE preferences (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL,
                updated_at TEXT NOT NULL
                    DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
            )
            """,
        ),
    ),
)
