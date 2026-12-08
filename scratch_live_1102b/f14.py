"""Disposable fixture 2 for issue 1102. Do not merge."""

import math


def round_half_up(x):
    """Round to the nearest integer, with halves rounded up (2.5 gives 3)."""
    return math.floor(x + 0.5)
