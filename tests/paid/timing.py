"""Timing and evidence of one paid case (issue 980): read from transcripts, never from a claim.

The delivery time of an ask is the time from the worker's turn ending (the timestamp of the record
that holds the marker line, or of the pending selection's tool use) to the first coordinator
``orchestration check`` result that holds the relay message of the ask (``check_scan`` and
``first_relay``, issue 1142). Both times come from the transcripts, so a reviewer can recompute
them.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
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


def tool_names(path: Path) -> list[str]:
    """The names of the ``tool_use`` blocks of the assistant records, in file order (for example
    ``["Bash", "AskUserQuestion"]``). Empty for a missing or unreadable file; never raises."""
    try:
        recs = records(path)
    except (OSError, ValueError):
        return []
    names: list[str] = []
    for rec in recs:
        message = rec.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if rec.get("type") != "assistant" or not isinstance(content, list):
            continue
        for block in content:
            if (
                isinstance(block, dict)
                and block.get("type") == "tool_use"
                and isinstance(block.get("name"), str)
            ):
                names.append(block["name"])
    return names


def marker_ask_id(session_id: str, uuid: str, n: int = 0) -> str:
    return f"ask1:{session_id}:rec:{uuid}#{n}"


def selection_ask_id(session_id: str, tool_use_id: str) -> str:
    return f"ask1:{session_id}:tu:{tool_use_id}"


def user_texts(path: Path) -> list[str]:
    """The text of every user record (what was typed or injected into the session)."""
    return [_text(r) for r in records(path) if r.get("type") == "user"]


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


# --- the check-result reader (issue 1142): the relay message as the coordinator received it ------
#
# The harness reads the coordinator's transcript file only, never the Run mailbox (a second reader
# would share the replay and the ack). One `CheckMessage` is one message in one tool result of an
# `orchestration check` call; the diagnostics in `CheckScan` say what could not be read.


@dataclass(frozen=True)
class CheckMessage:
    time: datetime
    tool_use_id: str
    delivery_id: str | None
    acknowledged: str | None
    message_id: str | None
    subject: str
    type: str
    body: str
    replayed: bool | None
    run_id: str | None


@dataclass(frozen=True)
class CheckScan:
    messages: tuple[CheckMessage, ...] = ()
    results_seen: int = 0
    empty_results: int = 0
    unparsed_results: int = 0
    rejected_results: int = 0
    acknowledged_ids: frozenset[str] = frozenset()


_CHECK_COMMAND = re.compile(r"\borchestration\s+check\b")


def _result_text(content: object) -> str | None:
    """A string as is; the ``text`` of a list's text blocks joined with no separator; else None."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(
            b["text"]
            for b in content
            if isinstance(b, dict)
            and b.get("type") == "text"
            and isinstance(b.get("text"), str)
        )
    return None


def _without_keepalive(text: str) -> str:
    """Drop the leading lines that decode to an object whose ``_keepalive`` is true."""
    lines = text.split("\n")
    at = 0
    while at < len(lines):
        try:
            obj = json.loads(lines[at])
        except ValueError:
            break
        if not (isinstance(obj, dict) and obj.get("_keepalive") is True):
            break
        at += 1
    return "\n".join(lines[at:]).strip()


def _str_or_none(value: object) -> str | None:
    return value if isinstance(value, str) and value else None


_PLAIN_HEADER = re.compile(r"(msg_[0-9a-f]+) (\S+) from \S+")


def _plain_messages(text: str) -> list[dict] | None:
    """The messages of a ``check`` run without ``--json``; None when the text is not one.

    A message is its header line and the lines under it indented by two spaces: the subject, then
    the body. A ``question`` has no subject line.
    """
    lines = text.split("\n")
    if not _PLAIN_HEADER.fullmatch(lines[0]):
        return None
    found: list[tuple[str, str, list[str]]] = []
    for line in lines:
        header = _PLAIN_HEADER.fullmatch(line)
        if header:
            found.append((header[1], header[2], []))
        elif line.startswith("  "):
            found[-1][2].append(line[2:])
    messages = []
    for message_id, kind, under in found:
        item = {"id": message_id, "type": kind, "body": "\n".join(under)}
        # no line under a header is no subject: left out, so check_scan rejects it
        if kind != "question" and under:
            item["subject"], item["body"] = under[0], "\n".join(under[1:])
        messages.append(item)
    return messages


def check_scan(path: Path) -> CheckScan:
    """Every message the coordinator received through ``orchestration check``; never raises."""
    try:
        recs = records(path)
    except (OSError, ValueError):
        return CheckScan(unparsed_results=1)
    check_calls: set[str] = set()
    for rec in recs:
        message = rec.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if rec.get("type") != "assistant" or not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict) or block.get("name") != "Bash":
                continue
            args = block.get("input")
            command = args.get("command") if isinstance(args, dict) else None
            if (
                isinstance(command, str)
                and isinstance(block.get("id"), str)
                and _CHECK_COMMAND.search(command)
            ):
                check_calls.add(block["id"])
    messages: list[CheckMessage] = []
    acked: set[str] = set()
    seen = empty = unparsed = rejected = 0
    for rec in recs:
        message = rec.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if rec.get("type") != "user" or not isinstance(content, list):
            continue
        when = parse_time(rec.get("timestamp"))
        for block in content:
            if (
                not isinstance(block, dict)
                or block.get("type") != "tool_result"
                or not isinstance(block.get("tool_use_id"), str)
                or block["tool_use_id"] not in check_calls
                or block.get("is_error") is True
            ):
                continue
            seen += 1
            text = _result_text(block.get("content"))
            if text is None:
                unparsed += 1
                continue
            rest = _without_keepalive(text)
            if not rest:
                empty += 1
                continue
            try:
                data = json.loads(rest)
            except ValueError:
                plain = _plain_messages(rest)
                if plain is None:
                    unparsed += 1
                    continue
                # the plain layout carries no delivery id and no run id
                data = {"ok": True, "result": {"messages": plain}}
            result = data.get("result") if isinstance(data, dict) else None
            raw = result.get("messages") if isinstance(result, dict) else None
            if (
                not isinstance(data, dict)
                or data.get("ok") is not True
                or not isinstance(raw, list)
            ):
                rejected += 1
                continue
            ack = _str_or_none(result.get("acknowledged"))
            if ack:
                acked.add(ack)
            if not raw:
                empty += 1
                continue
            built: list[CheckMessage] = []
            for item in raw:
                # Orca's question message has no subject
                if isinstance(item, dict) and item.get("type") == "question":
                    item = {"subject": "", **item}
                if (
                    not isinstance(item, dict)
                    or not all(
                        isinstance(item.get(k), str)
                        for k in ("subject", "type", "body")
                    )
                    or when is None
                ):
                    rejected += 1
                    continue
                replayed = result.get("replayed")
                built.append(
                    CheckMessage(
                        time=when,
                        tool_use_id=str(block.get("tool_use_id")),
                        delivery_id=_str_or_none(result.get("deliveryId")),
                        acknowledged=ack,
                        message_id=_str_or_none(item.get("id")),
                        subject=item["subject"],
                        type=item["type"],
                        body=item["body"],
                        replayed=replayed if isinstance(replayed, bool) else None,
                        run_id=_str_or_none(result.get("runId"))
                        or _str_or_none(item.get("run_id")),
                    )
                )
            messages.extend(built)
    return CheckScan(
        messages=tuple(messages),
        results_seen=seen,
        empty_results=empty,
        unparsed_results=unparsed,
        rejected_results=rejected,
        acknowledged_ids=frozenset(acked),
    )


def relay_messages(scan: CheckScan, ask_id: str) -> tuple[CheckMessage, ...]:
    """The ``Ask relay`` status messages of ``ask_id``; the first body line is compared whole,
    so ``#0`` never matches ``#01``."""
    want = f"{RELAY_PREFIX} {ask_id}"
    return tuple(
        m
        for m in scan.messages
        if m.subject == "Ask relay"
        and m.type == "status"
        and m.body.split("\n", 1)[0].strip() == want
    )


def first_relay(scan: CheckScan, ask_id: str) -> CheckMessage | None:
    """The relay message with the earliest time."""
    return min(relay_messages(scan, ask_id), key=lambda m: m.time, default=None)


def distinct_relay_ids(scan: CheckScan, ask_id: str) -> frozenset[str]:
    """Message ids of the relay messages; a message without an id is left out here and failed by
    the pass rule."""
    return frozenset(
        m.message_id for m in relay_messages(scan, ask_id) if m.message_id is not None
    )


def push_message(scan: CheckScan, needle: str) -> CheckMessage | None:
    """First message that is not an ``Ask relay`` and whose body holds ``needle`` (any case)."""
    low = needle.lower()
    return next(
        (
            m
            for m in scan.messages
            if m.subject != "Ask relay" and low in m.body.lower()
        ),
        None,
    )


def unacked_deliveries(scan: CheckScan) -> tuple[str, ...]:
    """Delivery ids that carried messages and never appear in ``acknowledged_ids``, first seen
    first. Print it as "not observed in capture": the transcript may simply not show the ack."""
    seen: dict[str, None] = {}
    for m in scan.messages:
        if m.delivery_id is not None and m.delivery_id not in scan.acknowledged_ids:
            seen.setdefault(m.delivery_id)
    return tuple(seen)


def mailbox_arrival(path: Path, ask_id: str) -> datetime | None:
    """Time of the first coordinator ``orchestration check`` result that holds the relay message
    of ``ask_id``. The message reached the coordinator's mailbox; it is NOT the owner-visible
    relay line."""
    found = first_relay(check_scan(path), ask_id)
    return found.time if found else None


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
