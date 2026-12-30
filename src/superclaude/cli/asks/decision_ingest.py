"""Record each observed ask as an ``asked`` event, before the relay sends it (issue 989).

``record_scan`` is step 1 of the asks module's ``output`` (design section 5.1): for every own-project
ask of one tick's scan, in payload order, it appends ``asked`` to the source of the ask's worktree
(requirements 5.3, 6.1, 7.7). It starts no process: the git reads are the lookups of
``decision_store`` (``registered_sources`` and ``coordinator_checkout``), and the caller passes their
answers in a ``SourceMap`` (``source_map`` builds one from a git runner).

The join field between an ask and its worktree (requirements 6.1 called it UNVERIFIED) is the
ask's ``project_key``. The sweep sets it to the name of the Claude project folder of the ask's
transcript (``report.to_json``, from the ``project_key`` that ``probes`` takes from
the transcript's folder), which is the session's working
folder written with every non-alphanumeric character as ``-`` (``relay._project_key``), and
``relay.own_project_asks`` already selects by it (``relay.py``) and the relay contract pins it
(``contract.CONSUMED_FIELDS`` in ``sweep``). ``rows[].detail.worktree_path`` is not used: it comes only from the Orca
join (``report._row_detail``) and is null for every transcript-only row (``classify.classify_all``).

A repeated observation writes zero lines: the ask is found in the folded ledger first, and a known
ask keeps the code it was first given. A changed payload under one ask id writes one
``flagged payload_conflict`` and no second ``asked``. A lock timeout is returned in the summary, never
raised, and the source that timed out is not tried again in the same call.

The selection-answer path and the worker-session flags (requirements 7.4, 7.6, 7.7) are also here
and only build events; the caller appends them:

* ``selection_answer``: the one place that builds an ``answered`` event here. A selection ask closes
  only by the ``tool_result`` of its own tool use id, and only when the label read from it is one
  of the question's listed options; anything else writes ``flagged selection_not_answered``.
* ``settle_records``: the events one session's parsed transcript records produce for the open asks
  of that session: those answers, and for a person-looking reply after a marker or Dispatch ask
  only ``flagged unverified_source`` (or ``flagged machine_record``). No free text closes an ask
  in version 1, so a worker-session reply and a Dispatch ``tool_result`` never write ``answered``.

``ForwardReader`` (requirements 6.11, design 5.2) reads each transcript forward from a stored
cursor and appends what happened between two ticks: ``asked`` for every ask after the cursor,
open or already settled, and ``answered`` for a valid selection result, in one hold of the
source's lock; the cursor is saved only after those lines are durable. The relay detector
``sweep/asks.py:detect_asks`` reports open asks only, so the reader runs it on each stretch of
records between two of a person's replies with the tool results and background job notices left
out, where every ask is still open.

The two values the plan marked UNVERIFIED, as found:

* The read cap is 4 MiB: ``TRANSCRIPT_TAIL = 4 * 1024 * 1024`` (``TRANSCRIPT_TAIL`` in ``sweep/probes.py``) is the
  size up to which the sweep reads a transcript whole (``probes.read_transcript_tail``); a larger file is read
  backward in ``TRANSCRIPT_CHUNK`` pieces of 1 MiB (``TRANSCRIPT_CHUNK`` in ``probes``). The reader copies the 4 MiB
  value by importing it, so the two stay equal.
* The asks module's folder under ``engine_dir(root_key(root))`` (``engine_dir`` and ``root_key`` in ``engine/state.py``)
  is ``asks``: the engine keeps each module's ``state.json`` at ``engine_dir(key) / <module name>``
  (``module_state_path``, called with ``spec.name`` by ``worker.run_attempt``) and the
  asks module is registered as ``name="asks"`` (``SPEC`` in ``asks/module.py``). Nothing in the engine
  removes a file it does not know from that folder, so the cursor file sits beside ``state.json``.
"""

from __future__ import annotations

import hashlib
import json
import os
import time
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

from superclaude.cli.engine.clock import iso_utc, parse_time, utc_now
from superclaude.cli.engine.state import (
    LOCK_TIMEOUT_SECONDS,
    LockTimeout,
    engine_dir,
    locked,
    private_umask,
    root_key,
    write_atomic,
)
from superclaude.cli.sweep.ask_format import CATEGORIES
from superclaude.cli.sweep.asks import (
    _PENDING_RESULT,
    AskEvidence,
    _bash_answers,
    _blocks,
    _copy_test,
    _ends_exchange,
    _is_human_reply,
    _marker_key,
    _result_text,
    _text_of,
    _usable,
    detect_asks,
)
from superclaude.cli.sweep.probes import TRANSCRIPT_TAIL
from superclaude.cli.sweep.report import sanitize

from . import relay, store
from .decision_fold import Fold, fold
from .decision_match import refuse_machine_record, short_code
from .decision_record import RECORD_VERSION, build_event_id, evidence_ref
from .decision_store import (
    COORDINATOR_SOURCE,
    LOCK_NAME,
    AppendResult,
    Checkout,
    Failure,
    GitRunner,
    Source,
    _append_locked,
    _on_network_fs,
    _refused,
    _serialize,
    append,
    coordinator_checkout,
    read_registered,
    read_source,
    registered_sources,
)

BY = "engine:asks"  # requirements 5.1: the writer of the tick
# The version of the question format a ``classified`` line was read with (issue 1623).
TAXONOMY_VERSION = "ask-format/1"
_COMPLEXITIES = ("quick", "standard", "deep")


@dataclass(frozen=True)
class SourceMap:
    """What the tick knows about where asks are written (requirements 6.1 and 6.2).

    ``registered`` are the registered checkouts, ``coordinator`` the Coordinator checkout; either
    is a ``Failure`` with its reason token when git could not answer.
    """

    registered: list[Source] | Failure
    coordinator: Checkout | Failure


def source_map(git_runner: GitRunner, root: Path | str) -> SourceMap:
    """The two lookups of ``decision_store`` for ``root``'s repository (no git literal here)."""
    return SourceMap(
        registered_sources(git_runner, root), coordinator_checkout(git_runner, root)
    )


@dataclass(frozen=True)
class Unwritten:
    """An ask that has no durable ``asked`` line (or no durable flag) after this call, and why."""

    ask_id: str
    reason: str


@dataclass
class IngestSummary:
    """The counts of one ``record_scan`` and the asks it could not write.

    ``asked``, ``classified`` and ``flagged`` count lines appended; ``unchanged`` counts asks
    already in the ledger with the same payload (zero lines); ``unwritten`` lists the asks whose
    line was refused or not tried, each with the reason token of the refusal; ``lock_timeout`` is
    True when any source was busy for the whole wait.
    """

    asked: int = 0
    classified: int = 0
    flagged: int = 0
    unchanged: int = 0
    unwritten: list[Unwritten] = field(default_factory=list)
    lock_timeout: bool = False


def _worktree_of(ask: dict[str, Any], registered: list[Source]) -> Source | None:
    """The one registered checkout whose project folder name is the ask's ``project_key``."""
    key = ask.get("project_key")
    if not isinstance(key, str):
        return None
    hits = [s for s in registered if relay._project_key(str(s.root)) == key]
    return hits[0] if len(hits) == 1 else None  # two roots with one key: unresolved


def _destination(
    source: Source | None, coordinator: Checkout | Failure
) -> Path | Failure:
    """The file an ask is appended to: its worktree's source, else ``Coordinator.jsonl``."""
    if source is None:
        return (
            coordinator.source_path
            if isinstance(coordinator, Checkout)
            else coordinator
        )
    if isinstance(coordinator, Checkout) and source.root == coordinator.root:
        return coordinator.source_path  # the Coordinator's own source has no mirror
    return source.path


def _read_ledger(
    registered: list[Source], coordinator: Checkout | Failure
) -> tuple[Fold, set[str]]:
    """The folded ledger of every source and the ``event_id`` of every line in it."""
    checkout = coordinator if isinstance(coordinator, Checkout) else None
    pairs = [
        (s.name, read_registered(s, checkout))
        for s in registered
        if checkout is None or s.root != checkout.root
    ]
    if checkout is not None:
        pairs.append((COORDINATOR_SOURCE, read_source(checkout.source_path)))
    return fold(pairs), {e["event_id"] for _, r in pairs for e in r.events}


def asked_code(
    ask: dict[str, Any],
    sources: SourceMap | None,
    cache: dict[Path, list[dict[str, Any]]] | None = None,
) -> str | None:
    """The code of the ``asked`` event of ``ask`` (a store row or a scan ask), or None.

    The relay body shows it (requirements 7.5). It reads the one file ``record_scan`` wrote the ask
    to: the source of the ask's worktree (found by its ``project_key``), else ``Coordinator.jsonl``,
    through ``read_source``. None when the lookup has no ``SourceMap``, when the file or the line is
    missing or damaged, and on any error: it never raises into ``relay.send``. A relay pass hands
    the same ``cache`` to each call, so one destination is read once in that pass.
    """
    try:
        if sources is None or isinstance(sources.registered, Failure):
            return None
        dest = _destination(_worktree_of(ask, sources.registered), sources.coordinator)
        if isinstance(dest, Failure):
            return None
        cache = {} if cache is None else cache
        if dest not in cache:
            cache[dest] = read_source(dest).events
        for event in cache[dest]:
            if event["event"] == "asked" and event["ask_id"] == ask.get("ask_id"):
                code = event.get("code")
                return code if isinstance(code, str) and code else None
    except Exception:  # a failed lookup is "no code", never a failed send
        return None
    return None


def _asked(
    ask: dict[str, Any],
    code: str,
    source: Source | None,
    run: str | None,
    stamp: str,
) -> dict[str, Any]:
    ask_id = ask["ask_id"]
    row_id = ask.get("row_id")
    recorded = parse_time(ask.get("record_time"))
    return {
        "event": "asked",
        "event_id": build_event_id("asked", ask_id=ask_id),
        "ask_id": ask_id,
        "at": stamp,
        "code": code,
        "worktree": source.name if source is not None else None,
        "session": ask_id.split(":", 2)[1] if ask_id.count(":") >= 2 else "",
        "run": run,
        "dispatch": row_id.removeprefix("orca:")
        if isinstance(row_id, str) and row_id.startswith("orca:")
        else None,
        "kind": ask.get("kind"),
        "question": ask.get("question"),
        "options": ask.get("options") or [],
        "payload_hash": store.payload_hash(ask),
        # the time of the ask record, never the scan time (requirements 5.3)
        "asked_at": iso_utc(recorded) if recorded is not None else None,
    }


def _classified(ask: dict[str, Any], stamp: str) -> dict[str, Any] | None:
    """The ``classified`` event of a scan ask, or None when it has no readable category.

    The category must be one of the five of the ask format; an ask with no parsed ``fields``, no
    category or another one gets no line, which is what makes the later routing fail closed
    (issue 1623). ``fields`` holds what the sweep parsed, as its sanitized copy.
    """
    fields = ask.get("fields")
    if not isinstance(fields, dict):
        return None
    category = fields.get("category")
    category = category.strip().lower() if isinstance(category, str) else ""
    if category not in CATEGORIES:
        return None
    complexity = fields.get("complexity")
    complexity = complexity.strip().lower() if isinstance(complexity, str) else ""
    quality = ask.get("quality")
    return {
        "event": "classified",
        "event_id": build_event_id(
            "classified", ask_id=ask["ask_id"], taxonomy_version=TAXONOMY_VERSION
        ),
        "ask_id": ask["ask_id"],
        "at": stamp,
        "category": category,
        "complexity": complexity if complexity in _COMPLEXITIES else "unspecified",
        "taxonomy_version": TAXONOMY_VERSION,
        "fields": {
            "question": fields.get("question"),
            "options": fields.get("options") or [],
            "recommend": fields.get("recommend"),
            "context": fields.get("context"),
            "risk": fields.get("risk"),
            "evidence": fields.get("evidence") or [],
            "prior_answer": fields.get("prior_answer"),
            "multi_select": bool(ask.get("multi_select")),
            "quality": list(quality) if isinstance(quality, list) else [],
        },
    }


def _flag(
    reason: str,
    ask_id: str,
    ref: str,
    stamp: str,
    refused: dict | None = None,
    *,
    candidates: list[str] | None = None,
    words: str | None = None,
    evidence: dict | None = None,
) -> dict[str, Any]:
    flag: dict[str, Any] = {
        "event": "flagged",
        "event_id": build_event_id("flagged", reason=reason, ask_id=ask_id, ref=ref),
        "ask_id": ask_id,
        "at": stamp,
        "reason": reason,
        "candidates": candidates or [ask_id],
        "words": words,
        "evidence": evidence,
    }
    if refused is not None:
        flag["refused"] = refused
    return flag


class _Writer:
    """Appends for one ``record_scan`` call and keeps its summary."""

    def __init__(
        self, summary: IngestSummary, seen: set[str], lock_timeout: float
    ) -> None:
        self.summary = summary
        self.seen = seen  # event ids already in the ledger, so a repeat writes nothing
        self.lock_timeout = lock_timeout
        self.busy: set[Path] = set()  # sources that timed out in this call

    def fail(self, ask_id: str, reason: str) -> bool:
        self.summary.unwritten.append(Unwritten(ask_id, reason))
        return False

    def emit(self, dest: Path | Failure, event: dict[str, Any]) -> bool:
        """True when the line is in the ledger (written now or already there)."""
        ask_id = event["ask_id"]
        if event["event_id"] in self.seen:
            return True
        if isinstance(dest, Failure):
            return self.fail(ask_id, dest.reason)
        if dest in self.busy:
            return self.fail(ask_id, "lock_timeout")
        result = append(dest, event, by=BY, lock_timeout=self.lock_timeout)
        if not result.ok:
            if result.reason == "lock_timeout":
                self.busy.add(dest)
                self.summary.lock_timeout = True
            return self.fail(ask_id, result.reason or "refused")
        self.seen.add(event["event_id"])
        if result.status == "appended":
            if event["event"] == "asked":
                self.summary.asked += 1
            elif event["event"] == "classified":
                self.summary.classified += 1
            else:
                self.summary.flagged += 1
        return True


def record_scan(
    payload: dict[str, Any],
    now: datetime,
    *,
    sources: SourceMap,
    run_id: str | None = None,
    lock_timeout: float = LOCK_TIMEOUT_SECONDS,
) -> IngestSummary:
    """Append an ``asked`` line for each own-project ask of ``payload`` that the ledger lacks.

    ``now`` stamps ``at``; ``run_id`` is the coordinator Run when the caller found it (else the
    one Run the scan read). An ask whose worktree does not resolve goes to ``Coordinator.jsonl``
    with a ``flagged unresolved_worktree`` line. Never raises on a lock timeout.
    """
    summary = IngestSummary()
    asks = [
        a
        for a in relay.own_project_asks(payload)
        if isinstance(a.get("ask_id"), str) and a["ask_id"]
    ]
    if not asks:
        return summary
    registered, coordinator = sources.registered, sources.coordinator
    if isinstance(registered, Failure):  # git could not list the worktrees
        summary.unwritten = [Unwritten(a["ask_id"], registered.reason) for a in asks]
        return summary
    ledger, seen = _read_ledger(registered, coordinator)
    rows = {r.ask_id: r for r in ledger.rows if r.code is not None}
    taken = {r.code for r in rows.values() if r.status == "open"}
    writer = _Writer(summary, seen, lock_timeout)
    stamp = iso_utc(now)
    run = run_id or relay.single_run(payload)
    for ask in asks:
        ask_id = ask["ask_id"]
        source = _worktree_of(ask, registered)
        dest = _destination(source, coordinator)
        held = rows.get(ask_id)
        if held is None:
            code = short_code(ask_id, taken)
            taken.add(code)
            if not writer.emit(dest, _asked(ask, code, source, run, stamp)):
                continue
            # Only an ask first ingested now is classified, never an old one (issue 1623). A failed
            # append is not retried: the ask stays uncategorised, goes to the owner, and is listed
            # in ``summary.unwritten``. shortcut: a lock timeout loses the category for good;
            # upgrade only if the tick's unwritten list shows it often.
            classified = _classified(ask, stamp)
            if classified is not None:
                writer.emit(dest, classified)
        elif held.payload_hash != store.payload_hash(ask):
            refused = {
                **_asked(ask, held.code, source, run, stamp),
                "v": RECORD_VERSION,
                "by": BY,
            }
            writer.emit(
                dest,
                _flag(
                    "payload_conflict", ask_id, refused["payload_hash"], stamp, refused
                ),
            )
            continue
        else:
            summary.unchanged += 1
        if source is None:
            # the part of the ask id after the session names the ask record (a record or a tool use)
            ref = ask_id.split(":", 2)[-1]
            writer.emit(dest, _flag("unresolved_worktree", ask_id, ref, stamp))
    return summary


# ------------------------------------------------- selection answers and worker-session flags


@dataclass(frozen=True)
class Answer:
    """The ``answered`` event of a selection result: the person's own choice (requirements 7.4)."""

    event: dict[str, Any]


@dataclass(frozen=True)
class Flag:
    """The ``flagged selection_not_answered`` event of a result that closes nothing."""

    event: dict[str, Any]


def _ask_session(ask_id: str) -> str:
    return ask_id.split(":", 2)[1] if ask_id.count(":") >= 2 else ""


def _tool_use_id(ask_id: str) -> str | None:
    """The tool use id of a ``tu:`` ask id (``ask1:<session>:tu:<id>``), else None."""
    parts = ask_id.split(":", 3)
    return parts[3] if len(parts) == 4 and parts[2] == "tu" else None


def _labels(options: Any) -> list[str]:
    return [
        o["label"] if isinstance(o, dict) else str(o)
        for o in (options if isinstance(options, list) else [])
    ]


def _questions(ask: dict[str, Any]) -> list[tuple[str, list[str]]]:
    """``(question text, option labels)`` of each question of the ask.

    An ask may carry ``questions`` (``[{"question", "options"}]``, from the tool use input, which
    the forward reader holds); without it the ask is one question with its flat ``options``.
    """
    given = ask.get("questions")
    if isinstance(given, list) and given:
        return [
            (str(q.get("question") or ""), _labels(q.get("options")))
            for q in given
            if isinstance(q, dict)
        ]
    return [(str(ask.get("question") or ""), _labels(ask.get("options")))]


def _read_picks(text: str, questions: list[tuple[str, list[str]]]) -> list[int] | None:
    """The chosen option index of each question read from the result text, or None.

    STAND-IN SHAPE (requirements open item O-2): a successful result is read as
    ``"<question>"="<label>"`` pairs, and, for one question only, as the bare label. The real
    host wording has not been captured. A question is read only when exactly one of its listed
    labels is paired with it exactly once, so an unlisted answer, a repeated label, a label
    shared by two questions without its question, or a duplicate question text is unreadable.
    """
    if len({q for q, _ in questions}) != len(questions):
        return None
    picks: list[int] = []
    for question, labels in questions:
        bare = text.strip()
        if len(questions) == 1 and bare in labels:
            found = [i for i, label in enumerate(labels) if label == bare]
        else:
            found = [
                i
                for i, label in enumerate(labels)
                for _ in range(text.count(f'"{question}"="{label}"'))
            ]
        if len(found) != 1:
            return None
        picks.append(found[0])
    return picks


def _record_time(record: dict[str, Any]) -> str | None:
    stamp = parse_time(record.get("timestamp"))
    return iso_utc(stamp) if stamp is not None else None


def selection_answer(
    block: dict[str, Any],
    ask: dict[str, Any],
    *,
    transcript: str,
    at: str,
    evidence_at: str | None = None,
) -> Answer | Flag | None:
    """What one ``tool_result`` block does to ``ask`` (requirements 7.4, 7.7).

    None when the block is not the ``tool_result`` of this selection ask's own tool use id: a
    Dispatch ask's result carries the coordinator's reply, never the owner's, and never closes.
    Otherwise ``Answer`` (one ``answered`` for the ask, ``channel: selection``, ``match:
    tool_result``, holding the labels read from the result, one per question joined by a newline)
    when the result has no true ``is_error`` and every question's label is one of its listed
    options; else ``Flag`` (``selection_not_answered`` holding the result text) and the ask stays
    open. ``ask`` is an ``asked`` event or fold row (``ask_id``, ``kind``, ``options``,
    ``payload_hash``), optionally with ``questions`` and ``multi_select``.
    """
    ask_id = ask["ask_id"]
    tool_use_id = _tool_use_id(ask_id)
    if (
        ask.get("kind") != "selection"
        or tool_use_id is None
        or block.get("type") != "tool_result"
        or block.get("tool_use_id") != tool_use_id
    ):
        return None
    evidence = {"tool_use_id": tool_use_id, "transcript": transcript}
    text = _result_text(block)
    questions = _questions(ask)
    picks = None
    # A multi-select result and a question list that does not add up to the ask's options are
    # not read (the host wording is not captured): the ask stays open and flagged.
    readable = (
        not block.get("is_error")
        and not ask.get("multi_select")
        and [label for _, labels in questions for label in labels]
        == _labels(ask.get("options"))
    )
    if readable:
        picks = _read_picks(text, questions)
    if picks is None:
        return Flag(
            _flag(
                "selection_not_answered",
                ask_id,
                evidence_ref(evidence),
                at,
                words=text,
                evidence=evidence,
            )
        )
    chosen = [labels[i] for (_, labels), i in zip(questions, picks, strict=True)]
    first, flat = 0, []
    for (_, labels), i in zip(questions, picks, strict=True):
        flat.append(first + i)
        first += len(labels)
    return Answer(
        {
            "event": "answered",
            "event_id": build_event_id(
                "answered", ask_id=ask_id, ref=evidence_ref(evidence)
            ),
            "ask_id": ask_id,
            "at": at,
            "answer": "\n".join(chosen),
            "channel": "selection",
            "evidence_at": evidence_at,
            "match": "tool_result",
            "payload_hash": ask["payload_hash"],
            "evidence": evidence,
            "selected_options": flat,
        }
    )


def _position(records: list[dict[str, Any]], ask_id: str) -> int:
    """The index of the assistant record that made the ask, or -1 when it is not in ``records``."""
    parts = ask_id.split(":", 3)
    if len(parts) < 4:
        return -1
    kind, ref = parts[2], parts[3]
    for i, record in enumerate(records):
        if record["type"] != "assistant":
            continue
        if kind == "rec" and record["uuid"] == ref.rsplit("#", 1)[0]:
            return i
        if kind == "tu" and any(
            b.get("type") == "tool_use" and b.get("id") == ref for b in _blocks(record)
        ):
            return i
    return -1


def settle_records(
    records: list[Any],
    asks: list[dict[str, Any]],
    *,
    session: str,
    transcript: str,
    at: str,
) -> list[dict[str, Any]]:
    """The events one session's parsed transcript ``records`` produce for its open ``asks``.

    Only asks of ``session`` count: matching never crosses sessions. The events are returned in
    record order for the caller to append; nothing is written here.

    * A ``tool_result`` is read by ``selection_answer`` (so a Dispatch or marker ask ignores it).
    * A person-looking user record (``_is_human_reply``: not a result, not injected, not a nudge)
      after open marker or Dispatch asks writes one flag per candidate and never ``answered``
      (requirements 7.6; ``WORKER_SESSION_CLOSURE_RELEASED`` is False). The candidates are the
      asks made after the previous person-looking record and before this one; an ask whose record
      is not in ``records`` is older than all of them. A record the machine-marker constant
      refuses (also for a candidate's own question text) is ``machine_record``, any other one is
      ``unverified_source`` holding its verbatim words. A record that ends in ``?`` is never a
      candidate for ``unverified_source`` and, like a nudge, does not end the candidate window.
    """
    return _settle(records, asks, session=session, transcript=transcript, at=at)[0]


def _settle(
    records: list[Any],
    asks: list[dict[str, Any]],
    *,
    session: str,
    transcript: str,
    at: str,
) -> tuple[list[dict[str, Any]], list[str]]:
    """``settle_records`` and the ids of the marker and Dispatch asks still in the candidate window.

    The second value is what a later read must still treat as older than its first record: the
    forward reader keeps those asks (``ForwardReader``), the others were already passed by a
    person-looking record.
    """
    usable = [
        r
        for r in records
        if isinstance(r, dict)
        and r.get("type") in ("assistant", "user")
        and isinstance(r.get("uuid"), str)
        and r["uuid"]
    ]
    mine = [a for a in asks if _ask_session(a["ask_id"]) == session]
    by_tool = {tid: a for a in mine if (tid := _tool_use_id(a["ask_id"])) is not None}
    position = {
        a["ask_id"]: _position(usable, a["ask_id"])
        for a in mine
        if a.get("kind") in ("marker", "dispatch")
    }
    events: list[dict[str, Any]] = []
    boundary = (
        -2
    )  # index of the last person-looking record that was not refused or a question
    for i, record in enumerate(usable):
        if record["type"] != "user":
            continue
        for block in _blocks(record):
            tid = block.get("tool_use_id")
            ask = by_tool.get(tid) if isinstance(tid, str) else None
            if block.get("type") == "tool_result" and ask is not None:
                result = selection_answer(
                    block,
                    ask,
                    transcript=transcript,
                    at=at,
                    evidence_at=_record_time(record),
                )
                if result is not None:
                    events.append(result.event)
        if not _is_human_reply(record):
            continue
        text = _text_of(record)
        window = [a for a in mine if boundary < position.get(a["ask_id"], i) < i]
        ids = [a["ask_id"] for a in window]
        evidence = {"record_uuid": record["uuid"], "transcript": transcript}
        question = text.strip().endswith("?")
        for ask in window:
            reason = (
                "machine_record"
                if refuse_machine_record(text, ask)
                else "unverified_source"
            )
            if reason == "unverified_source" and question:
                continue
            events.append(
                _flag(
                    reason,
                    ask["ask_id"],
                    record["uuid"],
                    at,
                    candidates=ids,
                    words=text,
                    evidence=evidence,
                )
            )
        if refuse_machine_record(text) is None and not question:
            boundary = i
    waiting = [ask_id for ask_id, at_index in position.items() if boundary < at_index]
    return events, waiting


# ------------------------------------------------------ the forward reader and its cursor

READ_CAP = TRANSCRIPT_TAIL  # 4 MiB, the sweep's whole-read size (see the docstring)
CURSOR_VERSION = 1
CURSOR_FOLDER = "asks"  # the folder of asks.module.SPEC under engine_dir
CURSOR_NAME = "decision-cursor.json"
_PENDING_KINDS = ("marker", "selection", "dispatch")
# An event the ledger can never take (the event itself is wrong, not the file or the lock): its
# ask is reported as unwritten and the cursor moves on. Every other refusal holds the cursor, so
# the next tick reads the same bytes again.
_FINAL_REFUSALS = (
    "invalid_event",
    "event_conflict",
    "payload_conflict",
    "asked_not_written",
)
ANCHOR_BYTES = 256  # the bytes before the offset that must still be the same bytes


def cursor_path(
    root: str | os.PathLike, state_home: str | os.PathLike | None = None
) -> Path:
    """``engine_dir(root_key(root)) / asks / decision-cursor.json`` (requirements 6.11 step 7)."""
    return engine_dir(root_key(root), state_home) / CURSOR_FOLDER / CURSOR_NAME


@dataclass(frozen=True)
class ForwardAsk:
    """One ask the reader found after a cursor and the record that settled it in the same read.

    ``asked`` is the ``asked`` event of the ask (written now, or already in the ledger).
    ``settled_by`` is the ``uuid`` of the person-looking reply that ended a marker ask, of the
    ``tool_result`` record of a selection ask, or of the record whose result answered a Dispatch
    ask (its own, one of an ``ask --resume`` of it, a later ``check``, or a whole read of a
    finished job's output); None while it is open.
    """

    asked: dict[str, Any]
    settled_by: str | None


@dataclass
class ForwardResult:
    """What one ``ForwardReader.read`` finished (a transcript whose lines are not durable is left out).

    ``behind`` is True while unread backlog remains (a read cut by the cap, a transcript not
    reached before the budget ended, or a transcript that must be read again): the view then
    carries the coverage label ``cursor_behind``. ``unwritten`` names what could not be written
    and why; a transcript-level failure is named by the transcript path.
    """

    asks: list[ForwardAsk] = field(default_factory=list)
    answers: list[dict[str, Any]] = field(default_factory=list)
    flags: list[dict[str, Any]] = field(default_factory=list)
    behind: bool = False
    unwritten: list[Unwritten] = field(default_factory=list)
    lock_timeout: bool = False


@dataclass
class _Pass:
    """What one ``read`` call knows of the ledger, updated as it writes."""

    registered: list[Source]
    coordinator: Checkout | Failure
    rows: dict[str, Any]
    taken: set[str]
    seen: set[str]
    stamp: str
    run: str | None
    busy: set[Path] = field(default_factory=set)


def _json_records(data: bytes) -> list[dict[str, Any]]:
    """The records of ``data`` (whole lines only); a line that is not a JSON object is skipped."""
    found = []
    for raw in data.split(b"\n"):
        try:
            record = json.loads(raw) if raw.strip() else None
        except (ValueError, RecursionError):
            continue
        if isinstance(record, dict):
            found.append(record)
    return found


def _all_asks(records: list[dict[str, Any]], session: str) -> list[Any]:
    """Every ask in ``records``, open or already settled (``detect_asks`` reports open ones only).

    The records are cut at each person's reply and the tool results are left out, so in each
    piece nothing settles an ask: a person's reply is the first record of the next piece, and a
    result is no longer there to answer a selection or Dispatch ask. A background job notice is
    left out too: nobody wrote it. A marker line that repeats a Bash ask is still one ask when
    both lie in one piece, as in the detector; ``_repeats_pending`` covers a printed copy read
    after its Bash ask.

    shortcut: a marker read before the Bash ask it repeats, or a question file and its Bash ask
    in two different reads, are two asks here; upgrade by keeping those in the cursor too.
    """
    pieces: list[list[dict[str, Any]]] = [[]]
    for record in records:
        if _ends_exchange(record):
            pieces.append([record])
        elif _is_human_reply(record):
            continue  # a job notice: in a piece it would settle a marker ask
        elif not any(b.get("type") == "tool_result" for b in _blocks(record)):
            pieces[-1].append(record)
    return [a for piece in pieces for a in detect_asks(piece, session, parse_time)]


def _raw_questions(
    records: list[dict[str, Any]], tool_use_id: str
) -> list[dict[str, Any]]:
    """The questions of an ``AskUserQuestion`` tool use, as the tool use input lists them."""
    for record in records:
        for block in _blocks(record):
            if block.get("type") != "tool_use" or block.get("id") != tool_use_id:
                continue
            tool_input = block.get("input")
            listed = (
                tool_input.get("questions") if isinstance(tool_input, dict) else None
            )
            return [
                {
                    "question": q["question"]
                    if isinstance(q.get("question"), str)
                    else "",
                    "options": [
                        {"label": o["label"], "description": o.get("description") or ""}
                        for o in (q.get("options") or [])
                        if isinstance(o, dict) and isinstance(o.get("label"), str)
                    ],
                }
                for q in (listed if isinstance(listed, list) else [])
                if isinstance(q, dict)
            ]
    return []


def _build(ask: Any, records: list[dict[str, Any]], session: str) -> tuple[dict, dict]:
    """``(payload, view)`` of one ask.

    ``payload`` has the shape and the sanitized text of the sweep's ``asks`` rows
    (``report.sanitize``), so ``store.payload_hash`` gives the same hash as the one
    ``record_scan`` stored for the same ask and a later scan finds no ``payload_conflict``.
    ``view`` is the ask as the matching code reads it: the raw option labels and, for a selection
    ask, the raw question list, which the result is read against.
    """
    payload = {
        "ask_id": sanitize(ask.ask_id),
        "kind": ask.kind,
        "row_id": f"transcript:{session}",
        "question": sanitize(ask.question),
        "options": [
            {"label": sanitize(label), "description": sanitize(desc)}
            for label, desc in ask.options
        ],
        "record_time": iso_utc(ask.record_ts) if ask.record_ts is not None else None,
    }
    view = {
        **payload,
        "question": ask.question,  # raw: an echo of it is found in a record's own words
        "payload_hash": store.payload_hash(payload),
        "options": [
            {"label": label, "description": desc} for label, desc in ask.options
        ],
        "multi_select": bool(ask.multi_select),
    }
    if ask.kind == "dispatch":
        # a printed copy of this question is dropped only while this is true
        view["hides_copy"] = "unparsed" not in ask.quality
    if ask.kind == "selection":
        view["questions"] = _raw_questions(records, ask.tool_use_id)
    return payload, view


def _repeats_pending(
    ask: Any, pending: list[dict[str, Any]], usable: list[dict[str, Any]]
) -> bool:
    """True when a marker ``ask`` only repeats a view that the cursor still holds pending.

    A person's reply before the ask's own record in this batch makes it a new question again. A
    marker view is compared by ``_marker_key``; a Dispatch view by the detector's copy rule, and
    only while its ``hides_copy`` is true. A view always carries its raw question, so there is no
    ``payload_hash`` fallback (issue 1452, owner ruling D1).

    shortcut: for a marker view the guard sees a person's reply only inside the current batch, so
    a question mark reply or a machine record reply in an earlier read keeps the old view pending,
    and ``_settle`` and this guard also differ on a question mark reply inside the batch (see
    ``_settle``); carry the last reply in the cursor if a real transcript shows it. A Dispatch
    view carries an earlier read's reply in ``hides_copy``.
    shortcut: ``record_scan`` and the forward reader write rows from different earliest copies, so
    one question can still get two rows; give the sweep copy's id to the reader if that shows up.
    """
    if ask.kind != "marker":
        return False
    key = _marker_key(ask)
    if not key[0]:
        return False
    at = _position(usable, ask.ask_id)
    if at < 0 or any(_ends_exchange(r) for r in usable[:at]):
        return False
    same = _copy_test(ask.question)
    for v in pending:
        if not isinstance(v.get("question"), str):
            continue
        if v["kind"] == "marker":
            held = AskEvidence(
                ask_id=v["ask_id"], kind="marker", question=v["question"]
            )
            if _marker_key(held) == key:
                return True
        elif v["kind"] == "dispatch" and v.get("hides_copy") and same(v["question"]):
            return True
    return False


def _settled_by(ask: Any, records: list[dict[str, Any]]) -> str | None:
    """The ``uuid`` of the record that settled ``ask`` inside ``records`` (the detector's rule)."""
    if ask.kind == "dispatch":
        return _bash_answers(records).get(ask.tool_use_id)
    first = next((i for i, r in enumerate(records) if r["uuid"] == ask.record_uuid), -1)
    for record in records[first + 1 :]:
        if record["type"] != "user":
            continue
        if ask.kind == "marker":
            if _is_human_reply(record):
                return record["uuid"]
            continue
        for block in _blocks(record):
            if (
                block.get("type") != "tool_result"
                or block.get("tool_use_id") != ask.tool_use_id
            ):
                continue
            if ask.kind == "selection" or (
                not block.get("is_error")
                and not _PENDING_RESULT.search(_result_text(block))
            ):
                return record["uuid"]
    return None


def _append_batch(
    dest: Path, events: list[dict[str, Any]], lock_timeout: float
) -> list[AppendResult]:
    """``decision_store.append`` for several events under ONE hold of ``dest``'s lock.

    The same guards as ``append`` (a symlink, a network disk, the line check) and the same locked
    step per event (``_append_locked``: the ``event_id`` lookup, the torn-tail repair, write, fsync),
    so the ``asked`` line and the ``answered`` line of one read are durable together or the later
    one is reported as not written (requirements 6.11 step 4). One result per event, in order.
    """
    dest = Path(dest)
    if any(p.is_symlink() for p in (dest, dest.parent, dest.parent / LOCK_NAME)):
        return [_refused("symlink")] * len(events)
    if _on_network_fs(dest):
        return [_refused("not_local_disk")] * len(events)
    lines = [_serialize(e, BY) for e in events]
    done: list[AppendResult] = []
    lost: set[str] = (
        set()
    )  # asks whose ``asked`` line was refused: nothing may follow it
    try:
        with private_umask(), locked(dest, LOCK_NAME, lock_timeout):
            for event, line in zip(events, lines, strict=True):
                if event["ask_id"] in lost:
                    done.append(_refused("asked_not_written"))
                    continue
                done.append(
                    line
                    if isinstance(line, AppendResult)
                    else _append_locked(dest, line, BY)
                )
                if event["event"] == "asked" and not done[-1].ok:
                    lost.add(event["ask_id"])
    except LockTimeout:
        return [_refused("lock_timeout")] * len(events)  # taken before the first line
    except OSError as exc:
        reason = f"{type(exc).__name__}: {exc}"
        done += [_refused("io_error", reason)] * (len(events) - len(done))
    return done


def _anchor(handle: Any, offset: int) -> str:
    """A hash of the ``ANCHOR_BYTES`` bytes that end at ``offset``.

    A transcript cut to nothing and written again keeps its inode, and may be longer than the old
    offset by then; the bytes before the offset are what tells it from the file the cursor saw.
    """
    first = max(0, offset - ANCHOR_BYTES)
    handle.seek(first)
    return hashlib.sha256(handle.read(offset - first)).hexdigest()


def _entry_ok(entry: Any) -> bool:
    return (
        isinstance(entry, dict)
        and type(entry.get("inode")) is int
        and type(entry.get("offset")) is int
        and entry["offset"] >= 0
        and isinstance(entry.get("anchor"), str)
        and isinstance(entry.get("pending"), list)
        and all(
            isinstance(v, dict)
            and isinstance(v.get("ask_id"), str)
            and v.get("kind") in _PENDING_KINDS
            for v in entry["pending"]
        )
    )


class ForwardReader:
    """Read registered transcripts forward from a stored cursor (requirements 6.11).

    The cursor file holds, for each transcript path, ``inode``, ``offset`` (the byte after the
    last complete LF that was read) and ``pending``: the asks that were seen and may still be
    settled by a later record, which is the question-to-tool-use mapping kept across reads. It is
    written whole with ``write_atomic`` and only after the events of that transcript are durable.
    A missing or damaged file, a transcript with no entry, a changed inode or a file shorter than
    its offset reads from byte 0; the deterministic ``event_id`` makes the reread add nothing.
    One tick reads one cap per transcript and never holds a lock while it reads a file.
    """

    def __init__(
        self,
        cursor_path: Path,
        *,
        sources: SourceMap,
        run_id: str | None = None,
        read_cap: int = READ_CAP,
        lock_timeout: float = LOCK_TIMEOUT_SECONDS,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self.cursor_path = Path(cursor_path)
        self.sources = sources
        self.run_id = run_id
        self.read_cap = read_cap
        self.lock_timeout = lock_timeout
        self.clock = clock
        self.entries: dict[str, dict[str, Any]] = {}

    def _load(self) -> dict[str, dict[str, Any]]:
        try:
            data = json.loads(self.cursor_path.read_text("utf-8"))
        except (OSError, ValueError, RecursionError):
            return {}  # lost cursor state: every transcript starts at byte 0
        listed = data.get("transcripts") if isinstance(data, dict) else None
        if not isinstance(listed, dict) or data.get("version") != CURSOR_VERSION:
            return {}
        return {k: v for k, v in listed.items() if _entry_ok(v)}

    def _save(self, out: ForwardResult) -> None:
        try:
            with private_umask():
                write_atomic(
                    self.cursor_path,
                    {"version": CURSOR_VERSION, "transcripts": self.entries},
                )
        except (
            OSError
        ):  # the events stay; the next tick reads the same bytes and adds nothing
            out.unwritten.append(Unwritten(str(self.cursor_path), "cursor_not_saved"))

    def read(
        self,
        transcripts: Iterable[Path | str],
        *,
        budget_s: float,
        now: datetime | None = None,
    ) -> ForwardResult:
        """Read one capped piece of each transcript, stopping before a transcript once ``budget_s`` is spent."""
        out = ForwardResult()
        paths = [Path(t) for t in transcripts]
        if not paths:
            return out
        registered, coordinator = self.sources.registered, self.sources.coordinator
        if isinstance(
            registered, Failure
        ):  # git could not list the worktrees: read nothing
            out.unwritten = [Unwritten(str(p), registered.reason) for p in paths]
            out.behind = True
            return out
        started = self.clock()
        ledger, seen = _read_ledger(registered, coordinator)
        rows = {r.ask_id: r for r in ledger.rows if r.code is not None}
        state = _Pass(
            registered,
            coordinator,
            rows,
            {r.code for r in rows.values() if r.status == "open"},
            seen,
            iso_utc(now or utc_now()),
            self.run_id,
        )
        stored = self._load()
        self.entries = {k: v for k, v in stored.items() if os.path.exists(k)}
        # saved once, here: a killed pass keeps the old cursor and rereads those bytes
        try:
            for path in paths:
                if self.clock() - started >= budget_s:
                    out.behind = True
                    break
                self._one(path, state, out)
        finally:
            if self.entries != stored:
                self._save(out)
        return out

    def _one(self, path: Path, state: _Pass, out: ForwardResult) -> None:
        key = str(path)
        try:
            handle = open(path, "rb")  # noqa: SIM115 - closed by the with below
        except OSError:
            out.unwritten.append(Unwritten(key, "transcript_unreadable"))
            return
        with handle:
            info = os.fstat(handle.fileno())
            entry = self.entries.get(key)
            fresh = (
                entry is None
                or entry["inode"] != info.st_ino
                or entry["offset"] > info.st_size
                or _anchor(handle, entry["offset"]) != entry["anchor"]
            )
            start, pending = (0, []) if fresh else (entry["offset"], entry["pending"])
            handle.seek(start)
            data = handle.read(self.read_cap)
            if b"\n" not in data:
                # a record longer than the cap is read whole; shortcut: no upper bound, add one
                # if a transcript with a multi-megabyte record ever shows up
                while more := handle.read(self.read_cap):
                    data += more
                    if b"\n" in more:
                        break
            cut = data.rfind(b"\n") + 1  # a half-written last line waits for its LF
            anchor = _anchor(handle, start + cut)
            handle.seek(start + len(data))
            if handle.read(1):
                out.behind = True  # the read stopped before the end of the file
        records = _json_records(data[:cut])
        usable = [r for r in records if _usable(r)]
        session = path.stem
        source = _worktree_of({"project_key": path.parent.name}, state.registered)
        dest = _destination(source, state.coordinator)

        events: list[dict[str, Any]] = []
        built: list[tuple[Any, dict, dict, dict]] = []
        for ask in _all_asks(usable, session):
            if _repeats_pending(ask, pending, usable):
                continue  # an equal copy of a still-pending question: no event, no new view
            payload, view = _build(ask, usable, session)
            ask_id = payload["ask_id"]
            held = state.rows.get(ask_id)
            code = held.code if held is not None else short_code(ask_id, state.taken)
            asked = _asked(payload, code, source, state.run, state.stamp)
            if held is None:
                state.taken.add(code)
                events.append(asked)
            elif held.payload_hash != view["payload_hash"]:
                refused = {**asked, "v": RECORD_VERSION, "by": BY}
                conflict = _flag(
                    "payload_conflict",
                    ask_id,
                    asked["payload_hash"],
                    state.stamp,
                    refused,
                )
                events.append(conflict)
                continue  # a conflicting ask is not settled either: it stays as it was
            built.append((ask, payload, view, asked))
            if source is None:
                ref = ask_id.split(":", 2)[-1]
                events.append(_flag("unresolved_worktree", ask_id, ref, state.stamp))
        views = [*pending, *(view for _, _, view, _ in built)]
        settled, waiting = _settle(
            usable, views, session=session, transcript=key, at=state.stamp
        )
        events += settled

        if not self._write(dest, events, state, out):
            out.behind = True  # the cursor stays: the next tick reads these bytes again
            return
        results = {
            b.get("tool_use_id")
            for r in usable
            if r["type"] == "user"
            for b in _blocks(r)
            if b.get("type") == "tool_result"
        }
        out.asks += [
            ForwardAsk(asked, _settled_by(ask, usable)) for ask, _, _, asked in built
        ]
        out.answers += [e for e in settled if e["event"] == "answered"]
        out.flags += [e for e in events if e["event"] == "flagged"]
        # a reply ending in "?" keeps the ask pending, but a later printed copy is a new question
        last_reply = max(
            (i for i, r in enumerate(usable) if _ends_exchange(r)), default=-1
        )
        self.entries[key] = {
            "inode": info.st_ino,
            "offset": start + cut,
            "anchor": anchor,
            "pending": [
                {**v, "hides_copy": False}
                if v.get("hides_copy") and last_reply > _position(usable, v["ask_id"])
                else v
                for v in views
                if (
                    v["kind"] == "selection"
                    and _tool_use_id(v["ask_id"]) not in results
                )
                or (v["kind"] != "selection" and v["ask_id"] in waiting)
            ],
        }

    def _write(
        self,
        dest: Path | Failure,
        events: list[dict[str, Any]],
        state: _Pass,
        out: ForwardResult,
    ) -> bool:
        """Append the events the ledger lacks in one lock hold; True when the cursor may move."""
        todo = [e for e in events if e["event_id"] not in state.seen]
        if not todo:
            return True
        if isinstance(dest, Failure):
            results = [_refused(dest.reason)] * len(todo)
        elif dest in state.busy:
            results = [_refused("lock_timeout")] * len(todo)
        else:
            results = _append_batch(dest, todo, self.lock_timeout)
        hold = False
        for event, result in zip(todo, results, strict=True):
            if result.ok:
                state.seen.add(event["event_id"])
                continue
            out.unwritten.append(Unwritten(event["ask_id"], result.reason or "refused"))
            if result.reason == "lock_timeout":
                out.lock_timeout = True
                if isinstance(dest, Path):
                    state.busy.add(dest)
            final = result.reason in _FINAL_REFUSALS or (
                result.reason == "oversized" and result.detail == "event"
            )
            hold = hold or not final
        return not hold
