"""Simple script to simulate attack events for the IAM risk engine."""

from datetime import datetime
from app.models import ActionEvent


def generate_event() -> ActionEvent:
    """Return a sample action event."""
    return ActionEvent(
        principal_id="attacker",
        action="assume-role",
        resource="admin",
        timestamp=datetime.utcnow(),
    )


def main() -> None:
    event = generate_event()
    print(event)


if __name__ == "__main__":
    main()
