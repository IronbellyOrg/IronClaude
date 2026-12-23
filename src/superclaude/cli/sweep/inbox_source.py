"""The coordinator inbox source of the engine tick's sweep (issue 1347, stage 2, Task 12).

One read-only source: the unread messages of the coordinator Run's mailbox, read with
``orchestration inbox --terminal run:<run> --limit 200 --json``. The listing marks nothing read, and
``--terminal run:<run>`` keeps only the coordinator's own mailbox. ``orchestration check`` cannot be used
here: it needs a calling terminal, and the tick runs from cron, which has none. The listing also returns
handled mail, so only rows whose ``handled`` is false are kept. The one template is
``engine.allowlist.ORCA_INBOX_PEEK`` ("peek": a read that marks nothing read); this module builds the
argv (``inbox_peek_argv``) and ``probes.inbox_peek`` (the only module that starts a process) checks it
before the process starts; a consuming read has no template.

The coordinator Run is found as the watcher finds it (``coord_watch.target.find_coordinator_run``: the one
Run whose objective starts with ``COORD-<RepoName>``). A message whose sender is the watcher's wake
(``coord-watch``) or the ask relay (``ask-relay``) is left out: the wake is itself an inbox message.
The lookup is bounded by the sweep Budget as well as the module deadline (it needs 30 s plus the peek's
``per_call_s``); when the Budget cannot hold it, the source is unscanned with the Budget reason, which
shows the whole Budget total, not the seconds left.

A Run that cannot be found, a failed call, a timeout, an unusable reply or a spent time budget records the
source as unscanned with a reason (unknown coverage), never as messages disappearing, and never blocks the
first seed. Only the message id is compared by the watcher, and the rows are add-only: a message that leaves
the unread set (read, or pushed past the row limit) is not a change.
"""

from __future__ import annotations

import dataclasses
import json
import re
import time

from superclaude.cli.engine.allowlist import INBOX_ROW_LIMIT, ArgvRejected
from superclaude.cli.engine.contract import ModuleContext

from . import probes
from .models import InboxMessage, SourceCoverage

# The payload source name the watcher counts as the inbox source; it must equal
# ``coord_watch.observation.INBOX_SOURCE`` (that package imports this one, so the pin is a test).
SOURCE_NAME = "orca inbox"
# The senders whose messages are left out. They equal ``coord_watch.policy.WATCH_FROM`` and
# ``asks.policy.ASK_FROM``; neither package is imported here, so the pin is a test.
EXCLUDED_SENDERS = frozenset({"coord-watch", "ask-relay"})
LINE_MAX = 120  # the one-line body of a message is cut to this many characters
_MESSAGE_ID = re.compile(r"[A-Za-z0-9_-]{1,64}")


# shortcut: only the newest 200 rows are read, so an unread message pushed past them between two
# scans is missed; page or raise the limit if that happens
def inbox_peek_argv(run: str) -> list[str]:
    """The one Orca argv of the source: a listing, which never marks a message read."""
    return [
        "orchestration",
        "inbox",
        "--terminal",
        f"run:{run}",
        "--limit",
        str(INBOX_ROW_LIMIT),
        "--json",
    ]


def _unscanned(reason: str) -> tuple[tuple[InboxMessage, ...], SourceCoverage]:
    return (), SourceCoverage(SOURCE_NAME, "unscanned", None, reason)


def _budget_reason(budget: probes.Budget) -> str:
    return probes._unscanned(budget.budget_reason()) or "time budget reached"


def _text(value: object) -> str | None:
    """``value`` when it is a string or absent (as ""), else None (a malformed field)."""
    if value is None:
        return ""
    return value if isinstance(value, str) else None


def _one_line(subject: str, body: str) -> str:
    """The subject, else the first non-empty line of the body, cut to ``LINE_MAX`` characters."""
    first = next((ln.strip() for ln in body.splitlines() if ln.strip()), "")
    return (subject.strip() or first)[:LINE_MAX]


def parse(text: str) -> tuple[InboxMessage, ...] | None:
    """The unread messages of an ``inbox --json`` reply, sorted by id; None when malformed.

    Handled rows and messages from ``EXCLUDED_SENDERS`` are left out. Every row must hold a boolean
    ``handled``: without it, unread mail cannot be told from read mail. The reply names no Run; the
    argv pins the mailbox.
    """
    try:
        data = json.loads(text)
    except ValueError:
        return None
    if not isinstance(data, dict) or data.get("ok") is not True:
        return None
    result = data.get("result")
    raw = result.get("messages") if isinstance(result, dict) else None
    if not isinstance(raw, list):
        return None
    found: dict[str, InboxMessage] = {}
    for item in raw:
        if not isinstance(item, dict):
            return None
        ident, sender = item.get("id"), item.get("from")
        handled = item.get("handled")
        subject, body, kind = (
            _text(item.get("subject")),
            _text(item.get("body")),
            _text(item.get("type")),
        )
        if (
            not isinstance(ident, str)
            or _MESSAGE_ID.fullmatch(ident) is None
            or ident in found
            or not isinstance(sender, str)
            or not isinstance(handled, bool)
            or None in (subject, body, kind)
        ):
            return None
        if handled or sender in EXCLUDED_SENDERS:
            continue
        assert subject is not None and body is not None and kind is not None
        found[ident] = InboxMessage(ident, sender, kind, _one_line(subject, body))
    return tuple(found[i] for i in sorted(found))


def _coordinator_run(
    ctx: ModuleContext, budget: probes.Budget
) -> tuple[str | None, str]:
    """The id of the coordinator Run, or ``(None, why not)``.

    The lookup (git 10 s, then Orca 30 s) is bounded by the module deadline and by the sweep Budget:
    its deadline is the earlier of the two, the Budget's side leaving ``per_call_s`` for the peek.
    So no lookup starts that the Budget cannot hold together with the peek, and a lookup stopped
    for that reason is reported as the Budget (issue 1618, G2).
    """
    # imported here, not at module level: ``target`` imports the ask relay, which imports this package
    from superclaude.cli.coord_watch.target import NO_TIME, find_coordinator_run

    room = time.monotonic() + budget.left() - budget.per_call_s
    try:
        found = find_coordinator_run(
            dataclasses.replace(ctx, deadline=min(ctx.deadline, room))
        )
    except ArgvRejected as exc:
        return None, str(exc)
    if found.kind == "unreadable" and found.message == NO_TIME and room < ctx.deadline:
        return None, _budget_reason(budget)
    if found.kind != "found" or found.run_id is None:
        detail = f": {found.message}" if found.kind == "unreadable" else ""
        return None, f"coordinator Run is {found.kind}{detail}"
    return found.run_id, ""


def read(
    ctx: ModuleContext, budget: probes.Budget
) -> tuple[tuple[InboxMessage, ...], SourceCoverage]:
    """The unread inbox messages and the coverage row of the source; never raises."""
    if budget.call_timeout() is None:
        return _unscanned(_budget_reason(budget))
    run, why = _coordinator_run(ctx, budget)
    if run is None:
        return _unscanned(why)
    timeout = budget.call_timeout()
    if timeout is None:
        return _unscanned(_budget_reason(budget))
    try:
        text = probes.inbox_peek(inbox_peek_argv(run), timeout)
    except ArgvRejected as exc:
        return _unscanned(str(exc))
    except probes.InboxCallFailed as exc:
        if str(exc).startswith("timeout") and budget.cut():
            return _unscanned(_budget_reason(budget))
        return _unscanned(str(exc))
    messages = parse(text)
    if messages is None:
        return _unscanned("malformed orca reply")
    return messages, SourceCoverage(SOURCE_NAME, "read", None, None)
