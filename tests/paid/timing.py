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


def outstanding_bash(path: Path, needle: str) -> str | None:
    """Id of the first Bash tool use whose command holds ``needle`` and has no tool result yet."""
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
    return next((i for i, c in calls if needle in c and i not in done), None)
