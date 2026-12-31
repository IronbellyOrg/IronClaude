"""The record format of the outstanding-decision ledger (issue 989, version 1).

One JSON object per line, UTF-8, ending in LF. Every line carries the six envelope keys ``v``,
``event``, ``event_id``, ``ask_id``, ``at`` and ``by``; the fields of each event are flat beside
them. This module only names the events, builds their ``event_id`` and checks one line: it
touches no file, so every other decision module (store, fold, ingest, commands) can import it.

Two sets of events:

* status events (``STATUS_EVENTS``, closed): ``asked``, ``answered``, ``withdrawn``,
  ``corrected``. Adding or changing one bumps ``RECORD_VERSION``;
* annotations (``ANNOTATIONS``, open): they never change status. An unknown event name is kept
  and ignored by the fold, so ``validate_line`` checks only the envelope of one.

Unknown keys are accepted and kept. A line whose ``v`` is above ``RECORD_VERSION`` is never
valid: it is a ``newer_version`` problem, not damage (the reader counts it and refuses to
write to the source).
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from datetime import datetime
from typing import Any

RECORD_VERSION = 1
MAX_EVENT_BYTES = 262144  # one line, without its LF; equality is allowed
MAX_SOURCE_BYTES = 67108864  # one source file
MAX_FOLDER_BYTES = 268435456  # one decisions folder

# Both stay False in version 1: worker-session free text and dashboard answers are specified and
# refused, they only write flags (design section 14).
DASHBOARD_ANSWERS_RELEASED = False
WORKER_SESSION_CLOSURE_RELEASED = False

STATUS_EVENTS = ("asked", "answered", "withdrawn", "corrected")
ANNOTATIONS = ("flagged", "classified", "decided", "repaired", "source_retired")

# ``file`` is reserved for issue 917 and accepted so a later writer does not make damage.
ASK_KINDS = ("marker", "selection", "dispatch", "file")
# ``worker_session``, ``relay`` and ``dashboard`` are reserved: the schema accepts them so the
# fold can show an ``invalid_close``; the writers refuse them in version 1.
CHANNELS = ("selection", "chat", "worker_session", "relay", "dashboard")
MATCHES = ("tool_result", "bound_code", "named_by_cli", "confirmed")
FLAG_REASONS = (
    "ambiguous_reply",
    "unverified_source",
    "hash_mismatch",
    "selection_not_answered",
    "machine_record",
    "context_request",
    "unresolved_worktree",
    "torn_tail",
    "event_conflict",
    "payload_conflict",
    "ambiguous_code",
)
PIPELINES = ("quick", "standard", "deep")
DECIDED_STATUSES = ("succeeded", "failed", "cancelled", "timed_out")
DECIDED_ROUTES = ("answer", "escalate")
CORRECTED_STATUSES = ("open", "answered", "withdrawn")

_HASH = re.compile(r"[0-9a-f]{64}")
_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"


@dataclass(frozen=True)
class Problem:
    """A line (or a source) that is not valid: where it is and why."""

    source: str
    offset: int
    reason: str


Event = dict[str, Any]


# ---------------------------------------------------------------- event ids

# Parts each event id is built from, in pattern order (requirements section 5.5).
_ID_PARTS = {
    "asked": ("ask_id",),
    "answered": ("ask_id", "ref"),
    "withdrawn": ("ask_id", "record_uuid"),
    "corrected": ("ask_id", "record_uuid"),
    "classified": ("ask_id", "taxonomy_version"),
    "decided": ("ask_id", "pipeline", "config", "attempt"),
    "repaired": ("source", "time"),
    "source_retired": ("ask_id", "source"),
}


def evidence_ref(evidence: dict) -> str:
    """The evidence part of an event id: the record uuid, or ``tu:<tool use id>``."""
    if evidence.get("record_uuid"):
        return str(evidence["record_uuid"])
    if evidence.get("tool_use_id"):
        return f"tu:{evidence['tool_use_id']}"
    raise ValueError("evidence names neither record_uuid nor tool_use_id")


def build_event_id(event: str, **parts: Any) -> str:
    """The deterministic ``event_id`` of ``event`` (requirements section 5.5).

    Patterns (parts in ``name``): ``asked:<ask_id>``; ``answered:<ask_id>:<ref>`` (``ref`` is
    ``evidence_ref(...)``); ``withdrawn|corrected:<ask_id>:<record_uuid>``;
    ``flagged:<reason>:<ask_id>:<ref>`` (``ref`` is an evidence ref, a byte offset, or for
    ``payload_conflict`` the refused ``payload_hash``; when ``ask_id`` is None the ``source``
    file name stands in its place); ``classified:<ask_id>:<taxonomy_version>``;
    ``decided:<ask_id>:<pipeline>:<config>:<attempt>``; ``repaired:<source>:<time>``;
    ``source_retired:<ask_id>:<source>``. A missing (absent, None or empty) part is a
    ``ValueError``; the same parts always give the same id, and no observation time takes part.
    """
    if event == "flagged":
        who = "ask_id" if parts.get("ask_id") not in (None, "") else "source"
        names: tuple[str, ...] = ("reason", who, "ref")
    elif event in _ID_PARTS:
        names = _ID_PARTS[event]
    else:
        raise ValueError(f"no event_id pattern for event {event!r}")
    values = []
    for name in names:
        value = parts.get(name)
        if value is None or value == "":
            raise ValueError(f"event_id of {event!r} needs the part {name!r}")
        values.append(str(value))
    return ":".join([event, *values])


# --------------------------------------------------------- field type checks


def _is_str(value: Any) -> bool:
    return isinstance(value, str)


def _is_nstr(value: Any) -> bool:
    return value is None or isinstance(value, str)


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_nint(value: Any) -> bool:
    return value is None or _is_int(value)


def _is_count(value: Any) -> bool:
    return _is_int(value) and value >= 0


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _is_time(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    try:
        datetime.strptime(value, _TIME_FORMAT)
    except ValueError:
        return False
    return True


def _is_ntime(value: Any) -> bool:
    return value is None or _is_time(value)


def _is_hash(value: Any) -> bool:
    return isinstance(value, str) and _HASH.fullmatch(value) is not None


def _in(allowed: tuple[str, ...]):
    return lambda value: isinstance(value, str) and value in allowed


def _is_options(value: Any) -> bool:
    return isinstance(value, list) and all(
        isinstance(o, dict)
        and isinstance(o.get("label"), str)
        and isinstance(o.get("description"), str)
        for o in value
    )


def _is_evidence(value: Any) -> bool:
    return (
        isinstance(value, dict)
        and isinstance(value.get("transcript"), str)
        and (
            isinstance(value.get("record_uuid"), str)
            or isinstance(value.get("tool_use_id"), str)
        )
    )


def _is_nobject(value: Any) -> bool:
    return value is None or isinstance(value, dict)


def _is_str_list(value: Any) -> bool:
    return isinstance(value, list) and all(isinstance(i, str) for i in value)


def _is_index_list(value: Any) -> bool:
    return isinstance(value, list) and all(_is_count(i) for i in value)


# A field table is (required, optional): ``{name: check}``. A required key must be present and
# pass its check; an optional key is checked only when present.
_ANSWER_FIELDS = {
    "answer": _is_str,
    "channel": _in(CHANNELS),
    "evidence_at": _is_ntime,
    "match": _in(MATCHES),
    "payload_hash": _is_hash,
    "evidence": _is_evidence,
}
_ANSWER_OPTIONAL = {
    "selected_options": _is_index_list,
    "shared_span": lambda v: isinstance(v, bool),
}

_FIELDS: dict[str, tuple[dict, dict]] = {
    "asked": (
        {
            "code": _is_str,
            "worktree": _is_nstr,
            "session": _is_str,
            "run": _is_nstr,
            "dispatch": _is_nstr,
            "kind": _in(ASK_KINDS),
            "question": _is_str,
            "options": _is_options,
            "payload_hash": _is_hash,
            "asked_at": _is_ntime,
        },
        {},
    ),
    "answered": (_ANSWER_FIELDS, _ANSWER_OPTIONAL),
    "withdrawn": (
        {
            **_ANSWER_FIELDS,
            "channel": _in(("chat",)),
            "match": _in(("bound_code", "named_by_cli", "confirmed")),
            "reason": _is_str,
        },
        _ANSWER_OPTIONAL,
    ),
    "corrected": (
        {
            "corrects": _is_str,
            "status": _in(CORRECTED_STATUSES),
            "answer": _is_nstr,
            "channel": _in(("chat",)),
            "match": _in(("bound_code", "named_by_cli")),
            "evidence_at": _is_ntime,
            "payload_hash": _is_hash,
            "evidence": _is_evidence,
        },
        {},
    ),
    "flagged": (
        {
            "reason": lambda v: isinstance(v, str) and v != "",
            "candidates": _is_str_list,
            "words": _is_nstr,
            "evidence": _is_nobject,
        },
        {
            "offset": _is_count,
            "refused": lambda v: isinstance(v, dict),
        },
    ),
    "classified": (
        {"category": _is_str, "complexity": _is_str, "taxonomy_version": _is_str},
        {"fields": _is_nobject},
    ),
    "decided": (
        {
            "pipeline": _in(PIPELINES),
            "config": _is_str,
            "attempt": _is_str,
            "answer": _is_nstr,
            "tokens": _is_nint,
            "seconds": lambda v: v is None or _is_number(v),
            "result_ref": _is_nstr,
        },
        {
            "status": lambda v: v is None or _in(DECIDED_STATUSES)(v),
            # issue 1623: how the coordinator routed the result (``asks decide route``)
            "route": lambda v: v is None or _in(DECIDED_ROUTES)(v),
            "reason": _is_nstr,
            "would_route": lambda v: v is None or _in(DECIDED_ROUTES)(v),
            "confidence": _is_nstr,
            "pick": _is_nstr,
        },
    ),
    "repaired": (
        {"source": _is_str, "evidence_copy": _is_str, "valid_bytes": _is_count},
        {},
    ),
    "source_retired": (
        {"source": _is_str, "retired_at": _is_time},
        {},
    ),
}


# ----------------------------------------------------------------- validation


def _check_fields(event: Event, required: dict, optional: dict) -> str | None:
    for name, check in required.items():
        if name not in event:
            return f"missing_field:{name}"
        if not check(event[name]):
            return f"bad_field:{name}"
    for name, check in optional.items():
        if name in event and not check(event[name]):
            return f"bad_field:{name}"
    return None


def _check_envelope(event: Event) -> str | None:
    for key in ("event", "event_id", "by"):
        if key not in event:
            return f"missing_field:{key}"
        if not isinstance(event[key], str) or event[key] == "":
            return f"bad_field:{key}"
    for key in ("ask_id", "at"):
        if key not in event:
            return f"missing_field:{key}"
    if not _is_time(event["at"]):
        return "bad_field:at"
    name = event["event"]
    # ask_id is null only on repaired lines and on flagged torn_tail lines.
    no_ask = name == "repaired" or (
        name == "flagged" and event.get("reason") == "torn_tail"
    )
    ask_id = event["ask_id"]
    if ask_id is None:
        if not no_ask and name in _FIELDS:
            return "bad_field:ask_id"
    elif not isinstance(ask_id, str) or ask_id == "":
        return "bad_field:ask_id"
    if name in _FIELDS:
        if not event["event_id"].startswith(f"{name}:"):
            return "bad_field:event_id"
        if name == "asked" and event["event_id"] != f"asked:{ask_id}":
            return "bad_field:event_id"
    return None


def validate_line(raw: bytes, *, source: str = "", offset: int = 0) -> Event | Problem:
    """The event held by one line, or a ``Problem`` saying why the line is not valid.

    ``raw`` is one line with or without its trailing LF. ``source`` and ``offset`` only label a
    ``Problem``. Reasons: ``oversized``, ``not_utf8``, ``not_json``, ``not_object``,
    ``embedded_newline``, ``bad_version``, ``newer_version`` (``v`` above ``RECORD_VERSION``;
    nothing else is checked), ``missing_field:<key>`` and ``bad_field:<key>``.
    """

    def problem(reason: str) -> Problem:
        return Problem(source, offset, reason)

    line = raw[:-1] if raw.endswith(b"\n") else raw
    if len(line) > MAX_EVENT_BYTES:
        return problem("oversized")
    if b"\n" in line:
        return problem("embedded_newline")
    try:
        text = line.decode("utf-8")
    except UnicodeDecodeError:
        return problem("not_utf8")
    try:
        event = json.loads(text)
    except (ValueError, RecursionError):
        return problem("not_json")
    if not isinstance(event, dict):
        return problem("not_object")
    version = event.get("v")
    if not _is_int(version) or version < 1:
        return problem("bad_version")
    if version > RECORD_VERSION:
        return problem("newer_version")
    reason = _check_envelope(event)
    if reason is None and event["event"] in _FIELDS:
        reason = _check_fields(event, *_FIELDS[event["event"]])
        if reason is None and event["event"] == "flagged":
            if event["reason"] == "torn_tail" and "offset" not in event:
                reason = "missing_field:offset"
    return problem(reason) if reason else event
