"""Findings block findings-v2: the findings-v1 container with the fence info string findings-v2.

A line that findings-v1 accepts and whose keys are all in V1_FIELDS passes check_finding unchanged.
A findings-v1-valid line with other keys may be rejected: a line that carries calibrated_confidence is rejected.
Where each rule difference from findings-v1 applies (anchor, prior lines, empty block, MAJOR grading) is
stated once, in findings.GRADING_STATEMENT; this module does not restate it.
observed_rows is supplied by the caller.
"""

from __future__ import annotations

from dataclasses import replace
from functools import partial
from typing import Any, Collection, Iterable

from superclaude.cli.review.findings import (
    EXTENSIONS,
    FINDINGS_HEADING,
    ROLES,  # noqa: F401  (re-export: fv2.ROLES stays importable)
    BlockFormat,
    blocks_after,
    check_claim,
    check_coverage_rows,
    check_evidence,
    check_identity,
    check_refs,
    lens_error,
    one_of,
    parse_findings,
)

INFO = "findings-v2"
V1_FIELDS = (
    "id",
    "severity",
    "blocking",
    "category",
    "anchor",
    "anchor2",
    "refs",
    "claim",
)
LENSES = ("spec", *EXTENSIONS[INFO].lenses, "decide")
DEVIATION_CLASSES = ("authorized", "necessary", "drift", "regression", "none")
# parse_block returns complete, truncated or invalid; failed and timed_out are for callers.
COMPLETION_STATES = ("complete", "truncated", "invalid", "failed", "timed_out")
REFLECT_CATEGORIES = {
    "ordering": ("other",),
    "acceptance": ("unpassable-check",),
    "coverage": ("missing-requirement",),
    "contradiction": ("contradiction",),
    "risk": ("safety", "other"),
    "deviation": ("other",),
}


def check_finding(
    obj: dict,
    seen: set[str],
    *,
    lens: str | None = None,
    assigned_rows: Collection[str] | None = None,
) -> str | None:
    """An error message for one findings-v2 line, or None when the line is valid; obj is not changed.

    reflect_category, citations, deviation_class, coverage_rows, lens, anchor2
    and a citation quote are treated as absent when set to null.
    """
    if "calibrated_confidence" in obj:
        return "calibrated_confidence is not allowed in a findings-v2 line"
    return (
        check_identity(obj, seen)
        or check_claim(obj)
        or check_refs(obj)
        or check_evidence(obj)
        or _check_reflect(obj, lens, assigned_rows)
    )


def _check_reflect(
    obj: dict, lens: str | None, assigned_rows: Collection[str] | None
) -> str | None:
    """The lens, deviation_class, reflect_category and coverage_rows rules of one line."""
    line_lens = obj.get("lens")
    if line_lens is not None and lens is not None and line_lens != lens:
        return f"the line's lens {line_lens!r} differs from the block lens {lens!r}"
    effective = line_lens if line_lens is not None else lens
    err = lens_error(effective, LENSES)
    if err:
        return err

    dclass = obj.get("deviation_class")
    if dclass is None and effective == "reflect-post":
        return "deviation_class is required when the lens is reflect-post"
    if dclass is not None and not one_of(dclass, DEVIATION_CLASSES):
        return (
            "deviation_class must be authorized, necessary, drift, regression or none"
        )

    rcat = obj.get("reflect_category")
    if rcat is not None:
        if not one_of(rcat, REFLECT_CATEGORIES):
            return "reflect_category is not one of the allowed values"
        if obj["category"] not in REFLECT_CATEGORIES[rcat]:
            return f"reflect_category {rcat} needs category {' or '.join(REFLECT_CATEGORIES[rcat])}"
        if obj["blocking"] != (obj["severity"] != "MINOR"):
            return "with reflect_category set, a MAJOR or CRITICAL finding must be blocking and a MINOR one must not"
        if rcat == "deviation" and dclass is None:
            return "reflect_category deviation needs deviation_class"

    err = check_coverage_rows(obj)
    if err:
        return err
    rows = obj.get("coverage_rows")
    if rows is not None:
        if rows and assigned_rows is None:
            return (
                "coverage_rows is set but there is no Coverage slice to check against"
            )
        outside = [r for r in rows if r not in (assigned_rows or ())]
        if outside:
            return f"coverage_rows {outside} are not in the assigned Coverage slice"
    return None


def coverage_context(entry: Any) -> tuple[list[str] | None, list[str]]:
    """(assigned_rows, observed_rows) from one {"assigned": [...], "observed": [...]} entry; (None, []) for no entry.

    Raises ValueError when the entry is not an object or a row list is not a list of strings (a bare string would be
    iterated character by character by parse_block).
    """
    if entry is None:
        return None, []
    if not isinstance(entry, dict):
        raise ValueError("a coverage entry must be an object")
    for key in ("assigned", "observed"):
        rows = entry.get(key)
        if rows is not None and (
            not isinstance(rows, list) or not all(isinstance(r, str) for r in rows)
        ):
            raise ValueError(f"coverage {key} must be a list of strings")
    return entry.get("assigned"), entry.get("observed") or []


REFLECT_FORMAT = BlockFormat(INFO, check_finding, False, "text")


def parse_block(
    text: str,
    *,
    lens: str | None = None,
    assigned_rows: Iterable[str] | None = None,
    observed_rows: Iterable[str] = (),
) -> dict:
    """Parse the findings-v2 block of text into {ok, state, findings, errors}; ok is True only when the state is complete.

    The state is truncated when the block is not closed, invalid on any other error, else complete.
    A closed, error-free empty block is complete only when assigned_rows is non-empty and every assigned row is in observed_rows.
    """
    if not blocks_after(text, FINDINGS_HEADING, INFO)[1]:
        assigned_rows = None  # without a block the rows are never read
    rows = None if assigned_rows is None else set(map(str, assigned_rows))
    check = partial(check_finding, lens=lens, assigned_rows=rows)
    got = parse_findings(text, replace(REFLECT_FORMAT, check=check))
    errors = got["errors"]
    if got["closed"] and not errors and not got["findings"]:
        if not rows or not rows <= set(observed_rows):
            msg = "an empty block is complete only with a coverage observation for every assigned row"
            errors.append({"line": got["line"], "msg": msg})
    state = "truncated" if not got["closed"] else "invalid" if errors else "complete"
    ok = state == "complete"
    return {"ok": ok, "state": state, "findings": got["findings"], "errors": errors}
