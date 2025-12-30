"""Database utilities for persisting IAM data."""

from typing import Any, Dict


def get_connection() -> Dict[str, Any]:
    """Return a placeholder connection object."""
    return {"status": "disconnected"}
