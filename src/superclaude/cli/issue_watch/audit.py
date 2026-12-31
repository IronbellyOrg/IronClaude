"""Audit log for the issue watcher: the closed reason table, the append-only
``audit.jsonl`` writer with rotation, the stderr fallback and the line builders.

The builders accept typed scalar fields only, and each value must also match a
closed shape (an enum, a fixed pattern or a range, see ``_RULES``). The one
exception is ``host`` and ``login``: they take any printable token of bounded
length (``login`` without whitespace), so a caller can still put arbitrary text
there. No issue title, body, label or stderr text has a key or a typed slot on
a line. This module imports nothing from the package and never reads the wall
clock for a decision.
"""

from __future__ import annotations

import contextlib
import datetime
import json
import os
import re
import socket
import sys
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import IO, Any, NamedTuple

from superclaude.cli.engine.atomic import fsync_dir as _fsync_dir

# Closed reason table: name -> (kind, exit).
REASON_TABLE: dict[str, tuple[str, int]] = {
    # Cycle reasons, exit 2.
    "config_invalid": ("cycle", 2),
    "approvers_invalid": ("cycle", 2),
    "platform_unsupported": ("cycle", 2),
    "worktree_invalid": ("cycle", 2),
    "origin_mismatch": ("cycle", 2),
    "orca_not_found": ("cycle", 2),
    "account_id_mismatch": ("cycle", 2),
    # Cycle reasons, exit 6.
    "store_invalid": ("cycle", 6),
    "store_missing": ("cycle", 6),
    "lock_missing": ("cycle", 6),
    "lock_invalid": ("cycle", 6),
    "state_dir_unwritable": ("cycle", 6),
    # Cycle reasons, exit 3.
    "login_invalid": ("cycle", 3),
    "gh_auth_failed": ("cycle", 3),
    "gh_timeout": ("cycle", 3),
    "gh_non_json": ("cycle", 3),
    "project_read_failed": ("cycle", 3),
    "approvers_unreadable": ("cycle", 3),
    # Cycle reasons, exit 4.
    "truncated": ("cycle", 4),
    "discovery_duplicate": ("cycle", 4),
    # Cycle reasons, exit 5.
    "rate_limited": ("cycle", 5),
    "rate_limit_clamped": ("cycle", 5),
    # Cycle reason, exit 75.
    "lock_held": ("cycle", 75),
    # Cycle reason, exit 1. [PROPOSAL] (Gate C fix C-3, executor decision): an
    # unexpected exception out of ``run_cycle``, written by ``once`` only.
    "cycle_crashed": ("cycle", 1),
    # Cycle reasons, exit 0.
    "disabled": ("cycle", 0),
    "disabled_mid_cycle": ("cycle", 0),
    "not_enabled": ("cycle", 0),
    # [PROPOSAL] (Gate C fix C-2, executor decision): a cycle that ran to its end
    # with no stop; its cycle line names this, never a skip or entry reason.
    "cycle_complete": ("cycle", 0),
    # Skip reasons, exit 0.
    "not_approved": ("skip", 0),
    "approval_before_trigger": ("skip", 0),
    "approval_before_init": ("skip", 0),
    "events_incomplete": ("skip", 0),
    "events_unreadable": ("skip", 0),
    "edited_after_approval": ("skip", 0),
    "project_mismatch": ("skip", 0),
    "project_unreadable": ("skip", 0),
    "unassigned": ("skip", 0),
    "assigned_other": ("skip", 0),
    "already_dispatched": ("skip", 0),
    "in_backoff": ("skip", 0),
    "day_cap": ("skip", 0),
    "budget_exhausted": ("skip", 0),
    "revalidation_failed": ("skip", 0),
    "marker_unreadable": ("skip", 0),
    "edits_unreadable": ("skip", 0),
    # The ship gate (R33): a Pipeline other than None while the gate is closed.
    "level_gated": ("skip", 0),
    # The issue has an open blocker (issue 999); checked again in a later cycle.
    "blocked": ("skip", 0),
    # Implement trigger (issue 891): source Status, coordinator move, level none.
    "implement_source_unknown": ("skip", 0),
    "implement_source_invalid": ("skip", 0),
    "implement_coordinator_move": ("skip", 0),
    "implement_mover_unauthorized": ("skip", 0),
    "implement_move_not_newer": ("skip", 0),
    "implement_level_none": ("skip", 0),
    "ready_level_none": ("skip", 0),
    # W11 retry skips: the dry-run notice, and a replay refused because the stage
    # prompt changed. retry_no_prompt and retry_id_unusable are status-only.
    "retry_due": ("skip", 0),
    "retry_stage_changed": ("skip", 0),
    # Entry reasons.
    "prompt_invalid": ("entry", 7),
    "revalidation_transient": ("entry", 7),
    "attempts_exhausted": ("entry", 0),
    "spawn_error": ("entry", 7),
    "launch_unknown": ("entry", 7),
    "pending_orphan": ("entry", 0),
    "claim_not_observed": ("entry", 0),
    "launched": ("entry", 0),
    "claimed": ("entry", 0),
    # W11 retry of an unknown launch (one replay per entry).
    "retry_started": ("entry", 0),
    "retry_launched": ("entry", 0),
    "retry_unknown": ("entry", 7),
    "retry_refused": ("entry", 7),
    "retry_protocol_fault": ("entry", 7),
    "retry_spawn_error": ("entry", 7),
    "retry_not_attempted": ("entry", 0),
    # Decision note, used only as the value of a ``note`` key.
    "re-approved": ("note", 0),
    # Warning reasons.
    "discovery_count": ("warning", 0),
    "clock_skew": ("warning", 0),
    "dry_run_shadow_reset": ("warning", 0),
    "reset_refused": ("warning", 2),
    "approver_roles_unreadable": ("warning", 0),
    "approvers_stale": ("warning", 0),
    "store_size_limit": ("warning", 0),
    # The "blocked by" list was not read in full (issue 999); the start goes on.
    "blockers_unreadable": ("warning", 0),
    # The notice after a cancelled approval (issue 775), written after the cycle.
    "notice_sent": ("warning", 0),
    "notice_failed": ("warning", 0),
    "notice_rate_limited": ("warning", 0),
    "note_failed": ("warning", 0),
    # Operator reset: decision line for an entry, warning line for the rate limit.
    "operator_reset": ("skip/warning", 0),
}

REASONS = frozenset(REASON_TABLE)

ROTATE_BYTES = 5 * 1024 * 1024
_ROTATIONS = 4

# Read budget of ``AuditLog.read_tail`` for ``status``: bytes read in total, across
# the current file and ``.1``. Unmeasured; tune after the FU-1 live numbers. A
# poller runs ``status`` every cycle, so it keeps this small budget (a pin test keeps
# it below ``ROTATE_BYTES``). The reader no longer depends on that: ``_read_chain``
# keeps every handle open and skips a file whose ``(st_dev, st_ino)`` equals one
# already read, so a rotation between two ``open`` calls never counts a line twice
# and a larger budget is safe (design section 10.3, constraint DC-1).
STATUS_TAIL_BYTES = 256 * 1024

# Read budget of ``AuditLog.read_history`` for the SLO report: enough for the whole
# rotation set, ``audit.jsonl`` plus ``.1`` to ``.4`` (``_ROTATIONS + 1`` files, each
# rotated at ``ROTATE_BYTES``), plus 1 MiB because a file ends a few lines past
# ``ROTATE_BYTES`` (rotation runs once per cycle, under the lock). About 26 MiB, read
# once per report by an operator, never by the poller.
HISTORY_TAIL_BYTES = (_ROTATIONS + 1) * ROTATE_BYTES + 1024 * 1024


def _encode(line: dict) -> bytes:
    text = json.dumps(line, sort_keys=True, ensure_ascii=True)
    return (text + "\n").encode("ascii")


@dataclass(frozen=True)
class AuditTail:
    """What ``AuditLog.read_tail`` found.

    ``lines`` holds the parsed audit lines of every ``kind``, oldest first.
    ``skipped`` counts damaged complete lines only, never the partial first line
    of a budget cut. ``files_read`` names the files (basenames, oldest first)
    from which at least one byte was read; ``()`` means no audit evidence at all.
    ``exhausted`` is true when the budget stopped the reader before the start of a
    file it was allowed to read. ``read_error`` is ``"audit_unreadable"`` after an
    ``OSError`` other than a missing file, else ``None``. ``torn`` is true when the
    last byte read of a file was not a newline, so a final record may be missing.
    """

    lines: tuple[dict, ...]
    skipped: int
    files_read: tuple[str, ...]
    exhausted: bool
    read_error: str | None
    torn: bool = False


class _Slice(NamedTuple):
    lines: list[bytes]
    consumed: int
    reached_start: bool
    dropped_first: bool
    torn: bool = False


def _tail_raw_lines(handle: IO[bytes], size: int, budget: int) -> _Slice:
    """Return the complete raw lines of the last ``budget`` bytes of one open file.

    The first byte of a window that does not start the file is a look-behind byte
    and is charged to the budget: when it is a newline the first line starts at the
    second byte, otherwise the first line is partial and is dropped (never counted
    as damage). A final piece without a newline may be an append in flight and is
    dropped as well. No JSON is parsed here.
    """
    n = min(size, budget)
    start = size - n
    handle.seek(start)
    data = handle.read(n)
    consumed = len(data)
    torn = bool(data) and data[-1:] != b"\n"  # decided before the first-fragment strip
    dropped_first = False
    if start > 0:
        if data[:1] == b"\n":
            data = data[1:]
        else:
            newline = data.find(b"\n")
            data = b"" if newline < 0 else data[newline + 1 :]
            dropped_first = True
    pieces = data.split(b"\n")
    pieces.pop()  # empty after a final newline, else a torn last line (not counted)
    return _Slice(pieces, consumed, start == 0, dropped_first, torn)


def _parse_tail_lines(raw: list[bytes]) -> tuple[list[dict], int]:
    """Parse complete raw lines; count each damaged one instead of raising."""
    lines: list[dict] = []
    skipped = 0
    for piece in raw:
        try:
            value = json.loads(piece.decode("ascii"))
        except (UnicodeError, ValueError, RecursionError):
            skipped += 1
            continue
        if not isinstance(value, dict) or not isinstance(value.get("kind"), str):
            skipped += 1
            continue
        lines.append(value)
    return lines, skipped


class AuditLog:
    """Append-only ``state_dir / "audit.jsonl"`` with rotations ``.1`` to ``.4``."""

    def __init__(self, state_dir: Path) -> None:
        self.state_dir = Path(state_dir)
        self.path = self.state_dir / "audit.jsonl"

    def append(self, line: dict) -> None:
        """Write one JSON line with a single ``os.write`` on an append fd."""
        data = _encode(line)
        fd = os.open(self.path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
        try:
            written = os.write(fd, data)
        finally:
            os.close(fd)
        if written != len(data):
            raise OSError(f"short audit write: {written} of {len(data)} bytes")

    def rotate_if_needed(self) -> None:
        """Rotate at ``ROTATE_BYTES`` or more; call only with the lock held."""
        try:
            size = os.stat(self.path).st_size
        except FileNotFoundError:
            return
        if size < ROTATE_BYTES:
            return
        base = str(self.path)
        for n in range(_ROTATIONS - 1, 0, -1):
            try:
                os.replace(f"{base}.{n}", f"{base}.{n + 1}")
            except FileNotFoundError:
                pass
        os.replace(base, f"{base}.1")
        _fsync_dir(self.state_dir)

    def read_tail(self, *, budget_bytes: int = STATUS_TAIL_BYTES) -> AuditTail:
        """Read the newest audit lines within ``budget_bytes`` bytes in total.

        Read-only and lock-free: plain ``open(..., "rb")``, sizes from ``fstat`` on
        the open handle, never ``O_CREAT``, ``append`` or ``rotate_if_needed``.
        ``audit.jsonl.1`` is joined only when the current file was read from its
        start and budget remains, so a gap is never bridged. Files ``.2`` to ``.4``
        are never opened here (``read_history`` reads them). ``OSError`` becomes
        ``read_error``; a damaged line is counted in ``skipped``.
        """
        paths = [self.path, self.path.with_name(self.path.name + ".1")]
        return self._read_chain(paths, budget_bytes)

    def read_history(self, *, budget_bytes: int = HISTORY_TAIL_BYTES) -> AuditTail:
        """Read the newest audit lines of the whole rotation set, oldest first.

        Same rules as ``read_tail`` (read-only, lock-free, plain ``open(..., "rb")``,
        sizes from ``fstat``, never ``O_CREAT``, ``OSError`` becomes ``read_error``,
        a damaged line is counted in ``skipped``), but over ``audit.jsonl`` and
        ``.1`` to ``.4`` with ``HISTORY_TAIL_BYTES`` by default. An older file is
        joined only when every newer file was read from its start, so a gap is never
        bridged; a missing file in the set is passed over; the handle-identity guard
        of ``_read_chain`` keeps a rotation during the read from counting a line twice.
        """
        paths = [self.path] + [
            self.path.with_name(f"{self.path.name}.{n}")
            for n in range(1, _ROTATIONS + 1)
        ]
        return self._read_chain(paths, budget_bytes)

    def _read_chain(self, paths: Sequence[Path], budget_bytes: int) -> AuditTail:
        """Read the newest lines of ``paths`` (newest file first) within the budget.

        The walk behind ``read_tail``. Every handle stays open until the read ends,
        and each is identified by ``(st_dev, st_ino)`` from ``os.fstat`` on the open
        handle. A file whose identity equals one already read is skipped and the
        walk goes on with the next name: a rotation between two ``open`` calls can
        make one inode answer to two names, and its lines must count once. An older
        file is joined only when every newer file was read from its start and budget
        remains, so a gap is never bridged; a missing file is passed over. An
        ``OSError`` on the first path returns no evidence; on a later path it keeps
        the lines already read and sets ``read_error``.
        """
        remaining = budget_bytes
        read: list[tuple[str, list[bytes]]] = []  # (name, raw lines), newest first
        seen: set[tuple[int, int]] = set()
        read_error: str | None = None
        exhausted = False
        torn = False
        reached_start = True  # a missing newer file has nothing newer
        with contextlib.ExitStack() as stack:
            for index, path in enumerate(paths):
                if index > 0 and (not reached_start or remaining <= 0):
                    break
                try:
                    handle = stack.enter_context(open(path, "rb"))
                except FileNotFoundError:
                    continue
                except OSError:
                    if index == 0:
                        return AuditTail((), 0, (), False, "audit_unreadable")
                    read_error = "audit_unreadable"
                    break
                try:
                    info = os.fstat(handle.fileno())
                    identity = (info.st_dev, info.st_ino)
                    if identity in seen:
                        continue
                    sl = _tail_raw_lines(handle, info.st_size, remaining)
                except OSError:
                    if index == 0:
                        return AuditTail((), 0, (), False, "audit_unreadable")
                    read_error = "audit_unreadable"
                    break
                seen.add(identity)
                torn = torn or sl.torn  # only slices actually read count
                remaining -= sl.consumed
                reached_start = sl.reached_start
                if sl.consumed > 0:
                    read.append((path.name, sl.lines))
                # Conservative when no budget is left for a file still to come.
                if not reached_start or (remaining <= 0 and index < len(paths) - 1):
                    exhausted = True
        lines: list[dict] = []
        skipped = 0
        for _, raw in reversed(read):
            parsed, damaged = _parse_tail_lines(raw)
            lines += parsed
            skipped += damaged
        return AuditTail(
            tuple(lines),
            skipped,
            tuple(name for name, _ in reversed(read)),
            exhausted,
            read_error,
            torn,
        )


_COMMON = frozenset({"kind", "ts", "host", "login", "cycle_id", "dry_run", "reason"})

# Line kind -> (required keys, optional keys).
_KEYS: dict[str, tuple[frozenset[str], frozenset[str]]] = {
    "cycle": (
        _COMMON | {"exit", "gh_calls", "duration_ms"},
        frozenset(
            {"discovery_count", "clock_skew_s", "approvers_commit", "blocker_reads"}
        ),
    ),
    "decision": (
        _COMMON | {"issue", "approver_id", "approval_event_id", "approved_at"},
        frozenset(
            {
                "state",
                "note",
                "approver_source",
                "approver_detail",
                "role_read_kind",
            }
        ),
    ),
    "warning": (
        _COMMON,
        frozenset(
            {
                "issue",
                "discovery_count",
                "clock_skew_s",
                "role_read_kind",
                "wait_s",
                "approvers_commit",
                "approvers_age_s",
                "store_bytes",
                "trimmed_entries",
                "compacted_entries",
            }
        ),
    ),
}

# Key -> (accepted type, null allowed).
_TYPES: dict[str, tuple[type, bool]] = {
    "kind": (str, False),
    "ts": (str, False),
    "host": (str, False),
    "login": (str, True),
    "cycle_id": (str, False),
    "dry_run": (bool, False),
    "exit": (int, False),
    "reason": (str, False),
    "gh_calls": (int, False),
    "duration_ms": (int, False),
    "issue": (int, False),
    "state": (str, False),
    "approver_id": (int, True),
    "approval_event_id": (int, True),
    "approved_at": (str, True),
    "discovery_count": (int, False),
    "clock_skew_s": (int, False),
    "note": (str, False),
    "approver_source": (str, False),
    "approver_detail": (str, False),
    "role_read_kind": (str, False),
    "wait_s": (int, False),
    "approvers_commit": (str, False),
    "approvers_age_s": (int, False),
    "store_bytes": (int, False),
    "trimmed_entries": (int, False),
    "compacted_entries": (int, False),
    "blocker_reads": (int, False),
}

# Closed value sets of the approver keys. audit.py imports nothing, so these are
# copies of predicates.VERDICT_SOURCES, VERDICT_REASONS and ROLE_READ_KINDS; a
# test in test_audit.py pins them equal.
_APPROVER_SOURCES = frozenset({"role", "static", "none"})
_APPROVER_DETAILS = frozenset(
    {
        "allowed",
        "invalid_actor",
        "excluded",
        "launch_account",
        "roles_unreadable",
        "not_member",
    }
)
_ROLE_READ_KINDS = frozenset(
    {
        "rate_limited",
        "incomplete",
        "non_json",
        "gh_timeout",
        "budget_exhausted",
        "auth_failed",
        "failed",
        "cannot_list",
    }
)


_UTC_TS_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
_UTC_TS_SHAPE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
_CYCLE_ID_SHAPE = re.compile(r"[0-9a-f]{32}")  # uuid4().hex
_COMMIT_SHAPE = re.compile(r"[0-9a-f]{40}")  # a git commit id
_MAX_ISSUE = 999_999_999  # the same bound as predicates.MAX_ISSUE_NUMBER
_ENTRY_STATES = frozenset(
    {"pending", "launched", "unknown", "failed", "abandoned", "claimed"}
)


def _is_utc_ts(value: str) -> bool:
    if _UTC_TS_SHAPE.fullmatch(value) is None:
        return False
    try:
        datetime.datetime.strptime(value, _UTC_TS_FORMAT)
    except ValueError:
        return False
    return True


def _is_token(value: str, longest: int) -> bool:
    """A printable string of 1..``longest`` characters."""
    return 0 < len(value) <= longest and value.isprintable()


# Key -> value rule, applied after the type check to a non-null value. The host
# and login rules only bound length and printability (login also bars
# whitespace), so they accept any such token; they do not filter free text. The
# login rule is deliberately looser than the cycle's login regex (design line
# 348), so a rejected login can still be written. Every other key is closed.
_RULES: dict[str, Callable[[Any], bool]] = {
    "ts": _is_utc_ts,
    "approved_at": _is_utc_ts,
    "cycle_id": lambda v: _CYCLE_ID_SHAPE.fullmatch(v) is not None,
    "state": lambda v: v in _ENTRY_STATES,
    "host": lambda v: _is_token(v, 255),
    "login": lambda v: _is_token(v, 100) and not any(c.isspace() for c in v),
    "issue": lambda v: 1 <= v <= _MAX_ISSUE,
    "approver_id": lambda v: v > 0,
    "approval_event_id": lambda v: v > 0,
    "exit": lambda v: 0 <= v <= 255,
    "gh_calls": lambda v: v >= 0,
    "duration_ms": lambda v: v >= 0,
    "discovery_count": lambda v: v >= 0,
    "approver_source": lambda v: v in _APPROVER_SOURCES,
    "approver_detail": lambda v: v in _APPROVER_DETAILS,
    "role_read_kind": lambda v: v in _ROLE_READ_KINDS,
    "approvers_commit": lambda v: _COMMIT_SHAPE.fullmatch(v) is not None,
    "approvers_age_s": lambda v: v >= 0,
    "store_bytes": lambda v: v >= 0,
    "trimmed_entries": lambda v: v >= 0,
    "compacted_entries": lambda v: v >= 0,
    "blocker_reads": lambda v: v >= 0,
}


def _check_value(key: str, value: object) -> None:
    expected, nullable = _TYPES[key]
    if value is None:
        if nullable:
            return
        raise ValueError(f"audit key {key!r} must not be null")
    if expected is int and isinstance(value, bool):
        raise ValueError(f"audit key {key!r} must be int, not bool")
    if not isinstance(value, expected):
        raise ValueError(f"audit key {key!r} must be {expected.__name__}")
    rule = _RULES.get(key)
    if rule is not None and not rule(value):
        raise ValueError(f"audit key {key!r} has a value outside its allowed shape")


def line(kind: str, **fields: object) -> dict:
    """Build one audit line, checking the reason and the key set of ``kind``.

    The call site chooses the line kind; the reason is checked for membership
    in ``REASONS`` only.
    """
    if kind not in _KEYS:
        raise ValueError(f"unknown audit line kind {kind!r}")
    required, optional = _KEYS[kind]
    out: dict = {"kind": kind, **fields}
    extra = set(out) - required - optional
    if extra:
        raise ValueError(f"keys not allowed on a {kind} line: {sorted(extra)}")
    missing = required - set(out)
    if missing:
        raise ValueError(f"keys missing from a {kind} line: {sorted(missing)}")
    for key, value in out.items():
        _check_value(key, value)
    reason = out["reason"]
    if reason not in REASONS or REASON_TABLE[reason][0] == "note":
        raise ValueError(f"unknown audit reason {reason!r}")
    note = out.get("note")
    if note is not None and REASON_TABLE.get(note, ("",))[0] != "note":
        raise ValueError(f"unknown audit note {note!r}")
    return out


def _optional(**fields: object) -> dict:
    return {key: value for key, value in fields.items() if value is not None}


def cycle_line(
    *,
    ts: str,
    host: str,
    login: str | None,
    cycle_id: str,
    dry_run: bool,
    exit_code: int,
    reason: str,
    gh_calls: int,
    duration_ms: int,
    discovery_count: int | None = None,
    clock_skew_s: int | None = None,
    approvers_commit: str | None = None,
    blocker_reads: int | None = None,
) -> dict:
    """Build a ``cycle`` line; ``exit_code`` is written under the ``exit`` key."""
    return line(
        "cycle",
        ts=ts,
        host=host,
        login=login,
        cycle_id=cycle_id,
        dry_run=dry_run,
        exit=exit_code,
        reason=reason,
        gh_calls=gh_calls,
        duration_ms=duration_ms,
        **_optional(
            discovery_count=discovery_count,
            clock_skew_s=clock_skew_s,
            approvers_commit=approvers_commit,
            blocker_reads=blocker_reads,
        ),
    )


def decision_line(
    *,
    ts: str,
    host: str,
    login: str | None,
    cycle_id: str,
    dry_run: bool,
    reason: str,
    issue: int,
    state: str | None = None,
    approver_id: int | None = None,
    approval_event_id: int | None = None,
    approved_at: str | None = None,
    note: str | None = None,
    approver_source: str | None = None,
    approver_detail: str | None = None,
    role_read_kind: str | None = None,
) -> dict:
    """Build a ``decision`` line; ``state`` only when an entry was written."""
    return line(
        "decision",
        ts=ts,
        host=host,
        login=login,
        cycle_id=cycle_id,
        dry_run=dry_run,
        reason=reason,
        issue=issue,
        approver_id=approver_id,
        approval_event_id=approval_event_id,
        approved_at=approved_at,
        **_optional(
            state=state,
            note=note,
            approver_source=approver_source,
            approver_detail=approver_detail,
            role_read_kind=role_read_kind,
        ),
    )


def warning_line(
    *,
    ts: str,
    host: str,
    login: str | None,
    cycle_id: str,
    dry_run: bool,
    reason: str,
    issue: int | None = None,
    discovery_count: int | None = None,
    clock_skew_s: int | None = None,
    role_read_kind: str | None = None,
    wait_s: int | None = None,
    approvers_commit: str | None = None,
    approvers_age_s: int | None = None,
    store_bytes: int | None = None,
    trimmed_entries: int | None = None,
    compacted_entries: int | None = None,
) -> dict:
    """Build a ``warning`` line."""
    return line(
        "warning",
        ts=ts,
        host=host,
        login=login,
        cycle_id=cycle_id,
        dry_run=dry_run,
        reason=reason,
        **_optional(
            issue=issue,
            discovery_count=discovery_count,
            clock_skew_s=clock_skew_s,
            role_read_kind=role_read_kind,
            wait_s=wait_s,
            approvers_commit=approvers_commit,
            approvers_age_s=approvers_age_s,
            store_bytes=store_bytes,
            trimmed_entries=trimmed_entries,
            compacted_entries=compacted_entries,
        ),
    )


def stderr_fallback(
    reason: str,
    exit_code: int,
    *,
    ts: str | None = None,
    host: str | None = None,
) -> None:
    """Write one JSON line to stderr with ``kind ts host exit reason`` only.

    Used when ``audit.jsonl`` cannot be written. ``ts`` and ``host`` default to
    the current UTC time and ``socket.gethostname()`` (a stamp, not a decision).
    """
    if reason not in REASONS:
        raise ValueError(f"unknown audit reason {reason!r}")
    if ts is None:
        now = datetime.datetime.now(datetime.timezone.utc)
        ts = now.strftime(_UTC_TS_FORMAT)
    if host is None:
        host = socket.gethostname()
    for key, value in (("exit", exit_code), ("ts", ts), ("host", host)):
        _check_value(key, value)
    out = {"kind": "cycle", "ts": ts, "host": host, "exit": exit_code, "reason": reason}
    sys.stderr.write(_encode(out).decode("ascii"))
    sys.stderr.flush()
