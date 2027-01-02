"""Interval records and a registry of time-source adapters.

Every adapter turns one kind of source (session transcripts today; Orca worker records, watcher audit records
later) into the same interval record, so the aggregation code never changes when a source is added:

    interval = {source, issue_key, start, end, session_id, agent_kind,
                prev_type, next_type, prev_session_id, next_session_id}

``issue_key`` is ``<owner>/<repo>#<number>`` in lower case, the same as a dataset ``record_key``. ``start`` and
``end`` are the ISO timestamps of the two events that bound the interval; ``prev_type`` and ``next_type`` are the
``type`` values of those two events and ``prev_session_id`` / ``next_session_id`` their session identifiers.
"""

from __future__ import annotations

from datetime import datetime, timezone

FIELDS = (
    "source",
    "issue_key",
    "start",
    "end",
    "session_id",
    "agent_kind",
    "prev_type",
    "next_type",
    "prev_session_id",
    "next_session_id",
)

ADAPTERS = {}  # name -> callable(context) returning a list of interval dicts


class AdapterError(Exception):
    """An adapter returned a malformed interval."""


def register(name, fn):
    """Add an adapter; a later call with the same name replaces it."""
    ADAPTERS[name] = fn
    return fn


def unregister(name):
    ADAPTERS.pop(name, None)


def seconds(text):
    """Epoch seconds of an ISO timestamp; one without a zone is UTC."""
    moment = datetime.fromisoformat(text.replace("Z", "+00:00"))
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=timezone.utc)
    return moment.timestamp()


def make_interval(
    source,
    issue_key,
    start,
    end,
    session_id,
    agent_kind,
    prev_type,
    next_type,
    prev_session_id=None,
    next_session_id=None,
):
    return {
        "source": source,
        "issue_key": issue_key,
        "start": start,
        "end": end,
        "session_id": session_id,
        "agent_kind": agent_kind,
        "prev_type": prev_type,
        "next_type": next_type,
        "prev_session_id": prev_session_id
        if prev_session_id is not None
        else session_id,
        "next_session_id": next_session_id
        if next_session_id is not None
        else session_id,
    }


def check(interval):
    missing = [f for f in FIELDS if f not in interval]
    if missing:
        raise AdapterError(f"interval lacks {missing}: {interval!r}")
    if seconds(interval["end"]) < seconds(interval["start"]):
        raise AdapterError(f"interval ends before it starts: {interval!r}")
    return interval


def collect(context, names=None):
    """Run every registered adapter (or the named ones) and return all intervals, sorted and checked."""
    out = []
    for name in names if names is not None else sorted(ADAPTERS):
        out.extend(check(i) for i in ADAPTERS[name](context))
    out.sort(
        key=lambda i: (
            i["issue_key"],
            seconds(i["start"]),
            seconds(i["end"]),
            i["source"],
            str(i["session_id"]),
            i["agent_kind"],
        )
    )
    return out
