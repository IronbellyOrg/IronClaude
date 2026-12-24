"""Record how long one issue was worked on, privately, outside every checkout.

``superclaude estimate record-time <N>`` reads the timestamps (never the text) of this computer's saved Claude
Code sessions and the issue's public dates, and saves one owner-only file per issue under the user's state
folder. The file holds the lengths of the gaps between events, not totals: the reader applies the idle limits
its caller passes, so no limit is shipped. Nothing is written to GitHub or ClickUp.

Fields, coverage words and how to resolve a conflict: ``docs/reference/working-time-record.md``.
"""

from __future__ import annotations

import copy
import hashlib
import itertools
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

from superclaude.cli.engine import state
from superclaude.cli.estimate import (
    acquire,
    active_time,
    collect,
    records,
    survey,
    transcripts,
)

METHOD = "m1"  # the version of the measuring rule; a changed rule gets a new name
SCHEMA_VERSION = 1
FLOOR_S = (
    30 * 86400
)  # Claude Code deletes a session file 30 days after its last use by default
COMMIT_CAP = 250  # GitHub lists at most this many commits of a pull request
_ISSUE_KEY = re.compile(r"([a-z0-9_.-]+)/([a-z0-9_.-]+)#([1-9][0-9]*)")
_RECORD_KEYS = {
    "content_key",
    "host_scope",
    "coverage",
    "closed_at",
    "follow_up_left_out",
    "windows",
}
_WINDOW_KEYS = {
    "start",
    "end",
    "end_kind",
    "method",
    "seen_at",
    "coverage",
    "head_s",
    "tail_s",
    "gaps",
    "cut",
    "evidence",
}


class RecordError(Exception):
    """A named refusal or failure; ``cause`` is the token the command prints."""

    def __init__(self, cause, detail=""):
        super().__init__(detail or cause)
        self.cause = cause


@dataclass(frozen=True)
class Window:
    """One stretch of work, in whole seconds."""

    start: int | None  # the public start
    end: int
    end_kind: str  # "merge" or "close"
    low: int | None  # events count from here; None: no lower limit (first span)


@dataclass(frozen=True)
class Anchors:
    windows: tuple
    closed_at: int
    follow_up_left_out: bool = False


def windows(state_events, claim_at, pulls):
    """The windows that the public facts give an issue, or None while it is open.

    ``state_events`` is ``[("closed"|"reopened", second)]`` in time order. Each entry of ``pulls`` is a linked
    merged pull request: ``merged_at``, ``first_commit`` (or None), ``shared``, ``commits`` (ids) and
    ``merge_commit``.
    """
    spans, reopened, is_open = [], None, True
    for kind, at in state_events:
        if kind == "closed" and is_open:
            spans.append((reopened, at))
            is_open = False
        elif kind == "reopened" and not is_open:
            reopened, is_open = at, True
    if is_open:
        return None
    pulls = sorted(pulls, key=lambda p: (p["merged_at"], p["first_commit"] or 0))
    found, inside = [], set()
    for low, closed in spans:
        members = [
            (i, p)
            for i, p in enumerate(pulls)
            if p["merged_at"] <= closed and (low is None or p["merged_at"] >= low)
        ]
        inside.update(i for i, _ in members)
        start = low
        if low is None:  # first span: the earliest public fact not after its close
            starts = [claim_at] + [
                p["first_commit"] for _, p in members if not p["shared"]
            ]
            start = min(
                (s for s in starts if s is not None and s <= closed), default=None
            )
        merges = [
            p["merged_at"]
            for _, p in members
            if start is None or p["merged_at"] >= start
        ]
        end, kind = (max(merges), "merge") if merges else (closed, "close")
        found.append(Window(start, end, kind, low))
    left_out = False
    for i, pull in enumerate(pulls):
        if i in inside:
            continue
        earlier = {
            sha
            for other in pulls
            if other["merged_at"] < pull["merged_at"]
            for sha in (*other["commits"], other["merge_commit"])
            if sha
        }
        if earlier & set(pull["commits"]):
            continue  # a release merge repeats older work
        before = max((w.end for w in found if w.end <= pull["merged_at"]), default=None)
        first = pull["first_commit"]
        start = None if first is None else max(first, before or first)
        if (
            pull["shared"]
            or start is None
            or start >= pull["merged_at"]
            or len(pull["commits"]) >= COMMIT_CAP
        ):
            left_out = True
            continue
        found.append(Window(start, pull["merged_at"], "merge", before))
    closed_at = max(at for kind, at in state_events if kind == "closed")
    return Anchors(tuple(sorted(found, key=lambda w: w.end)), closed_at, left_out)


def _digest(interval, role):
    """A fingerprint of one interval; its session id is long and random, so it cannot be read back."""
    parts = [
        interval["prev_session_id"],
        active_time.whole(interval["start"]),
        interval["prev_type"],
        interval["next_session_id"],
        active_time.whole(interval["end"]),
        interval["next_type"],
        role,
    ]
    text = json.dumps(parts, separators=(",", ":"))
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def measure(own, others, window):
    """One stored window from this issue's intervals and, per session, its intervals on other issues.

    Only intervals with both ends between ``window.low`` and the end are used. A gap is cut when the session
    had left for another issue; otherwise it is kept whole, with no limit applied and no cause guessed.
    """

    def used(intervals):
        rows = [
            (active_time.whole(i["start"]), active_time.whole(i["end"]), i)
            for i in intervals
        ]
        return [
            r
            for r in rows
            if (window.low is None or r[0] >= window.low) and r[1] <= window.end
        ]

    mine = used(own)
    theirs = {session: used(found) for session, found in others.items()}
    low = float("-inf") if window.low is None else window.low
    events = active_time.event_stream([i for _, _, i in mine], low, window.end)
    gaps, cut = [], []
    for a, b in zip(events, events[1:]):
        length = b[0] - a[0]
        if not length:
            continue
        spanning = {i["session_id"] for s, e, i in mine if s <= a[0] and e >= b[0]}
        if (
            spanning
        ):  # kept when a session covering the gap did not work elsewhere in it
            left = all(
                any(s < b[0] and e > a[0] for s, e, _ in theirs.get(name, ()))
                for name in spanning
            )
        else:  # kept unless the session before the gap went to another issue
            left = any(s < b[0] and e >= a[0] for s, e, _ in theirs.get(a[1], ()))
        if left:
            cut.append(length)
        elif a[1] != b[1]:
            gaps.append([length, "cross"])
        else:
            reply = a[2] == "assistant" and b[2] == "user"
            gaps.append([length, "reply" if reply else "same"])
    evidence = {_digest(i, "own") for _, _, i in mine}
    if events:  # the other work the rule reads: lose it and the fingerprints change
        evidence |= {
            _digest(i, "other")
            for name in {i["session_id"] for _, _, i in mine}
            for _, e, i in theirs.get(name, ())
            if e >= events[0][0]
        }
    start = window.start
    return {
        "start": None if start is None else active_time.iso(start),
        "end": active_time.iso(window.end),
        "end_kind": window.end_kind,
        "method": METHOD,
        "head_s": events[0][0] - start if events and start is not None else None,
        "tail_s": window.end - events[-1][0] if events else None,
        "gaps": sorted(gaps),
        "cut": sorted(cut),
        "evidence": sorted(evidence),
    }


def _may_be_deleted(window):
    """Whether evidence of the window could have been deleted before it was first read."""
    if window["start"] is None:
        return True
    oldest = active_time.whole(window["start"]) + min(window["head_s"] or 0, 0)
    return active_time.whole(window["seen_at"]) - oldest >= FLOOR_S


def content_key(record):
    """The same evidence gives the same key, whenever it was read."""
    windows_ = [
        {k: v for k, v in w.items() if k not in ("seen_at", "coverage")}
        for w in record["windows"]
    ]
    body = {
        "issue": record["issue"],
        "closed_at": record["closed_at"],
        "follow_up_left_out": record["follow_up_left_out"],
        "windows": windows_,
    }
    text = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode()).hexdigest()


def _seal(record):
    """Set the coverage words and the key from the windows (in place)."""
    for window in record["windows"]:
        if window["tail_s"] is None:
            window["coverage"] = "unavailable"
        else:
            window["coverage"] = "partial" if _may_be_deleted(window) else "observed"
    marks = {w["coverage"] for w in record["windows"]}
    if marks == {"unavailable"}:
        record["coverage"] = "unavailable"
    elif marks == {"observed"} and not record["follow_up_left_out"]:
        record["coverage"] = "observed"
    else:
        record["coverage"] = "partial"
    record["content_key"] = content_key(record)
    return record


def covers(new, old):
    """Whether the new window holds all of the old one's evidence. Durations play no part."""
    return (
        all(new[k] == old[k] for k in ("start", "end", "end_kind"))
        and int(new["method"][1:]) >= int(old["method"][1:])
        and set(old["evidence"]) <= set(new["evidence"])
    )


def _place(window):
    """What makes two stored windows the same stretch of work."""
    return window["start"], window["end"], window["end_kind"]


def _overlap(a, b):
    """Whether two windows can hold the same time, so that adding them would count it twice."""

    def extent(w):
        end = active_time.whole(w["end"])
        if w["start"] is None:
            return float("-inf"), end
        return active_time.whole(w["start"]) + min(w["head_s"] or 0, 0), end

    (a_low, a_end), (b_low, b_end) = extent(a), extent(b)
    return a_low < b_end and b_low < a_end


def _merge(new, old):
    """One record with the better evidence of every window, or None when that cannot be proven."""
    fresh = {_place(w): w for w in new["windows"]}
    chosen = {key: dict(w) for key, w in fresh.items()}
    for stored in old["windows"]:
        window = fresh.get(_place(stored))
        if window is None:
            return None
        if covers(window, stored):
            if stored["evidence"]:  # seen_at says when evidence was first read
                chosen[_place(stored)]["seen_at"] = stored["seen_at"]
        elif covers(stored, window):
            chosen[_place(stored)] = dict(stored)
        else:
            return None
    # a wider saved window can hold the time of a follow-up found since: never add the two
    if any(_overlap(a, b) for a, b in itertools.combinations(chosen.values(), 2)):
        return None
    return _seal(
        {
            **new,  # the run's own left-out mark
            "closed_at": max(new["closed_at"], old["closed_at"]),
            "windows": sorted(chosen.values(), key=lambda w: w["end"]),
        }
    )


def store_path(issue, store_root=None, *, check_checkout=True):
    """The private file of ``owner/repo#N``; refuses a relative root and, for a writer, a checkout."""
    match = _ISSUE_KEY.fullmatch(issue)
    if not match or {".", ".."} & {match[1], match[2]}:
        raise ValueError(f"not an issue key: {issue!r}")
    if store_root is None:
        store_root = os.environ.get("XDG_STATE_HOME") or state.state_base()
    if not os.path.isabs(store_root):
        raise RecordError(
            "state_root_relative", f"the state folder {store_root} is relative"
        )
    folder = Path(store_root) / "superclaude" / "worktime" / match[1] / match[2]
    if check_checkout:
        _refuse_checkout(folder)
    return folder / f"{match[3]}.json"


def _refuse_checkout(folder):
    """Raise unless git says the folder's nearest existing parent is in no repository."""
    parent = os.path.realpath(folder)
    while not os.path.isdir(parent):
        parent = os.path.dirname(parent)
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in ("GIT_DIR", "GIT_WORK_TREE", "GIT_CEILING_DIRECTORIES")
    }
    try:
        proc = subprocess.run(
            ["git", "-C", parent, "rev-parse", "--is-inside-work-tree"],
            capture_output=True,
            text=True,
            env={**env, "LC_ALL": "C"},
            timeout=30,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        raise RecordError("state_root_in_checkout", f"cannot check {parent}") from exc
    if proc.returncode == 0 or "not a git repository" not in proc.stderr:
        raise RecordError(
            "state_root_in_checkout",
            f"{parent} is under version control; point XDG_STATE_HOME elsewhere",
        )


def _stored_record(record, issue):
    """A record read from a file, with its issue; raises when its shape or content is not ours."""
    if set(record) != _RECORD_KEYS or any(
        set(w) != _WINDOW_KEYS for w in record["windows"]
    ):
        raise ValueError("unknown fields")
    for window in record["windows"]:
        for stamp in (window["start"] or window["end"], window["seen_at"]):
            active_time.whole(stamp)
        int(window["method"][1:])
        sum(length for length, _ in window["gaps"])
        sum(window["cut"])
    active_time.whole(record["closed_at"])
    record = {**record, "issue": issue}
    # the key and the coverage words must be what these windows give
    if record["host_scope"] != "this_host" or _seal(copy.deepcopy(record)) != record:
        raise ValueError("the content does not match its key or coverage")
    return record


def _load(path, issue):
    """The stored records of ``issue``, or ``[]`` when it has no file. Never changes the file."""
    try:
        data = path.read_bytes()
    except FileNotFoundError:
        return []
    except OSError as exc:
        raise RecordError("store_unwritable", f"cannot read {path}") from exc
    try:
        document = json.loads(data)
        version = document["schema_version"]
        if type(version) is int and version > SCHEMA_VERSION:
            raise RecordError("store_newer_schema", f"{path} has schema {version}")
        if set(document) != {"schema_version", "issue", "state", "records"}:
            raise ValueError("unknown fields")
        records_ = [_stored_record(r, issue) for r in document["records"]]
        wanted = "ok" if len(records_) == 1 else "conflict"
        shape = (version, document["issue"], document["state"])
        if not records_ or shape != (SCHEMA_VERSION, issue, wanted):
            raise ValueError("not this issue's file")
    except (AttributeError, KeyError, TypeError, ValueError, IndexError) as exc:
        raise RecordError("store_damaged", f"{path} is damaged: {exc}") from exc
    return records_


def save(path, new):
    """Lock the issue, read, decide, write and read back; ``(status, records kept)``."""
    issue = new["issue"]
    try:
        with state.private_umask(), state.locked(path, f"{path.stem}.lock"):
            stored = _load(path, issue)
            status, kept = decide(stored, new)
            if kept != stored:
                document = {
                    "schema_version": SCHEMA_VERSION,
                    "issue": issue,
                    "state": "ok" if len(kept) == 1 else "conflict",
                    "records": [
                        {k: v for k, v in r.items() if k != "issue"} for r in kept
                    ],
                }
                state.write_atomic(path, document)
                if json.loads(path.read_bytes()) != document:
                    raise RecordError("store_unwritable", f"{path} did not read back")
    except state.LockTimeout as exc:
        raise RecordError("store_locked", str(exc)) from exc
    except (OSError, ValueError) as exc:
        raise RecordError("store_unwritable", f"cannot write {path}: {exc}") from exc
    return status, kept


def decide(stored, new):
    """``(status, records to keep)`` for a new record beside the stored ones."""
    if not stored:
        return "saved", [new]
    candidate = new
    left = sorted(stored, key=lambda r: r["content_key"])
    dropped = True
    while dropped:
        dropped = False
        for record in list(left):
            merged = _merge(candidate, record)
            if merged is not None:
                candidate, dropped = merged, True
                left.remove(record)
    after = sorted([candidate, *left], key=lambda r: r["content_key"])
    keys = [r["content_key"] for r in after]
    if len(stored) == 1 and not left:
        if new["content_key"] == stored[0]["content_key"]:
            return "already_saved", stored
        if candidate["content_key"] == stored[0]["content_key"]:
            return "kept", stored
    if not left:
        return "replaced", after
    unchanged = keys == sorted(r["content_key"] for r in stored)
    return "conflict", stored if unchanged else after


def build(issue, anchors, intervals, *, now):
    """One record of ``issue`` (``owner/repo#N``) from the scanned intervals of its repository."""
    own = [i for i in intervals if i["issue_key"] == issue]
    others = {}
    for i in intervals:
        if i["issue_key"] != issue:
            others.setdefault(i["session_id"], []).append(i)
    seen = active_time.iso(now)
    return _seal(
        {
            "issue": issue,  # kept in memory only: the file names it once, above its records
            "host_scope": "this_host",
            "closed_at": active_time.iso(anchors.closed_at),
            "follow_up_left_out": anchors.follow_up_left_out,
            "windows": [
                {**measure(own, others, w), "seen_at": seen} for w in anchors.windows
            ],
        }
    )


def _compare(found):
    """The windows that several computers' records give together: ``(windows, reasons)``."""
    sides = [{_place(w): w for w in record["windows"]} for record in found]
    chosen, reasons = [], []
    for key in sorted(set().union(*sides), key=lambda k: k[1]):
        holding = [side[key] for side in sides if key in side]
        # equal evidence on two sides: the one read before it could be deleted says more
        holding.sort(key=lambda w: w["coverage"] != "observed")
        best = next((w for w in holding if all(covers(w, o) for o in holding)), None)
        if best is None:
            reasons.append("hosts_not_reconciled")
            best = holding[0]
        for record, side in zip(found, sides):
            if key not in side:
                closed = active_time.whole(record["closed_at"])
                older = closed < active_time.whole(key[1]) and not any(
                    _overlap(best, other) for other in side.values()
                )
                reasons.append(
                    "other_store_is_older" if older else "hosts_not_reconciled"
                )
        chosen.append(best)
    return chosen, reasons


def _totals(windows_, limit, bound):
    """Active and waiting seconds at one idle limit; the two are never added."""
    gaps = [gap for w in windows_ for gap in w["gaps"]]
    cut = [length for w in windows_ for length in w["cut"]]
    active = sum(min(length, limit) for length, _ in gaps)
    out = {
        "limit_s": limit,
        "active_s": active,
        "gaps_over": sum(length > limit for length, _ in gaps) + len(cut),
    }
    if bound is None:
        out["waiting_s"] = sum(length for length, _ in gaps) + sum(cut) - active
        return out
    buckets = dict.fromkeys(
        ("downtime_s", "interruption_s", "human_wait_s", "other_idle_s"), 0
    )
    for length, kind in gaps:  # the buckets of active_time.measure
        if length <= limit:
            continue
        if kind == "cross":
            name = "downtime_s"
        elif length > bound:
            name = "interruption_s"
        else:
            name = "human_wait_s" if kind == "reply" else "other_idle_s"
        buckets[name] += length - limit
    return {**out, **buckets, "other_issue_s": sum(cut)}


def read_record(
    issue,
    store_root=None,
    *,
    limits,
    closed_at,
    interruption_bound=None,
    other_stores=(),
):
    """What the stored record of ``issue`` says at the caller's idle limits, and whether it is usable.

    Reads files only. ``closed_at`` is the issue's current closing time, or None when the caller has none.
    ``other_stores`` are roots of copies of other computers' stores.
    """
    limits = list(limits)
    bounds = [] if interruption_bound is None else [interruption_bound]
    if not limits or any(type(n) is not int or n <= 0 for n in limits + bounds):
        raise ValueError("limits are positive whole seconds")
    view = {
        "issue": issue,
        "usable": False,
        "reasons": [],
        "coverage": "unavailable",
        "host_scope": "compared_stores" if other_stores else "this_host",
        "closed_at": None,
        "limits": [],
        "records": [],
    }
    path = store_path(issue, store_root, check_checkout=False)
    try:
        stored = _load(path, issue)
    except RecordError as exc:
        newer = exc.cause == "store_newer_schema"
        view["reasons"] = ["schema_unknown" if newer else "damaged"]
        return view
    if not stored:
        view["reasons"] = ["no_record"]
        return view

    reasons = ["conflict"] if len(stored) > 1 else []
    found = list(stored)
    for root in other_stores:
        path = store_path(issue, root, check_checkout=False)
        try:
            other = _load(path, issue)
        except RecordError:
            reasons.append("hosts_not_reconciled")
            continue
        if not other:
            reasons.append("other_store_has_no_record")
        elif len(other) > 1:
            reasons.append("hosts_not_reconciled")
        found += other

    latest = max(found, key=lambda r: active_time.whole(r["closed_at"]))
    view["closed_at"] = latest["closed_at"]
    view["records"] = [{k: v for k, v in r.items() if k != "issue"} for r in found]
    if "conflict" in reasons:  # a person looks at the records; no window is chosen
        view["reasons"] = list(dict.fromkeys(reasons))
        view["coverage"] = "partial"
        return view

    chosen, compared = _compare(found)
    reasons += compared
    smallest = min(limits)
    marks = set()
    for window in chosen:
        mark = window["coverage"]
        if window["start"] is None:
            reasons.append("no_start")
        elif mark == "partial":
            reasons.append("evidence_may_be_deleted")
        if mark == "observed":
            seen = window["head_s"] <= smallest and window["tail_s"] <= smallest
            mark = "complete" if seen else "partial"
            if not seen:
                reasons.append("edge_not_seen")
        marks.add(mark)
    if any(r["follow_up_left_out"] for r in found):
        reasons.append("follow_up_left_out")
        marks.add("partial")
    if any(w["method"] != METHOD for w in chosen):
        reasons.append("method_changed")
    if closed_at is None:
        reasons.append("currency_not_checked")
    elif abs(active_time.whole(closed_at) - active_time.whole(view["closed_at"])) > 60:
        reasons.append("issue_changed")

    view["reasons"] = list(dict.fromkeys(reasons))
    if marks == {"complete"}:
        view["coverage"] = "complete"
    elif marks != {"unavailable"}:
        view["coverage"] = "partial"
    blocking = set(reasons) - {"other_store_has_no_record", "other_store_is_older"}
    view["usable"] = view["coverage"] == "complete" and not blocking
    if "hosts_not_reconciled" not in reasons:
        view["limits"] = [_totals(chosen, n, interruption_bound) for n in limits]
    return view


def join(view, rating):
    """``view`` with the caller's rating beside it; nothing is read, written or scored."""
    if rating is None:
        return dict(view)
    if not rating.get("definition_version") or "value" not in rating:
        raise ValueError("a rating has a definition_version and a value")
    return {
        **view,
        "rating": {k: rating[k] for k in ("definition_version", "value")},
    }


def read_anchors(gh, repo, number):
    """``(anchors, file bound)`` from read-only GitHub reads, or None while the issue is open."""
    events = collect._pages(gh, f"repos/{repo}/issues/{number}/timeline")
    changes = sorted(
        (
            (e["event"], e["created_at"])
            for e in events
            if e.get("event") in ("closed", "reopened")
        ),
        key=lambda c: active_time.whole(c[1]),
    )
    state_events = [(kind, active_time.whole(at)) for kind, at in changes]
    spans = windows(state_events, None, [])
    if spans is None:
        return None
    comments = collect._pages(gh, f"repos/{repo}/issues/{number}/comments")
    claim_at = min(
        (
            active_time.whole(c["created_at"])
            for c in comments
            if acquire.MARKER in (c.get("body") or "")
        ),
        default=None,
    )
    closed = collect._pages(gh, f"repos/{repo}/pulls", ("-f", "state=closed"))
    merged = {p["number"]: p for p in closed if p.get("merged_at")}
    referenced = collect._cross_referenced_pulls(repo, events)
    candidates = acquire.link_candidates(repo, [number], merged, {})[number]
    pulls = []
    for n in sorted(set(candidates) | (referenced & set(merged))):
        pr = merged[n]
        # a timeline link counts against whichever closing the merge came just before
        if not any(
            records.link_channels(number, repo, pr, at, referenced)
            for kind, at in changes
            if kind == "closed"
        ):
            continue
        commits = collect._pages(gh, f"repos/{repo}/pulls/{n}/commits")
        dates = [
            c["commit"]["author"]["date"]
            for c in commits
            if (c["commit"].get("author") or {}).get("date")
        ]
        merged_at = active_time.whole(pr["merged_at"])
        # outside every span ``windows`` leaves such a pull request out and says so
        if len(commits) >= COMMIT_CAP and any(
            (w.low is None or w.low <= merged_at) and merged_at <= w.end
            for w in spans.windows
        ):
            raise collect.CollectError(f"pull request {n}: its commit list is capped")
        pulls.append(
            {
                "merged_at": merged_at,
                "first_commit": min(map(active_time.whole, dates), default=None),
                "shared": bool(records._other_issue_numbers(pr, repo) - {number}),
                "commits": [c["sha"] for c in commits],
                "merge_commit": pr.get("merge_commit_sha"),
            }
        )
    # issues and pull requests share one number series: no work on N is older than this
    older = [active_time.whole(p["created_at"]) for p in closed if p["number"] < number]
    bound = max(older) - 86400 if older else None
    return windows(state_events, claim_at, pulls), bound


def _check_listable(projects):
    """Raise for a session folder that cannot be listed; ``Path.glob`` skips it without a word."""
    pending = [(projects, 0)]
    while pending:  # projects / project / session / subagents
        folder, depth = pending.pop()
        try:
            with os.scandir(folder) as entries:
                pending += [
                    (e.path, depth + 1)
                    for e in entries
                    if (depth < 2 or (depth == 2 and e.name == "subagents"))
                    and e.is_dir()
                ]
        except FileNotFoundError:  # a computer with no saved session
            continue


def link_recent(projects, since, folder):
    """Link the session files last written at or after ``since`` into ``folder``, at the same paths."""
    projects = Path(projects)
    _check_listable(projects)
    for path, _, _ in transcripts.transcript_files(projects):
        if since is not None and path.stat().st_mtime < since:
            continue
        target = Path(folder) / path.relative_to(projects)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.symlink_to(os.path.abspath(path))


def record(number, *, repo=None, gh=None, projects=None, store_root=None, now=None):
    """Read, measure and save the record of one issue: ``(status, cause, record)``.

    A failed or incomplete read saves nothing.
    """
    if repo is None:
        url = collect._run_git(["git", "remote", "get-url", "origin"])[1]
        repo = collect.parse_origin_url(url)
        if repo is None:
            return "failed", "no_origin", None
    issue = f"{repo}#{number}".lower()
    try:
        path = store_path(issue, store_root)
        gh = gh or survey.Gh(survey._run_gh, time.sleep, 1)
        try:
            found = read_anchors(gh, repo, number)
        except (
            collect.CollectError,
            survey.SurveyError,
            AttributeError,
            KeyError,
            TypeError,
            ValueError,
        ):
            return "failed", "read_failed", None
        if found is None:
            return "none", "issue_open", None
        anchors, since = found
        try:
            with tempfile.TemporaryDirectory() as folder:
                link_recent(
                    transcripts.PROJECTS if projects is None else projects,
                    since,
                    folder,
                )
                intervals = transcripts.scan(folder, [repo])[0]
            now = int(time.time()) if now is None else now
            new = build(issue, anchors, intervals, now=now)
        except (OSError, AttributeError, TypeError, ValueError):
            return "failed", "unreadable_session_file", None
        if new["coverage"] == "unavailable" and not _load(path, issue):
            return "none", "no_evidence", None
        status, kept = save(path, new)
    except RecordError as exc:
        # the reason names the file or the fix; standard output keeps the one RECORD line
        print(f"record-time: {exc}", file=sys.stderr)
        return "failed", exc.cause, None
    return status, None, new if status == "conflict" else kept[0]
