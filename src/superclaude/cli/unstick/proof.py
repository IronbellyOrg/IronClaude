"""Which marked sessions are proven hung (issue 1264): a pure function over the sweep's output.

It applies P1, P2, P3, P6, P7 and P8 of the proof rule from published fields only; P4 and P5 need a
fresh read and belong to the acting step. A missing field or a wrong type is a named reason, never
a pass.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime

from superclaude.cli.sweep.models import RETRY_HELPER_HUNG, RETRY_HUNG

CANDIDATE = "candidate"
REPORT_ONLY = "report_only"
NOT_CANDIDATE = "not_candidate"

# P2: the run's first request is at least this old. 45 minutes is the longest silence a worker
# may declare (``expect_silence_min``), and a session declares nothing once its run has begun,
# so every declared window has then ended (decide run 20261227T131315Z-1264-silence-age).
RUN_MIN_AGE_S = 2700
# ... and its newest request at most this old, so the client is still retrying.
NEWEST_REQUEST_MAX_AGE_S = 420

KINDS = ("worker", "unknown")

_NONE = type(None)
# every field of ``detail.request_loop`` with the types it may hold
_FIELDS: dict[str, tuple[type, ...]] = {
    "session_id": (str,),
    "log_path": (str,),
    "terminals": (list,),
    "kind": (str,),
    "log_complete": (bool,),
    "first_request_at": (str,),
    "newest_request_at": (str,),
    "last_reply_at": (str, _NONE),
    "helper_newest_write_at": (str, _NONE),
    "helpers_complete": (bool,),
    "replaced": (bool, _NONE),
}


@dataclass(frozen=True)
class Record:
    """What earlier ticks left behind, as the proof reads it."""

    marks: Mapping[str, bool]  # incident key -> log_complete on the previous scan
    stepped: frozenset[str]  # incidents with a recorded step
    attempts: Mapping[str, datetime]  # session id -> its last attempt
    failed: frozenset[str]  # incidents whose fresh check failed on the last tick


@dataclass(frozen=True)
class Verdict:
    row_id: str
    verdict: str
    reason: str
    key: str | None = None  # the incident: session id plus the run's first request time
    log_complete: bool = False
    marked: bool = False  # retry is "hung" and the incident has a key
    session_id: str | None = None
    first_request_at: str | None = None


def incident_key(session_id: str, first_request_at: str) -> str:
    return f"{session_id}@{first_request_at}"


def _time(value: object) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def _judge(
    row: Mapping, coverage: object, record: Record, now: datetime
) -> tuple[str, str]:
    row_id = row.get("row_id")
    if not isinstance(row_id, str) or not row_id:
        return NOT_CANDIDATE, "row_id_missing"
    detail = row.get("detail")
    dimensions = detail.get("dimensions") if isinstance(detail, Mapping) else None
    if not isinstance(dimensions, Mapping) or "retry" not in dimensions:
        return NOT_CANDIDATE, "retry_missing"
    retry = dimensions["retry"]
    if retry == RETRY_HELPER_HUNG:  # P1: reported, never touched
        return REPORT_ONLY, "helper_hung"
    if retry != RETRY_HUNG:
        return NOT_CANDIDATE, "not_marked"

    loop = detail.get("request_loop")
    if not isinstance(loop, Mapping):
        return NOT_CANDIDATE, "request_loop_missing"
    for name, types in _FIELDS.items():
        if name not in loop:
            return NOT_CANDIDATE, f"{name}_missing"
        if type(loop[name]) not in types or loop[name] == "":
            return NOT_CANDIDATE, f"{name}_wrong"
    if not all(isinstance(t, str) and t for t in loop["terminals"]):
        return NOT_CANDIDATE, "terminals_wrong"
    times = {}
    for name in ("first_request_at", "newest_request_at"):
        times[name] = _time(loop[name])
        if times[name] is None:
            return NOT_CANDIDATE, f"{name}_wrong"
    for name in ("last_reply_at", "helper_newest_write_at"):
        times[name] = _time(loop[name])
        if times[name] is None and loop[name] is not None:
            return NOT_CANDIDATE, f"{name}_wrong"
    first, newest = times["first_request_at"], times["newest_request_at"]

    # P2
    if (now - first).total_seconds() < RUN_MIN_AGE_S:
        return NOT_CANDIDATE, "run_too_young"
    if newest > now:
        return NOT_CANDIDATE, "newest_request_after_scan"
    if (now - newest).total_seconds() > NEWEST_REQUEST_MAX_AGE_S:
        return NOT_CANDIDATE, "newest_request_too_old"

    # P3
    key = incident_key(loop["session_id"], loop["first_request_at"])
    if not loop["log_complete"]:
        return NOT_CANDIDATE, "log_incomplete"
    if key not in record.marks:
        return NOT_CANDIDATE, "not_marked_on_previous_scan"
    if record.marks[key] is not True:
        return NOT_CANDIDATE, "previous_log_incomplete"

    # P6
    if "waiting_kind" not in row:
        return NOT_CANDIDATE, "waiting_kind_missing"
    if row["waiting_kind"] is not None:
        return NOT_CANDIDATE, "waits_on_a_person"
    if not isinstance(coverage, Mapping):
        return NOT_CANDIDATE, "ask_coverage_missing"
    for name in ("unknown_rows", "excluded_rows"):
        listed = coverage.get(name)
        if not isinstance(listed, list):
            return NOT_CANDIDATE, "ask_coverage_missing"
        if row_id in listed:
            return NOT_CANDIDATE, f"ask_coverage_{name}"
    kind = loop["kind"]
    if kind not in KINDS:  # no source for a protected state of another kind
        return REPORT_ONLY, "unknown_kind"
    if kind == "worker" and dimensions.get("lifecycle") != "running":
        return NOT_CANDIDATE, "lifecycle_not_running"
    if loop["replaced"] is not False:
        return NOT_CANDIDATE, "replaced" if loop["replaced"] else "replaced_unknown"

    # P7
    if not loop["helpers_complete"]:
        return NOT_CANDIDATE, "helpers_incomplete"
    helper = times["helper_newest_write_at"]
    if helper is not None and helper > first:
        return NOT_CANDIDATE, "helper_wrote"

    # P8
    if key in record.stepped:
        return NOT_CANDIDATE, "incident_has_a_step"
    attempt = record.attempts.get(loop["session_id"])
    reply = times["last_reply_at"]
    if attempt is not None and (reply is None or reply <= attempt):
        return NOT_CANDIDATE, "no_reply_since_last_attempt"

    # only a session with exactly one recorded terminal can be acted on
    if len(loop["terminals"]) != 1:
        return REPORT_ONLY, "no_terminal" if not loop["terminals"] else "many_terminals"
    return CANDIDATE, "proven"


def decide(output: Mapping, record: Record, now: datetime) -> tuple[Verdict, ...]:
    """One verdict per row of the sweep's ``output``; candidates first, in the order to try them.

    ``now`` is the scan time. A candidate whose fresh check did not fail on the last tick comes
    first, then the oldest first request.
    """
    rows = output.get("rows")
    verdicts = []
    for row in rows if isinstance(rows, list) else ():
        if not isinstance(row, Mapping):
            continue
        verdict, reason = _judge(row, output.get("ask_coverage"), record, now)
        detail = row.get("detail")
        detail = detail if isinstance(detail, Mapping) else {}
        loop = detail.get("request_loop")
        loop = loop if isinstance(loop, Mapping) else {}
        sid, first = loop.get("session_id"), loop.get("first_request_at")
        known = isinstance(sid, str) and bool(sid) and _time(first) is not None
        dimensions = detail.get("dimensions")
        verdicts.append(
            Verdict(
                row_id=str(row.get("row_id")),
                verdict=verdict,
                reason=reason,
                key=incident_key(sid, first) if known else None,
                log_complete=loop.get("log_complete") is True,
                marked=known
                and isinstance(dimensions, Mapping)
                and dimensions.get("retry") == RETRY_HUNG,
                session_id=sid if known else None,
                first_request_at=first if known else None,
            )
        )

    def order(v: Verdict) -> tuple:
        if v.verdict != CANDIDATE:
            return (1, False, 0.0)
        return (0, v.key in record.failed, _time(v.first_request_at).timestamp())

    return tuple(sorted(verdicts, key=order))
