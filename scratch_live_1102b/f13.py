"""Disposable fixture 2 for issue 1102. Do not merge."""


def clamp(x, lo, hi):
    """Limit x to the range lo..hi."""
    return max(lo, min(hi, x))
