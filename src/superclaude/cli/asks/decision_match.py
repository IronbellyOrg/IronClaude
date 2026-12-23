"""Matching an owner's words to an open ask (issue 989, requirements sections 7.3 and 7.5).

Pure functions over text and ask dicts: no file, no clock, no Orca call. Every closer (the tick's
selection and flag path, ``asks answer``) imports the one machine-marker constant from here, so
no closer can accept a record the others refuse.

* ``refuse_machine_record``: a record that is automated text, never an owner's answer;
* ``bind_codes``: which short code in a record is bound to which words (the answer span);
* ``short_code``: the ``q-`` code of an ask, lengthened when it collides;
* ``check_hash``: a stale ``payload_hash`` never closes.

An ask is a dict with at least ``ask_id``, ``question``, ``code`` and ``payload_hash`` (an
``asked`` event or a fold row). An ask id or a code names a question; it never proves who
spoke.
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, replace
from typing import Any

from superclaude.cli.sweep.asks import MACHINE_PREFIXES as _DETECTOR_PREFIXES
from superclaude.cli.sweep.asks import NUDGES

# One constant of machine markers: the detector's seven injected prefixes plus the three texts this
# system sends itself. A record whose stripped text starts with a member is automated.
MACHINE_PREFIXES: tuple[str, ...] = (
    *_DETECTOR_PREFIXES,
    "[ASK-RELAY]",
    "[SWEEP-CHANGE]",
    "[COORD-TYPED]",
)
# The notice Orca types into a terminal. Verified against a live coordinator transcript on
# 2026-12-18: "\nYou have 3 orchestration messages. Run `orca orchestration check ...`" and
# "\nYou have 1 new orchestration message after delivery ...". The host records it as a human
# typed record, so only the text separates it from a person.
NOTICE_HEADER = re.compile(r"You have \d+ (?:new )?orchestration messages?\b")
# A relay can arrive wrapped inside an Orca notice, so these refuse wherever they appear.
ANYWHERE_MARKERS: tuple[str, ...] = ("[ASK-RELAY]", "[SWEEP-CHANGE]")

MACHINE_RECORD = "machine_record"
HASH_MISMATCH = "hash_mismatch"
AMBIGUOUS_CODE = "ambiguous_code"
CONTEXT_REQUEST = "context_request"
ANSWER = "answer"

_CODE = re.compile(r"(?<![\w-])q-[0-9a-f]{6,8}(?![\w-])")
_DELIMITER = re.compile(r"[ \t]*(?:[:=]|-)")
_BOUND_AFTER = re.compile(r"[ \t]*[:=]|[ \t]+-")
_FENCE = re.compile(r"^\s{0,3}(```|~~~)")
# Words that may join codes listed together before one shared span.
_CONNECTORS = re.compile(r"(?:[\s,&+/]|and\b|plus\b)*", re.IGNORECASE)


@dataclass(frozen=True)
class Binding:
    """One bound code of a record and what it means.

    ``result`` is ``answer`` (``answer`` holds the span, ``ask_id`` the ask), ``context_request``
    (an empty span, a nudge or a span ending in ``?``: never an answer), ``ambiguous_code`` (the
    code matches two open asks: ``candidates`` lists them, ``ask_id`` is None) or
    ``hash_mismatch`` (see ``check_hash``). ``answer`` always holds the verbatim span so a flag
    can quote it.
    """

    code: str
    ask_id: str | None
    result: str
    answer: str = ""
    shared_span: bool = False
    candidates: tuple[str, ...] = ()


# ------------------------------------------------------------ machine records


def short_code(ask_id: str, taken: set[str]) -> str:
    """``q-`` plus 6 hex of the SHA-256 of the ask id; 8 hex when that code is already taken."""
    digest = hashlib.sha256(ask_id.encode("utf-8")).hexdigest()
    code = f"q-{digest[:6]}"
    return f"q-{digest[:8]}" if code in taken else code


def _bound_tokens(text: str) -> list[tuple[int, int, str]]:
    """``(start, end, code)`` of each bound code outside quoted lines and code fences."""
    found: list[tuple[int, int, str]] = []
    in_fence = False
    pos = 0
    for line in text.splitlines(keepends=True):
        start, pos = pos, pos + len(line)
        if _FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence or line.lstrip().startswith(">"):
            continue
        for m in _CODE.finditer(line):
            starts_line = not line[: m.start()].strip()
            if starts_line or _BOUND_AFTER.match(line, m.end()):
                found.append((start + m.start(), start + m.end(), m.group()))
    return found


def refuse_machine_record(text: str, ask: dict[str, Any] | None = None) -> str | None:
    """``machine_record`` when ``text`` is automated text, else None.

    Refused: a stripped text starting with a member of ``MACHINE_PREFIXES`` or an Orca notice
    header; a text containing ``[ASK-RELAY]`` or ``[SWEEP-CHANGE]`` anywhere; and, when ``ask``
    is given, a text holding the ask's stored question or full ask id outside a bound span (the
    part before the first bound code). A bound span may quote them.
    """
    stripped = text.strip()
    if stripped.startswith(MACHINE_PREFIXES) or NOTICE_HEADER.match(stripped):
        return MACHINE_RECORD
    if any(marker in text for marker in ANYWHERE_MARKERS):
        return MACHINE_RECORD
    if ask:
        tokens = _bound_tokens(text)
        outside = text[: tokens[0][0]] if tokens else text
        question = str(ask.get("question") or "").strip()
        ask_id = str(ask.get("ask_id") or "")
        if (question and question in outside) or (ask_id and ask_id in outside):
            return MACHINE_RECORD
    return None


# ------------------------------------------------------------------- binding


def _is_context_request(span: str) -> bool:
    return not span or span.endswith("?") or span.lower().rstrip(".!") in NUDGES


def bind_codes(record_text: str, open_asks: list[dict[str, Any]]) -> list[Binding]:
    """The bound codes of a record that belong to ``open_asks``, in record order.

    A code is bound when it starts a line or is followed by ``:``, ``=`` or `` -``; its answer
    span runs to the next bound code or the end of the record. A code in a quoted (``>``) line
    or a code fence, or one not bound, is a mention and gives nothing. Codes listed together
    before one span (only connectors between them) each get that span with ``shared_span``. A
    code of no open ask delimits spans but gives no binding. Machine records are the caller's
    to refuse first (``refuse_machine_record``).
    """
    tokens = _bound_tokens(record_text)
    by_code: dict[str, list[str]] = {}
    for ask in open_asks:
        by_code.setdefault(str(ask.get("code")), []).append(str(ask["ask_id"]))

    spans: list[str] = []
    delimited: list[
        bool
    ] = []  # a code that has its own delimiter owns its span, empty or not
    for i, (_, end, _) in enumerate(tokens):
        stop = tokens[i + 1][0] if i + 1 < len(tokens) else len(record_text)
        delimiter = _DELIMITER.match(record_text, end)
        begin = min(delimiter.end() if delimiter else end, stop)
        spans.append(record_text[begin:stop].strip())
        delimited.append(delimiter is not None)

    out: list[Binding] = []
    group: list[str] = []  # codes waiting for the next real span
    for i, ((_, _, code), span) in enumerate(zip(tokens, spans)):
        group.append(code)
        if i < len(tokens) - 1 and not delimited[i] and _CONNECTORS.fullmatch(span):
            continue
        shared = len(group) > 1
        for member in group:
            ids = by_code.get(member, [])
            if not ids:
                continue
            if len(ids) > 1:
                out.append(
                    Binding(member, None, AMBIGUOUS_CODE, span, shared, tuple(ids))
                )
                continue
            result = CONTEXT_REQUEST if _is_context_request(span) else ANSWER
            out.append(Binding(member, ids[0], result, span, shared))
        group = []
    return out


def check_hash(
    binding: Binding, ask: dict[str, Any], payload_hash: str | None
) -> Binding:
    """``binding`` as a ``hash_mismatch`` result when the answer points at a stale question.

    ``payload_hash`` is the hash the answer cites; ``ask`` holds the ``asked`` value. A mismatch
    never closes: the writer records a ``flagged hash_mismatch`` with the verbatim words.
    """
    if binding.result == ANSWER and payload_hash != ask.get("payload_hash"):
        return replace(binding, result=HASH_MISMATCH)
    return binding
