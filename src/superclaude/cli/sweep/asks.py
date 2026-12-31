"""Open asks in the parsed tail of a worker transcript (issue 980).

A pure function over records the sweep already holds: no file, no Orca call, no screen read.
An ask exists only in four shapes (WORKER-CONTRACT.md WC-20 and S14):

* ``marker``: a line that starts exactly ``DECISION NEEDED:`` in a text block of the last
  assistant record that has text;
* ``selection``: an ``AskUserQuestion`` tool use with no tool result after it;
* ``dispatch``: a Bash ``orca orchestration ask --question ...`` tool use with no answer yet;
  a marker line that repeats its question is the same ask (issue 980, ruling B);
* ``file``: an ask block written into a file by a ``Write`` or ``Edit`` record (issue 1298).

Typed input, the startup placeholder and grey suggestions are screen state and never reach a
transcript, so they cannot match. Records of type ``api-request-blob`` carry copies of tool
uses and results and have no ``uuid``; only ``assistant`` and ``user`` records with a ``uuid``
are read, so a copy can neither mint an ask nor settle one.

What settles an ask: a selection, only its own ``tool_result``; a marker ask, a later human
user record (not a tool result, not an injected system record, not a bare nudge); a Bash ask,
its own ``tool_result``, unless that is a failure, a send receipt, a background notice, a
timeout, empty or one of Orca's notices; the result of an ``ask --resume`` of its message id, by
the same rule; and, for a command that went to the background, a whole read of its output file
after it exited with 0. A ``Re: Question`` reply in a later ordinary ``check`` result answers the latest question that was out when the reply's id was first seen
and is still open, once. Orca's own notices under that subject answer nothing, and a refused
question gets no reply. Elapsed time and a later assistant record settle nothing; a later
assistant record only sets ``moved_on``.
The injected-prefix list is UNVERIFIED against a live capture (decision record, step C1b).
"""

from __future__ import annotations

import json
import re
import shlex
from bisect import bisect_right
from collections.abc import Callable
from dataclasses import replace
from datetime import datetime
from typing import NamedTuple

from . import ask_format
from .ask_format import MARKER
from .models import AskEvidence

_ALIAS = re.compile(r"\[ask_id=([^\]\s]+)\]")
# Injected user records (hooks, system reminders, interrupts) are not a person's reply.
MACHINE_PREFIXES = (
    "<system-reminder>",
    "<command-",
    "<local-command",
    "Stop hook feedback",
    "[Request interrupted",
    "Caveat:",
    "[coordinator",
)
# A bare nudge does not answer a question.
NUDGES = frozenset({"continue", "go on", "keep going", "status", "?"})
# Private aliases keep the old names; the decision ledger reads the public ones (issue 989).
_INJECTED_PREFIXES = MACHINE_PREFIXES
_NUDGES = NUDGES

# The opening of the line Decide's answer is typed as (``decision_decide.typed_line``). It is machine
# text wherever it stands: typed after half-typed words, the record starts with the person's words.
TYPED_LINE_OPENING = "[coordinator] For your question q-"
# A long typed message is stored as one pasted block, whose closing tag repeats the id (issue 1685).
_PASTE = re.compile(
    r'<pasted_content id="([^"\n]+)">\n(.*)\n</pasted_content id="\1">', re.DOTALL
)


def unwrap_paste(text: str) -> str:
    """The body of ``text`` when it is exactly one pasted block, else ``text`` unchanged."""
    match = _PASTE.fullmatch(text.strip())
    if match is None or f'</pasted_content id="{match[1]}">' in match[2]:
        return text
    return match[2].strip()


def is_typed_by_coordinator(text: str) -> bool:
    """True for a line the coordinator typed that the plain ``[coordinator`` prefix would miss."""
    return TYPED_LINE_OPENING in text or unwrap_paste(text).startswith("[coordinator")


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
    if not text or text.startswith(_INJECTED_PREFIXES) or is_typed_by_coordinator(text):
        return False
    return text.lower().rstrip(".!") not in _NUDGES


def _ends_exchange(record: dict) -> bool:
    """A person's reply. A finished background job is also a user record, and nobody wrote it."""
    return _is_human_reply(record) and not _text_of(record).lstrip().startswith(
        "<task-notification>"
    )


# The body moved unchanged to ``ask_format.marker_lines`` (issue 1298); the old name stays an alias.
_marker_lines = ask_format.marker_lines


class _Last(NamedTuple):
    """Positions of the last records that settle or move past an ask; -1 when there is none."""

    human: int
    exchange: int
    assistant: int


def _last(records: list[dict]) -> _Last:
    def at(test: Callable[[dict], bool]) -> int:
        for k in range(len(records) - 1, -1, -1):
            if test(records[k]):
                return k
        return -1

    return _Last(
        at(_is_human_reply),
        at(_ends_exchange),
        at(lambda r: r["type"] == "assistant"),
    )


def _marker_asks(
    records: list[dict],
    session_id: str,
    parse_time: ParseTime,
    last_at: _Last | None = None,
) -> list[AskEvidence]:
    last_at = last_at or _last(records)
    asks: list[AskEvidence] = []
    for last, record in enumerate(records):
        if record["type"] != "assistant" or not _text_of(record).strip():
            continue
        # A later person's reply settles the ask; a bare nudge, a tool result, an injected
        # record and the worker's own later messages do not (WORKER-CONTRACT.md S14).
        if last < last_at.human:
            continue
        moved_on = last < last_at.assistant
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


def _quality_ids(findings) -> tuple[str, ...]:
    """The ids stored on an ask: a check id, with a soft check stored under its name."""
    return tuple(ask_format.FINDING_NAMES.get(f.id, f.id) for f in findings)


def _merge_ids(*groups: tuple[str, ...]) -> tuple[str, ...]:
    seen: dict[str, None] = {}
    for group in groups:
        for item in group:
            seen.setdefault(item, None)
    return tuple(seen)


def _block_text(ask: AskEvidence) -> str:
    """The ask as a block that starts at its marker line (a marker ask's body has no marker)."""
    return (
        ask.question if ask.question.startswith(MARKER) else f"{MARKER} {ask.question}"
    )


def _marker_key(ask: AskEvidence) -> tuple[str, bool]:
    """Merge key of a marker ask: its normalised block and whether that block fails the format check.

    The second part keeps a failing copy and an indentation-only repaired copy apart: the key line is
    read at column 0 only (``ask_format._scan``), and ``_annotate`` still links the repair."""
    block = _norm_block(_strip_marker(ask.question))
    return block, ask_format.check(_block_text(ask), source="chat").result == "invalid"


# shortcut: the earliest copy keeps its id only while it lies inside the transcript tail window (4 MiB
# read from the end, probes.py TRANSCRIPT_TAIL); when it slides out the next copy's id is used; replace
# this by an id kept in the ledger if a real transcript shows it
def _first_copies(asks: list[AskEvidence]) -> list[AskEvidence]:
    """Keep the earliest copy of every equal marker ask of one session (issue 1452).

    An open marker lies after the last person's reply (``_marker_asks``), so no reply check is needed
    here. Other kinds and an ask whose normalised block is empty are never merged."""
    seen: set[tuple[str, bool]] = set()
    kept: list[AskEvidence] = []
    for ask in asks:
        if ask.kind == "marker":
            key = _marker_key(ask)
            if key[0]:
                if key in seen:
                    continue
                seen.add(key)
        kept.append(ask)
    return kept


def _selection_asks(
    records: list[dict],
    session_id: str,
    parse_time: ParseTime,
    last_at: _Last | None = None,
) -> list[AskEvidence]:
    answered = {
        b.get("tool_use_id")
        for r in records
        if r["type"] == "user"
        for b in _blocks(r)
        if b.get("type") == "tool_result"
    }
    last_at = last_at or _last(records)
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
            checked = (
                ask_format.check(json.dumps(tool_input), source="ask-user")
                if isinstance(tool_input, dict)
                else None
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
                    moved_on=k < last_at.assistant,
                    multi_select=multi,
                    quality=_quality_ids(checked.findings) if checked else (),
                    fields={
                        **ask_format.parse(""),
                        "question": "\n".join(texts),
                        "options": [
                            {"label": label, "effect": desc} for label, desc in options
                        ],
                    },
                )
            )
    return asks


_ORCA_ASK = re.compile(r"\borchestration\s+ask\b")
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


def _norm_block(text: str) -> str:
    """A block with every line stripped and inner whitespace collapsed, blank lines dropped."""
    lines = (" ".join(ln.split()) for ln in text.strip().splitlines())
    return "\n".join(ln for ln in lines if ln)


def _has_fields(text: str) -> bool:
    """True when a marker body holds at least one ``Key: value`` field line of the ask block."""
    fields = ask_format.parse(text)
    return any(
        fields[key]
        for key in (
            "category",
            "context",
            "options",
            "recommend",
            "risk",
            "evidence",
            "complexity",
            "prior_answer",
            "reserved",
        )
    )


def _bash_questions(records: list[dict]) -> list[tuple[int, str, bool]]:
    """``(record index, --question text, unparsed)`` of every Bash ``orca orchestration ask`` call,
    answered or not. ``unparsed`` is True when the question could not be read exactly."""
    found: list[tuple[int, str, bool]] = []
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
                text, unparsed = ask_format.read_question_arg(command)
                if text and text.strip():
                    found.append((k, text.strip(), unparsed))
    return found


_ORCA_CHECK = re.compile(r"\borchestration\s+check\b")
_OLD_MESSAGES = re.compile(r"--(?:all|peek)\b")  # a check that re-reads or only looks
# The question is out: Orca's send receipt, or Claude Code put the command in the background.
_SENT = re.compile(
    r'^\s*Question msg_\S+ sent\.|"pending"\s*:\s*true'
    r"|\A\s*Command (?:running in|was moved to the) background",
    re.MULTILINE,
)
_RESUMABLE = re.compile(r"timed out|timeout|--resume", re.IGNORECASE)
_REPLY_SUBJECT = "Re: Question"
# Orca's own messages under the reply subject. None of them answers.
_ORCA_NOTICES = (
    "Decide it yourself and say what you chose",
    "may already be answered. Check the replies",
    "will not be answered. Decide without it",
)


_BACKGROUND = re.compile(r"\A\s*Command (?:running in|was moved to the) background")
_OUTPUT_PATH = re.compile(r"Output is being written to: (\S+)\.(?!\S)")
_EXIT_TRAILER = re.compile(r"^\[exited with code (\d+)\]\Z", re.MULTILINE)
# The message id an ask was sent under: its receipt, its JSON result or its timeout text.
_ASK_ID = re.compile(r'(?:Question |"messageId"\s*:\s*"|--resume )(msg_[\w-]+)')
_RESUMED_ID = re.compile(r"--resume[\s=]+['\"]?(msg_[\w-]+)")


def _without_keepalive(text: str) -> str:
    return "\n".join(
        ln for ln in text.split("\n") if not ln.startswith('{"_keepalive"')
    )


# One message a plain ``check`` printed: its ``msg_<id> <type> from <sender>`` line, an indented
# body and Orca's hints. An answer that only starts with a message id has no such shape.
_PRINTED_MESSAGE = re.compile(
    r"(?m)^msg_[\w-]+ [a-z_]+ from \S.*\n[ \t].*"
    r"(?:\n(?:[ \t].*|Reply: .*|To give this worker more work: .*|$))*"
)


def _without_messages(text: str) -> str:
    """The output of a command that also checks, without what its ``check`` printed."""
    text = _without_keepalive(text).lstrip()
    # ``check --json`` prints one object ahead of the ask's output
    if text.startswith("{"):
        try:
            data, end = json.JSONDecoder().raw_decode(text)
        except ValueError:
            data, end = None, 0
        result = data.get("result") if isinstance(data, dict) else None
        if isinstance(result, dict) and "messages" in result:
            text = text[end:]
    return _PRINTED_MESSAGE.sub("", text).strip()


def _whole_read(block: dict) -> str | None:
    """The file a tool use reads whole: a ``Read`` with no offset or limit, or ``cat`` of it alone."""
    tool_input = block.get("input")
    if not isinstance(tool_input, dict):
        return None
    if block.get("name") == "Read":
        path = tool_input.get("file_path")
        whole = "offset" not in tool_input and "limit" not in tool_input
        return path if whole and isinstance(path, str) else None
    command = tool_input.get("command")
    if block.get("name") != "Bash" or not isinstance(command, str):
        return None
    try:
        words = shlex.split(command)
    except ValueError:
        return None
    return words[1] if len(words) == 2 and words[0] == "cat" else None


def _exited_output(text: str, numbered: bool) -> tuple[str, bool] | None:
    """``(output, exited with 0)`` of a whole read of a finished job's file, else None."""
    text = re.sub(r"(?s)<system-reminder>.*?</system-reminder>", "", text)
    if numbered:  # the line numbers of ``Read``
        text = re.sub(r"(?m)^ *\d+(?:\t|→)", "", text)
    body = _without_keepalive(text).rstrip()
    trailer = _EXIT_TRAILER.search(body)
    if not trailer:
        return None
    return body[: trailer.start()].rstrip(), trailer.group(1) == "0"


def _ask_result_answers(block: dict, text: str) -> bool:
    """Whether the result of a Bash ask is its answer. When in doubt, the ask stays open."""
    if block.get("is_error") or any(notice in text for notice in _ORCA_NOTICES):
        return False
    rest = _without_keepalive(text).strip()
    if rest in ("", "(Bash completed with no output)"):
        return False
    try:
        data = json.loads(rest)
    except ValueError:
        data = None
    result = data.get("result") if isinstance(data, dict) else None
    if isinstance(result, dict):  # ``ask --json``: its own fields say what happened
        answer = result.get("answer")
        return bool(
            isinstance(answer, str)
            and answer.strip()
            and not result.get("timedOut")
            and not result.get("cancelled")
        )
    return not (_PENDING_RESULT.search(text) or _SENT.search(text))


def _reply_ids(text: str) -> list[str]:
    """The message ids of the answering replies in a ``check`` result, JSON or plain text."""
    lines = text.split("\n")
    while lines and lines[0].startswith('{"_keepalive"'):
        lines.pop(0)
    rest = "\n".join(lines)
    try:
        data = json.loads(rest)
    except ValueError:
        # plain layout: a message runs from its ``msg_`` line to the next one
        found = [
            (
                block.split()[0],
                block,
                any(ln.strip() == _REPLY_SUBJECT for ln in block.splitlines()),
            )
            for block in re.split(r"(?m)^(?=msg_)", rest)
            if block.startswith("msg_")
        ]
    else:
        result = data.get("result") if isinstance(data, dict) else None
        messages = result.get("messages") if isinstance(result, dict) else None
        found = [
            (str(m.get("id")), str(m.get("body")), m.get("subject") == _REPLY_SUBJECT)
            for m in (messages if isinstance(messages, list) else [])
            if isinstance(m, dict)
        ]
    return [
        mid
        for mid, body, is_reply in found
        if is_reply and not any(notice in body for notice in _ORCA_NOTICES)
    ]


def _bash_answers(records: list[dict]) -> dict[str, str]:
    """``{tool use id of a Bash ask: uuid of the record that answered it}``.

    ``_ask_result_answers`` says whether the ask's own result answers it. A reply can answer only
    the asks that were out when its id was first seen in any ``check`` result; an ordinary
    ``check`` then gives it to the latest of them still open, once.

    A ``check`` or ``ask`` that went to the background has a late result: a whole read of its
    output file after it exited with 0. That text is judged like the command's own result, and a
    reply first seen there can answer only the asks that were out when the command started.

    An ``ask --resume`` belongs to the ask that reported its message id (an exit code other than
    0 gives only the id); an id no ask reported answers nothing.

    shortcut: a later ``check`` reply is not compared with an answer a resume returned, so one
    delivered both ways would close another open ask (none seen in a local scan); upgrade by
    keeping the answered text per message id.
    """
    asked: dict[str, int] = {}  # tool use id -> order of the ask
    checks: dict[
        str, bool
    ] = {}  # tool use id -> an ordinary check, one that may answer
    waiting: set[str] = set()
    can_answer: dict[
        str, set[str]
    ] = {}  # reply id -> asks waiting when it was first seen
    answered: dict[str, str] = {}
    out_at: dict[str, set[str]] = {}  # command -> asks out when it was invoked
    started: dict[str, set[str]] = {}  # background command -> its ``out_at`` set
    outputs: dict[str, str] = {}  # output file -> the background command writing it
    reading: dict[str, tuple[str, bool]] = {}  # whole read -> (command, numbered)
    sent_as: dict[str, str] = {}  # message id -> the ask that reported it
    resumed: dict[str, str] = {}  # an ``ask --resume`` -> the ask it waits for

    def own_output(tid: str, text: str) -> str:
        """``text`` without other questions' messages when command ``tid`` also checks."""
        return _without_messages(text) if tid in checks else text

    def note_ids(tid: str, text: str) -> None:
        if tid in asked:
            for mid in _ASK_ID.findall(own_output(tid, text)):
                sent_as.setdefault(mid, tid)

    def judge(
        tid: str, block: dict, text: str, uuid: str, then: set[str] | None = None
    ) -> None:
        """Read ``text`` as the result of command ``tid``; ``then`` marks a late result."""
        sent = _SENT.search(text)
        own = own_output(tid, text)
        if tid in asked and tid in checks and sent:
            # printed above the receipt: read before this question went out
            before = waiting if then is None else then
            for mid in _reply_ids(text[: sent.start()]):
                can_answer.setdefault(mid, before - {tid})
        if tid in asked:
            if _ask_result_answers(block, own):
                answered.setdefault(tid, uuid)
            else:
                note_ids(tid, text)
                if sent or _RESUMABLE.search(own):
                    waiting.add(tid)  # a refused ask never waits: no reply is its own
        if tid in resumed and _ask_result_answers(block, own):
            answered.setdefault(resumed[tid], uuid)
        if tid in checks:
            for mid in _reply_ids(text):
                out = waiting if then is None else then | (waiting & {tid})
                seen_by = can_answer.setdefault(mid, set(out))
                open_asks = seen_by - answered.keys()
                if checks[tid] and not block.get("is_error") and open_asks:
                    can_answer[mid] = set()  # one reply answers once
                    latest = max(open_asks, key=asked.__getitem__)
                    answered[latest] = uuid

    for record in records:
        notice = _text_of(record).lstrip() if record["type"] == "user" else ""
        if notice.startswith("<task-notification>"):
            job = re.search(r"<tool-use-id>([^<]+)</tool-use-id>", notice)
            output = re.search(r"<output-file>([^<]+)</output-file>", notice)
            if job and output and job.group(1) in started:
                outputs[output.group(1)] = job.group(1)
        for b in _blocks(record):
            if record["type"] == "assistant":
                tool_input = b.get("input")
                command = (
                    tool_input.get("command") if isinstance(tool_input, dict) else None
                )
                tid = b.get("id")
                if b.get("type") != "tool_use" or not isinstance(tid, str):
                    continue
                source = outputs.get(_whole_read(b) or "")
                if source:
                    reading[tid] = (source, b.get("name") == "Read")
                if b.get("name") != "Bash" or not isinstance(command, str):
                    continue
                if _ORCA_ASK.search(command):
                    if ask_format.read_question_arg(command)[0]:
                        asked[tid] = len(asked)
                    else:
                        named = _RESUMED_ID.search(command)
                        if named and named.group(1) in sent_as:
                            resumed[tid] = sent_as[named.group(1)]
                if _ORCA_CHECK.search(command):
                    checks[tid] = not _OLD_MESSAGES.search(command)
                if tid in asked or tid in resumed or tid in checks:
                    out_at[tid] = set(waiting)
                continue
            tid = b.get("tool_use_id")
            if b.get("type") != "tool_result":
                continue
            text = _result_text(b)
            if tid in reading:
                source, numbered = reading[tid]
                late = None if b.get("is_error") else _exited_output(text, numbered)
                if late is not None:
                    output, succeeded = late
                    if succeeded:
                        judge(source, b, output, record["uuid"], started[source])
                    else:
                        note_ids(source, output)
                continue
            if (tid in asked or tid in checks or tid in resumed) and _BACKGROUND.match(
                text
            ):
                started[tid] = out_at[tid]  # not ``waiting``: asks sent since are newer
                output = _OUTPUT_PATH.search(text)
                if output:
                    outputs[output.group(1)] = tid
            judge(tid, b, text, record["uuid"])
    return answered


def _dispatch_all(
    records: list[dict],
    session_id: str,
    parse_time: ParseTime,
    last_at: _Last | None = None,
) -> list[tuple[AskEvidence, bool]]:
    """Every Bash ``orca orchestration ask --question ...`` of the records as ``(ask, answered)``.

    Its id is ``tu:<tool use id>``; ``_bash_answers`` says whether it was answered. A question
    that could not be read exactly carries the quality id ``unparsed``.
    """
    last_at = last_at or _last(records)
    answered = _bash_answers(records)
    asks: list[tuple[AskEvidence, bool]] = []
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
                or not isinstance(command, str)
                or not _ORCA_ASK.search(command)
            ):
                continue
            question, unparsed = ask_format.read_question_arg(command)
            if not question:
                continue  # a --resume wait or an unreadable command names no new question
            asks.append(
                (
                    AskEvidence(
                        ask_id=f"ask1:{session_id}:tu:{tid}",
                        kind="dispatch",
                        question=question.strip(),
                        record_uuid=record["uuid"],
                        tool_use_id=tid,
                        record_ts=parse_time(record.get("timestamp")),
                        moved_on=k < last_at.assistant,
                        quality=("unparsed",) if unparsed else (),
                    ),
                    tid in answered,
                )
            )
    return asks


def _dispatch_asks(
    records: list[dict], session_id: str, parse_time: ParseTime
) -> list[AskEvidence]:
    """A Dispatch worker's Bash ``orca orchestration ask --question ...`` with no answer yet."""
    return [
        ask
        for ask, answered in _dispatch_all(records, session_id, parse_time)
        if not answered
    ]


_KNOWN_ASK_FORMAT = "1"
_REFLECT_STATE = re.compile(r"^## Reflect Verdict State\b", re.MULTILINE)
_QUESTION_HEADING = re.compile(r"^## Question[ \t]*$", re.MULTILINE)


def _split_frontmatter(text: str) -> tuple[list[str], str]:
    """``(leading frontmatter lines, body)``; no leading frontmatter gives ``([], text)``."""
    lines = text.lstrip("\ufeff").splitlines()
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i >= len(lines) or lines[i].strip() != "---":
        return [], text
    for j in range(i + 1, len(lines)):
        if lines[j].strip() == "---":
            return lines[i + 1 : j], "\n".join(lines[j + 1 :])
    return [], text


def _front_value(front: list[str], key: str) -> str | None:
    for ln in front:
        m = re.match(rf"^{re.escape(key)}:[ \t]*(.*?)[ \t]*$", ln)
        if m:
            return m.group(1).strip("\"'")
    return None


def _file_blocks(path: str, text: str) -> tuple[list[str], tuple[str, ...]]:
    """``(question texts, flags)`` of the asks a file write holds; ``([], ())`` when it holds none.

    A file qualifies with an ``ask_format:`` line in its leading frontmatter (any file name) or in
    the legacy form (``.md``, ``needs_human_decision: true``, a ``## Question`` section, status not
    ``RESOLVED``). ``ask_status: answered`` mints nothing, and neither does a Reflect tasklist.
    """
    front, body = _split_frontmatter(text)
    if (_front_value(front, "ask_status") or "").lower() == "answered":
        return [], ()
    version = ask_format.file_opt_in(text)
    if version is not None:
        flags = () if version == _KNOWN_ASK_FORMAT else ("unknown_version",)
        found = ask_format.blocks(body)
        if found:
            return found, flags
        # no marker block: a legacy ask in the same file must not disappear, so read the legacy form
    if (
        path.endswith(".md")
        and (_front_value(front, "needs_human_decision") or "").lower() == "true"
        and (_front_value(front, "status") or "").upper() != "RESOLVED"
        and not _REFLECT_STATE.search(body)
    ):
        m = _QUESTION_HEADING.search(body)
        if m:
            rest = body[m.end() :]
            section = re.split(r"^## ", rest, maxsplit=1, flags=re.MULTILINE)[0].strip()
            if section:
                return [section], ("legacy_form",)
    return [], ()


def _file_asks(
    records: list[dict],
    session_id: str,
    parse_time: ParseTime,
    last_at: _Last | None = None,
) -> list[AskEvidence]:
    """Asks written into a file by a ``Write`` (``input.content``) or ``Edit`` (``input.new_string``).

    Id ``tu:<tool use id>#<n>`` with ``n`` counting the blocks of that tool input from 0. An error
    result and a hook denial (``ask-format:`` in the result) are not asks; no result yet gives the
    flag ``delivery_unknown``; a later person's reply settles it. Only records already parsed are read.
    """
    last_at = last_at or _last(records)
    results: dict[str, dict] = {}
    for r in records:
        if r["type"] == "user":
            for b in _blocks(r):
                tid = b.get("tool_use_id")
                if b.get("type") == "tool_result" and isinstance(tid, str):
                    results.setdefault(tid, b)
    asks: list[AskEvidence] = []
    for k, record in enumerate(records):
        if record["type"] != "assistant" or k < last_at.exchange:
            continue
        for b in _blocks(record):
            tool_input = b.get("input")
            tid = b.get("id")
            if (
                b.get("type") != "tool_use"
                or b.get("name") not in ("Write", "Edit")
                or not isinstance(tool_input, dict)
                or not isinstance(tid, str)
                or not isinstance(tool_input.get("file_path"), str)
            ):
                continue
            text = tool_input.get("content" if b["name"] == "Write" else "new_string")
            if not isinstance(text, str):
                continue
            questions, flags = _file_blocks(tool_input["file_path"], text)
            if not questions:
                continue
            if (
                "legacy_form" not in flags
            ):  # two blocks in one file, an opted-in file with no plain words
                whole = ask_format.check(text, source="write")
                flags = _merge_ids(
                    flags,
                    tuple(
                        ask_format.FINDING_NAMES[f.id]
                        for f in whole.findings
                        if f.id in ("W2", "W6")
                    ),
                )
            result = results.get(tid)
            if result is not None and (
                result.get("is_error") or "ask-format:" in _result_text(result)
            ):
                continue
            if result is None:
                flags = (*flags, "delivery_unknown")
            moved_on = k < last_at.assistant
            for n, question in enumerate(questions):
                asks.append(
                    AskEvidence(
                        ask_id=f"ask1:{session_id}:tu:{tid}#{n}",
                        kind="file",
                        question=question,
                        record_uuid=record["uuid"],
                        tool_use_id=tid,
                        record_ts=parse_time(record.get("timestamp")),
                        moved_on=moved_on,
                        source_path=tool_input["file_path"],
                        quality=flags,
                    )
                )
    return asks


def _norm_path(path: str) -> str:
    return path[2:] if path.startswith("./") else path


def _dedupe_announcements(
    asks: list[AskEvidence],
    files: list[AskEvidence],
    answered_dispatch: list[AskEvidence],
    records: list[dict],
    index: dict,
) -> list[AskEvidence]:
    """Announcements (design 3.2 step 7). A marker or dispatch ask in the same exchange whose
    ``Evidence:`` names the file and whose whole normalised block equals the file's is the same
    ask: the announcement goes and the file ask keeps its id. An answered dispatch announcement
    removes the file ask too (its settle rule is the dispatch result). A differing text keeps both.
    A file ask no ask names gets ``unannounced``."""
    drop: set[str] = set()
    kept_files: list[AskEvidence] = []
    # Each announcement is parsed once and filed under (the file path its Evidence line names, its
    # exchange), then under its normalised block, so a file ask reads one slot instead of meeting every
    # announcement of its path. The exchange of a record at position k is the number of a person's
    # replies at or before k. Every announcement and file ask comes from an assistant record (lines 104,
    # 369 and 496) while a person's reply is a user record (line 85), so the strict ``_any_between(humans,
    # lo, hi)`` is false exactly when the two exchange numbers are equal.
    humans = [k for k, r in enumerate(records) if _ends_exchange(r)]
    # slots[(path, exchange)][block] = [an answered announcement has this block, open announcement ids]
    slots: dict[tuple[str, int], dict[str, list]] = {}
    for answered, group in ((False, asks), (True, answered_dispatch)):
        for c in group:
            if c.kind not in ("marker", "dispatch"):
                continue
            n = index.get(c.record_uuid)
            if n is None:
                continue
            exchange = bisect_right(humans, n)
            block = _norm_block(_strip_marker(c.question))
            named_paths = {
                _norm_path(token) for token in ask_format.parse(c.question)["evidence"]
            }
            for named_path in named_paths:
                entry = slots.setdefault((named_path, exchange), {}).setdefault(
                    block, [False, []]
                )
                if answered:
                    entry[0] = True
                else:
                    entry[1].append(c.ask_id)
    for f in files:
        m = index.get(f.record_uuid)
        slot = (
            None
            if m is None
            else slots.get((_norm_path(f.source_path or ""), bisect_right(humans, m)))
        )
        equal = (
            None if slot is None else slot.get(_norm_block(_strip_marker(f.question)))
        )
        removed = False
        if equal is not None:
            removed = equal[0]
            # Consume once: a second equal file ask of the same key still sees the answered flag.
            drop.update(equal[1])
            equal[1].clear()
        if removed:
            continue
        kept_files.append(
            f
            if slot is not None
            else replace(f, quality=_merge_ids(f.quality, ("unannounced",)))
        )
    return [a for a in asks if a.ask_id not in drop] + kept_files


def _is_refusal(r: dict) -> bool:
    """True when a record is a hook refusal (``ask-format:``)."""
    if r["type"] != "user":
        return False
    if _text_of(r).startswith("Stop hook feedback") and "ask-format:" in _text_of(r):
        return True
    return any(
        b.get("type") == "tool_result"
        and b.get("is_error")
        and "ask-format:" in _result_text(b)
        for b in _blocks(r)
    )


def _refusal_between(records: list[dict], low: int, high: int) -> bool:
    """True when a hook refusal (``ask-format:``) sits between two records."""
    return any(_is_refusal(r) for r in records[low + 1 : high])


def _any_between(positions: list[int], low: int, high: int) -> bool:
    """True when a sorted position lies strictly between ``low`` and ``high``."""
    i = bisect_right(positions, low)
    return i < len(positions) and positions[i] < high


_REPAIR_LOOKBACK = 20


def _annotate(
    asks: list[AskEvidence], records: list[dict], index: dict
) -> list[AskEvidence]:
    """Attach ``quality`` and ``fields`` to every ask and the repair link (design 3.2 steps 8, 9).

    A marker, dispatch or file ask is checked as a block (a legacy file form is not); a later ask
    that keeps every option of an earlier, hard-failing ask, passes, shares its first line and
    follows a refusal record in the same exchange gets ``repairs=<earlier id>``. Nothing is removed.
    """
    hard_fail: dict[str, bool] = {}
    done: list[AskEvidence] = []
    for ask in asks:
        if ask.kind == "selection":
            done.append(ask)
            continue
        fields = ask_format.parse(ask.question)
        quality = ask.quality
        if "legacy_form" not in ask.quality:
            result = ask_format.check(_block_text(ask), source="chat")
            hard_fail[ask.ask_id] = result.result == "invalid"
            quality = _merge_ids(_quality_ids(result.findings), ask.quality)
        done.append(replace(ask, quality=quality, fields=fields))
    ordered = sorted(
        (a for a in done if a.ask_id in hard_fail),
        key=lambda a: (index.get(a.record_uuid, -1), a.ask_id),
    )
    repairs: dict[str, str] = {}
    # record positions of a person's reply and of a hook refusal, found once, so each candidate pair
    # is a binary search and not a walk over the records between the two asks
    humans = [k for k, r in enumerate(records) if _is_human_reply(r)]
    refusals = [k for k, r in enumerate(records) if _is_refusal(r)]
    # earlier hard-failing asks, by first line
    failed_by_key: dict[str, list[AskEvidence]] = {}
    for later in ordered:
        key = _first_line_key(_strip_marker(later.question))
        if hard_fail[later.ask_id]:
            failed_by_key.setdefault(key, []).append(later)
            continue
        # shortcut: only the latest _REPAIR_LOOKBACK failing asks with this first line are tried, so a
        # transcript full of asks stays near-linear; raise the limit if a real transcript needs more
        for earlier in reversed(failed_by_key.get(key, [])[-_REPAIR_LOOKBACK:]):
            m, n = index.get(earlier.record_uuid), index.get(later.record_uuid)
            if (
                m is None
                or n is None
                or m == n
                or _any_between(humans, min(m, n), max(m, n))
                or not _any_between(refusals, m, n)
            ):
                continue
            kept = (earlier.fields or {}).get("options") or []
            now = (later.fields or {}).get("options") or []
            if all(option in now for option in kept):
                repairs[later.ask_id] = earlier.ask_id
                break
    return [
        replace(a, repairs=repairs[a.ask_id]) if a.ask_id in repairs else a
        for a in done
    ]


def has_human_reply(parsed: list[object]) -> bool:
    """True when the records hold a person's own reply.

    A cut tail with such a reply settles every ask before it and shows every ask after it, so its
    ask coverage is known; a cut tail with none may hide an unsettled ask that began before it.
    """
    return any(_ends_exchange(r) for r in parsed if _usable(r))


def _copy_test(marker: str) -> Callable[[str], bool]:
    """Whether a Bash ask's question is the one the marker question ``marker`` repeats.

    A marker with field lines repeats only an equal whole block; a bare legacy marker keeps the
    first-line rule (issue 1118: "Use A" must not hide "Use A or B?")."""
    whole = _norm_block(marker) if _has_fields(marker) else None
    key = _first_line_key(marker)

    def same(asked: str) -> bool:
        asked = _strip_marker(asked)
        if whole is not None:
            full = _norm_block(asked)
            return bool(full) and full == whole
        first = _first_line_key(asked)
        return bool(first) and first == key

    return same


def detect_asks(
    parsed: list[object], session_id: str, parse_time: ParseTime
) -> tuple[AskEvidence, ...]:
    """The open asks in ``parsed`` (the tail's records, oldest first), in record order."""
    records = [r for r in parsed if _usable(r)]
    last_at = _last(records)
    dispatch_all = _dispatch_all(records, session_id, parse_time, last_at)
    dispatch = [ask for ask, answered in dispatch_all if not answered]
    answered_dispatch = [ask for ask, answered in dispatch_all if answered]
    # A marker line that repeats a Bash ask's question in the SAME exchange is the same ask (one
    # id, the `tu:` one), answered or not: once the Bash ask is answered its marker copy must not
    # come back as a separate `rec:` ask (issue 980 follow-up, Codex P2 on PR 1111). Same
    # exchange means no person's reply between the two records; a later, independent decision
    # with the same wording is its own ask.
    index = {r["uuid"]: k for k, r in enumerate(records)}
    # A question that could not be read exactly (unbalanced quote, substitution) never hides a marker.
    bash = [(k, q) for k, q, unparsed in _bash_questions(records) if not unparsed]

    def is_copy(ask: AskEvidence) -> bool:
        m = index.get(ask.record_uuid)
        if m is None:
            return False
        same = _copy_test(ask.question)
        for b, q in bash:
            if not same(q):
                continue
            low, high = sorted((m, b))
            if not any(_ends_exchange(r) for r in records[low + 1 : high]):
                return True
        return False

    markers = _first_copies(
        [
            a
            for a in _marker_asks(records, session_id, parse_time, last_at)
            if not is_copy(a)
        ]
    )
    files = _file_asks(records, session_id, parse_time, last_at)
    selections = _selection_asks(records, session_id, parse_time, last_at)
    asks = selections + dispatch + markers
    asks = _dedupe_announcements(asks, files, answered_dispatch, records, index)
    asks = _annotate(asks, records, index)
    return tuple(
        sorted(asks, key=lambda a: (a.record_ts is None, a.record_ts, a.ask_id))
    )
