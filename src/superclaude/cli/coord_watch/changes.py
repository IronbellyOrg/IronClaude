"""The change detector of the watcher (issue 1347, Task 7; design-spec.md sections 7.1 to 7.3).

``detect`` compares one observation with the baseline the watcher last delivered and returns the
changes worth a wake. It is a pure function: time comes in only as the ``observed_at`` of the
observation (the observation identity) and the ``now`` stamp that is recorded in new baseline records;
the module reads no clock, starts no process and writes no file. ``DetectorState`` holds only JSON
types, so the state file of Task 8 can store it as it is.

Two baselines come out. ``Detection.baseline`` is what to store now: the input baseline plus silent
bookkeeping only (the seed, a row first seen in a terminal ask, a row that vanished before it was
announced). ``Detection.snapshot`` is what the baseline becomes once the changes of this detection
are delivered; the pending-slot code adopts it on an accepted send.

Rules (section 7.2): ``new_row`` at once for a worker row first seen in a class of ``WAKE_NOW_CLASSES``
(issue 1347, stage 2: a row first seen as "could not determine" is held for ``GRACE_S`` first, recorded
as ``held_at`` in both the baseline and the snapshot; any other class joins silently; a ``pr:`` or
``inbox:`` row skips this class rule and is announced as ``pr_new`` or ``inbox_new``); a difference in a watched field, a disappearance of a row
(only with the positive proof that the scan was complete; a ``pr:`` or ``inbox:`` row that leaves its list is add-only and is not announced, scope ruling of 2026-12-22) and a revert need two distinct observations
at least ``HYSTERESIS_S`` apart; an unread row neither advances nor resets its candidate; a first seed
keeps every row silently and reports nothing (a recovery seed reports the full state). A source whose
first complete read comes after the seed (``DetectorState.sources``) joins the baseline silently, and a
row is only "gone" when its own source was scanned complete in the same observation. An ``inbox:`` row
is add-only (issue 1347, stage 2, Task 12): the inbox is only peeked, so a message that leaves it was
read or dropped past the newest 200 rows (``sweep/inbox_source.py``); neither counts as a change and
its record is dropped silently (and only after a complete read of the inbox).

Decision kinds are muted (issue 989, requirements section 8.7, FR-027): the watcher emits no
``new_decision`` and no decision bootstrap (a ``bootstrap`` with ``full_state`` false), so
``superclaude asks outstanding --if-changed`` is the only change-only decision display. The baseline
still follows a row that enters the decision set, silently, so later changes of that row are compared
with its current fields. ``is_decision_change`` names the muted kinds for the pending-slot code.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

from .observation import (
    INPUT_UNUSABLE,
    SOURCE_INBOX,
    SOURCE_PR,
    SOURCE_WORKERS,
    TERMINAL_ASK,
    Observation,
    Row,
    Unusable,
    diff_fields,
    fold,
    source_of,
)

HYSTERESIS_S = (
    240  # the floor between two distinct observations that confirm a candidate
)
STUCK_TICKS = 6  # unread observations in a row after which a row is ``stuck_partial``
HEALTH_LIMIT = 3  # unusable observations in a row after which the watcher is degraded
BOOTSTRAP_LINES = 20  # a bootstrap lists at most this many rows, then "and N more"
KIND_ORDER = (
    "bootstrap",
    "new_row",
    "new_decision",  # muted, never emitted now; kept so a state file of an earlier run still sorts
    "class_changed",
    "result_changed",
    "row_gone",
    "pr_new",  # the two kinds of the pull-request and inbox sources are urgent (Task 6 sorts them first)
    "inbox_new",
    "watch_degraded",
    "watch_recovered",
    "watch_fault",  # the not_seeded notice of ``fault.json`` (pending.py); urgent, never part of a detection
)
# The grace hold (issue 1347, stage 2, Task 5): a worker row first seen as "could not determine" waits this
# long before it wakes the coordinator; one first seen in a class of ``WAKE_NOW_CLASSES`` wakes at once, and
# one first seen in any other class joins the baseline silently. A worker that is live but silent wakes at
# once, because a worker sitting idle unnoticed is the case the watch exists for (issue 1599). The names are
# exact members of ``sweep.models.CLASSES``.
GRACE_S = 600
SILENT_CLASS = "live but silent"
WAKE_NOW_CLASSES = ("waiting on a person", "finished", "stalled (proved)", SILENT_CLASS)
UNKNOWN_CLASS = "could not determine"
WORKING_CLASS = "working"
# The fields a change may move and still be recorded without a wake (``_own_work``).
_OWN_WORK_FIELDS = frozenset({"class", "rule", "progress"})
# The kind a new row is announced as, by the source of its id; every other source is ``new_row``.
NEW_KINDS = {SOURCE_PR: "pr_new", SOURCE_INBOX: "inbox_new"}
_STAMP = "%Y-%m-%dT%H:%M:%SZ"


@dataclass(frozen=True)
class DetectorState:
    """What the detector carries between ticks (JSON types only)."""

    baseline: dict[str, dict[str, Any]] = field(default_factory=dict)
    candidates: dict[str, dict[str, Any]] = field(default_factory=dict)
    unread_ticks: dict[str, int] = field(default_factory=dict)
    consecutive_unreadable: int = 0
    degraded: bool = False
    seeded: bool = False
    # Source key (``observation.SOURCE_*``) to the observed_at of its first complete read. A source that
    # first reads complete after the seed joins the baseline silently; a failed or partial read never sets
    # a marker and never makes a row of that source "gone". A seeded state with no ``workers`` marker (an
    # old file) is read as having it, so a new worker row is still announced at once.
    sources: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class Detection:
    """The result of one ``detect``: the changes and the state to carry on with."""

    changes: tuple[dict[str, Any], ...]
    baseline: dict[str, dict[str, Any]]
    snapshot: dict[str, dict[str, Any]]
    candidates: dict[str, dict[str, Any]]
    unread_ticks: dict[str, int]
    stuck_partial: tuple[str, ...]
    consecutive_unreadable: int
    degraded: bool
    seeded: bool
    complete: bool
    sources: dict[str, str] = field(default_factory=dict)

    @property
    def quiet(self) -> bool:
        return not self.changes

    def state(self) -> DetectorState:
        """The state to store now (``baseline`` holds only silent bookkeeping)."""
        return DetectorState(
            self.baseline,
            self.candidates,
            self.unread_ticks,
            self.consecutive_unreadable,
            self.degraded,
            self.seeded,
            self.sources,
        )


def epoch(text: str) -> float | None:
    """Seconds since the epoch of an ``observed_at`` stamp, or None when it does not parse."""
    try:
        return datetime.strptime(text, _STAMP).replace(tzinfo=timezone.utc).timestamp()
    except (TypeError, ValueError):
        return None


def _change(kind: str, row_id: str, frm: Any, to: Any, **extra: Any) -> dict[str, Any]:
    return {"kind": kind, "row_id": row_id, "from": frm, "to": to, **extra}


def is_decision_change(change: dict[str, Any]) -> bool:
    """A change of a muted decision kind: ``new_decision`` or the first-seed decision bootstrap.

    A recovery bootstrap (``full_state`` true) lists every row and is not a decision kind. State
    files of earlier runs may still hold the muted kinds in a pending slot or an obligation list.
    """
    kind = change.get("kind")
    return kind == "new_decision" or (
        kind == "bootstrap" and change.get("full_state") is False
    )


def _sorted(changes: list[dict[str, Any]]) -> tuple[dict[str, Any], ...]:
    return tuple(
        sorted(changes, key=lambda c: (KIND_ORDER.index(c["kind"]), c["row_id"]))
    )


def _bootstrap(rows: list[Row], full_state: bool) -> dict[str, Any]:
    listed = [
        {"row_id": r.row_id, "class": r.class_name, "waiting_kind": r.waiting_kind}
        for r in rows[:BOOTSTRAP_LINES]
    ]
    return _change(
        "bootstrap",
        "",
        None,
        None,
        full_state=full_state,
        rows=listed,
        more=max(0, len(rows) - BOOTSTRAP_LINES),
    )


def _health_only(obs: Unusable | Observation, state: DetectorState) -> Detection:
    """A tick that read nothing usable: count it and, at the health limit, report it once."""
    count = state.consecutive_unreadable + 1
    changes: list[dict[str, Any]] = []
    degraded = state.degraded
    if count >= HEALTH_LIMIT and not degraded:
        reason = obs.detail if isinstance(obs, Unusable) else INPUT_UNUSABLE
        changes.append(_change("watch_degraded", "", None, reason))
        degraded = True
    return Detection(
        changes=_sorted(changes),
        baseline=state.baseline,
        snapshot=state.baseline,
        candidates=state.candidates,
        unread_ticks=state.unread_ticks,
        stuck_partial=(),
        consecutive_unreadable=count,
        degraded=degraded,
        seeded=state.seeded,
        complete=False,
        sources=state.sources,  # an unreadable tick keeps every marker
    )


def _seed(
    obs: Observation, state: DetectorState, now: str, recovery: bool
) -> Detection:
    """The first seed (or a recovery): every row goes into the baseline now, silently.

    Only a complete observation seeds; an incomplete one leaves the state missing. The seed reports
    nothing (the outstanding decisions are shown by ``asks outstanding``, not by a wake); a recovery
    reports the full state.
    """
    if not obs.complete:
        return Detection(
            changes=(),
            baseline=state.baseline,
            snapshot=state.baseline,
            candidates=state.candidates,
            unread_ticks=state.unread_ticks,
            stuck_partial=(),
            consecutive_unreadable=0,
            degraded=state.degraded,
            seeded=False,
            complete=False,
            sources=state.sources,
        )
    rows = [obs.rows[i] for i in sorted(obs.rows)]
    baseline = {
        r.row_id: {
            **fold(None, r, now),
            "entered_in_ask": False,  # the seed is silent: no deferred new_row
            "seeded_in_ask": r.terminal_ask,  # but its pre-ask fields are unknown
        }
        for r in rows
    }
    changes: list[dict[str, Any]] = []
    if recovery:
        changes.append(_bootstrap(rows, True))
    return Detection(
        changes=_sorted(changes),
        baseline=baseline,
        snapshot=baseline,
        candidates={},
        unread_ticks={},
        stuck_partial=(),
        consecutive_unreadable=0,
        degraded=False,
        seeded=True,
        complete=True,
        # every source scanned complete at the seed has its marker from now on (workers always: the
        # seed needs a complete scan); a source that fails here gets its marker when it first reads
        sources={key: obs.observed_at for key in sorted(obs.scanned_sources)},
    )


def _own_work(diff: list[str], prev: dict[str, Any], row: Row) -> bool:
    """A confirmed change that is only a session starting or ending a spell of work (issue 1599).

    A session with no Dispatch (the coordinator's own) moves between working and could not determine
    each time it replies or rests, and a row whose Dispatch was already settled can move the same
    way; a silent worker that replies again needs nothing. None of these wakes anybody. A settled
    session that replied again and then rests usually reads live but silent instead, and that does
    wake: it is the idle worker the watch exists for.
    """
    if "class" not in diff or not _OWN_WORK_FIELDS.issuperset(diff):
        return False
    old, new = prev.get("class"), row.class_name
    if old == SILENT_CLASS and new == WORKING_CLASS:
        return True
    ended = row.row_id.startswith("transcript:") or bool(
        prev.get("settled") and row.settled
    )
    return ended and {old, new} == {WORKING_CLASS, UNKNOWN_CLASS}


def _was_decision(record: dict[str, Any]) -> bool:
    return record.get("waiting_kind") is not None and record.get("rule") != TERMINAL_ASK


def detect(
    obs: Observation | Unusable,
    state: DetectorState,
    now: str,
    *,
    recovery: bool = False,
) -> Detection:
    """Compare ``obs`` with the baseline of ``state``; never changes its arguments.

    ``now`` is stored as ``first_seen_at`` of new baseline records. ``recovery`` makes a seeding
    detection send a full-state bootstrap (a new epoch after a quarantined state file).
    """
    at = epoch(obs.observed_at) if isinstance(obs, Observation) else None
    if isinstance(obs, Observation) and at is None:
        obs = Unusable(INPUT_UNUSABLE, "observed_at")
    if isinstance(obs, Unusable):
        return _health_only(obs, state)
    if not state.seeded:
        return _seed(obs, state, now, recovery)
    assert at is not None

    baseline = {k: dict(v) for k, v in state.baseline.items()}
    snapshot = {k: dict(v) for k, v in state.baseline.items()}
    candidates = {k: dict(v) for k, v in state.candidates.items()}
    unread_ticks = dict(state.unread_ticks)
    changes: list[dict[str, Any]] = []
    stuck: list[str] = []
    scanned = obs.scanned_sources
    # a seeded state without a ``workers`` marker (an old file) counts as having it
    markers = {SOURCE_WORKERS: obs.observed_at, **state.sources}

    def confirmed(cand: dict[str, Any]) -> bool:
        first = epoch(cand["first_obs_at"])
        return (
            first is not None
            and obs.observed_at != cand["last_obs_id"]
            and at - first >= HYSTERESIS_S
        )

    def candidate(kind: str, frm: Any, to: Any) -> dict[str, Any]:
        return {
            "kind": kind,
            "from": frm,
            "to": to,
            "first_obs_at": obs.observed_at,
            "agree_count": 1,
            "last_obs_id": obs.observed_at,
        }

    def announce(row: Row) -> None:
        kind = NEW_KINDS.get(source_of(row.row_id), "new_row")
        changes.append(_change(kind, row.row_id, None, row.fields()))

    for row_id in sorted(obs.rows):
        row = obs.rows[row_id]
        prev = state.baseline.get(row_id)
        diff_key, gone_key = f"diff:{row_id}", f"gone:{row_id}"
        candidates.pop(gone_key, None)  # a row that reappears clears its disappearance
        if row.unread:
            unread_ticks[row_id] = unread_ticks.get(row_id, 0) + 1
            if unread_ticks[row_id] >= STUCK_TICKS:
                stuck.append(row_id)
        else:
            unread_ticks.pop(row_id, None)

        if prev is None:
            source = source_of(row_id)
            if source not in markers:
                # the first rows of a source that had no complete read at the seed: they join the
                # baseline silently, like the seed; rows of a source not read complete now wait. Every
                # silent record is written to both maps and says when it joined (``joined_at``, kept out
                # of the fingerprint), so an accepted resend of an older slot can carry it over.
                if source in scanned:
                    record = {
                        **fold(None, row, now),
                        "entered_in_ask": False,
                        "seeded_in_ask": row.terminal_ask,
                        "joined_at": obs.observed_at,
                    }
                    baseline[row_id] = snapshot[row_id] = record
                continue
            if (
                row.terminal_ask
            ):  # stored frozen; its new_row waits until it leaves the ask
                record = fold(None, row, now)
                baseline[row_id] = snapshot[row_id] = record
            elif source != SOURCE_WORKERS or row.class_name in WAKE_NOW_CLASSES:
                # a pull request or inbox message never goes through the class rule; a worker row in a
                # wake-now class is announced at once
                announce(row)
                snapshot[row_id] = fold(None, row, now)
            else:
                # any other worker class joins silently; "could not determine" is held for GRACE_S
                stamp = "held_at" if row.class_name == UNKNOWN_CLASS else "joined_at"
                record = {**fold(None, row, now), stamp: obs.observed_at}
                baseline[row_id] = snapshot[row_id] = record
            continue
        if prev.get("entered_in_ask"):
            if not row.terminal_ask:  # it left the ask: announce it now
                announce(row)
                snapshot[row_id] = fold(None, row, prev.get("first_seen_at", now))
            continue
        if row.terminal_ask:  # frozen: the ask itself moves nothing
            continue
        if prev.get("held_at") is not None:
            # a held row (after the terminal-ask guard: a held row in an ask stays frozen and keeps its
            # original ``held_at``). The time is read only through ``obs.observed_at``.
            held = epoch(prev["held_at"])
            expired = held is None or at - held >= GRACE_S
            if row.class_name in WAKE_NOW_CLASSES or (
                row.class_name == UNKNOWN_CLASS and expired
            ):
                # a real change, or a stuck row: announce once; the snapshot clears the hold
                announce(row)
                snapshot[row_id] = fold(prev, row, now)
            elif row.class_name != UNKNOWN_CLASS:
                baseline[row_id] = snapshot[row_id] = fold(prev, row, now)  # promoted
            continue
        if prev.get("seeded_in_ask") and not row.decision:
            # seeded while in a terminal ask: its fields from before the ask are unknown, so what
            # it looks like after the ask is adopted silently, not reported as a class change
            baseline[row_id] = snapshot[row_id] = fold(
                None, row, prev.get("first_seen_at", now)
            )
            candidates.pop(diff_key, None)
            continue
        if row.decision and not _was_decision(prev):
            # a row entering the decision set: nothing is sent (the kind is muted), but the baseline
            # follows it now, so a later change of the row is compared with its current fields
            baseline[row_id] = snapshot[row_id] = fold(prev, row, now)
            candidates.pop(diff_key, None)
            continue
        if row.unread:  # neither advances nor resets a candidate
            continue
        diff = diff_fields(prev, row)
        if not diff:
            candidates.pop(diff_key, None)  # a revert before confirmation sends nothing
            if bool(prev.get("settled")) != row.settled:
                # not a compared field, so it is kept current here (issue 1599)
                baseline[row_id] = snapshot[row_id] = {**prev, "settled": row.settled}
            continue
        kind = "result_changed" if diff == ["result"] else "class_changed"
        frm = {f: prev.get(f) for f in diff}
        to = {f: row.fields()[f] for f in diff}
        cand = candidates.get(diff_key)
        if cand is None or cand["kind"] != kind or cand["to"] != to:
            candidates[diff_key] = candidate(kind, frm, to)
        elif confirmed(cand):
            candidates.pop(diff_key)
            snapshot[row_id] = fold(prev, row, now)
            if _own_work(diff, prev, row):
                baseline[row_id] = snapshot[row_id]  # recorded, no wake
            else:
                changes.append(_change(kind, row_id, frm, to))

    for row_id in sorted(set(state.baseline) - set(obs.rows)):
        prev = state.baseline[row_id]
        candidates.pop(f"diff:{row_id}", None)
        if (
            source_of(row_id) not in scanned
        ):  # a partial scan of its source removes nothing, a held row's hold included
            continue
        if prev.get("entered_in_ask") or prev.get("held_at") is not None:
            # it was never announced, so it is not "gone" (a held row just drops its hold)
            baseline.pop(row_id, None)
            snapshot.pop(row_id, None)
            continue
        if source_of(row_id) in (SOURCE_INBOX, SOURCE_PR):
            # add-only (issue 1347, stage 2, Task 12; Task 11 after the owner's ruling of 2026-12-22 that the
            # merged pull request check moves to issue 1593): the inbox is only peeked, so a message that is
            # no longer there was read by the coordinator or dropped past the newest 200 rows
            # (``sweep/inbox_source.py``), and a pull request that is no longer in the open list was closed
            # or merged; neither counts as a change, so the record is just dropped
            baseline.pop(row_id, None)
            snapshot.pop(row_id, None)
            continue
        gone_key = f"gone:{row_id}"
        cand = candidates.get(gone_key)
        if cand is None:
            candidates[gone_key] = candidate("row_gone", fields_of(prev), None)
        elif confirmed(cand):
            changes.append(_change("row_gone", row_id, fields_of(prev), None))
            candidates.pop(gone_key)
            snapshot.pop(row_id, None)
    for row_id in [i for i in unread_ticks if i not in obs.rows]:
        del unread_ticks[row_id]

    for key in sorted(scanned):  # the first complete read of a source sets its marker
        markers.setdefault(key, obs.observed_at)

    degraded = state.degraded
    if degraded and obs.complete:
        changes.append(_change("watch_recovered", "", None, None))
        degraded = False
    return Detection(
        changes=_sorted(changes),
        baseline=baseline,
        snapshot=snapshot,
        candidates=candidates,
        unread_ticks=unread_ticks,
        stuck_partial=tuple(stuck),
        consecutive_unreadable=0,
        degraded=degraded,
        seeded=True,
        complete=obs.complete,
        sources=markers,
    )


def fields_of(record: dict[str, Any]) -> dict[str, Any]:
    """The watched fields of a baseline record, for a ``row_gone`` change."""
    return {
        name: record.get(name)
        for name in (
            "class",
            "waiting_kind",
            "rule",
            "policy",
            "person_started",
            "result",
        )
    }
