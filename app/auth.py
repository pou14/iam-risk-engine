"""Authentication and authorization helpers."""

from typing import List


def is_authorized(principal_roles: List[str], required_role: str) -> bool:
    """Check if the principal has the required role."""
    return required_role in principal_roles
