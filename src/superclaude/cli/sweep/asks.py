"""Open asks in the parsed tail of a worker transcript (issue 980).

A pure function over records the sweep already holds: no file, no Orca call, no screen read.
An ask exists only in three shapes (WORKER-CONTRACT.md WC-20 and S14):

* ``marker``: a line that starts exactly ``DECISION NEEDED:`` in a text block of the last
  assistant record that has text;
* ``selection``: an ``AskUserQuestion`` tool use with no tool result after it;
* ``dispatch``: a Bash ``orca orchestration ask --question ...`` tool use with no answering
  tool result; a marker line that repeats its question is the same ask (issue 980, ruling B).

Typed input, the startup placeholder and grey suggestions are screen state and never reach a
transcript, so they cannot match. Records of type ``api-request-blob`` carry copies of tool
uses and results and have no ``uuid``; only ``assistant`` and ``user`` records with a ``uuid``
are read, so a copy can neither mint an ask nor settle one.

What settles an ask: a selection, only its own ``tool_result``; a marker ask, a later human
user record (not a tool result, not an injected system record, not a bare nudge). Elapsed time
and a later assistant record settle nothing; a later assistant record only sets ``moved_on``.
The injected-prefix list is UNVERIFIED against a live capture (decision record, step C1b).
"""

from __future__ import annotations

import re
from collections.abc import Callable
from datetime import datetime

from .models import AskEvidence

MARKER = "DECISION NEEDED:"
_FENCE = re.compile(r"^\s{0,3}(```|~~~)")
_ALIAS = re.compile(r"\[ask_id=([^\]\s]+)\]")
# Injected user records (hooks, system reminders, interrupts) are not a person's reply.
_INJECTED_PREFIXES = (
    "<system-reminder>",
    "<command-",
    "<local-command",
    "Stop hook feedback",
    "[Request interrupted",
    "Caveat:",
)
# A bare nudge does not answer a question.
_NUDGES = frozenset({"continue", "go on", "keep going", "status", "?"})

ParseTime = Callable[[object], "datetime | None"]


def _blocks(record: dict) -> list[dict]:
    message = record.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    if isinstance(content, list):
        return [b for b in content if isinstance(b, dict)]
    return []


def _usable(record: object) -> bool:
    return (
        isinstance(record, dict)
        and record.get("type") in ("assistant", "user")
        and isinstance(record.get("uuid"), str)
        and bool(record["uuid"])
    )


def _text_of(record: dict) -> str:
    return "\n".join(
        b["text"]
        for b in _blocks(record)
        if b.get("type") == "text" and isinstance(b.get("text"), str)
    )


def _is_human_reply(record: dict) -> bool:
    """A user record that is a person's own words: not a result, not injected, not a nudge."""
    if record.get("type") != "user" or record.get("isMeta"):
        return False
    if any(b.get("type") == "tool_result" for b in _blocks(record)):
        return False
    text = _text_of(record).strip()
    if not text or text.startswith(_INJECTED_PREFIXES):
        return False
    return text.lower().rstrip(".!") not in _NUDGES


def _marker_lines(text_blocks: list[str]) -> list[tuple[int, int, str]]:
    """``(block index, line index, rest of line)`` for each marker line outside a code fence."""
    lines = [
        (i, j, ln)
        for i, t in enumerate(text_blocks)
        for j, ln in enumerate(t.splitlines())
    ]
    fences = sum(1 for _, _, ln in lines if _FENCE.match(ln))
    honour_fences = (
        fences % 2 == 0
    )  # an unbalanced fence is "unknown": relay, never hide
    found: list[tuple[int, int, str]] = []
    in_fence = False
    for i, j, ln in lines:
        if honour_fences and _FENCE.match(ln):
            in_fence = not in_fence
            continue
        if in_fence or not ln.startswith(MARKER):
            continue
        found.append((i, j, ln[len(MARKER) :].strip()))
    return found


def _marker_asks(
    records: list[dict], session_id: str, parse_time: ParseTime
) -> list[AskEvidence]:
    asks: list[AskEvidence] = []
    for last, record in enumerate(records):
        if record["type"] != "assistant" or not _text_of(record).strip():
            continue
        # A later person's reply settles the ask; a bare nudge, a tool result, an injected
        # record and the worker's own later messages do not (WORKER-CONTRACT.md S14).
        if any(_is_human_reply(r) for r in records[last + 1 :]):
            continue
        moved_on = any(r["type"] == "assistant" for r in records[last + 1 :])
        blocks = [
            b["text"]
            for b in _blocks(record)
            if b.get("type") == "text" and isinstance(b.get("text"), str)
        ]
        marks = _marker_lines(blocks)
        for n, (i, j, rest) in enumerate(marks):
            lines = blocks[i].splitlines()
            end = len(lines)
            for i2, j2, _ in marks[n + 1 :]:
                if i2 == i:
                    end = j2
                break
            body = "\n".join([rest, *lines[j + 1 : end]]).strip()
            alias = _ALIAS.search(lines[j])
            asks.append(
                AskEvidence(
                    ask_id=f"ask1:{session_id}:rec:{record['uuid']}#{n}",
                    kind="marker",
                    question=body,
                    record_uuid=record["uuid"],
                    record_ts=parse_time(record.get("timestamp")),
                    moved_on=moved_on,
                    alias=alias.group(1) if alias else None,
                )
            )
    return asks


def _selection_asks(
    records: list[dict], session_id: str, parse_time: ParseTime
) -> list[AskEvidence]:
    answered = {
        b.get("tool_use_id")
        for r in records
        if r["type"] == "user"
        for b in _blocks(r)
        if b.get("type") == "tool_result"
    }
    asks: list[AskEvidence] = []
    for k, record in enumerate(records):
        if record["type"] != "assistant":
            continue
        for b in _blocks(record):
            tid = b.get("id")
            if (
                b.get("type") != "tool_use"
                or b.get("name") != "AskUserQuestion"
                or not isinstance(tid, str)
                or tid in answered
            ):
                continue
            tool_input = b.get("input")
            questions = (
                tool_input.get("questions") if isinstance(tool_input, dict) else None
            )
            questions = questions if isinstance(questions, list) else []
            texts: list[str] = []
            options: list[tuple[str, str]] = []
            multi = False
            for q in questions:
                if not isinstance(q, dict):
                    continue
                if isinstance(q.get("question"), str):
                    texts.append(q["question"])
                multi = multi or bool(q.get("multiSelect"))
                shown = q.get("options")
                for o in shown if isinstance(shown, list) else []:
                    if isinstance(o, dict) and isinstance(o.get("label"), str):
                        desc = o.get("description")
                        options.append(
                            (o["label"], desc if isinstance(desc, str) else "")
                        )
            asks.append(
                AskEvidence(
                    ask_id=f"ask1:{session_id}:tu:{tid}",
                    kind="selection",
                    question="\n".join(texts),
                    options=tuple(options),
                    record_uuid=record["uuid"],
                    tool_use_id=tid,
                    record_ts=parse_time(record.get("timestamp")),
                    moved_on=any(r["type"] == "assistant" for r in records[k + 1 :]),
                    multi_select=multi,
                )
            )
    return asks


_ORCA_ASK = re.compile(r"\borchestration\s+ask\b")
_QUESTION_ARG = re.compile(r"--question(?:\s+|=)(?:'([^']*)'|\"([^\"]*)\"|(\S+))")
# A tool result that only says the wait timed out leaves the question pending in Orca, so it is
# not the answer. UNVERIFIED against a live capture (decision record INV-011; paid case C4).
_PENDING_RESULT = re.compile(
    r"timed out|timeout|--resume|\"ok\"\s*:\s*false|dispatch_inactive|sender_not_assignee",
    re.IGNORECASE,
)


def _result_text(block: dict) -> str:
    content = block.get("content")
    if isinstance(content, str):
        return content
    parts = content if isinstance(content, list) else []
    return "\n".join(
        p["text"]
        for p in parts
        if isinstance(p, dict) and isinstance(p.get("text"), str)
    )


def _strip_marker(text: str) -> str:
    text = text.strip()
    return text[len(MARKER) :].strip() if text.startswith(MARKER) else text


def _first_line_key(text: str) -> str:
    """Compare key of a question: its first line, whitespace collapsed and case folded.

    A marker ask's question is the marker line plus the option lines under it, while a Bash
    ``--question`` is one line, so the two are compared by their first line. The cut comes
    before the collapse, which would turn the newlines into spaces (issue 1118)."""
    text = text.strip()
    first = text.splitlines()[0] if text else ""
    return " ".join(first.split()).casefold()


def _bash_questions(records: list[dict]) -> list[tuple[int, str]]:
    """``(record index, --question text)`` of every Bash ``orca orchestration ask`` call, answered
    or not."""
    found: list[tuple[int, str]] = []
    for k, record in enumerate(records):
        if record["type"] != "assistant":
            continue
        for b in _blocks(record):
            tool_input = b.get("input")
            command = (
                tool_input.get("command") if isinstance(tool_input, dict) else None
            )
            if (
                b.get("type") == "tool_use"
                and b.get("name") == "Bash"
                and isinstance(command, str)
                and _ORCA_ASK.search(command)
            ):
                arg = _QUESTION_ARG.search(command)
                text = next((g for g in arg.groups() if g), "") if arg else ""
                if text.strip():
                    found.append((k, text.strip()))
    return found


def _dispatch_asks(
    records: list[dict], session_id: str, parse_time: ParseTime
) -> list[AskEvidence]:
    """A Dispatch worker's Bash ``orca orchestration ask --question ...`` with no answer yet.

    Its id is ``tu:<tool use id>``, settled only by that tool use's own ``tool_result`` (a result
    that only reports a timeout or offers ``--resume`` is not an answer).
    """
    answered = {
        b.get("tool_use_id")
        for r in records
        if r["type"] == "user"
        for b in _blocks(r)
        if b.get("type") == "tool_result"
        and not b.get("is_error")
        and not _PENDING_RESULT.search(_result_text(b))
    }
    asks: list[AskEvidence] = []
    for k, record in enumerate(records):
        if record["type"] != "assistant":
            continue
        for b in _blocks(record):
            tid = b.get("id")
            tool_input = b.get("input")
            command = (
                tool_input.get("command") if isinstance(tool_input, dict) else None
            )
            if (
                b.get("type") != "tool_use"
                or b.get("name") != "Bash"
                or not isinstance(tid, str)
                or tid in answered
                or not isinstance(command, str)
                or not _ORCA_ASK.search(command)
            ):
                continue
            found = _QUESTION_ARG.search(command)
            question = next((g for g in found.groups() if g), "") if found else ""
            if not question:
                continue  # a --resume wait or an unreadable command names no new question
            asks.append(
                AskEvidence(
                    ask_id=f"ask1:{session_id}:tu:{tid}",
                    kind="dispatch",
                    question=question.strip(),
                    record_uuid=record["uuid"],
                    tool_use_id=tid,
                    record_ts=parse_time(record.get("timestamp")),
                    moved_on=any(r["type"] == "assistant" for r in records[k + 1 :]),
                )
            )
    return asks


def has_human_reply(parsed: list[object]) -> bool:
    """True when the records hold a person's own reply.

    A cut tail with such a reply settles every ask before it and shows every ask after it, so its
    ask coverage is known; a cut tail with none may hide an unsettled ask that began before it.
    """
    return any(_is_human_reply(r) for r in parsed if _usable(r))


def detect_asks(
    parsed: list[object], session_id: str, parse_time: ParseTime
) -> tuple[AskEvidence, ...]:
    """The open asks in ``parsed`` (the tail's records, oldest first), in record order."""
    records = [r for r in parsed if _usable(r)]
    dispatch = _dispatch_asks(records, session_id, parse_time)
    # A marker line that repeats a Bash ask's question in the SAME exchange is the same ask (one
    # id, the `tu:` one), answered or not: once the Bash ask is answered its marker copy must not
    # come back as a separate `rec:` ask (issue 980 follow-up, Codex P2 on PR 1111). Same
    # exchange means no person's reply between the two records; a later, independent decision
    # with the same wording is its own ask.
    index = {r["uuid"]: k for k, r in enumerate(records)}
    bash = [(k, _first_line_key(_strip_marker(q))) for k, q in _bash_questions(records)]

    def is_copy(ask: AskEvidence) -> bool:
        m = index.get(ask.record_uuid)
        if m is None:
            return False
        key = _first_line_key(ask.question)
        for b, q in bash:
            # equal first lines only: a short Bash question must not hide a longer marker that
            # merely contains it (issue 1118, "Use A" against "Use A or B?")
            if not q or q != key:
                continue
            low, high = sorted((m, b))
            if not any(_is_human_reply(r) for r in records[low + 1 : high]):
                return True
        return False

    markers = [
        a for a in _marker_asks(records, session_id, parse_time) if not is_copy(a)
    ]
    asks = _selection_asks(records, session_id, parse_time) + dispatch + markers
    return tuple(
        sorted(asks, key=lambda a: (a.record_ts is None, a.record_ts, a.ask_id))
    )
