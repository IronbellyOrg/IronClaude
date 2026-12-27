"""Replay today's release behaviour (A) and apply the early stop (plan.md).

replay.py RAW --out DIR --window-end DAY --collected-at TIME --unread FILE [--sample]
"""

import argparse
import hashlib
import json
import sys
import time
from datetime import date, datetime, timedelta
from pathlib import Path

import events
import manifest

from superclaude.pr_submit.merge_guard import (
    FinalEvidence,
    GuardRead,
    final_release_decision,
    fold_draft_guard,
)
from superclaude.pr_submit.reviewers import WAIT_ABSENT, codex_wait_outcome

HERE = Path(__file__).parent
HASHED = ("plan.md", "events.py", "replay.py")
WAIT = timedelta(seconds=600)  # A's code-review wait and its security wait
SILENCE = 300  # a silent Codex, as the live wait has it
B_LIMIT = timedelta(seconds=1200)
DAY = timedelta(hours=24)
MEDIUM = ("Critical", "High", "Medium")
GREEN = ("SUCCESS", "NEUTRAL", "SKIPPED")
PASS_LINES = (
    "B's wrong readies at most half of A's and at least 5 fewer",
    "no wrong ready by B where A was right",
    "at most 2 of 40 held back wrongly",
    "median added wait at most 10 minutes",
    "no commit held without end",
    "report check agrees with readers on at least 19 of 20",
    "report check accepts no unfinished report",
)


def ts(text: str) -> datetime:
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def iso(moment: datetime) -> str:
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


def release(head: str, unanswered: int, security: str):
    """The real release function, fed a held draft this run owns, and an open read."""
    base = {"run_id": "replay", "cycle_id": "run", "to": "draft", "pr_number": 1}
    base["idempotency_key"] = "guard:replay:run:draft:a1"
    guard = fold_draft_guard(
        [
            {
                "event_type": "draft_guard_requested",
                **base,
                "purpose": "created_draft",
                "original_is_draft": False,
                "timeline_baseline": 0,
                "expected_head": head,
            },
            {
                "event_type": "draft_guard_settled",
                **base,
                "outcome": "confirmed",
                "changed": False,
                "cause": "created_draft",
            },
        ]
    )
    read = GuardRead(
        ok=True,
        state="OPEN",
        is_draft=True,
        head_sha=head,
        auto_merge_armed=False,
        transitions=0,
        complete=True,
    )
    evidence = FinalEvidence(
        reviews_unanswered=unanswered,
        rereview_pending=False,
        threads_blocking=0,
        threads_unanswered=0,
        pushes_unconfirmed=0,
        security_review=security,
        ci_green_sha=head,
        ci_vacuous=False,
    )
    return final_release_decision(
        mode="draft", ordinal=3, guard=guard, read=read, evidence=evidence
    ).action


def green_at(found: list) -> datetime | None:
    """When every check run the commit ever gets has finished, the latest ones passing.

    Unlike ``superclaude.pr_submit.ci``, which reads gh's pass, fail, pending and
    cancel buckets and takes an empty list as clean unless checks are expected, an
    empty list is never green here. Neutral and skipped pass, as gh buckets them.
    """
    runs = [e["data"] for e in found if e["kind"] == "check"]
    if not runs or not all(r["completedAt"] for r in runs):
        return None
    latest = {}
    for run in sorted(runs, key=lambda r: r["startedAt"] or ""):
        latest[run["app"], run["name"]] = run
    if any(r["conclusion"] not in GREEN for r in latest.values()):
        return None
    return max(ts(r["completedAt"]) for r in runs)


def threads_of(found: list) -> list[tuple[datetime, datetime | None]]:
    """(root time, first reply time) of every reviewer thread."""
    replies = {}
    for e in found:
        if e["kind"] == "reply":
            replies.setdefault(e["data"]["root"], ts(e["at"]))
    return [
        (ts(e["at"]), replies.get(e["data"]["root"]))
        for e in found
        if e["kind"] == "bot_comment"
    ]


def replied_from(moment: datetime, threads: list, strict: bool) -> datetime | None:
    """First moment from ``moment`` on with no unreplied root posted by then."""
    while True:
        open_then = [
            reply
            for root, reply in threads
            if (root < moment if strict else root <= moment)
            and (reply is None or reply > moment)
        ]
        if not open_then:
            return moment
        if None in open_then:
            return None
        moment = max(open_then)


def waits(found: list, pushed: datetime) -> dict:
    """Per started reviewer: latest visible start, answer, and when A stops waiting."""
    out = {}
    for reviewer in ("augment", "codex"):
        mine = [e for e in found if e["reviewer"] == reviewer]
        starts = sorted(ts(e["at"]) for e in mine if e["kind"] == "review_started")
        answers = [ts(e["at"]) for e in mine if e["kind"] == "review_answered"]
        answer = min((a for a in answers if a >= pushed), default=None)
        in_time = answer is not None and answer <= pushed + WAIT
        # A request made after the wait had ended started nothing A could see,
        # unless the reviewer had already answered within that wait.
        if not starts or (starts[0] > pushed + WAIT and not in_time):
            continue
        latest, end = pushed, pushed + WAIT
        for start in starts:
            if start <= end:
                latest, end = max(latest, start), max(end, start + WAIT)
        if answer is not None:
            end = min(end, answer)
        out[reviewer] = {"start": latest, "answer": answer, "end": end}
    codex = out.get("codex")
    if codex:
        augment = out.get("augment")
        # A silent Codex is recorded absent when Augment settles or at the silence
        # deadline, whichever comes first, and stays absent.
        deadline = pushed + timedelta(seconds=SILENCE)
        settled = min(augment["end"], deadline) if augment else deadline
        # The live wait counts anything Codex posted on the pull request by then.
        active = any(
            e["kind"] == "activity"
            and e["reviewer"] == "codex"
            and ts(e["at"]) <= settled
            for e in found
        )
        outcome = codex_wait_outcome(
            "polling",
            active=active,
            elapsed=int((settled - pushed).total_seconds()),
            timeout=int(WAIT.total_seconds()),
            silence_timeout=SILENCE,
            other_settled=augment is not None and augment["end"] <= deadline,
        )
        # An answer that comes after that moment cannot lengthen the wait.
        silent = codex["answer"] is None or codex["answer"] > settled
        if outcome == WAIT_ABSENT and silent:
            codex["end"] = min(codex["end"], settled)
    return out


def unanswered_at(found: list, pushed: datetime, ready: datetime) -> dict:
    """Reviews started by the ready moment with no answer by then: latest start each.

    Wider than ``waits``: a review asked for after the wait had ended is not waited
    on, but it is still running when the pull request is marked ready.
    """
    out = {}
    for reviewer in ("augment", "codex"):
        seen = [
            (e["kind"], ts(e["at"]))
            for e in found
            if e["reviewer"] == reviewer and pushed <= ts(e["at"]) <= ready
        ]
        starts = [at for kind, at in seen if kind == "review_started"]
        answers = [at for kind, at in seen if kind == "review_answered"]
        # One answer covers the requests before it, not one made after it.
        if starts and (not answers or max(starts) > max(answers)):
            out[reviewer] = max(starts)
    return out


def replay(record: dict, window_end: str) -> dict:
    found = record["events"]
    result = {"eligible": False, "reason": None, "g": None, "w": None, "tA": None}
    result |= {"a_says": False, "unanswered": {}}

    def stop(reason):
        return result | {"reason": reason}

    if record["excluded"]:
        return stop(record["excluded"])
    merged = next(ts(e["at"]) for e in found if e["kind"] == "merged")
    end = date.fromisoformat(window_end)
    if not end - timedelta(days=55) <= merged.date() <= end:
        return stop("outside the window")
    pushed = next(ts(e["at"]) for e in found if e["kind"] == "push")
    next_push = ts(record["next_push"]) if record["next_push"] else None
    green = green_at(found)
    if green is None:
        return stop("not green")
    threads = threads_of(found)
    g = replied_from(green, threads, strict=False)
    if g is None:
        return stop("a bot thread never got a reply")
    if next_push and g >= next_push:
        return stop("not green and replied before the next push")
    started = waits(found, pushed)
    w = max((s["end"] for s in started.values()), default=pushed)
    completed = [s for s in started.values() if s["answer"] and s["answer"] <= s["end"]]
    active = any(e["kind"] == "activity" and ts(e["at"]) <= w for e in found)
    if started and not completed and active:
        return stop("held")
    ready = max(g, w)
    answers = [ts(e["at"]) for e in found if e["kind"] == "security_answered"]
    security = min(answers, default=None)
    if security is None or security > ready:
        ready = min(security, ready + WAIT) if security else ready + WAIT
    ready = replied_from(ready, threads, strict=True)
    if ready is None:
        return stop("a bot thread never got a reply")
    unanswered = unanswered_at(found, pushed, ready)
    result |= {"g": iso(g), "w": iso(w), "tA": iso(ready)}
    result["unanswered"] = {name: iso(start) for name, start in unanswered.items()}
    if ready >= merged or (next_push and ready >= next_push):
        return stop("dropped")
    answered = "answered" if security and security <= ready else "unobservable"
    action = release(record["head"], len(unanswered), answered)
    result |= {"eligible": True, "a_says": action.name == "RELEASE"}
    return result


def late_findings(record: dict, result: dict) -> list[dict]:
    """Medium or higher roots on this commit, within a day after tA, from a silent one."""
    ready = ts(result["tA"])
    return [
        e
        for e in record["events"]
        if e["kind"] == "bot_comment"
        and e["head"] == record["head"]
        and e["reviewer"] in result["unanswered"]
        and e["severity"] in MEDIUM
        and ready < ts(e["at"]) <= ready + DAY
    ]


def count(pulls: list, window_end: str, collected_at: str) -> dict:
    counted, left_out = [], {}
    info = dict.fromkeys(
        ("explicit_label", "b_could_catch", "post_ready_window", "merged_first"), 0
    )
    commits_seen = {}
    dropped = 0
    collected = ts(collected_at)

    def leave(reason):
        left_out[reason] = left_out.get(reason, 0) + 1

    for pull in pulls:
        records = events.commits(pull)
        commits_seen[pull["number"]] = len(records)
        for gone in pull["missingCommits"]:
            records.pop(gone, None)
            leave("commit GitHub no longer has")
        for head, record in records.items():
            result = replay(record, window_end)
            if not result["eligible"] and result["reason"] != "dropped":
                leave(result["reason"])
                continue
            ready = ts(result["tA"])
            if ready > collected - DAY:
                leave("ready under 24 hours ago")
                continue
            # Dropped commits still count towards the early stop, so they are
            # tallied here and not among the commits left out.
            dropped += result["reason"] == "dropped"
            findings = late_findings(record, result)
            if not findings:
                continue
            g = ts(result["g"])
            merged = next(
                ts(e["at"]) for e in record["events"] if e["kind"] == "merged"
            )
            info["explicit_label"] += any(f["data"]["explicit"] for f in findings)
            info["b_could_catch"] += any(
                ts(f["at"]) <= max(g, ts(result["unanswered"][f["reviewer"]])) + B_LIMIT
                for f in findings
            )
            info["post_ready_window"] += any(
                ts(f["at"]) <= ready + WAIT for f in findings
            )
            info["merged_first"] += merged <= min(ts(f["at"]) for f in findings)
            counted.append(
                {
                    "pull_request": pull["number"],
                    "commit": head,
                    "tA": result["tA"],
                    "dropped": result["reason"] == "dropped",
                    "evidence": [
                        f"pull request {pull['number']}, comment {f['data']['root']}"
                        for f in findings
                    ],
                }
            )
    return {
        "count": len(counted),
        "counted": counted,
        "left_out": left_out,
        "dropped": dropped,
        "information": info,
        "head_commits_per_pull_request": commits_seen,
        "limits": "Facts that live only in run logs are taken as none outstanding.",
    }


def recorded_hashes() -> dict:
    """The frozen hashes, after checking that the files still match them."""
    if manifest.main(["check"], root=HERE) != 0:
        raise ValueError("manifest check failed")
    files = json.loads((HERE / manifest.NAME).read_text("utf-8"))["files"]
    missing = [name for name in HASHED if name not in files]
    if missing:
        raise ValueError(f"no recorded hash for {', '.join(missing)}")
    return {name: files[name] for name in HASHED}


def load(raw: Path) -> list[dict]:
    """Every saved pull request, each matching its recorded sha256."""
    lines = (raw / "SHA256SUMS").read_text("utf-8").splitlines()
    sums = {name: digest for digest, _, name in (x.partition("  ") for x in lines)}
    if not sums:
        raise ValueError("no saved pull request")
    unlisted = {path.name for path in raw.glob("pr-*.json")} - set(sums)
    if unlisted:
        raise ValueError(f"not in SHA256SUMS: {sorted(unlisted)}")
    pulls = []
    for name in sorted(sums):
        body = (raw / name).read_bytes()
        if hashlib.sha256(body).hexdigest() != sums[name]:
            raise ValueError(f"{name}: sha256 does not match")
        pulls.append(json.loads(body))
    return pulls


def result_text(found: dict, seconds: float) -> str:
    lines = [
        "# Readiness-verdict experiment: result",
        "",
        "FAIL",
        "",
        f"Early stop: {found['count']} qualifying commits, under 5.",
        "",
        f"- Replay wall time: {seconds:.1f} s. Collection time: not measured.",
        "- Tokens in and out: not measured. The replay calls no model.",
        f"- Limit: {found['limits']}",
        "",
        "## Information only",
        "",
        *[f"- {name}: {n}" for name, n in found["information"].items()],
        f"- dropped (replaced or merged before ready): {found['dropped']}",
        "",
        "## Left out",
        "",
        *[f"- {reason}: {n}" for reason, n in sorted(found["left_out"].items())],
        *[f"- not read: {line}" for line in found["unread"]],
        "",
        "## Pass lines",
        "",
        *[f"- {line}: not measured" for line in PASS_LINES],
    ]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None, check=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--window-end", required=True)
    parser.add_argument("--collected-at", required=True)
    parser.add_argument("--unread", required=True, type=Path)
    parser.add_argument("--sample", action="store_true")
    args = parser.parse_args(argv)
    started = time.monotonic()
    try:
        hashes = (check or recorded_hashes)()
        lines = args.unread.read_text("utf-8").splitlines()
        unread = [line.strip() for line in lines if line.strip()]
        if any(line.lower().startswith("range ") for line in unread):
            raise ValueError("a date range was not listed: pull requests are missing")
        found = count(load(args.raw), args.window_end, args.collected_at)
    except (OSError, ValueError, KeyError) as error:
        print(f"no count written: {error}")
        return 1
    found |= {"unread": unread, "sha256": hashes}
    if not args.sample:
        found["verdict"] = "FAIL" if found["count"] < 5 else "continue"
    args.out.mkdir(parents=True, exist_ok=True)
    body = json.dumps(found, indent=1) + "\n"
    (args.out / "count.json").write_text(body, "utf-8")
    if body.count("\n") > 1000:
        digest = hashlib.sha256(body.encode()).hexdigest()
        print(f"count.json is over 1000 lines: keep out of git, sha256 {digest}")
    if found.get("verdict") == "FAIL":
        text = result_text(found, time.monotonic() - started)
        (args.out / "result.md").write_text(text, "utf-8")
    else:
        # An earlier run's FAIL must not survive a run that does not fail.
        (args.out / "result.md").unlink(missing_ok=True)
    print(f"qualifying commits: {found['count']}, {found.get('verdict', 'sample')}")
    print(f"information only: {found['information']}, dropped: {found['dropped']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
