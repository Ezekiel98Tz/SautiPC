"""SQLite persistence foundation for SautiPC."""

from app.database.connection import Database
from app.database.init import get_schema_version, initialize_database

__all__ = ["Database", "get_schema_version", "initialize_database"]
