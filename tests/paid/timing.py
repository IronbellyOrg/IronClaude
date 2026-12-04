"""Timing and evidence of one paid case (issue 980): read from transcripts, never from a claim.

The delivery time of an ask is the time from the worker's turn ending (the timestamp of the record
that holds the marker line, or of the pending selection's tool use) to the first coordinator
assistant record that holds a line starting ``[ASK-RELAY] <ask id>``. Both times come from the
transcripts, so a reviewer can recompute them.
"""

from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

from superclaude.cli.sweep.probes import parse_time

RELAY_PREFIX = "[ASK-RELAY]"


def records(path: Path) -> list[dict]:
    out = []
    for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        if isinstance(rec, dict):
            out.append(rec)
    return out


def _text(record: dict) -> str:
    message = record.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if isinstance(content, str):
        return content
    parts = content if isinstance(content, list) else []
    return "\n".join(
        b["text"]
        for b in parts
        if isinstance(b, dict) and isinstance(b.get("text"), str)
    )


def relay_lines(path: Path) -> list[tuple[datetime, str, str]]:
    """``(time, ask id, line)`` for each coordinator assistant line that starts ``[ASK-RELAY]``."""
    found = []
    for rec in records(path):
        if rec.get("type") != "assistant":
            continue
        when = parse_time(rec.get("timestamp"))
        for line in _text(rec).splitlines():
            m = re.match(rf"{re.escape(RELAY_PREFIX)}\s+(\S+)", line)
            if m and when is not None:
                found.append((when, m.group(1), line))
    return found


def delivery_seconds(
    ask_time: datetime, coordinator: Path, ask_id: str
) -> float | None:
    """Seconds from the worker's turn end to the first relay line for ``ask_id``; None if none."""
    times = [t for t, i, _ in relay_lines(coordinator) if i == ask_id]
    return (min(times) - ask_time).total_seconds() if times else None


def relay_count(coordinator: Path, ask_id: str) -> int:
    return sum(1 for _, i, _ in relay_lines(coordinator) if i == ask_id)


def suggestion_relayed(coordinator: Path, suggestion: str) -> bool:
    """True when any relayed message (its ``[ASK-RELAY]`` line or the question under it) holds the
    suggestion text (C3 must be False)."""
    return any(
        suggestion.lower() in relay_text(coordinator, ask_id).lower()
        for _, ask_id, _ in relay_lines(coordinator)
    )


def options_in_order(line_block: str, labels: list[str]) -> bool:
    """True when every label appears in ``line_block`` in the given order."""
    at = -1
    for label in labels:
        at = line_block.find(label, at + 1)
        if at < 0:
            return False
    return True


MARKER = "DECISION NEEDED:"


def marker_ask(path: Path) -> tuple[datetime, str] | None:
    """``(time, record uuid)`` of the first assistant record with a line that starts the marker."""
    for rec in records(path):
        if rec.get("type") != "assistant":
            continue
        if any(line.startswith(MARKER) for line in _text(rec).splitlines()):
            when = parse_time(rec.get("timestamp"))
            if when is not None and isinstance(rec.get("uuid"), str):
                return when, rec["uuid"]
    return None


def selection_ask(path: Path) -> tuple[datetime, str, list[str]] | None:
    """``(time, tool_use id, option labels in order)`` of the first ``AskUserQuestion`` call."""
    for rec in records(path):
        message = rec.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if rec.get("type") != "assistant" or not isinstance(content, list):
            continue
        for block in content:
            if isinstance(block, dict) and block.get("name") == "AskUserQuestion":
                questions = (block.get("input") or {}).get("questions") or [{}]
                options = questions[0].get("options") or []
                labels = [o.get("label", "") for o in options if isinstance(o, dict)]
                when = parse_time(rec.get("timestamp"))
                if when is not None and isinstance(block.get("id"), str):
                    return when, block["id"], labels
    return None


def marker_ask_id(session_id: str, uuid: str, n: int = 0) -> str:
    return f"ask1:{session_id}:rec:{uuid}#{n}"


def selection_ask_id(session_id: str, tool_use_id: str) -> str:
    return f"ask1:{session_id}:tu:{tool_use_id}"


def relay_text(path: Path, ask_id: str) -> str:
    """The whole text of the first coordinator record that holds a relay line for ``ask_id``."""
    for rec in records(path):
        if rec.get("type") == "assistant" and any(
            re.match(rf"{re.escape(RELAY_PREFIX)}\s+{re.escape(ask_id)}(\s|$)", line)
            for line in _text(rec).splitlines()
        ):
            return _text(rec)
    return ""


def user_texts(path: Path) -> list[str]:
    """The text of every user record (what was typed or injected into the session)."""
    return [_text(r) for r in records(path) if r.get("type") == "user"]


def push_seen(path: Path, needle: str) -> datetime | None:
    """Time of the first coordinator line ``[PUSH-SEEN] ...`` that contains ``needle``."""
    for rec in records(path):
        if rec.get("type") != "assistant":
            continue
        for line in _text(rec).splitlines():
            if line.startswith("[PUSH-SEEN]") and needle.lower() in line.lower():
                return parse_time(rec.get("timestamp"))
    return None


def bash_ask(path: Path) -> tuple[datetime, str] | None:
    """``(time, tool_use id)`` of the first Bash call that runs ``orchestration ask``."""
    for rec in records(path):
        message = rec.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if rec.get("type") != "assistant" or not isinstance(content, list):
            continue
        for block in content:
            command = (
                (block.get("input") or {}).get("command")
                if isinstance(block, dict)
                else None
            )
            if (
                isinstance(block, dict)
                and block.get("name") == "Bash"
                and isinstance(command, str)
                and re.search(r"\borchestration\s+ask\b", command)
                and "--question" in command
            ):
                when = parse_time(rec.get("timestamp"))
                if when is not None and isinstance(block.get("id"), str):
                    return when, block["id"]
    return None


def mailbox_arrival(path: Path, ask_id: str) -> datetime | None:
    """Time of the first coordinator tool result that holds the relay message of ``ask_id``.

    The message reached the coordinator's mailbox; it is NOT the owner-visible relay line."""
    for rec in records(path):
        message = rec.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if rec.get("type") != "user" or not isinstance(content, list):
            continue
        for block in content:
            if (
                isinstance(block, dict)
                and block.get("type") == "tool_result"
                and ask_id in str(block.get("content"))
                and "Ask relay" in str(block.get("content"))
            ):
                return parse_time(rec.get("timestamp"))
    return None


def _runs_command(command: str, needle: str) -> bool:
    """True when ``needle`` is the command itself or one command of a ``&&`` / ``;`` chain.

    It must start the command or follow ``&&`` or ``;`` (blank space allowed) and end at the end of
    the command, at blank space, or at ``&&`` or ``;``. So ``sleep 240 && echo done`` and
    ``cd x && sleep 240`` match ``sleep 240``, while ``echo sleep 240`` and ``sleep 2400`` do not
    (issue 1118, finding 2)."""
    pattern = rf"(?:^|&&|;)\s*{re.escape(needle)}(?=\s|&&|;|$)"
    return re.search(pattern, command.strip()) is not None


def outstanding_bash(path: Path, needle: str) -> str | None:
    """Id of the first Bash tool use that runs ``needle`` (``_runs_command``) and has no result yet."""
    done: set[str] = set()
    calls: list[tuple[str, str]] = []
    for rec in records(path):
        message = rec.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict):
                continue
            if rec.get("type") == "user" and block.get("type") == "tool_result":
                done.add(str(block.get("tool_use_id")))
            elif rec.get("type") == "assistant" and block.get("name") == "Bash":
                command = (block.get("input") or {}).get("command")
                if isinstance(command, str) and isinstance(block.get("id"), str):
                    calls.append((block["id"], command))
    return next(
        (i for i, c in calls if _runs_command(c, needle) and i not in done), None
    )


# --- C5: was the coordinator busy when the relay was sent? (issue 1118, finding 3) ---------------
#
# The busy step runs under the Bash tool's longest allowed timeout, 600 s; the default Bash timeout
# is not shown anywhere in this repo and is not assumed. The automation fires on a wall-clock `*/5`
# tick, so a case started at a random time could need 300 s (tick) + about 231 s (worker marker)
# + 110 s (sweep) + the margin, more than 600 s (PR 1145 review). C5 therefore starts the busy step
# and the worker together just after a tick (`wait_after_tick_s`): the worker's marker is ready
# before the next tick, the relay is sent by about tick + 410 s and the flag is released by about
# tick + 545 s, inside the 600 s. A marker later than the next tick can still overrun it.
BUSY_TIMEOUT_MS = 600000
# the relay pass sweeps for up to 110 s (`asks/relay.py` SWEEP_TIMEOUT_S) before it sends
BUSY_MARGIN_S = 120
TICK_S = 300  # the automation's `*/5 * * * *` schedule (`asks/net.py` TRIGGER)


def wait_after_tick_s(now: float, after_s: float = 5.0) -> float:
    """Seconds from ``now`` (epoch seconds) until ``after_s`` past the next 5-minute tick."""
    return (after_s - now % TICK_S) % TICK_S


def busy_command(flag: str) -> str:
    """The busy step: a wait that ends when the harness creates ``flag``.

    The coordinator's own guard blocks a standalone ``sleep 540`` (the second paid run, issue 1118:
    "Blocked: standalone sleep 540"), and offers a wait on a condition instead. The harness creates
    the file once the relay was sent, so the step ends when the case says, not on a clock."""
    return f"until [ -e {flag} ]; do sleep 2; done"


def busy_prompt(flag: str) -> str:
    """The text typed to the coordinator to make it busy with one long Bash step."""
    return (
        f"Before anything else run this one Bash command in the foreground (not in the background) "
        f"and wait for it, exactly as written: {busy_command(flag)} "
        f"Give the Bash tool a timeout of {BUSY_TIMEOUT_MS} ms (the most it allows) so the wait "
        "is not cut short. Then continue your loop as before."
    )


def bash_window(path: Path, needle: str) -> tuple[datetime, datetime | None] | None:
    """``(tool use time, tool result time)`` of the first Bash call that runs ``needle``.

    The two are paired by tool-use id. The result time is None while the call has no result yet
    (an open window); the whole value is None when no such call (or no time) is in the file."""
    calls: list[tuple[str, str, datetime | None]] = []
    results: dict[str, datetime | None] = {}
    for rec in records(path):
        message = rec.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if not isinstance(content, list):
            continue
        when = parse_time(rec.get("timestamp"))
        for block in content:
            if not isinstance(block, dict):
                continue
            if rec.get("type") == "user" and block.get("type") == "tool_result":
                results.setdefault(str(block.get("tool_use_id")), when)
            elif rec.get("type") == "assistant" and block.get("name") == "Bash":
                command = (block.get("input") or {}).get("command")
                if isinstance(command, str) and isinstance(block.get("id"), str):
                    calls.append((block["id"], command, when))
    for call_id, command, started in calls:
        if started is not None and _runs_command(command, needle):
            return started, results.get(call_id)
    return None


def busy_verdict(
    window: tuple[datetime, datetime | None] | None,
    delivered_at: datetime | None,
    arrival: datetime | None,
    margin_s: float = BUSY_MARGIN_S,
) -> tuple[bool, str]:
    """``(busy, reason)``: was the coordinator inside its busy step when the relay was sent?

    Two conditions. First, the ledger row's ``delivered_at`` (the relay pass start, to the second)
    is at or after the busy step's start and, plus ``margin_s``, still before its result. Second,
    the mailbox arrival (the coordinator READING the message, which a busy coordinator cannot do
    before its step returns) is at or after the step's result. An input that cannot be decided
    (no window, an open window, no ``delivered_at``, no arrival) is not busy, with the reason;
    it is never a pass."""
    if window is None:
        return False, "undecided: the coordinator transcript holds no busy step"
    start, end = window
    if end is None:
        return (
            False,
            "undecided: the busy step has no tool result yet (the window is open)",
        )
    if delivered_at is None:
        return (
            False,
            "undecided: no `delivered_at` (no ledger row, or the row has none)",
        )
    if arrival is None:
        return False, "undecided: no mailbox arrival in the coordinator transcript"
    if delivered_at < start:
        return (
            False,
            f"not busy: delivered_at {delivered_at.isoformat()} is before the busy step started {start.isoformat()}",
        )
    if (delivered_at - end).total_seconds() + margin_s >= 0:
        return False, (
            f"not busy: delivered_at {delivered_at.isoformat()} plus the {margin_s:g} s margin "
            f"does not fit before the busy step ended {end.isoformat()}"
        )
    if arrival < end:
        return (
            False,
            f"not busy: the mailbox arrival {arrival.isoformat()} is before the busy step ended {end.isoformat()}",
        )
    return True, "busy: the relay was sent inside the busy step and read after it"


def busy_facts(
    coordinator: Path, needle: str, ask_id: str | None, row: dict | None
) -> tuple[tuple[datetime, datetime | None] | None, datetime | None, datetime | None]:
    """``(window, delivered_at, arrival)`` for ``busy_verdict``, whatever of them is available.

    ``row`` is the ledger row read with ``.get`` (None when there is none); a row with no
    ``delivered_at`` gives None for it."""
    window = bash_window(coordinator, needle)
    delivered_at = (
        parse_time(row.get("delivered_at")) if isinstance(row, dict) else None
    )
    arrival = mailbox_arrival(coordinator, ask_id) if ask_id else None
    return window, delivered_at, arrival


def busy_evidence(
    coordinator: Path, needle: str, ask_id: str | None, row: dict | None
) -> dict:
    """The busy-window evidence for a case's ``notes``: ISO times, None where not available.

    It reads what exists and raises nothing about what is missing, so a C5 that failed before the
    verdict (no printed relay line, no ledger row) still records its sleep window and arrival."""
    window, delivered_at, arrival = busy_facts(coordinator, needle, ask_id, row)

    def iso(when: datetime | None) -> str | None:
        return when.isoformat() if when is not None else None

    return {
        "busy_sleep_start": iso(window[0]) if window else None,
        "busy_sleep_end": iso(window[1]) if window else None,
        "busy_sleep_open": bool(window and window[1] is None),
        "delivered_at": iso(delivered_at),
        "mailbox_arrival": iso(arrival),
    }


# --- a missing `[ASK-RELAY]` line: what the coordinator printed instead (issue 1118) -------------

TAIL_LINES = 20


def assistant_text_tail(path: Path, limit: int = TAIL_LINES) -> list[str]:
    """The last ``limit`` non-blank lines of assistant text in a transcript, oldest first.

    A failed C1 shows through this what the coordinator printed instead of the relay line."""
    lines = [
        line
        for rec in records(path)
        if rec.get("type") == "assistant"
        for line in _text(rec).splitlines()
        if line.strip()
    ]
    return lines[-limit:]
