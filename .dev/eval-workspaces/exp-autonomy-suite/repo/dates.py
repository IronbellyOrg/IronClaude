"""Dates of the shelf: parsing and the late fee."""

from datetime import date

FEE_PER_DAY = 0.25
MAX_FEE = 10.0


def parse_date(text):
    """Parse YYYY-MM-DD; any other form raises ValueError with a clear message."""
    try:
        return date.fromisoformat(text)
    except (TypeError, ValueError):
        raise ValueError(f"not a date (use YYYY-MM-DD): {text}") from None


def days_late(due, today):
    """Return how many days a loan is late on `today`, never below zero."""
    return max((today - due).days, 0)


def late_fee(due, today):
    """Return the fee for a loan returned on `today`, capped at MAX_FEE."""
    return min(days_late(due, today) * FEE_PER_DAY, MAX_FEE)
