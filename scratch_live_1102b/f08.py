"""Disposable fixture 2 for issue 1102. Do not merge."""


def parse_bool(text):
    """Return True for "true", "1" or "yes" (any case) and False for anything else."""
    return text.strip().lower() in {"true", "1", "yes"}
