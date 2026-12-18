"""The watcher's view of one sweep payload (issue 1347, Task 6; design-spec.md sections 6.1 to 6.4).

``observe`` validates the in-process sweep JSON (the dict in ``ctx.upstream["sweep"].payload["sweep"]``)
and returns the rows the watcher compares, or ``Unusable`` with the reason token the module ends with.
There is no file read here, so the age and lock rules of the file design do not apply. The names the
read flag looks for are imported from the sweep package, so a renamed constant breaks an import in the
unit test instead of silently changing what counts as "read".

Issue 1443 narrows rule 1 of section 6.3 for a row whose ``detail.dimensions.lifecycle`` is exactly
``"settled"``, by exact text only: the sweep never fills in ``fenced_evidence``, so every exited row carries
the exit note, and the contract of a removed worktree can never be read again. Without the exemption the
first scan never completes and the watcher never seeds. See ``_unread_rows``.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from superclaude.cli.sweep import classify
from superclaude.cli.sweep.classify import (
    NOTE_CONTRACT_UNREADABLE,
    NOTE_EXITED_UNREADABLE,
    NOTE_INCONSISTENT,
    NOTE_ORCA_NOT_OBSERVED,
    NOTE_TRANSCRIPT_UNREADABLE,
)
from superclaude.cli.sweep.contract import ASK_SOURCE_PREFIXES
from superclaude.cli.sweep.models import (
    JSON_SCHEMA_VERSION,
    SHOW_CAP_REASON,
    TIME_BUDGET_REASON,
)

INPUT_UNUSABLE = "input_unusable"
RUN_MISMATCH = "run_mismatch"
KNOWN_SCHEMA_VERSIONS = frozenset({JSON_SCHEMA_VERSION})

# The lifecycle value of a row whose worker has finished (``classify._lifecycle``).
SETTLED = "settled"
# The reason the sweep gives a dispatch whose worktree is gone, so its contract can never be read again.
# It must equal ``probes.WORKTREE_GONE_REASON``; this module does not import ``probes``, and
# ``tests/coord_watch/test_observation.py`` pins the two equal.
WORKTREE_GONE_REASON = "worktree removed: contract gone"

# A row note that says the row was not read completely (section 6.3, rule 1): the five named
# constants and every ``NOTE_ORIGIN_*`` value of the classifier. For a settled row ``_unread_rows``
# sets two of them aside by exact text (issue 1443).
UNREAD_NOTES = (
    NOTE_CONTRACT_UNREADABLE,
    NOTE_TRANSCRIPT_UNREADABLE,
    NOTE_INCONSISTENT,
    NOTE_EXITED_UNREADABLE,
    NOTE_ORCA_NOT_OBSERVED,
    *(
        value
        for name, value in sorted(vars(classify).items())
        if name.startswith("NOTE_ORIGIN_") and isinstance(value, str)
    ),
)
CUT_SHOW_REASONS = (SHOW_CAP_REASON, TIME_BUDGET_REASON)
TERMINAL_ASK = "terminal_ask"
# The fields whose change the detector looks at (section 6.2, "in fingerprint").
FINGERPRINT_FIELDS = (
    "class",
    "waiting_kind",
    "rule",
    "policy",
    "person_started",
    "result",
)
# The fields that move when a finished worker's worktree is removed (issue 1443): its row becomes
# "could not determine", so ``diff_fields`` ignores these three for a ``cleaned`` row and no others.
CLEANUP_FIELDS = ("class", "rule", "result")


@dataclass(frozen=True)
class Row:
    """One row of the sweep, with the fields of section 6.2 and its read flag."""

    row_id: str
    class_name: str
    waiting_kind: str | None
    rule: str
    policy: str | None
    person_started: bool | None
    result: str | None
    notes: tuple[str, ...]
    unread: bool
    # The removed-worktree exemption of ``_unread_rows`` applied to this row and nothing else keeps it
    # unread (issue 1443). Not in ``fields()`` or the fingerprint, so a stored record never holds it.
    cleaned: bool = False

    @property
    def terminal_ask(self) -> bool:
        return self.rule == TERMINAL_ASK

    @property
    def decision(self) -> bool:
        """In the decision set: waiting on someone, and not through a terminal ask (section 6.5)."""
        return self.waiting_kind is not None and not self.terminal_ask

    def fields(self) -> dict[str, Any]:
        return {
            "class": self.class_name,
            "waiting_kind": self.waiting_kind,
            "rule": self.rule,
            "policy": self.policy,
            "person_started": self.person_started,
            "result": self.result,
        }


@dataclass(frozen=True)
class Observation:
    """A usable sweep payload. ``complete`` is the positive proof of section 6.3.

    ``run`` is empty when ``observe`` builds it: the Run the wake goes to is not in the scan, the
    module looks up the coordinator Run and sets it (``module.process``, ``target.py``).
    """

    observed_at: str
    run: str
    window: str
    rows: dict[str, Row]
    complete: bool


@dataclass(frozen=True)
class Unusable:
    """An unusable payload: ``reason`` is the engine reason token, ``detail`` a bounded label."""

    reason: str
    detail: str


def _unusable(detail: str, reason: str = INPUT_UNUSABLE) -> Unusable:
    return Unusable(reason, detail)


def _str_or_none(value: object) -> bool:
    return value is None or isinstance(value, str)


def _parse_row(raw: object) -> dict[str, Any] | None:
    """The fields of one JSON row, or None when the row is malformed."""
    if not isinstance(raw, dict):
        return None
    detail = raw.get("detail")
    dims = detail.get("dimensions") if isinstance(detail, dict) else None
    notes = raw.get("notes")
    fields = {
        "row_id": raw.get("row_id"),
        "class_name": raw.get("class"),
        "waiting_kind": raw.get("waiting_kind"),
        "rule": raw.get("rule"),
        "policy": raw.get("policy"),
        "person_started": raw.get("person_started"),
        "result": dims.get("result") if isinstance(dims, dict) else None,
        # not in the validity clause below, in ``Row.fields()`` or in the fingerprint: an absent or odd
        # value only leaves the row on the plain read rule
        "lifecycle": dims.get("lifecycle") if isinstance(dims, dict) else None,
        "notes": notes,
    }
    ok = (
        isinstance(fields["row_id"], str)
        and fields["row_id"]
        and isinstance(fields["class_name"], str)
        and isinstance(fields["rule"], str)
        and _str_or_none(fields["waiting_kind"])
        and _str_or_none(fields["policy"])
        and (
            fields["person_started"] is None
            or isinstance(fields["person_started"], bool)
        )
        and _str_or_none(fields["result"])
        and isinstance(notes, list)
        and all(isinstance(n, str) for n in notes)
    )
    return fields if ok else None


def _unscanned(sources: list[dict[str, Any]]) -> list[tuple[str, str]]:
    return [
        (s["name"], s["unscanned"])
        for s in sources
        if isinstance(s.get("name"), str) and isinstance(s.get("unscanned"), str)
    ]


def _contracts_read(sources: list[dict[str, Any]]) -> set[str]:
    """The dispatches that have a ``contract <dispatch>`` source the sweep read (no unscanned reason)."""
    return {
        s["name"].removeprefix("contract ")
        for s in sources
        if isinstance(s.get("name"), str)
        and s["name"].startswith("contract ")
        and s.get("unscanned") is None
    }


def _unread_rows(
    rows: list[dict[str, Any]],
    unscanned: list[tuple[str, str]],
    read_contracts: set[str] | frozenset[str] = frozenset(),
) -> tuple[set[str], set[str]]:
    """The ids of rows the sweep did not read completely (section 6.3), and the ids of ``cleaned`` rows.

    A cleaned row is a settled row whose dispatch has only the removed-worktree reason, no contract the
    sweep did read (``read_contracts``), and that nothing else keeps unread; the change detector treats it
    as the worktree going away, not as a change. A dispatch with a readable contract beside the removed
    one still has a real result to compare, so it is not exempt and stays unread, as it did before issue 1443.

    Issue 1443: a row whose lifecycle is exactly ``"settled"`` is read although it carries the exit note
    (``NOTE_EXITED_UNREADABLE``: the sweep puts it on every exited row), and although its contract note
    (``NOTE_CONTRACT_UNREADABLE``) and ``contract <dispatch>`` gap stay, provided every unscanned
    ``contract <dispatch>`` source of that dispatch reads exactly ``WORKTREE_GONE_REASON``. Both are exact
    equality. A row with any other unread note, a cut worker-show, any other lifecycle or any other reason
    (``outside root``, ``kept copy refused: ...``, a mixed set) stays unread.
    """
    unread: set[str] = set()
    cleaned: set[str] = set()
    transcript_gap = any(name.startswith("transcript ") for name, _ in unscanned)
    cut_shows = {
        name.removeprefix("orca worker-show ")
        for name, why in unscanned
        if name.startswith("orca worker-show ")
        and any(reason in why for reason in CUT_SHOW_REASONS)
    }
    # why each dispatch's contract could not be read: the texts of its unscanned ``contract`` sources
    reasons: dict[str, set[str]] = {}
    for name, why in unscanned:
        if name.startswith("contract "):
            reasons.setdefault(name.removeprefix("contract "), set()).add(why)
    contract_gaps = set(reasons)
    gone_only = {
        d
        for d, why in reasons.items()
        if why == {WORKTREE_GONE_REASON} and d not in read_contracts
    }
    for row in rows:
        row_id = row["row_id"]
        dispatch = row_id.removeprefix("orca:") if row_id.startswith("orca:") else None
        settled = row.get("lifecycle") == SETTLED
        gone = settled and dispatch in gone_only
        triggers = [note for note in row["notes"] if note.startswith(UNREAD_NOTES)]
        if settled:
            triggers = [note for note in triggers if note != NOTE_EXITED_UNREADABLE]
        if gone:
            triggers = [note for note in triggers if note != NOTE_CONTRACT_UNREADABLE]
        if triggers:
            unread.add(row_id)
        elif dispatch is not None and (
            dispatch in cut_shows or (dispatch in contract_gaps and not gone)
        ):
            unread.add(row_id)
        elif row_id.startswith("transcript:") and transcript_gap:
            unread.add(row_id)  # coarse on purpose: it errs towards unread
        elif gone:
            cleaned.add(row_id)
    return unread, cleaned


def observe(
    payload: object, root: Path, recorded_window: str | None = None
) -> Observation | Unusable:
    """Validate ``payload`` and build the observation, or say why it cannot be used.

    Checks in order, the first failure decides: a known ``schema_version``; a non-empty
    ``observed_at``; ``rows`` a list of well-formed rows with unique ids; ``scope.root`` equal to
    ``root``; ``window`` equal to ``recorded_window`` when one is recorded; ``sources`` a list;
    ``scope.runs`` a list of strings, of any length (the Runs the sweep read say nothing about where
    the wake goes: the module finds the coordinator Run itself). The returned ``run`` is empty.
    """
    if not isinstance(payload, dict):
        return _unusable("payload")
    if payload.get("schema_version") not in KNOWN_SCHEMA_VERSIONS:
        return _unusable("schema_version")
    observed_at = payload.get("observed_at")
    if not isinstance(observed_at, str) or not observed_at:
        return _unusable("observed_at")
    raw_rows = payload.get("rows")
    if not isinstance(raw_rows, list):
        return _unusable("rows")
    parsed = [_parse_row(r) for r in raw_rows]
    if any(p is None for p in parsed):
        return _unusable("row")
    rows = [p for p in parsed if p is not None]
    if len({r["row_id"] for r in rows}) != len(rows):
        return _unusable("row_id")
    scope = payload.get("scope")
    scope_root = scope.get("root") if isinstance(scope, dict) else None
    if (
        not isinstance(scope_root, str)
        or Path(scope_root).resolve() != Path(root).resolve()
    ):
        return _unusable("scope_root")
    window = payload.get("window")
    if not isinstance(window, str) or (
        recorded_window is not None and window != recorded_window
    ):
        return _unusable("window")
    sources = payload.get("sources")
    if not isinstance(sources, list) or not all(isinstance(s, dict) for s in sources):
        return _unusable("sources")
    runs = scope.get("runs") if isinstance(scope, dict) else None
    if not isinstance(runs, list) or not all(isinstance(r, str) for r in runs):
        return _unusable("runs")

    unscanned = _unscanned(sources)
    unread, cleaned = _unread_rows(rows, unscanned, _contracts_read(sources))
    # Positive proof that a row that is absent is really gone: nothing is unread, the Run-level
    # worker list was read in full and no transcript source was left unscanned.
    gap = any(
        name.startswith(("orca worker-list",) + tuple(ASK_SOURCE_PREFIXES))
        for name, _ in unscanned
    )
    return Observation(
        observed_at=observed_at,
        run="",
        window=window,
        rows={
            r["row_id"]: Row(
                row_id=r["row_id"],
                class_name=r["class_name"],
                waiting_kind=r["waiting_kind"],
                rule=r["rule"],
                policy=r["policy"],
                person_started=r["person_started"],
                result=r["result"],
                notes=tuple(r["notes"]),
                unread=r["row_id"] in unread,
                cleaned=r["row_id"] in cleaned,
            )
            for r in rows
        },
        complete=not unread and not gap,
    )


# --- the baseline record of one row (sections 6.2 and 6.4) -----------------------------------------


def diff_fields(record: dict[str, Any], row: Row) -> list[str]:
    """The fingerprint fields where ``row`` differs from a stored ``record``.

    A ``cleaned`` row (issue 1443) against a baseline of ``finished`` does not differ in ``class``,
    ``rule`` or ``result``: the worker's worktree was removed, which turns it into "could not determine",
    and that is not a change of the worker. The other fields (``waiting_kind``, ``policy``,
    ``person_started``) are still compared, so a real change on such a row is still reported. When
    nothing else differs, ``changes.detect`` takes the empty answer as "no difference" and drops a
    pending candidate, where an unread row is skipped and keeps its candidate frozen; ``changes.py`` is
    deliberately not edited. A baseline of anything else (a worker that was still ``working``) does
    change and is reported in full.
    """
    ignored = (
        CLEANUP_FIELDS if row.cleaned and record.get("class") == "finished" else ()
    )
    now = row.fields()
    return [
        name
        for name in FINGERPRINT_FIELDS
        if name not in ignored and record.get(name) != now[name]
    ]


def fold(previous: dict[str, Any] | None, row: Row, seen_at: str) -> dict[str, Any]:
    """The baseline record to keep for ``row`` after this observation.

    A row seen for the first time is stored with its fields and ``first_seen_at``; one first seen in
    a terminal ask is also stored ``frozen`` and ``entered_in_ask`` (its ``new_row`` is deferred until
    it leaves the ask). While a row is in a terminal ask its record is frozen: the fields of the last
    observation outside the ask stay, so running, ask, running compares equal and sends nothing.
    Outside an ask the record follows the row.
    """
    if previous is None:
        return {
            **row.fields(),
            "first_seen_at": seen_at,
            "frozen": row.terminal_ask,
            "entered_in_ask": row.terminal_ask,
        }
    if row.terminal_ask:
        return {**previous, "frozen": True}
    return {
        **row.fields(),
        "first_seen_at": previous["first_seen_at"],
        "frozen": False,
        "entered_in_ask": previous.get("entered_in_ask", False),
    }
