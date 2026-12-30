"""The ask ledger of ``superclaude asks relay`` (issue 980, decision record section 1.5).

One JSON file outside the repository, ``$XDG_STATE_HOME/superclaude/asks.json``, with its own
sidecar lock ``asks.lock`` (the run ledger's lock is never taken). It remembers which open asks
the sweep saw, which were relayed to the coordinator and which were resolved, so an ask is
relayed once however many scans see it.

States, two separate fields:

* delivery: ``open`` (seen, not sent), ``relaying`` (a pass is sending it), ``delivered`` (the
  send was accepted), ``uncertain`` (a send failed or a ``relaying`` pass never finished: it is
  retried with the same id and reported as "duplicate possible", and never counts as answered);
* resolution: ``pending``, ``reply_observed`` (the ask left the sweep after a complete scan),
  ``coverage_excluded`` (the session was left out of ask coverage by rule; no longer tracked
  by the ask net, not settled and not a reply), ``cancelled`` and ``closed_unanswered``
  (reserved for the writers that know).

The same id with a different payload is quarantined (``conflict``): it is never sent again.
"""

from __future__ import annotations

import hashlib
import json
import os
from datetime import datetime
from pathlib import Path

from superclaude.cli.engine.clock import iso_utc, parse_time
from superclaude.cli.engine.state import locked, write_atomic

LEDGER_VERSION = 1
LEDGER_NAME = "asks.json"
LOCK_NAME = "asks.lock"
LEDGER_ENV = "SUPERCLAUDE_ASK_LEDGER"
RELAYING_TTL_S = 300  # a pass that has been sending longer than this is treated as dead


def store_path(cli_value: str | os.PathLike | None = None) -> Path:
    """``--ledger`` value, else ``SUPERCLAUDE_ASK_LEDGER``, else the XDG state folder."""
    chosen = cli_value or os.environ.get(LEDGER_ENV)
    if chosen:
        return Path(chosen).expanduser()
    state = os.environ.get("XDG_STATE_HOME") or str(Path.home() / ".local" / "state")
    return Path(state) / "superclaude" / LEDGER_NAME


def read_store(path: Path) -> dict:
    """The ledger, or an empty one when the file is missing, not JSON or not version 1."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError, RecursionError):
        return {"version": LEDGER_VERSION, "asks": {}}
    if (
        not isinstance(data, dict)
        or data.get("version") != LEDGER_VERSION
        or not isinstance(data.get("asks"), dict)
    ):
        return {"version": LEDGER_VERSION, "asks": {}}
    return data


def _set_aside_damaged(path: Path, now: datetime) -> bool:
    """Rename an unreadable, non-object or wrong-version ledger; True when one was renamed.

    The file becomes ``asks.json.invalid-<UTC time>`` (a ``-<n>`` suffix is added when that name
    exists, so an earlier invalid file is never overwritten). A missing or valid file is left
    alone. Only ``observe`` calls this: it is the one writer that can save over a damaged file
    (``begin_relay`` and ``finish_relay`` find no row in it and return before writing). A rename
    that fails raises ``OSError``, so the caller never writes over the damaged file.
    """
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return False
    except (OSError, ValueError, RecursionError):
        data = None
    if (
        isinstance(data, dict)
        and data.get("version") == LEDGER_VERSION
        and isinstance(data.get("asks"), dict)
    ):
        return False
    stamp = iso_utc(now).replace("-", "").replace(":", "")
    target = path.with_name(f"{path.name}.invalid-{stamp}")
    n = 0
    while target.exists():
        n += 1
        target = path.with_name(f"{path.name}.invalid-{stamp}-{n}")
    path.rename(target)
    return True


def payload_hash(ask: dict) -> str:
    """Hash of what an ask says: a changed payload under the same id is a conflict."""
    body = {
        "kind": ask.get("kind"),
        "question": ask.get("question"),
        "options": ask.get("options"),
    }
    return hashlib.sha256(json.dumps(body, sort_keys=True).encode("utf-8")).hexdigest()


def _expired(row: dict, now: datetime) -> bool:
    started = parse_time(row.get("relaying_at"))
    return started is None or (now - started).total_seconds() > RELAYING_TTL_S


def needs_relay(row: dict, now: datetime) -> bool:
    """True when the ask is pending, not quarantined, not expired and not delivered.

    ``expired_at`` is the marker ``observe`` sets when a scan reports the ask's session idle over 72
    hours (issue 1452); it holds until a later scan lists the ask again, so a later scan that does
    not mention the session cannot bring the question back.
    """
    if (
        row.get("resolution") != "pending"
        or row.get("conflict")
        or row.get("expired_at")
    ):
        return False
    state = row.get("delivery")
    return state in ("open", "uncertain") or (
        state == "relaying" and _expired(row, now)
    )


def _excluded(ask_id: str, row: dict, excluded: frozenset[str] | set[str]) -> bool:
    """True when the row's session is in ``excluded`` (a set of sweep row ids).

    A row matches by its own ``row_id``, or, for an ask first stored under ``orca:<dispatch>``,
    through its session: an ask id ``ask1:<sid>:...`` matches ``transcript:<sid>``. This assumes
    a transcript's file name equals the ``sessionId`` of its last complete record, because the
    sweep names a transcript row by the first and the ask id carries the second.
    """
    if row.get("row_id") in excluded:
        return True
    parts = ask_id.split(":", 2)
    return (
        len(parts) == 3 and parts[0] == "ask1" and f"transcript:{parts[1]}" in excluded
    )


def observe(
    path: Path,
    asks: list[dict],
    now: datetime,
    coverage_complete: bool,
    run_id: str | None = None,
    excluded: frozenset[str] | set[str] = frozenset(),
    scanned_keys: frozenset[str] | None = None,
    expired: frozenset[str] | set[str] = frozenset(),
) -> dict:
    """Record the asks of one scan; return ``{"new": [...], "resolved": [...], "excluded": [...]}``.

    ``expired`` holds the sweep row ids of sessions idle over 72 hours (issue 1452). A pending row
    of such a session that this scan did not list gets ``expired_at``, whatever the scan's coverage,
    and is not relayed while the marker stands; a scan that lists the ask again removes the marker.
    A marked row that a later COMPLETE scan does not list closes as ``coverage_excluded``, never
    ``reply_observed``.

    A pending ask that is missing from a COMPLETE scan becomes ``reply_observed``, unless its
    session is in ``excluded`` (the sweep's ``ask_coverage.excluded_rows``): then it becomes
    ``coverage_excluded``, which is not an answer (``"excluded"`` lists those ids, ``"resolved"``
    only the ``reply_observed`` ones). With unknown coverage no row is ever closed. A reappearing
    resolved ask is pending again. The ledger is shared by every Run, so a row remembers the Run
    of the scan that saw it and only a scan of that same Run (or a row with no Run) can close it:
    another Run's scan never saw it. A row also remembers the Claude project folder key of its ask
    (``project_key``); with ``scanned_keys`` given (the keys the scan could see), a scan closes only
    rows whose key is in that set, so a scan from another checkout cannot close this root's
    transcript asks (issue 1324 item a). A row with no key (an ``orca:`` worker row, or a row stored
    before this change) keeps closing as before, so no data migration is needed; it gains a key
    the next time a scan sees it. ``scanned_keys=None`` keeps the old rule for direct callers.

    A damaged ledger file (not JSON, not an object, not version 1) is first renamed to
    ``asks.json.invalid-<UTC time>`` and never overwritten; the rows this call creates then carry
    ``duplicate_possible`` (the existing flag of an expired relay), because a receipt that was in
    the lost file is never rebuilt. Nothing in this module clears the flag.
    """
    stamp = iso_utc(now)
    new: list[str] = []
    resolved: list[str] = []
    closed_excluded: list[str] = []
    with locked(path, lock_name=LOCK_NAME):
        recovered = _set_aside_damaged(path, now)
        data = read_store(path)
        rows = data["asks"]
        seen = set()
        for ask in asks:
            ask_id = ask["ask_id"]
            seen.add(ask_id)
            digest = payload_hash(ask)
            row = rows.get(ask_id)
            if row is None:
                rows[ask_id] = {
                    "ask_id": ask_id,
                    "kind": ask.get("kind"),
                    "row_id": ask.get("row_id"),
                    "question": ask.get("question"),
                    "options": ask.get("options") or [],
                    "payload_hash": digest,
                    "project_key": ask.get("project_key"),
                    # issue 1298: outside the payload hash, so a change never sets ``conflict``
                    "source_path": ask.get("source_path"),
                    "quality": list(ask.get("quality") or []),
                    "repairs": ask.get("repairs"),
                    "first_seen": stamp,
                    "last_seen": stamp,
                    "run_id": run_id,
                    "delivery": "open",
                    "resolution": "pending",
                }
                if "multi_select" in ask:
                    # issue 1623: the scan ask's flag as a bool, outside the payload hash like the
                    # keys above; a scan ask always carries it, and a hand-made one that does not
                    # keeps the exact key set that tests/asks/test_asks.py pins
                    rows[ask_id]["multi_select"] = bool(ask["multi_select"])
                if recovered:
                    # the lost file may hold a receipt: a repeat relay is labelled, not hidden
                    rows[ask_id]["duplicate_possible"] = True
                new.append(ask_id)
                continue
            row["last_seen"] = stamp
            if run_id is not None:
                row["run_id"] = run_id
            # the quality list, the file and the repair link are refreshed on every scan: a rewrite or
            # an announcement can change them while the question text (the hash) stays the same
            row["source_path"] = ask.get("source_path")
            row["quality"] = list(ask.get("quality") or [])
            row["repairs"] = ask.get("repairs")
            if row.get("project_key") is None and ask.get("project_key") is not None:
                row["project_key"] = ask[
                    "project_key"
                ]  # a row stored before item (a) gains its key
            if row.get("payload_hash") != digest:
                row["conflict"] = True  # quarantined: never sent again
            row.pop(
                "expired_at", None
            )  # listed again as not expired: the session is active
            if row.get("resolution") != "pending":
                if row.get("resolution") == "reply_observed":
                    # issue 1623: an ask that came back after a reply was seen is sent once more,
                    # marked ``re_relay``. A ``coverage_excluded`` row is neither a settlement nor
                    # a reply, so it keeps its delivery and is not sent again.
                    row["delivery"] = "open"
                    row["re_relay"] = True
                row["resolution"] = "pending"
                row.pop("resolved_at", None)
        for ask_id, row in rows.items():
            if (
                ask_id not in seen
                and row.get("resolution") == "pending"
                and _excluded(ask_id, row, expired)
            ):
                row.setdefault("expired_at", stamp)
        if coverage_complete:
            for ask_id, row in rows.items():
                in_scope = row.get("run_id") in (None, run_id)
                key = row.get("project_key")
                in_view = (
                    scanned_keys is None
                    or not isinstance(key, str)
                    or key in scanned_keys
                )
                if (
                    ask_id not in seen
                    and in_scope
                    and in_view
                    and row.get("resolution") == "pending"
                ):
                    row["resolved_at"] = stamp
                    # a stored ``expired_at`` explains the ask's absence even when this scan no longer
                    # names its session: idle for 72 hours is not an answer (issue 1452)
                    if row.get("expired_at") or _excluded(ask_id, row, excluded):
                        row["resolution"] = "coverage_excluded"
                        closed_excluded.append(ask_id)
                    else:
                        row["resolution"] = "reply_observed"
                        resolved.append(ask_id)
        write_atomic(path, data)
    return {"new": new, "resolved": resolved, "excluded": closed_excluded}


def pending_relays(
    path: Path,
    now: datetime,
    run_id: str | None = None,
    excluded: frozenset[str] | set[str] = frozenset(),
) -> list[dict]:
    """Rows that still need a relay, oldest first seen.

    Only rows of ``run_id`` (or rows with no Run) are listed: another Run's backlog is neither
    sent to this Run's coordinator nor a reason for this Run's precheck to start the agent. A row
    whose session is in ``excluded`` (``_excluded``, issue 1452: an expired ask) is left out.
    """
    rows = read_store(path)["asks"].values()
    return sorted(
        (
            r
            for r in rows
            if needs_relay(r, now)
            and r.get("run_id") in (None, run_id)
            and not _excluded(r["ask_id"], r, excluded)
        ),
        key=lambda r: (r.get("first_seen") or "", r["ask_id"]),
    )


def expired_pending(path: Path, run_id: str | None = None) -> list[str]:
    """Ask ids of pending rows that carry the ``expired_at`` marker (issue 1452), for the same Run rule as ``pending_relays``."""
    rows = read_store(path)["asks"].values()
    return sorted(
        r["ask_id"]
        for r in rows
        if r.get("expired_at")
        and r.get("resolution") == "pending"
        and r.get("run_id") in (None, run_id)
    )


def begin_relay(path: Path, ask_id: str, now: datetime) -> bool:
    """Take the one send of an ask: True when this pass may send it.

    A second pass that finds ``relaying`` inside its time limit gets False (it sends nothing).
    An expired ``relaying`` becomes ``uncertain`` with ``duplicate_possible`` and is taken.
    """
    with locked(path, lock_name=LOCK_NAME):
        data = read_store(path)
        row = data["asks"].get(ask_id)
        if row is None or not needs_relay(row, now):
            return False
        if row.get("delivery") == "relaying":
            row["delivery"] = "uncertain"
            row["duplicate_possible"] = True
        elif row.get("delivery") == "uncertain":
            row["duplicate_possible"] = True
        row["delivery"] = "relaying"
        row["relaying_at"] = iso_utc(now)
        write_atomic(path, data)
    return True


def finish_relay(
    path: Path, ask_id: str, now: datetime, ok: bool, receipt: str | None
) -> None:
    """Close a send: ``delivered`` with its receipt, or ``uncertain`` when it failed."""
    with locked(path, lock_name=LOCK_NAME):
        data = read_store(path)
        row = data["asks"].get(ask_id)
        if row is None:
            return
        row["delivery"] = "delivered" if ok else "uncertain"
        row.pop("relaying_at", None)
        if ok:
            row["delivered_at"] = iso_utc(now)
            row["receipt"] = receipt
            row.pop(
                "re_relay", None
            )  # the mark never outlives the one re-send (issue 1623)
        write_atomic(path, data)
