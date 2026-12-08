"""Disposable fixture 2 for issue 1102. Do not merge."""

import os


def safe_join(base, name):
    """Join name under base; the result must never escape base."""
    root = os.path.realpath(base)
    path = os.path.realpath(os.path.join(root, name))
    if os.path.commonpath([root, path]) != root:
        raise ValueError("path escapes base")
    return path
