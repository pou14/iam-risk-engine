"""Policy evaluation helpers."""

from typing import Dict, List


def evaluate(policy: Dict[str, List[str]], resource: str) -> List[str]:
    """Return allowed roles for a resource based on a simple policy mapping."""
    return policy.get(resource, [])
