"""The fold of the outstanding-decision ledger (issue 989, requirements 5.7, 7.1, 7.2, 7.8).

``fold`` turns the events of every registered source into one row per ask. It is a pure function
of the events it is given: the same sources in any order give a byte-identical ``Fold`` (see
``Fold.to_json``). Status is derived only from closing events (``answered``, ``withdrawn``,
``corrected``), and a closing event counts only when its ``channel`` and ``by`` pair is a released
row of the authority table (requirements 7.1). The ``by`` text of a line is the writer's own claim,
so it is never the whole proof: a ``chat`` closer (always the owner's answer through ``asks
answer``) also has to be read from ``Coordinator.jsonl``, the one file its writer appends to. The
same line in a worktree source or a mirror is an ``invalid_close``; two sources of that name are
trusted by neither (``duplicate_source``). A ``selection`` closer is written into the worktree
source of its ask, so it cannot be bound to a file and is taken as written (not verified against
the transcript: a limit recorded in ``docs/reference/decision-ledger.md``). Annotations (``flagged``, ``classified``,
``decided``, ``repaired``, ``source_retired``) and unknown event names never change status, so
worker completion, ``asks.json`` resolutions, nudges and Decide output cannot close an entry.

The answer, its channel and its location are returned as ``Fold.resolved`` (separate resolved
history), never inside the rows of ``Fold.outstanding``.
"""

from __future__ import annotations

import json
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import asdict, dataclass, replace
from datetime import datetime
from typing import Any

from . import decision_record as record
from .decision_record import Problem
from .decision_store import COORDINATOR_SOURCE, ReadResult, Source

CLOSING_EVENTS = ("answered", "withdrawn", "corrected")
# The one source a ``chat`` closer is released from: the Coordinator checkout's own file.
COORDINATOR_FILE = f"{COORDINATOR_SOURCE}.jsonl"
# Policy order of the channels when two closing events carry the same time (requirements 5.7).
# ``worker_session`` is not in the ordering rule; it ranks last and is not released in version 1.
CHANNEL_RANK = {
    "selection": 0,
    "chat": 1,
    "relay": 2,
    "dashboard": 3,
    "worker_session": 4,
}
_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"


# ------------------------------------------------------------------ ordering


def closing_order_key(event: dict, source: str = "", offset: int = 0) -> tuple:
    """Sort key of a closing event: ``(evidence_at or +inf, channel rank, source name, byte offset)``.

    A null ``evidence_at`` sorts after every time (written here as a leading boolean, because a
    string and ``+inf`` do not compare). The times are UTC ``YYYY-MM-DDTHH:MM:SSZ``, so string
    order is time order. This is a policy order, not a claim about which human action came first.
    """
    at = event.get("evidence_at")
    rank = CHANNEL_RANK.get(event.get("channel"), len(CHANNEL_RANK))
    return (at is None, at or "", rank, source, offset)


@dataclass(frozen=True)
class Located:
    """An event with the source file name and byte offset it was read from."""

    event: dict
    source: str
    offset: int

    @property
    def key(self) -> tuple:
        return closing_order_key(self.event, self.source, self.offset)

    @property
    def event_id(self) -> str:
        return self.event["event_id"]


def _released(event: dict, source: str = "", coordinator: str | None = None) -> bool:
    """True when the ``channel`` and ``by`` pair of a closing event is a released authority row.

    ``selection`` is written by the asks engine module, ``chat`` by a coordinator's
    ``superclaude asks answer``; ``relay`` has no writer in version 1; ``dashboard`` and
    ``worker_session`` are released only by their constants (both False in version 1).

    ``by`` is text any writer of the file can type, so a ``chat`` closer is also released only
    when ``source`` (the file the line was read from) is ``coordinator``, the trusted name of the
    Coordinator's own file, or None when that name is not trusted (``fold``). ``asks answer`` is
    the only writer of a chat closer and appends to that file alone.
    """
    channel, by = event.get("channel"), event.get("by")
    if not isinstance(by, str):
        return False
    if channel == "selection":
        return event["event"] == "answered" and by == "engine:asks"
    if channel == "chat":
        return (
            coordinator is not None
            and source == coordinator
            and by.startswith("coordinator:")
            and len(by) > len("coordinator:")
        )
    if channel == "worker_session":
        return record.WORKER_SESSION_CLOSURE_RELEASED and by == "engine:asks"
    if channel == "dashboard":
        return (
            record.DASHBOARD_ANSWERS_RELEASED
            and by.startswith("dashboard:")
            and len(by) > len("dashboard:")
        )
    return False


# ---------------------------------------------------------------- time to answer


def _seconds(
    status: str | None, asked_at: str | None, evidence_at: str | None
) -> tuple[int | None, str | None]:
    if status != "answered":
        return None, None  # open or withdrawn: no time to answer, and no reason either
    if not asked_at:
        return None, "asked_at_missing"
    if not evidence_at:
        return None, "evidence_at_missing"
    seconds = int(
        (
            datetime.strptime(evidence_at, _TIME_FORMAT)
            - datetime.strptime(asked_at, _TIME_FORMAT)
        ).total_seconds()
    )
    if seconds < 0:
        return None, "negative"  # never clamped
    return seconds, None


def time_to_answer(row: Any) -> tuple[int | None, str | None]:
    """``(seconds, None)`` or ``(None, reason)`` for a resolved-history entry.

    Seconds are ``evidence_at`` minus ``asked_at``; never computed from scan time. Reasons:
    ``asked_at_missing``, ``evidence_at_missing``, ``negative``. An entry that is not an answer
    gives ``(None, None)``. ``row`` needs ``status``, ``asked_at`` and ``evidence_at``.
    """
    return _seconds(row.status, row.asked_at, row.evidence_at)


# ------------------------------------------------------------------- results


@dataclass(frozen=True)
class Flag:
    """A computed flag of one ask; ``detail`` lists the event ids (or ask ids) it concerns."""

    name: str
    ask_id: str
    detail: tuple[str, ...] = ()


@dataclass(frozen=True)
class Row:
    """One ask. Holds no answer: that is in ``Fold.resolved``. ``asked`` fields are None when no
    source holds an ``asked`` line (the row then carries ``missing_evidence``)."""

    ask_id: str
    status: str  # "open", "answered" or "withdrawn"
    flags: tuple[str, ...] = ()
    code: str | None = None
    kind: str | None = None
    question: str | None = None
    options: list | None = None
    worktree: str | None = None
    session: str | None = None
    run: str | None = None
    dispatch: str | None = None
    asked_at: str | None = None
    payload_hash: str | None = None
    source: str | None = None  # file name of the source that holds the ``asked`` line


@dataclass(frozen=True)
class Resolved:
    """The resolved history of one answered or withdrawn ask: the closing event that applies."""

    ask_id: str
    status: str  # "answered" or "withdrawn"
    answer: str | None
    channel: str
    by: str
    match: str
    via: str  # the event name that set the status: answered, withdrawn or corrected
    event_id: str
    at: str
    evidence: dict
    evidence_at: str | None
    source: str  # file name of the source that holds the closing event
    offset: int
    asked_at: str | None
    seconds: int | None
    seconds_reason: str | None
    selected_options: list | None = None
    shared_span: bool | None = None


@dataclass(frozen=True)
class Fold:
    """The folded ledger. ``complete`` is False when any source is missing, unreadable, damaged
    (damage no ``torn_tail`` flag or ``repaired`` range acknowledges) or written by a newer format."""

    rows: list[Row]
    resolved: list[Resolved]
    flags: list[Flag]
    problems: list[Problem]
    coverage: dict[
        str, str
    ]  # source file name -> "ok", "damaged", "newer_version", ...
    skipped_newer: int
    complete: bool

    @property
    def outstanding(self) -> list[Row]:
        return [row for row in self.rows if row.status == "open"]

    def to_json(self) -> str:
        """Canonical text of the whole fold: equal folds give equal bytes."""
        return json.dumps(
            asdict(self), sort_keys=True, ensure_ascii=False, separators=(",", ":")
        )


# ---------------------------------------------------------------------- fold


def _file_name(name: str) -> str:
    return name if name.endswith(".jsonl") else f"{name}.jsonl"


def _label(result: ReadResult) -> str:
    if result.file_problems:
        return result.file_problems[0].reason
    if result.damage:
        return "damaged"
    if result.skipped_newer:
        return "newer_version"
    return "ok"


def _differs(event: dict, other: dict) -> bool:
    """Different terminal state (answer versus withdrawal) or different answer text."""

    def state(e: dict) -> str:
        return "withdrawn" if e["event"] == "withdrawn" else "answered"

    return state(event) != state(other) or event.get("answer") != other.get("answer")


@dataclass
class _Settled:
    applied: Located | None
    status: str
    flags: list[Flag]


def _settle(
    ask_id: str, items: list[Located], has_asked: bool, coordinator: str | None
) -> _Settled:
    """Status and computed flags of one ask from its closing events (requirements 5.7, 7.8)."""
    flags: list[Flag] = []
    valid = sorted(
        (loc for loc in items if _released(loc.event, loc.source, coordinator)),
        key=lambda loc: loc.key,
    )
    invalid = [
        loc for loc in items if not _released(loc.event, loc.source, coordinator)
    ]
    base = [loc for loc in valid if loc.event["event"] != "corrected"]
    # A correction counts only when it names a closing event that stands: a base one, or an
    # earlier correction. Otherwise it is ignored and shown as ``invalid_close``.
    known = {loc.event_id for loc in base}
    corrections: list[Located] = []
    for loc in valid:
        if loc.event["event"] != "corrected":
            continue
        if loc.event["corrects"] in known:
            corrections.append(loc)
            known.add(loc.event_id)
        else:
            invalid.append(loc)
    applied = base[0] if base else None
    if base:
        first = base[0]
        clash = [loc for loc in base[1:] if _differs(loc.event, first.event)]
        involved = [first, *clash]
        ids = {loc.event_id for loc in involved}
        settled = any(c.event["corrects"] in ids for c in corrections)
        if clash and not settled:
            flags.append(
                Flag("double_close", ask_id, tuple(loc.event_id for loc in involved))
            )
    if corrections:
        applied = corrections[-1]
    if invalid:
        flags.append(
            Flag(
                "invalid_close", ask_id, tuple(sorted(loc.event_id for loc in invalid))
            )
        )
    if not has_asked and items:
        flags.append(
            Flag(
                "missing_evidence", ask_id, tuple(sorted(loc.event_id for loc in items))
            )
        )
    if any(loc.event.get("evidence_at") is None for loc in valid):
        flags.append(
            Flag(
                "no_evidence_time",
                ask_id,
                tuple(
                    loc.event_id
                    for loc in valid
                    if loc.event.get("evidence_at") is None
                ),
            )
        )
    if applied is None:
        status = "open"
    elif applied.event["event"] == "corrected":
        status = applied.event["status"]
    else:
        status = applied.event["event"]
    return _Settled(applied, status, flags)


def _resolved(loc: Located, status: str, asked_at: str | None) -> Resolved:
    event = loc.event
    seconds, reason = _seconds(status, asked_at, event.get("evidence_at"))
    return Resolved(
        ask_id=event["ask_id"],
        status=status,
        answer=event.get("answer"),
        channel=event["channel"],
        by=event["by"],
        match=event["match"],
        via=event["event"],
        event_id=event["event_id"],
        at=event["at"],
        evidence=event["evidence"],
        evidence_at=event.get("evidence_at"),
        source=loc.source,
        offset=loc.offset,
        asked_at=asked_at,
        seconds=seconds,
        seconds_reason=reason,
        selected_options=event.get("selected_options"),
        shared_span=event.get("shared_span"),
    )


def fold(
    sources: Iterable[tuple[str, ReadResult]], *, registered: Iterable[Source] = ()
) -> Fold:
    """Fold the events of every source into rows, resolved history, flags and coverage.

    ``sources`` pairs each source's file name (``issue-989.jsonl``, ``Coordinator.jsonl``; a name
    without ``.jsonl`` gets it) with its ``read_source`` or ``read_registered`` result; the name
    is the "source name" of the closing order. ``registered`` are the registered checkouts: one
    that has no entry in ``sources`` is missing evidence (``missing_source``), never an empty
    ledger. The result does not depend on the order of ``sources``.

    A ``chat`` closer is released only from the source named ``Coordinator.jsonl``. When two
    sources carry that name (a worktree folder called ``Coordinator``) neither is trusted: the fold
    is incomplete (coverage and problem ``duplicate_source``) and no chat closer is released.
    """
    named = sorted(
        ((_file_name(name), result) for name, result in sources), key=lambda p: p[0]
    )
    copies = [name for name, _ in named].count(COORDINATOR_FILE)
    coordinator = COORDINATOR_FILE if copies == 1 else None
    asked: dict[str, Located] = {}
    closers: dict[str, list[Located]] = defaultdict(list)
    problems: list[Problem] = []
    coverage: dict[str, str] = {}
    skipped = 0
    for name, result in named:
        coverage[name] = _label(result)
        skipped += result.skipped_newer
        problems += [*result.file_problems, *result.damage]
        for event, offset in zip(result.events, result.offsets, strict=True):
            loc = Located(event, name, offset)
            if event["event"] == "asked":
                held = asked.get(event["ask_id"])
                if held is None or (name, offset) < (held.source, held.offset):
                    asked[event["ask_id"]] = loc
            elif event["event"] in CLOSING_EVENTS:
                closers[event["ask_id"]].append(loc)
    if copies > 1:  # two claimants of the trusted name: say so, trust neither
        coverage[COORDINATOR_FILE] = "duplicate_source"
        problems.append(Problem(COORDINATOR_FILE, -1, "duplicate_source"))
    for source in registered:
        name = _file_name(source.name)
        if name not in coverage:
            coverage[name] = "missing_source"
            problems.append(Problem(name, -1, "missing_source"))

    rows: list[Row] = []
    resolved: list[Resolved] = []
    flags: list[Flag] = []
    for ask_id in sorted(asked.keys() | closers.keys()):
        head = asked.get(ask_id)
        settled = _settle(
            ask_id, closers.get(ask_id, []), head is not None, coordinator
        )
        asked_at = head.event["asked_at"] if head else None
        if settled.applied is not None and settled.status != "open":
            resolved.append(_resolved(settled.applied, settled.status, asked_at))
        flags += settled.flags
        rows.append(_row(ask_id, head, settled.status))

    # Two open asks with one payload_hash in one source file: one line naming both.
    twins: dict[tuple[str, str], list[str]] = defaultdict(list)
    for row in rows:
        if row.status == "open" and row.source is not None and row.payload_hash:
            twins[(row.source, row.payload_hash)].append(row.ask_id)
    for ids in twins.values():
        if len(ids) > 1:
            flags += [Flag("possible_duplicate", i, tuple(sorted(ids))) for i in ids]

    flags.sort(key=lambda f: (f.ask_id, f.name, f.detail))
    by_ask: dict[str, list[str]] = defaultdict(list)
    for flag in flags:
        by_ask[flag.ask_id].append(flag.name)
    rows = [replace(row, flags=tuple(sorted(set(by_ask[row.ask_id])))) for row in rows]
    rows.sort(key=lambda r: (r.asked_at is None, r.asked_at or "", r.ask_id))
    resolved.sort(key=lambda r: (r.evidence_at is None, r.evidence_at or "", r.ask_id))
    problems.sort(key=lambda p: (p.source, p.offset, p.reason))
    return Fold(
        rows=rows,
        resolved=resolved,
        flags=flags,
        problems=problems,
        coverage=dict(sorted(coverage.items())),
        skipped_newer=skipped,
        complete=all(label == "ok" for label in coverage.values()),
    )


def _row(ask_id: str, head: Located | None, status: str) -> Row:
    if head is None:
        return Row(ask_id=ask_id, status=status)
    e = head.event
    return Row(
        ask_id=ask_id,
        status=status,
        code=e["code"],
        kind=e["kind"],
        question=e["question"],
        options=e["options"],
        worktree=e["worktree"],
        session=e["session"],
        run=e["run"],
        dispatch=e["dispatch"],
        asked_at=e["asked_at"],
        payload_hash=e["payload_hash"],
        source=head.source,
    )
