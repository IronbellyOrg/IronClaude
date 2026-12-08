"""Disposable fixture 2 for issue 1102. Do not merge."""


def dedupe(items):
    """Remove duplicates and keep the first occurrence order."""
    return list(dict.fromkeys(items))
