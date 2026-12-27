"""One saved pull request into one time-ordered event list per commit (plan.md, Terms)."""

import json
import re

from superclaude.pr_submit import DetectionContract
from superclaude.pr_submit.reviewers import (
    _CODEX_MARKER,
    REVIEWERS,
    codex_security_review,
    codex_severity_hint,
    parse_codex_priority,
    retrigger_phrase,
    reviewer_identities,
)
from superclaude.pr_submit.severity_router import finding_from_comment, remap_severity

# The shipped contract, never a local override: the replay must not depend on a machine.
CONTRACT = DetectionContract.load()
OTHER_BOTS = {"greptile-apps", "github-actions"}
_CLEAN = re.compile(
    r"Didn't find any major issues.*?Reviewed commit:\*\*\s*`(\w{7,40})`", re.S
)
_ORDER = (
    "push check review_started review_answered security_answered "
    "activity bot_comment reply merged"
).split()
_UNRECOVERABLE = "completion time of an edited comment cannot be recovered"


def login(node: dict) -> str:
    return ((node.get("author") or {}).get("login") or "").removesuffix("[bot]")


def who(node: dict) -> str | None:
    for reviewer in REVIEWERS:
        names = reviewer_identities(CONTRACT, reviewer)
        if login(node) in {name.removesuffix("[bot]") for name in names}:
            return reviewer
    return None


def is_bot(node: dict) -> bool:
    return who(node) is not None or login(node) in OTHER_BOTS


def event(ident, at, kind, head, reviewer=None, severity=None, **data) -> dict:
    return {
        "id": f"{ident}:{kind}",
        "at": at,
        "kind": kind,
        "reviewer": reviewer,
        "head": head,
        "severity": severity,
        "data": data,
    }


def runs_of(commit: dict) -> list[dict]:
    """Check runs of one commit, Greptile's left out."""
    found = []
    for suite in commit["checkSuites"]["nodes"]:
        app = (suite.get("app") or {}).get("slug") or ""
        if app != "greptile-apps":
            found += [{**run, "app": app} for run in suite["checkRuns"]["nodes"]]
    return found


def push_times(pull: dict) -> dict[str, str]:
    """Head commits and when each was pushed: the force push, else the first check."""
    times = {}
    for oid, commit in pull["checks"].items():
        starts = [r["startedAt"] for r in runs_of(commit) if r.get("startedAt")]
        if starts:
            times[oid] = min(starts)
    for moved in pull["timelineItems"]["nodes"]:
        forced = moved.get("__typename") == "HeadRefForcePushedEvent"
        if forced and moved.get("afterCommit"):
            times[moved["afterCommit"]["oid"]] = moved["createdAt"]
    return times


def edits_of(comment: dict) -> list[dict]:
    return sorted(comment["userContentEdits"]["nodes"], key=lambda e: e["editedAt"])


def first_shown(comment: dict, shows) -> str | None:
    """When the comment first said it: its first saved edit that shows it.

    A comment never edited takes its creation time. None means edited, but no
    saved edit shows it, so the time cannot be recovered.
    """
    edits = edits_of(comment)
    if not edits:
        return comment["createdAt"]
    return next((e["editedAt"] for e in edits if shows(e.get("diff") or "")), None)


def code_state(body: str) -> tuple[str, str] | None:
    """(status, commit) of the code review in Codex's summary marker.

    The live parser is not used: it wants ``has_any_findings`` true or false, and
    that field is null while a review runs.
    """
    found = _CODEX_MARKER.search(body or "")
    try:
        review = json.loads(found[1])["code_review"]
        return review["status"], review["commit_sha"]
    except (TypeError, ValueError, KeyError):
        return None


def summary_events(comment: dict, oid: str, current) -> tuple[list[dict], str | None]:
    """A start or an answer each time the code review turns to running or completed."""
    found, previous = [], None
    history = edits_of(comment) or [
        {
            "id": comment["id"],
            "editedAt": comment["createdAt"],
            "diff": comment["body"],
        }
    ]
    for edit in history:
        state = code_state(edit.get("diff"))
        if state is None or state == previous:
            continue
        previous = state
        at = edit["editedAt"]
        if state == ("running", oid) and current(at):
            found.append(event(edit["id"], at, "review_started", oid, "codex"))
        if state == ("completed", oid):
            found.append(event(edit["id"], at, "review_answered", oid, "codex"))
    answered = any(e["kind"] == "review_answered" for e in found)
    lost = code_state(comment["body"]) == ("completed", oid) and not answered
    return found, _UNRECOVERABLE if lost else None


def security_done(comment: dict, body: str, oid: str) -> bool:
    payload = {"comments": [{"author": comment.get("author"), "body": body}]}
    return codex_security_review(payload, CONTRACT, current_head_sha=oid) == "answered"


def clean_summary(body: str, oid: str) -> bool:
    found = _CLEAN.search(body)
    return bool(found) and oid.startswith(found[1])


def finding_of(root: dict, reviewer: str) -> tuple[str, bool]:
    """(severity, whether a label said so). A missing label counts as Medium."""
    raw = {**root, "reviewer": reviewer}
    if reviewer == "codex":
        priority = parse_codex_priority(root["body"])
        raw["severity_hint"] = codex_severity_hint(priority)
    try:
        finding = finding_from_comment(raw)
    except ValueError:
        return "Medium", False
    severity = remap_severity(finding).remapped_severity.name.title()
    return severity, bool(finding.severity_hint)


def thread_events(pull: dict) -> list[dict]:
    """Every reviewer thread root and every non-bot reply to one, whatever its commit."""
    out = []
    for thread in pull["reviewThreads"]["nodes"]:
        comments = thread["comments"]["nodes"]
        if not comments or who(comments[0]) is None:
            continue
        root, reviewer = comments[0], who(comments[0])
        severity, explicit = finding_of(root, reviewer)
        commit = (root.get("originalCommit") or {}).get("oid")
        number = root["databaseId"]
        out.append(
            event(
                root["id"],
                root["createdAt"],
                "bot_comment",
                commit,
                reviewer,
                severity,
                explicit=explicit,
                root=number,
            )
        )
        out += [
            event(c["id"], c["createdAt"], "reply", commit, root=number)
            for c in comments[1:]
            if not is_bot(c)
        ]
    return out


def activity(pull: dict) -> list[dict]:
    """Anything a reviewer posted: today's wait treats a silent reviewer differently."""
    posted = [(c, c["createdAt"]) for c in pull["comments"]["nodes"]]
    posted += [(r, r["submittedAt"]) for r in pull["reviews"]["nodes"]]
    for thread in pull["reviewThreads"]["nodes"]:
        posted += [(c, c["createdAt"]) for c in thread["comments"]["nodes"]]
    return [
        event(node["id"], at, "activity", None, who(node))
        for node, at in posted
        if who(node) and at
    ]


def comment_events(pull: dict, oid: str, current) -> tuple[list[dict], str | None]:
    """Triggers, Codex acknowledgements and Codex answers found in comments."""
    found, excluded = [], None
    phrases = {
        "augment": {p.lower() for p in CONTRACT.accepted_trigger_phrases},
        "codex": {retrigger_phrase(CONTRACT, "codex").lower()},
    }
    for comment in pull["comments"]["nodes"]:
        ident, created = comment["id"], comment["createdAt"]
        first = comment["body"].strip().lower().split("\n")[0].strip()
        for reviewer, words in phrases.items():
            if first in words and not is_bot(comment) and current(created):
                found.append(event(ident, created, "review_started", oid, reviewer))
        if who(comment) != "codex":
            continue
        said, lost = summary_events(comment, oid, current)
        found += said
        excluded = excluded or lost
        bodies = [comment["body"]]
        bodies += [e.get("diff") or "" for e in edits_of(comment)]
        for kind, shows in (
            ("review_answered", lambda b: clean_summary(b, oid)),
            ("security_answered", lambda b, c=comment: security_done(c, b, oid)),
        ):
            if not any(shows(body) for body in bodies):
                continue
            at = first_shown(comment, shows)
            if at is None:
                excluded = _UNRECOVERABLE
            else:
                found.append(event(ident, at, kind, oid, "codex"))
    return found, excluded


def automatic_starts(pull: dict, oid: str, pushed: str, found: list) -> list[dict]:
    """A review that names the commit but was never asked for started by itself."""
    added = []
    for reviewer in REVIEWERS:
        mine = [e for e in found if e["reviewer"] == reviewer]
        answers = sorted(e["at"] for e in mine if e["kind"] == "review_answered")
        asked = [e["at"] for e in mine if e["kind"] == "review_started"]
        # A request made after the first answer did not start that review.
        if not answers or (asked and min(asked) <= answers[0]):
            continue
        ready = [
            item["createdAt"]
            for item in pull["timelineItems"]["nodes"]
            if item.get("__typename") == "ReadyForReviewEvent"
            and item["createdAt"] <= answers[0]
        ]
        at = max([pushed, pull["createdAt"], *ready])
        ident = f"auto-{reviewer}-{oid}"
        added.append(event(ident, at, "review_started", oid, reviewer))
    return added


def commit_record(pull: dict, oid: str, pushed: str, end: str | None) -> dict:
    found = [event(f"push-{oid}", pushed, "push", oid)]
    for run in runs_of(pull["checks"].get(oid, {"checkSuites": {"nodes": []}})):
        fields = ("app", "name", "startedAt", "completedAt", "conclusion")
        at = run.get("completedAt") or run.get("startedAt") or pushed
        data = {field: run.get(field) for field in fields}
        found.append(event(run["id"], at, "check", oid, **data))
    said, excluded = comment_events(
        pull, oid, lambda at: pushed <= at and (end is None or at < end)
    )
    found += said
    for review in pull["reviews"]["nodes"]:
        commit = (review.get("commit") or {}).get("oid")
        at = review.get("submittedAt")
        security = "Codex Security Review" in (review.get("body") or "")
        if who(review) and commit == oid and at and not security:
            found.append(event(review["id"], at, "review_answered", oid, who(review)))
    found += automatic_starts(pull, oid, pushed, found)
    found += thread_events(pull) + activity(pull)
    found.append(event(pull["id"], pull["mergedAt"], "merged", oid))
    found.sort(key=lambda e: (e["at"], _ORDER.index(e["kind"]), e["id"]))
    return {
        "events": found,
        "excluded": excluded,
        "next_push": end,
        "number": pull["number"],
        "head": oid,
    }


def commits(pull: dict) -> dict:
    times = push_times(pull)
    ordered = sorted(times, key=lambda oid: (times[oid], oid))
    out = {}
    for index, oid in enumerate(ordered):
        later = [times[o] for o in ordered[index + 1 :] if times[o] > times[oid]]
        out[oid] = commit_record(pull, oid, times[oid], later[0] if later else None)
    return out
