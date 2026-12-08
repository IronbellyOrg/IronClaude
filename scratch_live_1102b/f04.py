"""Disposable fixture 2 for issue 1102. Do not merge."""


def median(values):
    """Return the median; for an even count, the mean of the two middle values."""
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2
