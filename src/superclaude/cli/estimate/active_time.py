"""Resolve each record's start and compute active working time and overhead from attributed intervals.

Everything is computed in whole seconds (an event time is floored to its second) and printed as hours with six
decimals, so the identity below holds exactly in seconds (an hour value rounded to six decimals is within 0.004 s
of its seconds; compare in whole seconds, never in rounded hours).

For a record with ``active_coverage`` ``complete``, at each idle threshold T, over the sorted event stream of the
union of all sessions between the resolved start and the end:

- ``union_hours``: the sum over consecutive events of ``min(gap, T)``;
- ``summed_hours``: the same over each session's own intervals, added up (agent-hours; overlap counts twice);
- the excess ``max(gap - T, 0)`` goes to exactly one bucket: ``downtime`` when the two events belong to different
  sessions; else ``interruption`` when the gap is longer than the interruption bound B (policy A-4); else
  ``human_wait`` when the earlier event has type ``assistant`` and the later ``user``; else ``other_idle``;
- ``event_span_hours`` (same for every T) = last event minus first event, and always equals
  union + human_wait + interruption + downtime + other_idle.

UNVERIFIED: a ``user`` line can also be a tool result, so a long wait for a tool counts as a human wait (message
content may not be read). When sessions overlap, a gap in one session that holds an event of another session is a
gap between sessions (downtime), so downtime can be overstated and human wait understated for such records.

Coverage is judged at the smallest idle threshold of the policy: ``complete`` when the first attributed event is
within T of the start and the last within T of the end; ``partial`` when some attributed event lies in the window;
``unavailable`` when none does (or the end is unknown). Partial or unavailable leaves every active and overhead
field null; nothing is substituted.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

from superclaude.cli.estimate import adapters, records

BUCKETS = ("human_wait", "interruption", "downtime", "other_idle")
TRANSCRIPT_START = "first_attributed_transcript_event"


def whole(text):
    """Seconds since the epoch of an ISO timestamp, floored to the second."""
    return int(adapters.seconds(text))


def iso(sec):
    return datetime.fromtimestamp(sec, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def hours(sec):
    return (Decimal(sec) / Decimal(3600)).quantize(Decimal("0.000001"))


def to_seconds(value):
    """Whole seconds of an hours value (a Decimal with six decimals); the way identities are compared."""
    return int((Decimal(value) * 3600).to_integral_value())


def load_intervals(path):
    """Group the interval file (jsonl) by issue key."""
    by_issue = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            by_issue.setdefault(row["issue_key"], []).append(row)
    return by_issue


def event_stream(intervals, start, end):
    """Events (second, session, type) of the intervals that fall in [start, end], in real order.

    De-duplicated and ordered by the full timestamp, so two events of one second
    keep their order; the returned time is the whole second.
    """
    events = set()
    for i in intervals:
        for edge, side in (("start", "prev"), ("end", "next")):
            events.add(
                (
                    adapters.seconds(i[edge]),
                    i[f"{side}_session_id"],
                    i[f"{side}_type"],
                )
            )
    ordered = sorted(events, key=lambda e: (e[0], str(e[1]), str(e[2])))
    return [(int(t), s, k) for t, s, k in ordered if start <= int(t) <= end]


def coverage_of(events, start, end, smallest):
    if not events:
        return "unavailable"
    return (
        "complete"
        if events[0][0] - start <= smallest and end - events[-1][0] <= smallest
        else "partial"
    )


def measure(intervals, start, end, thresholds, bound):
    """Active hours and overhead buckets of a complete record, one entry per threshold."""
    events = event_stream(intervals, start, end)
    own = [
        (whole(i["start"]), whole(i["end"]))
        for i in intervals
        if start <= whole(i["start"]) and whole(i["end"]) <= end
    ]
    out = {"active": [], **{b: [] for b in BUCKETS}}
    for cap in thresholds:
        union = sum(min(b[0] - a[0], cap) for a, b in zip(events, events[1:]))
        summed = sum(min(e - s, cap) for s, e in own)
        sums = dict.fromkeys(BUCKETS, 0)
        for a, b in zip(events, events[1:]):
            excess = max(b[0] - a[0] - cap, 0)
            if not excess:
                continue
            gap = b[0] - a[0]
            if a[1] != b[1]:
                sums["downtime"] += excess
            elif gap > bound:
                sums["interruption"] += excess
            elif a[2] == "assistant" and b[2] == "user":
                sums["human_wait"] += excess
            else:
                sums["other_idle"] += excess
        out["active"].append(
            {
                "idle_seconds": cap,
                "union_hours": hours(union),
                "summed_hours": hours(summed),
            }
        )
        for b in BUCKETS:
            out[b].append({"idle_seconds": cap, "hours": hours(sums[b])})
    span = events[-1][0] - events[0][0] if events else 0
    return out, hours(span)


def apply(record, intervals, policy):
    """Resolve the final start and fill the active-time fields of one record (in place)."""
    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
    bound = policy["interruption_bound_seconds"]["illustration"]
    flags = {
        f
        for f in record["quality_flags"]
        if f not in ("pre-claim", "start=first-commit", "start=transcript")
    }
    first = min((whole(i["start"]) for i in intervals), default=None)
    if first is not None and first < whole(record["start_at"]):
        record["start_at"], record["start_kind"] = iso(first), TRANSCRIPT_START
    if whole(record["start_at"]) < whole(record["claim_created_at"]):
        flags.add("pre-claim")
    if record["start_kind"] == "first_commit_of_linked_pull_request":
        flags.add("start=first-commit")
    if record["start_kind"] == TRANSCRIPT_START:
        flags.add("start=transcript")
    end = record["end_at"]
    record["elapsed_hours"] = (
        records.hours_between(record["start_at"], end) if end else None
    )
    null_list = [
        {"idle_seconds": T, "union_hours": None, "summed_hours": None}
        for T in thresholds
    ]
    null_buckets = [{"idle_seconds": T, "hours": None} for T in thresholds]
    result = {
        "active_hours_by_threshold": null_list,
        "event_span_hours": None,
        **{f"{b}_hours_by_threshold": null_buckets for b in BUCKETS},
    }
    coverage = "unavailable"
    if end is not None:
        s, e = whole(record["start_at"]), whole(end)
        coverage = (
            coverage_of(event_stream(intervals, s, e), s, e, min(thresholds))
            if e >= s
            else "unavailable"
        )
        if coverage == "complete":
            measured, span = measure(intervals, s, e, thresholds, bound)
            result = {
                "active_hours_by_threshold": measured["active"],
                "event_span_hours": span,
                **{f"{b}_hours_by_threshold": measured[b] for b in BUCKETS},
            }
    record.update(result)
    record["active_coverage"] = coverage
    record["quality_flags"] = sorted(flags)
    return record
