"""Tell the approver that a later comment or edit cancelled an approval (issue 775).

Two independent halves, both used only after a watcher cycle has ended:

* the comment half posts one fixed notice comment on the issue, at most once per
  approval (a hidden marker carries the approval's numeric event id);
* the note half keeps one small file in the watcher's state directory, which the
  coordinator's listing reads. It runs no command and never touches GitHub.

``send_due`` is the step ``once`` runs after the cycle: for each cancelled approval
it writes the note, then posts the comment unless something forbids it.

This module, ``issue_watch/repo_init.py`` and ``issue_pipeline/complete.py`` are the
only code that writes to GitHub. The cycle and ``github.py`` stay read-only.

No text from GitHub is used here: the notice wording is a constant, and the only
values that vary are the repository, the issue number, the approval's event id and
the watcher's own clock times.
"""

from __future__ import annotations

import json
import os
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path
from uuid import uuid4

from . import audit, github, predicates, record
from .runner import Runner

# --- the comment half --------------------------------------------------------

MARKER_PREFIX = "<!-- sc:issue:approval-cancelled"
"""Start of the hidden marker, in the style of ``predicates.ADVANCE_MARKER_PREFIX``."""

NOTICE_TEXT = (
    "The approval of this issue no longer counts for the automation, because the "
    "issue was edited or commented on at or after the approval time. The automation "
    "did not start new work on this approval.\n\n"
    "If the issue should still be worked on: finish all edits, then clear the "
    "`Approved` field, wait a few seconds and set it to `Yes` as one of the "
    "approvers. An approval given after this comment appeared counts."
)
"""The whole notice. A constant: no title, body, comment text or login reaches it."""

SENT = "sent"
FAILED = "failed"
RATE_LIMITED = "rate-limited"


def _event_id_ok(value: object) -> bool:
    return type(value) is int and value > 0


def marker(event_id: int) -> str:
    """The hidden marker of one approval; ``ValueError`` unless a positive ``int``."""
    if not _event_id_ok(event_id):
        raise ValueError("invalid approval event id")
    return f"{MARKER_PREFIX} event={event_id} -->"


def already_posted(
    runner: Runner,
    n: int,
    event_id: int,
    own_login: str,
    timeout_for: Callable[[], float | None],
    *,
    repo: str,
) -> github.Read:
    """Has ``own_login`` already posted the marker of this approval on issue ``n``?

    A ``Read`` whose value is True or False. A failed read is returned as it is
    (value None): kind ``rate_limited`` for a rate limit, ``budget_exhausted``
    when ``timeout_for`` gave no time and no call was made.
    """
    read = github.advance_marker_comments(
        runner,
        github.CallBudget(),
        n,
        timeout_for,
        repo=repo,
        marker=marker(event_id),
    )
    if read.value is None:
        return read
    return github.Read(
        bool(own_login) and any(c.marker and c.login == own_login for c in read.value)
    )


def argv_post(n: int, event_id: int, *, repo: str) -> list[str]:
    """The one write: post the notice with the marker; ``--jq .id`` keeps text out."""
    if not github.valid_repo(repo):
        raise ValueError("invalid repository")
    if not predicates.valid_issue_number(n):
        raise ValueError("invalid issue number")
    return [
        "gh",
        "api",
        "--method",
        "POST",
        f"repos/{repo}/issues/{n}/comments",
        "-f",
        f"body={NOTICE_TEXT}\n\n{marker(event_id)}",
        "--jq",
        ".id",
    ]


def post(runner: Runner, n: int, event_id: int, timeout: float, *, repo: str) -> str:
    """Post the notice once: ``SENT``, ``FAILED`` or ``RATE_LIMITED``. Never raises."""
    try:
        result = runner.run(argv_post(n, event_id, repo=repo), timeout)
        if not result.timed_out and result.returncode == 0:
            return SENT
        if github.classify(result).kind == "rate_limited":
            return RATE_LIMITED
    except Exception:  # noqa: BLE001 - a notice must never break the command
        pass
    return FAILED


# --- the note half (no command, no GitHub) ------------------------------------

CANCELLED_FILE = "approval-cancelled.json"
"""Kept in the watcher's state directory beside ``dispatch.json``; one row per issue."""

KEEP = timedelta(days=14)
"""A row last seen longer ago than this is neither returned nor kept."""

MAX_ROWS = 500


@dataclass(frozen=True)
class Cancelled:
    """One noted cancelled approval, as the coordinator's listing reads it."""

    issue: int
    approval_event_id: int
    noted_at: datetime


def _rows(
    state_dir: Path, *, strict: bool = False
) -> dict[int, tuple[int, datetime, datetime]]:
    """Every well-formed row as ``issue -> (event id, noted_at, last_seen)``.

    An unreadable or malformed file reads as none; a row is kept only when its key
    is a plain issue number, its event id a positive ``int`` and both times parse.
    Opens the file for reading only. With ``strict``, an existing file that cannot
    be opened or read raises, so a writer never replaces rows it has not seen.
    """
    try:
        data = json.loads((Path(state_dir) / CANCELLED_FILE).read_text("utf-8"))
    except FileNotFoundError:
        return {}
    except OSError:
        if strict:
            raise
        return {}
    except (ValueError, RecursionError):
        return {}
    if not isinstance(data, dict):
        return {}
    rows: dict[int, tuple[int, datetime, datetime]] = {}
    for key, row in data.items():
        # the length check comes first: int() raises on a very long digit string
        if not (len(key) <= 9 and key.isascii() and key.isdigit()):
            continue
        if str(int(key)) != key:
            continue
        if not predicates.valid_issue_number(int(key)) or not isinstance(row, dict):
            continue
        event_id = row.get("approval_event_id")
        if not _event_id_ok(event_id):
            continue
        try:
            noted = predicates.parse_utc(row.get("noted_at"))
            seen = predicates.parse_utc(row.get("last_seen"))
        except ValueError:
            continue
        rows[int(key)] = (event_id, noted, seen)
    return rows


def read_cancelled(state_dir: Path, now: datetime) -> tuple[Cancelled, ...]:
    """The notes, by issue number; rows last seen more than 14 days ago are left out."""
    return tuple(
        Cancelled(issue, event_id, noted)
        for issue, (event_id, noted, seen) in sorted(_rows(state_dir).items())
        if now - seen <= KEEP
    )


def remember_cancelled(
    state_dir: Path, issue: int, event_id: int, now: datetime
) -> bool:
    """Note that this run saw the cancelled approval ``event_id`` of ``issue``.

    The same event id seen again within 14 days keeps its ``noted_at``; anything
    else writes the row new. Returns False when nothing was written; never raises.
    Takes no lock: two overlapping runs can lose one update, and the next run
    repairs it because it reports the approval again. Each write goes through
    its own temporary file, so an overlap never leaves a half-written file.
    """
    tmp: Path | None = None
    try:
        if not predicates.valid_issue_number(issue) or not _event_id_ok(event_id):
            return False
        rows = _rows(state_dir, strict=True)
        old = rows.get(issue)
        same = old is not None and old[0] == event_id and now - old[2] <= KEEP
        rows[issue] = (event_id, old[1] if same and old else now, now)
        kept = sorted(
            (item for item in rows.items() if now - item[1][2] <= KEEP),
            key=lambda item: (item[1][2], item[0]),
        )[-MAX_ROWS:]
        data = {
            str(n): {
                "approval_event_id": eid,
                "noted_at": predicates.format_utc(noted),
                "last_seen": predicates.format_utc(seen),
            }
            for n, (eid, noted, seen) in kept
        }
        target = Path(state_dir) / CANCELLED_FILE
        tmp = Path(state_dir) / f"{CANCELLED_FILE}.{uuid4().hex}.tmp"
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, sort_keys=True)
        os.replace(tmp, target)
        return True
    except Exception:  # noqa: BLE001 - a note must never break the command
        if tmp is not None:
            try:
                tmp.unlink()
            except OSError:
                pass
        return False


# --- the step after the cycle ---------------------------------------------------

_RATE_WAIT = timedelta(seconds=github.RATE_LIMIT_MAX_WAIT_S)
"""The wait stored after a rate-limit reply: the hour the cycle's own stop stores."""


def _read_outcome(read: github.Read) -> str | None:
    """What a failed read means for the comment half (None: say nothing, try later)."""
    if read.kind == "rate_limited":
        return RATE_LIMITED
    if read.kind == "budget_exhausted":  # no time left: no call was made
        return None
    return FAILED


def _still_newest(events: Iterable[predicates.LabelEvent], event_id: int) -> bool:
    """True when the newest ``Approved`` field event is the cancelled set event.

    A newer set event is a fresh approval and a newer clearing means the approver
    is already acting; a clearing in the same second counts as newer. Only kinds,
    times and ids are compared.
    """
    events = tuple(events)
    if not events:
        return False
    top = max((e.created_at, e.id) for e in events)
    newest = [e for e in events if (e.created_at, e.id) == top]
    return top[1] == event_id and all(e.event == "labeled" for e in newest)


def _comment(
    runner: Runner,
    store: record.Store,
    now: datetime,
    issue: int,
    event_id: int,
    own_login: str | None,
    repo: str,
    timeout_for: Callable[[], float | None],
) -> str | None:
    """The comment half for one approval: an outcome, or None when nothing is to be said."""
    if store.disabled():
        return None
    wait = store.load().next_permitted_at
    if wait is not None and now < wait:
        return None  # no GitHub call during a rate-limit wait
    if timeout_for() is None:
        return None  # no time left in this run; a later run tries again
    if not own_login:
        return FAILED  # without the own login the marker cannot be told apart
    posted = already_posted(runner, issue, event_id, own_login, timeout_for, repo=repo)
    if posted.value is None:
        return _read_outcome(posted)
    if posted.value:
        return None
    events = github.approval_events(
        runner, github.CallBudget(), issue, timeout_for, repo=repo
    )
    if events.value is None:
        return _read_outcome(events)
    if not _still_newest(events.value, event_id):  # type: ignore[arg-type]
        return None
    timeout = timeout_for()
    if timeout is None:
        return None
    return post(runner, issue, event_id, timeout, repo=repo)


def _store_wait(store: record.Store, now: datetime) -> None:
    """Store the hour's wait, as the cycle's own rate-limit stop does. Best effort."""
    try:
        with store.lock():
            store.save(record.set_next_permitted(store.load(), now + _RATE_WAIT))
            record.mark_guessed_wait(store.state_dir, now + _RATE_WAIT)
    except Exception:  # noqa: BLE001 - lock held or save failed: the line is still written
        pass


_REASON_OF = {
    SENT: "notice_sent",
    FAILED: "notice_failed",
    RATE_LIMITED: "notice_rate_limited",
}


def send_due(
    *,
    cancelled: Iterable[tuple[int, int]],
    own_login: str | None,
    cycle_id: str,
    host: str,
    repo: str,
    state_dir: Path,
    store: record.Store,
    log: audit.AuditLog,
    runner: Runner,
    clock,
    timeout_for: Callable[[], float | None],
) -> None:
    """Make both notices for each cancelled approval of one finished cycle.

    The note for the coordinator comes first and needs no GitHub call; the outcome
    of one half never decides the other. After a rate-limit reply no further
    GitHub call is made in this run, and the remaining notes are still written.
    An exception for one approval becomes one ``notice_failed`` line. An audit
    write that fails is held and raised after the loop, so every approval is
    still tried.
    """
    held: list[BaseException] = []
    stopped = False  # set by a rate-limit reply, before anything is written

    def warn(reason: str, issue: int) -> None:
        try:
            log.append(
                audit.warning_line(
                    ts=predicates.format_utc(clock.now()),
                    host=host,
                    login=own_login,
                    cycle_id=cycle_id,
                    dry_run=False,
                    reason=reason,
                    issue=issue,
                )
            )
        except Exception as exc:  # noqa: BLE001 - raised after the loop
            held.append(exc)

    for issue, event_id in cancelled:
        try:
            if not remember_cancelled(state_dir, issue, event_id, clock.now()):
                warn("note_failed", issue)
            if stopped:
                continue
            outcome = _comment(
                runner,
                store,
                clock.now(),
                issue,
                event_id,
                own_login,
                repo,
                timeout_for,
            )
            if outcome == RATE_LIMITED:
                stopped = True
                _store_wait(store, clock.now())
            if outcome is not None:
                warn(_REASON_OF[outcome], issue)
        except Exception:  # noqa: BLE001 - one approval never stops the others
            warn("notice_failed", issue)
    if held:
        raise held[0]
