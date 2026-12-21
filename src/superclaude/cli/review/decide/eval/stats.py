"""Statistics for the score formulas (CORE layer, standard library only).

Formulas are those of requirements section 8.1. Every function is deterministic: the same
inputs (and, for the bootstrap, the same seed) give the same bytes, so a frozen copy of this
module reproduces a study's numbers.
"""

from __future__ import annotations

import math
import random
from collections.abc import Callable, Sequence
from math import comb

Z = 1.959964  # 97.5th percentile of the standard normal (two-sided 95 percent)
ALPHA = 0.05


def _check(k: int, n: int) -> None:
    if not (0 <= k <= n):
        raise ValueError(f"need 0 <= k <= n, got k={k}, n={n}")


def wilson(k: int, n: int) -> tuple[float, float] | None:
    """Wilson 95 percent interval for k of n; None (null) when n is 0.

    p = k/n, d = 1 + z^2/n, centre = (p + z^2/(2n)) / d,
    half = (z/d) * sqrt(p(1-p)/n + z^2/(4n^2)); interval = centre -/+ half, kept in [0, 1].
    """
    _check(k, n)
    if n == 0:
        return None
    p = k / n
    d = 1 + Z * Z / n
    centre = (p + Z * Z / (2 * n)) / d
    half = (Z / d) * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n))
    return max(0.0, centre - half), min(1.0, centre + half)


def sign_test(a: int, b: int) -> float:
    """Exact two-sided sign test of a against b (ties already dropped).

    p = min(1, 2 * sum_{i=0}^{min(a,b)} C(a+b, i) / 2^(a+b)); 1.0 when a + b is 0.
    Integer arithmetic until the final division, so the result is exact to one float rounding.
    """
    if a < 0 or b < 0:
        raise ValueError("counts must be non-negative")
    total = a + b
    tail = sum(comb(total, i) for i in range(min(a, b) + 1))
    return min(1.0, 2 * tail / 2**total)


def min_split(total: int) -> tuple[int, int] | None:
    """Least lopsided split (a, b) of `total`, a >= b, whose sign-test p is below 0.05.

    Returns None when even (total, 0) cannot reach p < 0.05 (total below 6).
    """
    if total < 0:
        raise ValueError("total must be non-negative")
    for b in range(total // 2, -1, -1):  # from the most even split toward the most lopsided
        if sign_test(total - b, b) < ALPHA:
            return total - b, b
    return None


def _log_pmf(i: int, n: int, p: float) -> float:
    return (
        math.lgamma(n + 1)
        - math.lgamma(i + 1)
        - math.lgamma(n - i + 1)
        + i * math.log(p)
        + (n - i) * math.log1p(-p)
    )


def _tail(lo: int, hi: int, n: int, p: float) -> float:
    """P(lo <= X <= hi) for X ~ Binomial(n, p), 0 < p < 1."""
    return math.fsum(math.exp(_log_pmf(i, n, p)) for i in range(lo, hi + 1))


def clopper_pearson(k: int, n: int) -> tuple[float, float] | None:
    """Exact (Clopper-Pearson) 95 percent interval for k of n; None (null) when n is 0.

    Method: the interval is the pair of beta quantiles, found here without a beta function
    by bisection (200 halvings of [0, 1], then the midpoint) on the binomial tail sums.
    The lower bound is the p where P(X >= k | p) = 0.025 (0 when k = 0); the upper bound is
    the p where P(X <= k | p) = 0.025 (1 when k = n). The first tail rises with p and the
    second falls, so each bisection is monotone. Closed forms for the edges: k = 0 gives
    upper 1 - 0.025^(1/n); k = n gives lower 0.025^(1/n).
    """
    _check(k, n)
    if n == 0:
        return None
    half = ALPHA / 2

    def solve(rising: bool, lo_i: int, hi_i: int) -> float:
        a, b = 0.0, 1.0
        for _ in range(200):
            mid = (a + b) / 2
            if mid <= a or mid >= b:
                break
            t = _tail(lo_i, hi_i, n, mid)
            if (t < half) == rising:
                a = mid
            else:
                b = mid
        return (a + b) / 2

    lower = 0.0 if k == 0 else solve(True, k, n)
    upper = 1.0 if k == n else solve(False, 0, k)
    return lower, upper


def _rank_index(n: int, per_mille: int) -> int:
    """Nearest-rank index: ceil(per_mille/1000 * n) - 1, in integers (no float rounding)."""
    return (per_mille * n + 999) // 1000 - 1


def bootstrap(
    cases: Sequence,
    fn: Callable[[list], float],
    seed: int,
    n: int = 10000,
) -> tuple[float, float] | None:
    """Case-resampling percentile interval of fn(cases); None (null) when cases is empty.

    Draws n resamples of len(cases) cases with replacement from random.Random(seed). Each
    index is int(rng.random() * len(cases)): Mersenne Twister random() is the same stream on
    every Python version, unlike randrange, choices or shuffle, whose draw rules have changed
    between versions. The n values fn(resample) are sorted; the endpoints use the nearest-rank
    rule: low = sorted[ceil(0.025 n) - 1], high = sorted[ceil(0.975 n) - 1] (for n = 10000,
    indexes 249 and 9749). Same cases, fn, seed and n give byte-identical endpoints.
    """
    m = len(cases)
    if m == 0:
        return None
    rng = random.Random(seed)
    values = sorted(fn([cases[int(rng.random() * m)] for _ in range(m)]) for _ in range(n))
    return values[_rank_index(n, 25)], values[_rank_index(n, 975)]
