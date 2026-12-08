"""Disposable fixture 2 for issue 1102. Do not merge."""


def paginate(items, page, size):
    """Return the items on a 1-based page of the given size."""
    start = page * size
    return items[start : start + size]
