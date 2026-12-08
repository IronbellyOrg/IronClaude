"""Disposable fixture 2 for issue 1102. Do not merge."""

import math


def round_half_up(x):
    """Round to the nearest integer, with halves rounded up (2.5 gives 3)."""
    low = math.floor(x)
    return low + 1 if x - low >= 0.5 else low
