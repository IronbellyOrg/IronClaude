"""Disposable fixture for issue 1102. Do not merge."""


def average(values):
    """Return the mean of a list of numbers (an empty list gives 0)."""
    return sum(values) / len(values) if values else 0
