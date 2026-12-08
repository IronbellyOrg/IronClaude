"""Disposable fixture 2 for issue 1102. Do not merge."""


def merge_dicts(a, b):
    """Merge two dicts; when a key is in both, the value from b wins."""
    return {**a, **b}
