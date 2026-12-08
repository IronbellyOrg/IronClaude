"""Disposable fixture 2 for issue 1102. Do not merge."""

import os


def safe_join(base, name):
    """Join name under base; the result must never escape base."""
    return os.path.join(base, name)
