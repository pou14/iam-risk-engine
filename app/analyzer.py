"""Risk analysis routines."""

from .models import ActionEvent


def score_event(event: ActionEvent) -> float:
    """Return a placeholder risk score for an event."""
    return 0.0
