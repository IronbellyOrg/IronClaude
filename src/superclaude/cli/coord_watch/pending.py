"""The pending wake and its delivery (issue 1347, Task 8; design-spec.md sections 8.1 to 8.4).

One slot holds the one event that is not delivered yet. The rules, in the words of the design:

* State (a), with the slot in it, is on disk *before* any send; a failed write raises and nothing is
  sent.
* A tick that finds a slot resends the same payload first.
* An accepted send writes state (b): the baseline of the event's snapshot, ``seq`` plus one, the
  obligations cleared, ``send_refusals`` back to 0.
* A refused send keeps the slot (``attempts`` and ``send_refusals`` count up; two in a row give the
  outcome ``send_refused``). An uncertain send (no answer, timeout, an answer that cannot be read)
  keeps the slot with ``duplicate_possible`` true and gives the outcome ``send_uncertain``.
* New changes before a successful send replace the slot with one combined event that names the old
  id in ``supersedes``. Positive facts of the old event that the new list no longer holds stay as
  obligations until a send that carries them is accepted; at 50 of them the watcher sets ``degraded``
  and adds a ``watch_degraded`` change instead of dropping any.

The send is a callable passed in, so nothing here starts a process, and the writer is injectable so a
test can stop the run at any write.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Callable
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

from superclaude.cli.engine.state import write_atomic

from . import state as watch_state
from .changes import (
    BOOTSTRAP_LINES,
    KIND_ORDER,
    Detection,
    detect,
    is_decision_change,
)
from .observation import Observation, Unusable
from .state import WatchState

ACCEPTED, REFUSED, UNCERTAIN = "accepted", "refused", "uncertain"
SKIPPED = "skipped"  # no send was started (too little time left): the outcome is send_uncertain
STATE_INVALID = "state_invalid"
NOT_SEEDED = (
    "not_seeded"  # a first scan that was read but is not complete: nothing is seeded
)
SEND_REFUSED = "send_refused"
SEND_UNCERTAIN = "send_uncertain"
OBLIGATION_BOUND = 50
# class_changed is not kept as an obligation: a class change that is still true is found again after
# the hysteresis floor, and one that reverted is dropped (section 8.3). The decision kinds are muted
# (issue 989), so ``new_decision`` is no obligation any more.
OBLIGATION_KINDS = (
    "bootstrap",
    "new_row",
    "result_changed",
    "row_gone",
    "pr_new",
    "inbox_new",
    "watch_degraded",
    "watch_recovered",
)
# The kinds that remove a row from the baseline once delivered.
GONE_KINDS = ("row_gone",)
# The baseline records that say a row was admitted silently in a tick (the grace hold and the late join).
CARRY_KEYS = ("held_at", "joined_at")
HEADER = "[SWEEP-CHANGE]"
# The wire copy of an event is bounded (issue 1347, stage 2, Task 6); the full event is kept on disk.
MAX_WIRE_CHANGES = 50
MAX_WIRE_BYTES = 32768
EVENTS_DIR = "events"
KEEP_EVENTS = 20

Sender = Callable[
    [str, str, dict[str, Any]], str
]  # (subject, body, payload) -> ACCEPTED|REFUSED|UNCERTAIN|SKIPPED
Saver = Callable[[Path, WatchState], None]


@dataclass(frozen=True)
class TickResult:
    """What one watcher tick did: ``outcome`` is a reason token or None."""

    outcome: str | None
    event_id: str | None
    state: WatchState | None


def _text(value: Any) -> str:
    if value is None:
        return "none"
    if isinstance(value, str):
        return value
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def _lines(changes: list[dict[str, Any]]) -> list[str]:
    lines: list[str] = []
    for c in changes:
        if c["kind"] == "bootstrap":
            for r in c["rows"]:
                lines.append(
                    f"bootstrap {r['row_id']} {r['class']} {_text(r['waiting_kind'])}"
                )
        else:
            lines.append(
                f"{c['kind']} {c['row_id']} {_text(c['from'])} -> {_text(c['to'])}".rstrip()
            )
    return lines


def urgent_first(changes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The wire order: every kind but ``new_row`` and ``bootstrap`` in ``KIND_ORDER`` order, then those two.

    Stable, so rows of one kind keep their stored order; the stored order itself is not changed.
    """
    return sorted(
        changes,
        key=lambda c: (
            c["kind"] in ("new_row", "bootstrap"),
            KIND_ORDER.index(c["kind"]),
        ),
    )


def _keep_event(state_dir: Path, slot: dict[str, Any]) -> None:
    """Save the full event to ``<state folder>/events/<event_id>.json`` before it is sent (kept after acceptance).

    Written once per event id; each write prunes the folder to the newest ``KEEP_EVENTS`` files. A slot
    of an older run has no ``full_event`` in its payload and is skipped. A failed write raises, so
    nothing is sent.
    """
    rel = slot["payload"].get("full_event")
    path = Path(state_dir) / rel if rel else None
    if path is None or path.exists():
        return
    write_atomic(
        path,
        {
            "event_id": slot["event_id"],
            "subject": slot["subject"],
            "supersedes": slot["supersedes"],
            "changes": slot["changes"],
            "lines": _lines(urgent_first(slot["changes"])),
        },
    )
    files = sorted(
        path.parent.glob("*.json"),
        key=lambda p: (p.stat().st_mtime_ns, p.name),
        reverse=True,
    )
    for old in files[KEEP_EVENTS:]:
        old.unlink(missing_ok=True)


def event_id(
    root: str, run: str, epoch: int, seq: int, changes: list[dict[str, Any]]
) -> str:
    """The first 16 hex characters of SHA-256 over the canonical JSON of root, run, epoch, seq, changes."""
    canonical = json.dumps(
        {"root": root, "run": run, "epoch": epoch, "seq": seq, "changes": changes},
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]


def build_event(
    s: WatchState,
    changes: list[dict[str, Any]],
    snapshot: dict[str, dict[str, Any]],
    *,
    observed_at: str,
    complete: bool,
    now: str,
    supersedes: str | None = None,
    duplicate_possible: bool = False,
    recovery: bool = False,
) -> dict[str, Any]:
    """The slot for one event. The payload is immutable once written."""
    eid = event_id(s.root, s.run, s.epoch, s.seq, changes)
    subject = f"Sweep change {eid}"
    ordered = urgent_first(changes)
    # a bootstrap already cut its own row list; its `more` rows count as hidden lines too
    all_lines = len(_lines(ordered)) + sum(
        c.get("more", 0) for c in ordered if c["kind"] == "bootstrap"
    )

    def render(kept: list[dict[str, Any]]) -> tuple[str, dict[str, Any]]:
        shown = _lines(kept)[:BOOTSTRAP_LINES]
        if all_lines - len(shown):
            shown.append(f"and {all_lines - len(shown)} more")
        payload: dict[str, Any] = {
            "source": "coord-watch",
            "version": 1,
            "run": s.run,
            "epoch": s.epoch,
            "seq": s.seq,
            "event_id": eid,
            "kinds": sorted({c["kind"] for c in changes}),
            "changes": kept,
            "coverage": {"complete": complete},
            "snapshot_observed_at": observed_at,
            "full_event": f"{EVENTS_DIR}/{eid}.json",
        }
        if len(kept) < len(changes):
            omitted: dict[str, int] = {}
            for c in ordered[len(kept) :]:
                omitted[c["kind"]] = omitted.get(c["kind"], 0) + 1
            payload["omitted"] = omitted
        if supersedes is not None:
            payload["supersedes"] = supersedes
            payload["duplicate_possible"] = duplicate_possible
        return "\n".join([f"{HEADER} {eid}", *shown]), payload

    # The wire copy: at most MAX_WIRE_CHANGES changes and MAX_WIRE_BYTES, dropped from the tail. A retry
    # after an uncertain send adds ``duplicate_possible`` (``_wire``), so that key is counted here too.
    n = min(len(ordered), MAX_WIRE_CHANGES)
    while True:
        body, payload = render(ordered[:n])
        wire = {
            "subject": subject,
            "body": body,
            "payload": {**payload, "duplicate_possible": True},
        }
        size = len(json.dumps(wire, separators=(",", ":")).encode("utf-8"))
        if n == 0 or size <= MAX_WIRE_BYTES:
            break
        n -= 1
    return {
        "event_id": eid,
        "seq_at_create": s.seq,
        "subject": subject,
        "body": body,
        "payload": payload,
        "changes": changes,
        "snapshot": snapshot,
        "supersedes": supersedes,
        "duplicate_possible": duplicate_possible,
        "first_tried_at": now,
        "attempts": 0,
        "recovery": recovery,
    }


def _marked(record: dict[str, Any]) -> bool:
    """True when a baseline record carries a grace hold or a late join (a ``CARRY_KEYS`` key)."""
    return any(key in record for key in CARRY_KEYS)


def _accept(s: WatchState, slot: dict[str, Any], *, carry: bool = False) -> WatchState:
    """State (b): the baseline of the event's snapshot, ``seq`` plus one, the obligations cleared.

    A candidate for a row the new baseline does not hold is dropped: it has nothing to compare with.

    ``carry`` is set for an accepted resend of an older slot, whose snapshot lacks the records this
    tick wrote (issue 1347, stage 2, F2). Only a record of the live baseline (``s.baseline``) that carries
    ``held_at`` or ``joined_at`` and is missing from the slot's snapshot is kept: never every missing
    key, and never a row that a gone kind of the slot removed (it must not come back).

    A row the snapshot holds with a hold or join marker, and the live baseline also holds, takes the
    live record: a later tick may have cleared the marker (a held row that promoted silently), and the
    older snapshot must not bring the hold back (issue 1618, G1).

    A row both hold that the slot's changes do not name takes the live record too: it may have been
    recorded since without a wake, for example a silent worker that replied (issue 1699). Such a
    row's snapshot record without a marker is still never replaced by a held or joined one.
    """
    baseline = slot["snapshot"]
    if carry:
        removed = {c["row_id"] for c in slot["changes"] if c["kind"] in GONE_KINDS}
        named = {c["row_id"] for c in slot["changes"]}
        baseline = {
            **{
                k: s.baseline[k]
                if k in s.baseline
                and (_marked(v) or (k not in named and not _marked(s.baseline[k])))
                else v
                for k, v in baseline.items()
            },
            **{
                k: v
                for k, v in s.baseline.items()
                if k not in baseline and k not in removed and _marked(v)
            },
        }
    return replace(
        s,
        candidates={
            k: v for k, v in s.candidates.items() if k.split(":", 1)[1] in baseline
        },
        baseline=baseline,
        seq=s.seq + 1,
        pending=None,
        obligations=[],
        send_refusals=0,
    )


def _after_failure(
    s: WatchState, slot: dict[str, Any], result: str
) -> tuple[WatchState, str | None]:
    if (
        result == SKIPPED
    ):  # nothing was started: the slot stays as it is, no duplicate is possible
        return s, SEND_UNCERTAIN
    slot = {**slot, "attempts": slot["attempts"] + 1}
    if (
        result != REFUSED
    ):  # anything but a clear refusal (or an unknown answer) is uncertain
        slot["duplicate_possible"] = True  # the event may already be stored
        return replace(s, pending=slot), SEND_UNCERTAIN
    refusals = s.send_refusals + 1
    return replace(s, pending=slot, send_refusals=refusals), (
        SEND_REFUSED if refusals >= 2 else None
    )


def _wire(slot: dict[str, Any]) -> tuple[str, str, dict[str, Any]]:
    """What goes to the sender. After an uncertain send the payload also says ``duplicate_possible``.

    The stored payload is never changed (it is immutable once written); only this copy is.
    """
    payload = slot["payload"]
    if slot["duplicate_possible"] and payload.get("duplicate_possible") is not True:
        payload = {**payload, "duplicate_possible": True}
    return slot["subject"], slot["body"], payload


def _obligations(
    old: dict[str, Any], fresh: list[dict[str, Any]], kept: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """Positive facts of the old event that the fresh list does not hold, plus the ones already kept."""
    have = {(c["kind"], c["row_id"]) for c in fresh}
    out: list[dict[str, Any]] = []
    for c in [*kept, *old["changes"]]:
        key = (c["kind"], c["row_id"])
        if c["kind"] in OBLIGATION_KINDS and key not in have:
            have.add(key)
            out.append(c)
    return out


# The keys of a snapshot record that are bookkeeping of the announcement, not fields of the row.
_BOOKKEEPING = ("entered_in_ask", "first_seen_at")


def _combined_snapshot(
    old: dict[str, dict[str, Any]],
    new: dict[str, dict[str, Any]],
    merged: list[dict[str, Any]],
    fresh: list[dict[str, Any]],
) -> dict[str, dict[str, Any]]:
    """The snapshot of a replacement event: what accepting it must leave in the baseline.

    The detector compares with the undelivered baseline, so ``new`` still holds the old fields of
    every row whose change is only kept from the old event, and it still holds a row whose removal
    is kept. Start from ``new`` (keeping the rows only ``old`` holds), apply the fields of each kept
    ``result_changed`` (the changed fields are in its ``to``), and only then drop the row of every
    ``row_gone`` the event carries, so a removal is never undone by a field update. Without this,
    accepting the event would announce a change and leave the old state in the baseline, and the same
    change would be announced again after the next confirmation. A row that comes back later is
    announced as a new row.

    One rule covers every kind: a row with a fresh change (new_row, result_changed or class_changed)
    was folded by the detector in this very scan, so its record in ``new`` holds the current fields
    and nothing older from a kept change may overwrite them; only the announcement bookkeeping of a
    kept new_row is carried over.
    """
    snapshot = {**{k: v for k, v in old.items() if k not in new}, **new}
    fresh_keys = {(c["kind"], c["row_id"]) for c in fresh}
    # A row with any fresh change of these kinds was folded by the detector in this very scan, so its
    # record in ``new`` holds the current fields of the row.
    fresh_rows = {
        c["row_id"]
        for c in fresh
        if c["kind"] in ("new_row", "result_changed", "class_changed")
    }
    for change in merged:
        # A kept new_row: the event's own record of the row holds what announcing it set (for example
        # that a row seen in a terminal ask is announced); the detector's record is the undelivered
        # baseline, which does not.
        row_id = change["row_id"]
        if (
            change["kind"] == "new_row"
            and (change["kind"], row_id) not in fresh_keys
            and row_id in old
        ):
            if row_id in fresh_rows and row_id in new:
                # A fresh change confirmed the row's current fields: keep them and take only the
                # announcement bookkeeping of the kept event, never its older fields.
                kept = {k: old[row_id][k] for k in _BOOKKEEPING if k in old[row_id]}
                snapshot[row_id] = {**new[row_id], **kept}
            else:
                snapshot[row_id] = old[row_id]
    for change in merged:
        kind, row_id, to = change["kind"], change["row_id"], change.get("to")
        if (
            kind == "result_changed"
            and row_id
            not in fresh_rows  # a fresh change of any kind holds the current fields
            and row_id in snapshot
            and isinstance(to, dict)
        ):
            snapshot[row_id] = {**snapshot[row_id], **to}
    for change in merged:
        if change["kind"] in GONE_KINDS:
            snapshot.pop(change["row_id"], None)
    return snapshot


def _without_muted(s: WatchState) -> WatchState:
    """Drop the decision kinds that a state file of an earlier run still holds (issue 989, FR-027).

    The watcher no longer emits ``new_decision`` or a decision bootstrap. A slot or an obligation
    list written before that may still carry them; they are dropped silently so an upgrade never
    re-sends one. A slot that held only muted changes is dropped; a mixed slot is replaced by an event
    of the rest that names the old one in ``supersedes`` (the old event may have reached the Run, so
    ``duplicate_possible`` is kept). The snapshot of the slot is kept as it is.
    """
    slot = s.pending
    if slot is not None and any(is_decision_change(c) for c in slot["changes"]):
        kept = [c for c in slot["changes"] if not is_decision_change(c)]
        if kept:
            payload = slot["payload"]
            slot = {
                **build_event(
                    s,
                    kept,
                    slot["snapshot"],
                    observed_at=payload["snapshot_observed_at"],
                    complete=payload["coverage"]["complete"],
                    now=slot["first_tried_at"],
                    supersedes=slot["event_id"],
                    duplicate_possible=slot["duplicate_possible"],
                    recovery=slot.get("recovery", False),
                ),
                "attempts": slot["attempts"],
            }
        else:
            slot = None
    obligations = [c for c in s.obligations if not is_decision_change(c)]
    return replace(s, pending=slot, obligations=obligations)


def deliver(
    s: WatchState,
    d: Detection,
    *,
    observed_at: str,
    now: str,
    send: Sender,
    save: Saver,
    state_dir: Path,
    recovery: bool = False,
    exists: bool = True,
) -> TickResult:
    """Apply one detection to the stored state and send what has to go. See the module docstring.

    ``exists`` is False when ``s`` is not on disk yet, so even a quiet seed is written.
    """
    before = s
    s = _without_muted(s.with_detector(d.state()))
    slot = s.pending
    if slot is not None:
        _keep_event(state_dir, slot)  # a no-op once the event is on disk
        result = send(*_wire(slot))  # the same payload first
        if result == ACCEPTED:
            # This tick's own changes were dropped with the resend. Row changes come back from the
            # baseline, but a health change is emitted only on the flag moving, so keep the
            # pre-tick health and let the next tick report the move.
            # ``carry`` keeps this tick's hold and late-join records, which the old snapshot lacks
            done = replace(
                _accept(s, slot, carry=True),
                degraded=before.degraded,
                consecutive_unreadable=before.consecutive_unreadable,
            )
            save(state_dir, done)
            if slot.get("recovery"):
                watch_state.mark_recovered(state_dir)
            return TickResult(None, slot["event_id"], done)
        s, outcome = _after_failure(s, slot, result)
        slot = s.pending
        fresh = list(d.changes)
        obligations = _obligations(slot, fresh, s.obligations)
        over = len(obligations) >= OBLIGATION_BOUND
        if over:
            # Still over the bound: the watcher stays degraded, so a scan that reads fine now is not
            # "recovered" yet. Without this each failed send would flip the flag and add one more
            # watch_degraded change.
            fresh = [c for c in fresh if c["kind"] != "watch_recovered"]
            obligations = _obligations(slot, fresh, s.obligations)
        merged = [*fresh, *obligations]
        if not merged:  # nothing left to say: drop the slot
            s = replace(s, pending=None, obligations=[])
        else:
            if over:
                if not any(c["kind"] == "watch_degraded" for c in merged):
                    merged.append(
                        {
                            "kind": "watch_degraded",
                            "row_id": "",
                            "from": None,
                            "to": "bound",
                        }
                    )
                s = replace(s, degraded=True)
            if event_id(s.root, s.run, s.epoch, s.seq, merged) != slot["event_id"]:
                snapshot = _combined_snapshot(
                    slot["snapshot"], d.snapshot, merged, fresh
                )
                new = build_event(
                    s,
                    merged,
                    snapshot,
                    observed_at=observed_at,
                    complete=d.complete,
                    now=now,
                    supersedes=slot["event_id"],
                    duplicate_possible=slot["duplicate_possible"],
                    recovery=slot.get("recovery", False) or recovery,
                )
                _keep_event(state_dir, new)
                s = replace(s, pending=new, obligations=obligations)
        save(state_dir, s)
        return TickResult(outcome, s.pending["event_id"] if s.pending else None, s)

    if not d.changes:  # a quiet tick: the state is written only when it moved
        if not exists or s != before:
            save(state_dir, s)
        return TickResult(None, None, s)

    new = build_event(
        s,
        list(d.changes),
        d.snapshot,
        observed_at=observed_at,
        complete=d.complete,
        now=now,
        recovery=recovery,
    )
    _keep_event(state_dir, new)  # before state (a) and the send
    s = replace(s, pending=new)
    save(state_dir, s)  # state (a): a failed write raises here and nothing is sent
    result = send(*_wire(new))
    if result == ACCEPTED:
        done = _accept(s, new)
        save(state_dir, done)
        if recovery:
            watch_state.mark_recovered(state_dir)
        return TickResult(None, new["event_id"], done)
    s, outcome = _after_failure(s, new, result)
    save(state_dir, s)
    return TickResult(outcome, new["event_id"], s)


# --- the not_seeded fault notice (issue 1347, stage 2, Task 7) -----------------------------------------
# While ``watch.json`` is missing and the scans stay incomplete, nothing can count the failures in it. They
# are counted in ``fault.json`` beside it: {version, episode, count, notice: {event_id, subject, body,
# accepted, tries}}. At FAULT_AT counted ticks one notice is made for the episode and is resent unchanged
# (through ``_wire``, the one send template) until a send is accepted. The first tick of a usable scan on
# a seeded host closes the episode: the next one starts with a zero count and no notice. A file that cannot
# be read is left exactly as it is, as ``watch.json`` is.
FAULT_NAME = "fault.json"
FAULT_VERSION = 1
FAULT_AT = 3
FAULT_GAPS = 5
_NOTICE_TYPES: dict[str, type] = {
    "event_id": str,
    "subject": str,
    "body": str,
    "accepted": bool,
    "tries": int,
}


def _fault_ok(data: object) -> bool:
    if not isinstance(data, dict) or data.get("version") != FAULT_VERSION:
        return False
    if any(
        type(data.get(name)) is not int for name in ("episode", "count")
    ):  # bool is no count
        return False
    notice = data.get("notice")
    return notice is None or (
        isinstance(notice, dict)
        and all(type(notice.get(k)) is t for k, t in _NOTICE_TYPES.items())
    )


def _load_fault(state_dir: Path) -> tuple[str, dict[str, Any]]:
    """``("ok", record)``, ``("missing", a fresh record)`` or ``("invalid", {})``; never writes."""
    try:
        data = json.loads((Path(state_dir) / FAULT_NAME).read_bytes())
    except FileNotFoundError:
        fresh = {"version": FAULT_VERSION, "episode": 1, "count": 0, "notice": None}
        return "missing", fresh
    except (OSError, ValueError):
        return "invalid", {}
    return ("ok", data) if _fault_ok(data) else ("invalid", {})


def _fault_change(episode: int) -> dict[str, Any]:
    return {
        "kind": "watch_fault",
        "row_id": "",
        "from": None,
        "to": {"episode": episode},
    }


def _fault_notice(root: Path, obs: Observation, episode: int) -> dict[str, Any]:
    """The notice of one episode: its identity comes from the episode and ``FAULT_AT``, never the time."""
    eid = event_id(
        str(Path(root).resolve()), obs.run, episode, FAULT_AT, [_fault_change(episode)]
    )
    unread = sum(1 for r in obs.rows.values() if r.unread)
    detail = ", ".join([str(unread), *obs.gaps[:FAULT_GAPS]])
    return {
        "event_id": eid,
        "subject": f"Sweep change {eid}",
        "body": f"{HEADER} {eid} watcher not seeded after {FAULT_AT} ticks: {detail}",
        "accepted": False,
        "tries": 0,
    }


def _fault_wire(
    notice: dict[str, Any], run: str, episode: int
) -> tuple[str, str, dict[str, Any]]:
    """The notice through the same ``_wire`` as an event; a retry (``tries`` above 0) says ``duplicate_possible``."""
    payload = {
        "source": "coord-watch",
        "version": 1,
        "run": run,
        "event_id": notice["event_id"],
        "kinds": ["watch_fault"],
        "changes": [_fault_change(episode)],
        "coverage": {"complete": False},
    }
    return _wire(
        {
            "subject": notice["subject"],
            "body": notice["body"],
            "payload": payload,
            "duplicate_possible": notice["tries"] > 0,
        }
    )


def _fault_step(state_dir: Path, root: Path, obs: Observation, send: Sender) -> None:
    """One not_seeded tick with a known Run: count it, make the notice at ``FAULT_AT``, send it until accepted."""
    status, fault = _load_fault(state_dir)
    if status == "invalid":
        return
    notice = fault["notice"]
    count = fault["count"] + 1
    if notice is None and count >= FAULT_AT:
        notice = _fault_notice(root, obs, fault["episode"])
    fault = {**fault, "count": count, "notice": notice}
    path = Path(state_dir) / FAULT_NAME
    write_atomic(path, fault)  # before the send, as state (a) is
    if notice is None or notice["accepted"]:
        return
    result = send(*_fault_wire(notice, obs.run, fault["episode"]))
    if result == SKIPPED:  # nothing was started: the same notice goes on the next tick
        return
    notice = {**notice, "tries": notice["tries"] + 1, "accepted": result == ACCEPTED}
    write_atomic(path, {**fault, "notice": notice})


def _fault_close(state_dir: Path) -> None:
    """A usable scan on a seeded host ends the episode (a notice not yet sent is dropped with it)."""
    status, fault = _load_fault(state_dir)
    if status != "ok" or (fault["count"] == 0 and fault["notice"] is None):
        return
    write_atomic(
        Path(state_dir) / FAULT_NAME,
        {
            "version": FAULT_VERSION,
            "episode": fault["episode"] + 1,
            "count": 0,
            "notice": None,
        },
    )


def tick(
    state_dir: Path,
    root: Path,
    obs: Observation | Unusable,
    *,
    send: Sender,
    now: str,
    save: Saver = watch_state.save,
) -> TickResult:
    """One watcher tick over one observation: load, detect, deliver.

    An invalid state file is left exactly as it is: nothing is written and nothing is sent, and the
    outcome is ``state_invalid``. A missing file is seeded only from a complete observation; on an
    incomplete tick nothing is seeded or sent and the file stays missing; with a known Run such a tick is
    counted in ``fault.json`` and the third one sends one notice (``_fault_step``).
    """
    loaded = watch_state.load(state_dir)
    if loaded.status == "invalid":
        return TickResult(STATE_INVALID, None, None)
    if (
        loaded.status == "ok"
        and loaded.state is not None
        and not (loaded.state.pending or {}).get("recovery")
    ):
        # A valid state with no recovery bootstrap still waiting: any quarantined sibling is settled.
        # This finishes the rename when a run died between state (b) and ``mark_recovered``.
        watch_state.mark_recovered(state_dir)
    recovering = loaded.status == "missing" and loaded.recovering
    base = loaded.state or WatchState(
        epoch=loaded.epoch, root=str(Path(root).resolve())
    )
    d = detect(obs, base.detector(), now, recovery=recovering)
    if loaded.status == "missing" and not d.seeded:
        # The missing state stays missing. A scan that was read but is not complete is named, so a
        # host whose scans never complete shows ``not_seeded`` instead of looking healthy (the
        # counters cannot live in a file that does not exist).
        named = NOT_SEEDED if isinstance(obs, Observation) else None
        if (
            isinstance(obs, Observation) and obs.run
        ):  # an unusable payload is shown, not counted
            _fault_step(Path(state_dir), Path(root), obs, send)
        return TickResult(named, None, None)
    if isinstance(obs, Observation):
        _fault_close(Path(state_dir))
        base = replace(base, run=obs.run, window=obs.window)
    return deliver(
        base,
        d,
        observed_at=obs.observed_at if isinstance(obs, Observation) else "",
        now=now,
        send=send,
        save=save,
        state_dir=Path(state_dir),
        recovery=recovering,
        exists=loaded.status == "ok",
    )
