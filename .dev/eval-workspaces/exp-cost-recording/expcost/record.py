"""Reader of a package's task record: its lines and the tool calls that wrote them.

Returns ids, kinds and timestamps only, never text of a record line.
"""

import json
from collections import Counter
from datetime import datetime
from pathlib import Path

from expcost import sessions
from expcost.sessions import (
    RECORD_LINE_PATTERN,
    TOKEN_NAMES,
    UNKNOWN,
    record_lines,
    seconds_between,
)


class UnmatchedRecord(Exception):
    """A record line and the calls do not pair one to one. Names the task id, the kind and the short side."""

    def __init__(self, task_id, kind, side, reason):
        self.task_id, self.kind, self.side = task_id, kind, side
        label = "FINAL: " if kind == "final" else f"T{task_id} {kind}: " if kind else ""
        super().__init__(label + (reason if side is None else f"{side} side: {reason}"))


class OpenTask(Exception):
    """A task has a start line and neither a complete nor a blocked line."""

    def __init__(self, task_id):
        self.task_id = task_id
        super().__init__(f"T{task_id}: start line with no complete or blocked line")


class OverlappingTasks(Exception):
    """A task starts inside the span of another task."""

    def __init__(self, first, second):
        self.task_ids = (first, second)
        super().__init__(f"T{second} starts inside the span of T{first}")


def holds(start, end, instant):
    """Whether the span (start, end] holds an instant."""
    return start < instant <= end


def task_spans(matched, replies):
    """The tasks in start order with start, end and round ends, plus the package window, from the matched lines."""
    last_line = {reply["call_id"]: reply["last_ts"] for reply in replies}
    by_task = {}
    instants = []
    for line in matched:
        if line["reply_id"] not in last_line:
            raise UnmatchedRecord(line["task_id"], line["kind"], None, "the paired call's reply is not among the replies")
        instant = last_line[line["reply_id"]]
        instants.append(instant)
        if line["kind"] != "final":
            by_task.setdefault(line["task_id"], []).append((line["kind"], instant))
    tasks = []
    for task_id, lines in by_task.items():
        starts = [instant for kind, instant in lines if kind == "start"]
        if not starts:
            continue  # lines of a task this record never started change no span
        completes = [instant for kind, instant in lines if kind == "complete"]
        blocked = [instant for kind, instant in lines if kind == "blocked"]
        if not completes and not blocked:
            raise OpenTask(task_id)
        end = completes[0] if completes else blocked[-1]
        round_ends = sorted(instant for kind, instant in lines if kind in ("complete", "blocked") and instant <= end)
        tasks.append({"task_id": task_id, "start": starts[0], "end": end, "round_ends": round_ends})
    if not tasks:
        raise UnmatchedRecord("", "", None, "the record holds no task start line")
    tasks.sort(key=lambda task: task["start"])
    for first in tasks:
        for second in tasks:
            if first is not second and first["start"] <= second["start"] < first["end"]:
                raise OverlappingTasks(first["task_id"], second["task_id"])
    return {"tasks": tasks, "window": (tasks[0]["start"], max(instants))}


def parse_record(progress_path):
    """The lines of a task record in file order as (task id, kind); lines of other shapes are passed over."""
    with open(progress_path, encoding="utf-8") as handle:
        return [record_lines(line)[0] for line in handle if RECORD_LINE_PATTERN.match(line)]


def _takes_part(call, package_name):
    path = call["record_path"]
    return path == UNKNOWN or (path is not None and path.endswith("/" + package_name + "/progress.md"))


def match_record(record_lines, calls, package_name):
    """Pair every record line with exactly one call line; returns the record lines in file order with their call."""
    written = {}  # (task id, kind) -> [(time order, sure, call)]
    sure_lines = {}  # record path -> Counter of the lines sure calls wrote so far
    taking_part = [
        call for call in calls
        if _takes_part(call, package_name) and not (call["tool"] in ("Edit", "Write") and call["result"] == "error")
    ]
    for order, call in enumerate(sorted(taking_part, key=lambda call: call["ts"])):
        if call["removes_lines"]:
            raise UnmatchedRecord("", "", None, f"record line removed by call {call['tool_use_id']}")
        lines = Counter(call["record_lines"])
        sure = call["result"] == "ok"
        own = sure_lines.setdefault(call["record_path"], Counter())
        if call["whole_file"]:
            # A path that stays unknown may be this record, so its sure lines are not new in a whole-file write.
            earlier = own if call["record_path"] == UNKNOWN else own + sure_lines.get(UNKNOWN, Counter())
            lines = Counter({line: count - earlier[line] for line, count in lines.items() if count > earlier[line]})
        if sure:
            own.update(lines)
        for line, count in lines.items():
            written.setdefault(line, []).extend([(order, sure, call)] * count)
    wanted = Counter(record_lines)
    used = {}
    for line in [*wanted, *(line for line in written if line not in wanted)]:
        entries = written.get(line, [])
        sure = [entry for entry in entries if entry[1]]
        unsure = [entry for entry in entries if not entry[1]]
        if len(sure) > wanted[line]:
            raise UnmatchedRecord(*line, "call", "a call wrote a line the record does not hold")
        if len(sure) + len(unsure) < wanted[line]:
            raise UnmatchedRecord(*line, "record", "a record line no call wrote")
        used[line] = sorted(sure + unsure[:wanted[line] - len(sure)], key=lambda entry: entry[0])
    matched = []
    for task_id, kind in record_lines:
        call = used[(task_id, kind)].pop(0)[2]
        matched.append({
            "task_id": task_id, "kind": kind, "ts": call["ts"], "reply_id": call["reply_id"],
            "tool_use_id": call["tool_use_id"], "file": call["file"],
        })
    return matched


# The longest gap between two neighbouring events that still counts as working time, in seconds.
IDLE_CAP_S = 300


def _at(stamp):
    return datetime.fromisoformat(stamp.replace("Z", "+00:00"))


def _new_row(kind, task_id="", round_no="", review=""):
    return {
        "kind": kind, "task_id": task_id, "round": round_no, "review": review, "by_model": {},
        **dict.fromkeys(TOKEN_NAMES, 0), "replies": 0, "wall_s": 0.0, "work_s": 0.0, "events": [],
    }


def _add(row, reply):
    per_model = row["by_model"].setdefault(reply["served_model"], dict.fromkeys(TOKEN_NAMES, 0))
    for name in TOKEN_NAMES:
        per_model[name] += reply[name]
        row[name] += reply[name]
    row["replies"] += 1
    row["events"] += [reply["first_ts"], reply["last_ts"]]


def _finish(row, span=None):
    """Set the elapsed and working seconds of a row from its span (task, round) or its events."""
    events = sorted(_at(stamp) for stamp in row.pop("events"))
    gaps = (min((later - earlier).total_seconds(), IDLE_CAP_S) for earlier, later in zip(events, events[1:]))
    row["work_s"] = sum(gaps, 0.0)
    if span:
        row["wall_s"] = seconds_between(*span)
    elif len(events) >= 2:
        row["wall_s"] = (events[-1] - events[0]).total_seconds()
    return row


def _by_requested(reply_list):
    sums = {}
    for reply in reply_list:
        per_model = sums.setdefault(reply["requested_model"], dict.fromkeys(TOKEN_NAMES, 0))
        for name in TOKEN_NAMES:
            per_model[name] += reply[name]
    return sums


def _totals_check(session_path, own, with_helpers):
    """The last running total of a session file beside the sums of its replies, or None without a running total."""
    totals = sessions.running_totals(session_path)
    if not totals:
        return None
    zero = dict.fromkeys(TOKEN_NAMES, 0)
    sums = {"total": totals[-1]["by_model"], "main": _by_requested(own), "main_plus_helpers": _by_requested(with_helpers)}

    def filled(by_model):
        return {model: counts for model, counts in by_model.items() if counts != zero}

    match = next((name for name in ("main", "main_plus_helpers") if filled(sums[name]) == filled(sums["total"])), "none")
    models = sorted({model for by_model in sums.values() for model in by_model})
    return {
        "kind": "totals_check", "file": Path(session_path).name, "match": match,
        "by_model": {model: {name: sums[name].get(model, zero) for name in sums} for model in models},
    }


def _copy_rank(helper):
    """Sort key of the copies of one helper row: started before unlinked, a start in a main session before one in a helper file."""
    return helper["parent"] == "unlinked", helper["parent"] is not None, helper["start_reply_id"] or "", helper["parent"] or ""


def rows(package_dir, session_paths):
    """The rows of one package: per task, round and review, the work outside tasks, other work and the totals checks."""
    package_dir = Path(package_dir)
    own = {}  # reply id -> the helper id whose file holds it, or None for a main session file
    reply_lists, call_lists, helpers, checks = [], [], {}, []
    for session_path in session_paths:
        for helper in sessions.helper_calls(session_path):  # raises MissingHelper
            # A helper file can sit under several session files: the copy with a start call wins, whatever the order.
            helpers[helper["call_id"]] = min(helpers.get(helper["call_id"], helper), helper, key=_copy_rank)
        main = sessions.replies(session_path)
        reply_lists.append(main)
        call_lists.append(sessions.tool_calls(session_path))
        for reply in main:
            own[reply["call_id"]] = None
        of_session = [main]
        for helper_id, path in sessions.helper_files(session_path).items():
            of_helper = sessions.replies(path)
            of_session.append(of_helper)
            call_lists.append(sessions.tool_calls(path))
            for reply in of_helper:
                own.setdefault(reply["call_id"], helper_id)
        reply_lists += of_session[1:]
        checks.append(_totals_check(session_path, main, sessions.merge_replies(of_session)))
    merged = {reply["call_id"]: reply for reply in sessions.merge_replies(reply_lists)}
    calls = sessions.merge_calls(call_lists)
    matched = match_record(parse_record(package_dir / "progress.md"), calls, package_dir.name)
    spans = task_spans(matched, list(merged.values()))
    tasks, window = spans["tasks"], spans["window"]
    writers = {line["file"][len("agent-"):-len(".jsonl")] for line in matched if line["file"].startswith("agent-")}

    def instant_of(reply_id):
        if reply_id not in merged:
            raise sessions.UsageError(f"reply {reply_id} that starts a helper was not read")
        return merged[reply_id]["last_ts"]

    def anchor(helper_id):
        """The instant that places a whole helper: of its start reply, of the helper it follows, or of its first reply."""
        helper = helpers[helper_id]
        if helper["parent"] == "unlinked":
            first = min((reply for reply in merged.values() if own[reply["call_id"]] == helper_id),
                        key=lambda reply: reply["first_ts"], default=None)
            return first["last_ts"] if first else None
        if helper["parent"] is None or helper["parent"] in writers or helper_id in writers:
            return instant_of(helper["start_reply_id"])
        return anchor(helper["parent"])

    task_rows = {task["task_id"]: _new_row("task", task["task_id"]) for task in tasks}
    round_rows = {
        (task["task_id"], number): _new_row("round", task["task_id"], number)
        for task in tasks for number in range(1, len(task["round_ends"]) + 1)
    }
    outside, other = _new_row("outside"), _new_row("other")

    def place(instant):
        """(task id, round number) of the task whose span holds the instant, else `outside` or `other`."""
        for task in tasks:
            if holds(task["start"], task["end"], instant):
                edges = [task["start"], *task["round_ends"]]
                return task["task_id"], next(n for n in range(1, len(edges)) if holds(edges[n - 1], edges[n], instant))
        return "outside" if holds(*window, instant) else "other"

    for reply_id, reply in merged.items():
        helper_id = own[reply_id]
        instant = reply["last_ts"] if helper_id is None or helper_id in writers else anchor(helper_id)
        where = place(instant)
        if where == "outside":
            _add(outside, reply)
        elif where == "other":
            _add(other, reply)
        else:
            _add(task_rows[where[0]], reply)
            _add(round_rows[where], reply)

    def in_review(helper_id):
        parent = helpers[helper_id]["parent"]
        return parent in helpers and (helpers[parent]["is_review"] or in_review(parent))

    def under(helper_id, top):
        return helper_id == top or (helpers[helper_id]["parent"] in helpers and under(helpers[helper_id]["parent"], top))

    reviews = sorted(
        (instant_of(helper["start_reply_id"]), helper_id) for helper_id, helper in helpers.items()
        if helper["is_review"] and not in_review(helper_id) and holds(*window, instant_of(helper["start_reply_id"]))
    )
    review_rows = []
    for number, (_, top) in enumerate(reviews, 1):
        where = place(anchor(top))
        review = _new_row("review", *(where if isinstance(where, tuple) else ("", "")), number)
        for reply_id, reply in merged.items():
            if own[reply_id] is not None and under(own[reply_id], top):
                _add(review, reply)
        review_rows.append(_finish(review))

    result = []
    for task in tasks:
        result.append(_finish(task_rows[task["task_id"]], (task["start"], task["end"])))
        edges = [task["start"], *task["round_ends"]]
        for number in range(1, len(edges)):
            result.append(_finish(round_rows[task["task_id"], number], (edges[number - 1], edges[number])))
    result += [*review_rows, _finish(outside), _finish(other), *(check for check in checks if check)]

    # Work of a separate model client is in no session file, so a package with such a start is incomplete.
    starts = []
    for call in calls:
        if not call["starts_client"]:
            continue
        instant = merged[call["reply_id"]]["last_ts"] if call["reply_id"] in merged else call["ts"]
        helper_id = call["file"][len("agent-"):-len(".jsonl")] if call["file"].startswith("agent-") else None
        whole = helper_id in helpers and helper_id not in writers and anchor(helper_id) is not None
        if holds(*window, instant) or (whole and place(anchor(helper_id)) != "other"):
            where = place(instant)
            starts.append({"ts": call["ts"], "task_id": where[0] if isinstance(where, tuple) else ""})
    if starts:
        result.append({"kind": "client_starts", "calls": sorted(starts, key=lambda start: start["ts"])})
    for row in result:
        row["incomplete"] = bool(starts)
    return result


def write_rows(rows, out_path):
    """Write one JSON object per line; the keys keep the fixed order the rows were built in."""
    with open(out_path, "w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row) + "\n")
