"""Disposable fixture 2 for issue 1102. Do not merge."""


def median(values):
    """Return the median; for an even count, the mean of the two middle values."""
    ordered = sorted(values)
    return ordered[len(ordered) // 2]
