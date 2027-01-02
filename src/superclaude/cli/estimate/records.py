"""Build one dataset record per closed issue from the raw pages stored by acquire.py.

``build(...)`` returns the included records, one ledger entry for every issue that is
excluded or rejected (exactly one reason from policy.json each), and a report. It reads
only stored pages (hash checked) and, as a cross-check, the claim summary files of this
checkout. It writes nothing; build_dataset.py (Task 6) serialises the result.

Link channels of a merged pull request to a closed issue (recomputed from the raw pages):

- ``closing_keyword``: the pull request body says close/fix/resolve plus ``#<issue>``.
- ``branch``: the head branch name holds ``issue-<issue>``.
- ``closing_reference``: the pull request is a timeline cross reference of the issue and was
  merged within 60 seconds before the issue was closed (GitHub closes an issue at the merge
  of a pull request that carries a closing reference). UNVERIFIED: GitHub's own link record
  is not in the REST timeline, so this is an inference from the two times.
"""

from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime
from decimal import Decimal
from pathlib import Path

from superclaude.cli.estimate import acquire

SCHEMA_VERSION = "1"
FIELDS = (
    "schema_version",
    "record_key",
    "repo",
    "issue_number",
    "issue_url",
    "completion_reason",
    "issue_type",
    "create_time_complexity",
    "claim_complexity",
    "claim_estimate_hours",
    "claim_estimate_source",
    "claim_created_at",
    "claim_updated_at",
    "claimant_kind",
    "start_at",
    "start_kind",
    "merged_prs",
    "closed_at",
    "end_at",
    "end_kind",
    "elapsed_hours",
    "active_hours_by_threshold",
    "active_coverage",
    "event_span_hours",
    "human_wait_hours_by_threshold",
    "interruption_hours_by_threshold",
    "downtime_hours_by_threshold",
    "other_idle_hours_by_threshold",
    "subsystems",
    "quality_flags",
    "sources",
)
START_ORDER = (
    "claim_comment",
    "first_commit_of_linked_pull_request",
    "first_attributed_transcript_event",
    "watcher_and_worker_events_where_a_source_exists",
)
CLOSING_REFERENCE_WINDOW_SECONDS = 60
CREATE_FIELD_WINDOW_SECONDS = (
    60  # issue field events name no field; gaps at creation seen in the data: 1 to 12 s
)

_EFFORT = re.compile(r"^\s*[-*]\s*\*\*Effort estimate:\*\*\s*(.+?)\s*$", re.M | re.I)
_COMPLEXITY = re.compile(r"^\s*[-*]\s*\*\*Complexity:\*\*\s*([A-Za-z-]+)", re.M | re.I)
_HOURS = re.compile(
    r"(\d+(?:\.\d+)?)(?:\s*(?:-|to)\s*(\d+(?:\.\d+)?))?\s*hours?\b", re.I
)
_SUMMARY_EFFORT = re.compile(r"Effort estimate:\**\s*(\d+(?:\.\d+)?)\s*hours?", re.I)
BRANCH_ISSUE = re.compile(r"(?:^|[/_-])issue-(\d+)(?!\d)")
CLOSING_KEYWORD = re.compile(
    r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s+(?:([\w.-]+/[\w.-]+))?#(\d+)",
    re.I,
)


class RecordsError(Exception):
    """Base class of named record-building stops."""


class PopulationGuardError(RecordsError):
    """The population cannot be accounted for; no dataset is produced."""


class SchemaError(RecordsError):
    """A record does not match the schema."""


def ts(text):
    return datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ")


def hours_between(a, b):
    return (Decimal((ts(b) - ts(a)).total_seconds()) / Decimal(3600)).quantize(
        Decimal("0.000001")
    )


def parse_claim(body):
    """Return (complexity word or None, hours Decimal or None, range (lo, hi) or None, hours text or None)."""
    complexity = None
    m = _COMPLEXITY.search(body)
    if m:
        complexity = m.group(1).lower()
    e = _EFFORT.search(body)
    if not e:
        return complexity, None, None, None
    h = _HOURS.search(e.group(1))
    if not h:
        return complexity, None, None, e.group(1)
    if h.group(2):
        return complexity, None, (Decimal(h.group(1)), Decimal(h.group(2))), e.group(1)
    return complexity, Decimal(h.group(1)), None, e.group(1)


def link_channels(number, repo, pr, issue_closed_at, timeline_prs):
    """Channels by which merged pull request ``pr`` links to issue ``number`` (sorted names)."""
    found = set()
    for target, issue in CLOSING_KEYWORD.findall(pr.get("body") or ""):
        if int(issue) == number and (not target or target.lower() == repo.lower()):
            found.add("closing_keyword")
    m = BRANCH_ISSUE.search((pr.get("head") or {}).get("ref") or "")
    if m and int(m.group(1)) == number:
        found.add("branch")
    if pr["number"] in timeline_prs and issue_closed_at and pr.get("merged_at"):
        gap = (ts(issue_closed_at) - ts(pr["merged_at"])).total_seconds()
        if 0 <= gap <= CLOSING_REFERENCE_WINDOW_SECONDS:
            found.add("closing_reference")
    return sorted(found)


def page_hashes(folder, kind, prefix):
    """(relative locator, sha256) of each stored page of one kind whose name starts with ``prefix``."""
    out = []
    pattern = (
        prefix if prefix.endswith(".json") else f"{prefix}*.json"
    )  # a prefix ending in .json is one exact page
    for p in sorted((Path(folder) / kind).glob(pattern)):
        out.append(
            (f"{kind}/{p.name}", p.with_name(p.name + ".sha256").read_text().strip())
        )
    return out


def claim_page_hash(folder, number, comment_id):
    """sha256 of the stored comments page (or size-split chunk) that holds comment ``comment_id``.

    The claim's source hash must cover the page the claim is on, not the first page of the
    issue; the first page's hash is the fallback only when no page holds the comment.
    """
    pages = page_hashes(folder, "comments", f"comments-{number}-")
    for locator, digest in pages:
        name = locator.split("/", 1)[1]
        items = acquire.load_pages(
            folder, "comments", name
        )  # one exact page, hash checked
        if any(c.get("id") == comment_id for c in items):
            return digest
    return pages[0][1]


def reject(entry_list, repo, number, kind, reason, detail, locator, policy):
    allowed = policy["rejection_reasons" if kind == "rejected" else "exclusion_reasons"]
    if reason not in allowed:
        raise RecordsError(f"reason not in policy.json: {reason}")
    entry_list.append(
        {
            "record_key": f"{repo}#{number}".lower(),
            "kind": kind,
            "reason": reason,
            "detail": detail,
            "locator": locator,
        }
    )


def check_survey_list(repo, survey_numbers, claimed):
    """Population guard against the survey list; returns the acquired claimed issues the list lacks."""
    if survey_numbers is None:
        raise PopulationGuardError(
            f"{repo}: the survey list of claimed issues is missing"
        )
    missing = sorted(set(survey_numbers) - set(claimed))
    if missing:
        raise PopulationGuardError(
            f"{repo}: listed claimed issues not acquired: {missing}"
        )
    return sorted(set(claimed) - set(survey_numbers))


def read_survey_numbers(repo, repo_visibility, public_survey, local_survey):
    """The survey's list of closed claimed issues of ``repo``.

    A public repository's list is in survey.json, a non-public one's in survey-local.json (both in the
    input folder of the build). A missing file or list stops the run with a named error.
    """
    if repo_visibility == "public":
        path, rows = Path(public_survey), "repositories"
    else:
        path, rows = Path(local_survey), "repositories"
    if not path.is_file():
        raise PopulationGuardError(f"{repo}: survey file missing: {path}")
    for row in json.loads(path.read_text(encoding="utf-8")).get(rows, []):
        if row.get("repository") == repo and row.get("claim_issue_numbers") is not None:
            return list(row["claim_issue_numbers"])
    raise PopulationGuardError(f"{repo}: no claimed-issue list in {path.name}")


def build(repo, folder, survey_numbers, policy, summary_dir=None):
    """Build records for one repository from its raw folder (the ``raw/<owner>__<repo>`` directory)."""
    folder = Path(folder)
    index = acquire.load_pages(folder, "index")[0]
    closed_numbers = index["closed_issues"]
    claimed_ids = {int(k): v for k, v in index["claimed_issues"].items()}
    unlisted = check_survey_list(repo, survey_numbers, claimed_ids)
    issues = {
        i["number"]: i
        for i in acquire.load_pages(folder, "issues")
        if "pull_request" not in i
    }
    merged = {
        p["number"]: p
        for p in acquire.load_pages(folder, "pulls")
        if p.get("merged_at")
    }
    records, ledger = [], []
    for number in closed_numbers:
        issue = issues[number]
        locator = f"issues/issues-p*.json#{number}"
        reason = issue.get("state_reason")
        if reason in ("not_planned", "duplicate"):
            reject(
                ledger,
                repo,
                number,
                "excluded",
                reason.replace("_", "-"),
                f"state_reason {reason}",
                locator,
                policy,
            )
            continue
        if number not in claimed_ids:
            reject(
                ledger,
                repo,
                number,
                "excluded",
                "no-claim-comment",
                "no comment holds the claim marker",
                locator,
                policy,
            )
            continue
        rec = build_record(
            repo,
            folder,
            issue,
            claimed_ids[number],
            merged,
            index,
            policy,
            summary_dir,
            ledger,
        )
        if rec is not None:
            records.append(rec)
    if not records and not ledger:
        raise PopulationGuardError(f"{repo}: no included and no excluded records")
    if len(records) + len(ledger) != len(closed_numbers):
        raise PopulationGuardError(
            f"{repo}: included {len(records)} + excluded {len(ledger)} != closed issues {len(closed_numbers)}"
        )
    keys = [r["record_key"] for r in records]
    if len(keys) != len(set(keys)):
        raise SchemaError("duplicate record key")
    report = {
        "repository": repo,
        "closed_issues": len(closed_numbers),
        "included": len(records),
        "excluded": len(ledger),
        "claimed_acquired_not_listed": unlisted,
    }
    return {"records": records, "ledger": ledger, "report": report}


def build_record(
    repo, folder, issue, claim_ids, merged, index, policy, summary_dir, ledger
):
    number = issue["number"]
    comments = acquire.load_pages(folder, "comments", f"comments-{number}-")
    claims = sorted(
        (c for c in comments if c["id"] in claim_ids),
        key=lambda c: (c["created_at"], c["id"]),
    )
    first = claims[0]
    complexity, hours, rng, hours_text = parse_claim(first.get("body") or "")
    flags = []
    key = f"{repo}#{number}".lower()
    comment_locator = f"comments/comments-{number}-p*.json#{first['id']}"
    if hours is None and rng is None:
        reject(
            ledger,
            repo,
            number,
            "rejected",
            "claim-estimate-unparseable",
            f"no hours in the Effort estimate line: {hours_text!r}",
            comment_locator,
            policy,
        )
        return None
    if rng is not None:
        flags.append("estimate-range")
    if len(claims) > 1:
        flags.append("re-claim")
    if first["updated_at"] != first["created_at"]:
        flags.append("claim-comment-edited")
    if issue["closed_at"] < issue["created_at"]:
        reject(
            ledger,
            repo,
            number,
            "rejected",
            "impossible-event-order",
            "closed before created",
            comment_locator,
            policy,
        )
        return None
    timeline = acquire.load_pages(folder, "timeline", f"timeline-{number}-")
    timeline_prs = {
        e["source"]["issue"]["number"]
        for e in timeline
        if e.get("event") == "cross-referenced"
        and "pull_request" in (e.get("source") or {}).get("issue", {})
        and acquire.is_local_issue(e["source"]["issue"], repo)
    }
    assignees = {
        (e.get("assignee") or {}).get("login")
        for e in timeline
        if e.get("event") == "assigned"
    }
    if len(assignees - {None}) > 1:
        flags.append("multiple-assignees")
    linked = {}
    for n, pr in merged.items():
        channels = link_channels(number, repo, pr, issue["closed_at"], timeline_prs)
        if channels:
            linked[n] = channels
    known = set(index["closed_issues"])
    shared = [
        n for n in linked if (_other_issue_numbers(merged[n], repo) & known) - {number}
    ]
    prs, first_commits, sources = [], [], []
    for n in sorted(linked):
        detail = acquire.load_pages(folder, "pull_detail", f"pull-{n}.json")[0]
        files = acquire.load_pages(folder, "pull_files", f"files-{n}-")
        commits = acquire.load_pages(folder, "pull_commits", f"commits-{n}-")
        flag = index["pull_requests"][str(n)]["files_truncated"]
        if flag and "files_truncated" not in flags:
            flags.append("files_truncated")
        dates = [
            c["commit"]["author"]["date"]
            for c in commits
            if (c.get("commit") or {}).get("author", {}).get("date")
        ]
        if dates:
            first_commits.append(min(dates))
        prs.append(
            {
                "number": n,
                "url": detail.get("html_url"),
                "merged_at": merged[n]["merged_at"],
                "link_channel": linked[n],
                "changed_paths": sorted(f["filename"] for f in files),
            }
        )
        for kind, prefix in (
            ("pull_detail", f"pull-{n}.json"),
            ("pull_files", f"files-{n}-"),
            ("pull_commits", f"commits-{n}-"),
        ):
            sources += [
                {"kind": kind, "locator": loc, "content_hash": h}
                for loc, h in page_hashes(folder, kind, prefix)
            ]
    sources.insert(
        0,
        {
            "kind": "claim_comment",
            "locator": comment_locator,
            "content_hash": claim_page_hash(folder, number, first["id"]),
        },
    )
    sources.insert(
        0,
        {
            "kind": "issue",
            "locator": f"issues/issues-p*.json#{number}",
            "content_hash": hashlib.sha256(
                json.dumps(issue, sort_keys=True).encode()
            ).hexdigest(),
        },
    )
    events = {"claim_comment": first["created_at"]}
    if first_commits:
        events["first_commit_of_linked_pull_request"] = min(first_commits)
    start_kind = min(events, key=lambda k: (events[k], START_ORDER.index(k)))
    start_at = events[start_kind]
    if start_at < first["created_at"]:
        flags.append("pre-claim")
    if start_kind == "first_commit_of_linked_pull_request":
        flags.append("start=first-commit")
    if not prs:
        flags.append("close-only")
        end_at, end_kind = issue["closed_at"], "close"
    elif shared:
        flags.append("ambiguous-link")
        end_at, end_kind = None, "ambiguous-link"
    else:
        end_at, end_kind = max(p["merged_at"] for p in prs), "last-linked-pr-merge"
    if end_at is not None and end_at < start_at:
        reject(
            ledger,
            repo,
            number,
            "rejected",
            "negative-duration",
            f"end {end_at} is before start {start_at}",
            comment_locator,
            policy,
        )
        return None
    if hours is not None and hours > hours_between(
        first["created_at"], issue["closed_at"]
    ):
        flags.append("estimate-exceeds-wallclock")
    field_complexity, field_flag = create_time_complexity(issue, timeline)
    if field_flag:
        flags.append(field_flag)
    summary = cross_check_summary(summary_dir, number, hours)
    if summary:
        sources.append(summary["source"])
        if summary["differs"]:
            flags.append("summary-differs")
    source_text = (
        f"claim-comment:{first['id']}"
        if rng is None
        else f"claim-comment:{first['id']} range {rng[0]}-{rng[1]} hours"
    )
    rec = {
        "schema_version": SCHEMA_VERSION,
        "record_key": key,
        "repo": repo,
        "issue_number": number,
        "issue_url": issue.get("html_url"),
        "completion_reason": issue.get("state_reason") or "unspecified",
        "issue_type": (issue.get("type") or {}).get("name"),
        "create_time_complexity": field_complexity,
        "claim_complexity": complexity,
        "claim_estimate_hours": hours,
        "claim_estimate_source": source_text,
        "claim_created_at": first["created_at"],
        "claim_updated_at": first["updated_at"],
        "claimant_kind": ((first.get("user") or {}).get("type") or "unknown").lower(),
        "start_at": start_at,
        "start_kind": start_kind,
        "merged_prs": prs,
        "closed_at": issue["closed_at"],
        "end_at": end_at,
        "end_kind": end_kind,
        "elapsed_hours": hours_between(start_at, end_at) if end_at else None,
        "active_hours_by_threshold": None,
        "active_coverage": None,
        "event_span_hours": None,
        "human_wait_hours_by_threshold": None,
        "interruption_hours_by_threshold": None,
        "downtime_hours_by_threshold": None,
        "other_idle_hours_by_threshold": None,
        "subsystems": None,
        "quality_flags": sorted(set(flags)),
        "sources": sources,
    }
    validate_record(rec)
    return rec


def create_time_complexity(issue, timeline):
    """The Complexity field value as of issue creation, or None when the timeline cannot prove it.

    Returns ``(value or None, flag or None)``. The stored value is the one read at acquisition. It counts as
    the create-time value only when every current issue field has an ``issue_field_added`` event within
    CREATE_FIELD_WINDOW_SECONDS of the issue's ``created_at`` and no field event of any kind (changed, removed,
    added later) exists. The events name no field, so every field must be accounted for.
    """
    values = issue.get("issue_field_values") or []
    stored = next(
        (
            (v.get("single_select_option") or {}).get("name")
            for v in values
            if v.get("issue_field_name") == "Complexity"
        ),
        None,
    )
    if not stored:
        return None, None
    events = [e for e in timeline if str(e.get("event", "")).startswith("issue_field_")]
    created = ts(issue["created_at"])
    proven = len(events) >= len(values) and all(
        e["event"] == "issue_field_added"
        and 0
        <= (ts(e["created_at"]) - created).total_seconds()
        <= CREATE_FIELD_WINDOW_SECONDS
        for e in events
    )
    if proven:
        return stored.lower(), None
    return None, "complexity-field-not-proven-at-create"


def _other_issue_numbers(pr, repo):
    """Issue numbers the pull request names by keyword or branch (to detect a pull request shared by issues)."""
    nums = {
        int(i)
        for t, i in CLOSING_KEYWORD.findall(pr.get("body") or "")
        if not t or t.lower() == repo.lower()
    }
    m = BRANCH_ISSUE.search((pr.get("head") or {}).get("ref") or "")
    if m:
        nums.add(int(m.group(1)))
    return nums


def cross_check_summary(summary_dir, number, hours):
    """Compare the claim estimate with .dev/issues/<N>/issue-summary.md of this checkout, when it exists."""
    if summary_dir is None:
        return None
    path = Path(summary_dir) / str(number) / "issue-summary.md"
    if not path.is_file():
        return None
    data = path.read_bytes()
    m = _SUMMARY_EFFORT.search(data.decode("utf-8", "replace"))
    differs = bool(m) and hours is not None and Decimal(m.group(1)) != hours
    return {
        "differs": differs,
        "source": {
            "kind": "issue_summary_file",
            "locator": f".dev/issues/{number}/issue-summary.md",
            "content_hash": hashlib.sha256(data).hexdigest(),
        },
    }


def validate_record(rec):
    missing = [f for f in FIELDS if f not in rec]
    extra = [k for k in rec if k not in FIELDS]
    if missing or extra:
        raise SchemaError(
            f"fields differ from the schema: missing {missing}, unknown {extra}"
        )
    if rec["schema_version"] != SCHEMA_VERSION:
        raise SchemaError(f"unknown schema_version {rec['schema_version']!r}")


def validate_dataset(records):
    seen = set()
    for rec in records:
        validate_record(rec)
        if rec["record_key"] in seen:
            raise SchemaError(f"duplicate record key {rec['record_key']}")
        seen.add(rec["record_key"])
    return len(seen)
