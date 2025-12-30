"""Application entrypoint for the IAM risk engine."""

from . import analyzer, auth, database, policy, risk


def main() -> None:
    """Placeholder CLI entrypoint."""
    print("IAM Risk Engine starting...")


if __name__ == "__main__":
    main()
