"""Disposable fixture for issue 1102. Do not merge."""


def last_n(items, n):
    """Return the last n items of a list."""
    return items[len(items) - n - 1 :]
