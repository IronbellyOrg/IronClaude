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
from superclaude.cli.sweep.asks import NUDGES, is_typed_by_coordinator

# One constant of machine markers: the detector's seven injected prefixes, the three texts this
# system sends itself and the host's background-task notice (issue 1628: the host records it as a
# typed user record, so it must not cut a relay window or pass as an owner's reply; it is added
# here only, never to the sweep detector's tuple). A record whose stripped text starts with a
# member is automated.
MACHINE_PREFIXES: tuple[str, ...] = (
    *_DETECTOR_PREFIXES,
    "[ASK-RELAY]",
    "[SWEEP-CHANGE]",
    "[COORD-TYPED]",
    "<task-notification>",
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
    header; a text containing ``[ASK-RELAY]`` or ``[SWEEP-CHANGE]`` anywhere; a line the
    coordinator typed that was stored as a paste or merged with half-typed words; and, when ``ask``
    is given, a text holding the ask's stored question or full ask id outside a bound span (the
    part before the first bound code). A bound span may quote them.
    """
    stripped = text.strip()
    if stripped.startswith(MACHINE_PREFIXES) or NOTICE_HEADER.match(stripped):
        return MACHINE_RECORD
    if any(marker in text for marker in ANYWHERE_MARKERS) or is_typed_by_coordinator(
        text
    ):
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


# --------------------------------------------------- relay fit (issue 1628, rules R2 to R8)
#
# A plain owner reply carries no ``q-`` code. A relay line in the coordinator's transcript only
# NAMES a question the owner may have answered; it never proves who spoke or what they meant. So
# the proof is judged here, from the owner's own words against the LEDGER row of each relayed ask
# (its option labels, its numbers), never against transcript text.

AFFIRMATIONS = frozenset({"yes", "ok", "sure", "approved", "no"})
LABEL_MIN_CHARS = 4
QUESTION_CHARS = 80  # how much of a question a candidate entry shows

# Refusal details (the ``detail`` of an ``ambiguous`` refusal).
NOT_OPEN = "not_open"
NO_RELAY_EVIDENCE = "no_relay_evidence"
SEVERAL_FIT = "several_fit"
TARGET_NOT_FIT = "target_not_fit"
AFFIRMATION_UNSEEN = "affirmation_unseen"
NO_FIT = "no_fit"

# A whole-token number: 3 or more ASCII digits with no word character on either side, so digits
# inside a hash, an identifier (``abc_1301``) or a longer number never match, while a path such as
# ``.../issue-1301/tests/...`` does (``-`` and ``/`` are not word characters).
_NUMBER = re.compile(r"(?<![0-9A-Za-z_])[0-9]{3,}(?![0-9A-Za-z_])")
_NOT_WORD = re.compile(r"[\W_]+")
_LABEL_PIECES = re.compile(r"\s-\s(?=[A-Z0-9])")


def _normalise(text: str) -> str:
    """Case-folded words joined by single spaces: punctuation and layout never decide a fit."""
    return _NOT_WORD.sub(" ", text.casefold()).strip()


def _usable_labels(labels: list[str]) -> list[str]:
    """Labels of 4 or more characters that are not an affirmation word."""
    kept: list[str] = []
    for label in labels:
        label = label.strip()
        if len(label) >= LABEL_MIN_CHARS and _normalise(label) not in AFFIRMATIONS:
            kept.append(label)
    return kept


def parse_option_labels(question: str) -> list[str]:
    """The option labels of a flattened stored question (``Options: - A: ... - B: ... Recommend: ...``).

    The block is the text between ``Options:`` and the next ``Recommend:`` or ``Evidence:`` (or the
    end); it is split on `` - `` followed by an uppercase letter or a digit, and the label is the
    text before the first ``: `` of each piece. A piece with no ``: `` yields no label. Labels
    shorter than 4 characters and affirmation words are dropped. A question with no ``Options:``
    block has no labels.
    """
    start = question.find("Options:")
    if start < 0:
        return []
    block = question[start + len("Options:") :]
    ends = [i for i in (block.find("Recommend:"), block.find("Evidence:")) if i >= 0]
    if ends:
        block = block[: min(ends)]
    block = block.strip()
    if block.startswith("- "):
        block = block[2:]
    labels = []
    for piece in _LABEL_PIECES.split(block):
        head, colon, _ = piece.partition(": ")
        if colon:
            labels.append(head)
    return _usable_labels(labels)


def ask_labels(ask: dict[str, Any]) -> list[str]:
    """The labels an ask offers: its ``options`` list when it is not empty, else the parsed question."""
    options = ask.get("options")
    if isinstance(options, list) and options:
        return _usable_labels(
            [
                str(o.get("label") or "") if isinstance(o, dict) else str(o)
                for o in options
            ]
        )
    return parse_option_labels(str(ask.get("question") or ""))


def words_fit(words: str, ask: dict[str, Any]) -> bool:
    """Whether the owner's ``words`` fit the ledger row ``ask``.

    F1: the normalised words contain one of the ask's labels as a whole phrase. F2: the words hold
    a whole-token number of 3 or more digits that is also a whole-token number of the stored
    question. Nothing else fits.
    """
    padded = f" {_normalise(words)} "
    if any(f" {_normalise(label)} " in padded for label in ask_labels(ask)):
        return True
    numbers = set(_NUMBER.findall(words))
    return bool(numbers & set(_NUMBER.findall(str(ask.get("question") or ""))))


def is_bare_affirmation(words: str) -> bool:
    """Whether every word of the reply is an affirmation word (yes, ok, sure, approved, no)."""
    tokens = _normalise(words).split()
    return bool(tokens) and all(token in AFFIRMATIONS for token in tokens)


@dataclass(frozen=True)
class RelayDecision:
    """The outcome of ``relay_target``: accepted, or refused with a ``detail``.

    ``candidates`` lists every relayed ask for the coordinator: ``ask_id``, ``code``, ``question``
    (at most 80 characters), ``fits`` and ``relay_uuid``.
    """

    accepted: bool
    detail: str | None
    candidates: tuple[dict[str, Any], ...] = ()


def relay_target(
    words: str,
    named: dict[str, Any],
    candidates: list[dict[str, Any]],
    *,
    shown_verbatim: bool,
) -> RelayDecision:
    """Rules R2 to R8: may the owner's ``words`` close the ``named`` ask, given the relayed ones.

    ``named`` is the ask the command was pointed at (``open`` says whether its row is open).
    ``candidates`` is every ask relayed in the window, open or closed, with or without a code, each
    with its ``relay_uuid``; the named ask must be one of them (the command's target is never
    evidence by itself). ``shown_verbatim`` says the coordinator's last text before the reply
    showed the question word for word. Pure: the caller reads the transcript and the ledger.
    """
    fits = {
        str(c["ask_id"]): not is_bare_affirmation(words) and words_fit(words, c)
        for c in candidates
    }
    entries = tuple(
        {
            "ask_id": c["ask_id"],
            "code": c.get("code"),
            "question": str(c.get("question") or "")[:QUESTION_CHARS],
            "fits": fits[str(c["ask_id"])],
            "relay_uuid": c.get("relay_uuid"),
        }
        for c in candidates
    )

    def refuse(detail: str) -> RelayDecision:
        return RelayDecision(False, detail, entries)

    named_id = str(named.get("ask_id"))
    if not (named.get("open") and named.get("code")):
        return refuse(NOT_OPEN)  # R2
    if named_id not in fits:
        return refuse(NO_RELAY_EVIDENCE)  # R3
    if is_bare_affirmation(words):  # R7
        only_named = len(fits) == 1
        if only_named and shown_verbatim:
            return RelayDecision(True, None, entries)
        return refuse(AFFIRMATION_UNSEEN)
    others = [cid for cid, fit in fits.items() if fit and cid != named_id]
    if fits[named_id]:
        return (
            refuse(SEVERAL_FIT) if others else RelayDecision(True, None, entries)
        )  # R5
    return refuse(TARGET_NOT_FIT if others else NO_FIT)  # R6, R8
