"""Risk scoring utilities."""

from typing import Iterable


def aggregate_scores(scores: Iterable[float]) -> float:
    """Aggregate individual scores into a total risk value."""
    return sum(scores)
