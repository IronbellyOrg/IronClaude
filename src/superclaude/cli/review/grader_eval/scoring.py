"""Scoring of the grader evaluation (issue 1438), as the analysis plan defines it.

The primary measure is consistency: the share of real items whose verdict is identical in every
repeat. Quality is agreement with the Opus majority. Counts and comparisons are integers; the
pass rule never uses floating point. Intervals come from `wilson` and `bootstrap` of the Decide
evaluation package, imported unchanged.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from fractions import Fraction
from statistics import median
from typing import Any

from superclaude.cli.review.decide.eval.stats import bootstrap, wilson

SEED = 1438
VALID_LABELS = ("blocking", "minor")
INVALID = "INVALID"
UNDECIDED = "undecided"
REFERENCE_UNAVAILABLE = "reference unavailable"
MIN_REFERENCE_PERCENT = 80
MIN_REFERENCE_VALID = 3
MARGIN = (5, 100)


def label(verdict: Any) -> str:
    """`blocking`, `minor` or `undecided` from a boolean, None or a `ClaimResult`."""
    verdict = getattr(verdict, "verdict", verdict)
    return UNDECIDED if verdict is None else "blocking" if verdict else "minor"


def item_matrix(
    claims_by_batch: Mapping[str, Sequence[str]],
    repeat_results: Mapping[str, Sequence[Mapping[str, Any]]],
    repeats: int = 5,
) -> dict[str, list[str]]:
    """Item id to its verdict label in each repeat. A missing or INVALID repeat gives INVALID for
    every item of the batch."""
    matrix: dict[str, list[str]] = {}
    for batch_id, claims in claims_by_batch.items():
        results = repeat_results.get(batch_id, [])
        for claim in claims:
            row = []
            for r in range(repeats):
                res = results[r] if r < len(results) else None
                if res is None or res.get("status") != "valid":
                    row.append(INVALID)
                else:
                    row.append(label(res["verdicts"][claim]))
            matrix[claim] = row
    return matrix


def consistent_items(matrix: Mapping[str, Sequence[str]]) -> list[str]:
    """Items whose label is the same, valid and decided, in every repeat."""
    return [
        i for i, row in matrix.items() if len(set(row)) == 1 and row[0] in VALID_LABELS
    ]


def consistency(matrix: Mapping[str, Sequence[str]]) -> tuple[int, int]:
    """`(k, n)`: consistent items and all items. An INVALID or undecided repeat counts against."""
    return len(consistent_items(matrix)), len(matrix)


def reference(matrix: Mapping[str, Sequence[str]]) -> dict[str, str | None]:
    """The gold verdict per item: the strict majority of at least 3 valid repeats, else None."""
    out: dict[str, str | None] = {}
    for item, row in matrix.items():
        valid = [x for x in row if x in VALID_LABELS]
        blocking = valid.count("blocking")
        minor = len(valid) - blocking
        if len(valid) < MIN_REFERENCE_VALID:
            out[item] = None
        elif 2 * blocking > len(valid):
            out[item] = "blocking"
        elif 2 * minor > len(valid):
            out[item] = "minor"
        else:
            out[item] = None
    return out


def usable_share(ref: Mapping[str, str | None]) -> tuple[int, int]:
    return sum(v is not None for v in ref.values()), len(ref)


def reference_available(
    usable: int, n: int, percent: int = MIN_REFERENCE_PERCENT
) -> bool:
    """True when the usable items are at least `percent` percent of n (integer arithmetic)."""
    return n > 0 and usable * 100 >= percent * n


def agreement(
    matrix: Mapping[str, Sequence[str]], ref: Mapping[str, str | None]
) -> tuple[int, int]:
    """`(agreeing repeats, repeats of items with a reference)`; INVALID and undecided disagree."""
    agree = total = 0
    for item, row in matrix.items():
        if ref.get(item) is None:
            continue
        total += len(row)
        agree += sum(x == ref[item] for x in row)
    return agree, total


def canary_accuracy(attempts: Sequence[Mapping[str, Any]]) -> tuple[int, int]:
    """`(replies with both canaries right, replies that parsed)`."""
    parsed = [a for a in attempts if a.get("parsed")]
    return sum(bool(a.get("canary_ok")) for a in parsed), len(parsed)


def valid_reply_rate(attempts: Sequence[Mapping[str, Any]]) -> tuple[int, int]:
    """`(replies that passed the reply check, terminal attempts)`."""
    return sum(bool(a.get("valid")) for a in attempts), len(attempts)


def tie_share(matrix: Mapping[str, Sequence[str]]) -> tuple[int, int]:
    """`(undecided repeat-items, repeat-items that are not INVALID)`."""
    cells = [x for row in matrix.values() for x in row if x != INVALID]
    return cells.count(UNDECIDED), len(cells)


def median_cost(values: Sequence[float | int | None]) -> float | int | None:
    """Median of the present values; None when no value is present."""
    present = [v for v in values if v is not None]
    return median(present) if present else None


def passes(
    k_arm: int, k_opus: int, n: int, num: int = MARGIN[0], den: int = MARGIN[1]
) -> bool:
    """The integer pass rule: k_arm * den >= k_opus * den - num * n (margin num over den)."""
    if den <= 0 or num < 0 or n < 0:
        raise ValueError("margin needs den > 0, num >= 0 and n >= 0")
    return k_arm * den >= k_opus * den - num * n


def difference_interval(
    arm: Mapping[str, Sequence[str]],
    opus: Mapping[str, Sequence[str]],
    seed: int = SEED,
    resamples: int = 10000,
) -> tuple[float, float] | None:
    """Seeded bootstrap interval of (arm consistency - Opus consistency), resampling items."""
    items = sorted(set(arm) & set(opus))
    a, o = set(consistent_items(arm)), set(consistent_items(opus))

    def diff(sample: list[str]) -> float:
        return (sum(i in a for i in sample) - sum(i in o for i in sample)) / len(sample)

    return bootstrap(items, diff, seed, resamples)


def classify(
    opus: Mapping[str, Sequence[str]],
    arms: Mapping[str, Mapping[str, Sequence[str]]],
    num: int = MARGIN[0],
    den: int = MARGIN[1],
    percent: int = MIN_REFERENCE_PERCENT,
) -> dict[str, Any]:
    """Study result and the pass flag of every arm. When the gold reference is unavailable the
    result is `reference unavailable` and no arm passes."""
    usable, n = usable_share(reference(opus))
    k_opus = consistency(opus)[0]
    ok = reference_available(usable, n, percent)
    out: dict[str, Any] = {
        "result": "ok" if ok else REFERENCE_UNAVAILABLE,
        "usable": usable,
        "n": n,
        "k_opus": k_opus,
        "arms": {},
    }
    for arm_id, matrix in arms.items():
        k = consistency(matrix)[0]
        out["arms"][arm_id] = {
            "k": k,
            "n": len(matrix),
            "passes": ok and passes(k, k_opus, n, num, den),
        }
    return out


def best_passing(candidates: Sequence[Mapping[str, Any]]) -> list[Mapping[str, Any]]:
    """Order passing arms: highest consistency, fewest seats, lower median tokens, lower median
    seconds, then arm id. A missing cost sorts last."""

    def key(c: Mapping[str, Any]) -> tuple:
        tokens, seconds = c.get("tokens"), c.get("seconds")
        return (
            -Fraction(c["k"], c["n"]) if c["n"] else Fraction(0),
            c["seats"],
            tokens is None,
            tokens if tokens is not None else 0,
            seconds is None,
            seconds if seconds is not None else 0,
            c["arm_id"],
        )

    return sorted(candidates, key=key)


def summarize(
    matrix: Mapping[str, Sequence[str]],
    ref: Mapping[str, str | None],
    opus: Mapping[str, Sequence[str]] | None = None,
    attempts: Sequence[Mapping[str, Any]] = (),
    seconds: Sequence[float | None] = (),
    tokens: Sequence[int | None] = (),
    resamples: int = 10000,
) -> dict[str, Any]:
    """Every measure of one arm with its Wilson interval."""
    k, n = consistency(matrix)
    a_k, a_n = agreement(matrix, ref)
    c_k, c_n = canary_accuracy(attempts)
    v_k, v_n = valid_reply_rate(attempts)
    t_k, t_n = tie_share(matrix)
    return {
        "consistency": {"k": k, "n": n, "wilson": wilson(k, n)},
        "agreement": {"k": a_k, "n": a_n, "wilson": wilson(a_k, a_n)},
        "canary_accuracy": {"k": c_k, "n": c_n, "wilson": wilson(c_k, c_n)},
        "valid_reply_rate": {"k": v_k, "n": v_n, "wilson": wilson(v_k, v_n)},
        "tie_share": {"k": t_k, "n": t_n, "wilson": wilson(t_k, t_n)},
        "median_seconds": median_cost(seconds),
        "median_tokens": median_cost(tokens),
        "difference_to_opus": (
            difference_interval(matrix, opus, resamples=resamples) if opus else None
        ),
    }
