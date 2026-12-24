"""Consensus and average aggregation of grader verdicts (issue 1438).

Pure functions, no model call. A seat is one grader call; each seat grades the same claim
ids with a boolean (True means blocking). `aggregate` combines the seats per claim:

- `majority`: True when more than half of the seats say blocking, False when more than half say
  minor, None (a tie) otherwise; only an exact tie of an even seat count gives None.
- `unanimous`: True when every seat says blocking, False when every seat says minor, None otherwise.
- `average`: the score is the share of seats saying blocking; True above 0.5, False below, None at
  exactly 0.5. With boolean seat verdicts this equals `majority`; it stays a separate mode because
  the score is reported and a seat may later give a graded answer.

The result does not depend on seat order. Standard library only; nothing is imported from the
Decide evaluation package, so this module can join a frozen scorer set.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from fractions import Fraction

MODES = ("majority", "unanimous", "average")


class GraderError(Exception):
    """An aggregation was refused: unknown mode, no seats, mismatched claim ids or a non-boolean verdict."""


@dataclass(frozen=True)
class ClaimResult:
    """The aggregate of one claim: `verdict` (True, False or None for a tie), `score` (the share of
    seats saying blocking) and `votes` (blocking and minor counts)."""

    verdict: bool | None
    score: float
    votes: tuple[int, int]


def _decide(mode: str, blocking: int, seats: int) -> bool | None:
    minor = seats - blocking
    if mode == "majority":
        return True if 2 * blocking > seats else False if 2 * minor > seats else None
    if mode == "unanimous":
        return True if blocking == seats else False if minor == seats else None
    share = Fraction(blocking, seats)
    return True if share > Fraction(1, 2) else False if share < Fraction(1, 2) else None


def aggregate(
    seat_verdicts: Mapping[str, Mapping[str, bool]], mode: str
) -> dict[str, ClaimResult]:
    """Combine the seats into one `ClaimResult` per claim id (claim ids in sorted order)."""
    if mode not in MODES:
        raise GraderError(f"unknown mode {mode!r}; expected one of {', '.join(MODES)}")
    if not seat_verdicts:
        raise GraderError("no seats to aggregate")
    claim_sets = {frozenset(claims) for claims in seat_verdicts.values()}
    if len(claim_sets) != 1:
        raise GraderError("seats do not grade the same claim ids")
    ids = sorted(next(iter(claim_sets)))
    seats = len(seat_verdicts)
    out: dict[str, ClaimResult] = {}
    for cid in ids:
        votes = [claims[cid] for claims in seat_verdicts.values()]
        if any(not isinstance(v, bool) for v in votes):
            raise GraderError(f"claim {cid}: a seat verdict is not a boolean")
        blocking = sum(votes)
        out[cid] = ClaimResult(
            _decide(mode, blocking, seats),
            blocking / seats,
            (blocking, seats - blocking),
        )
    return out
