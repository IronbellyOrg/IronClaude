"""Survey the IronbellyOrg repositories for claim data (read only).

Writes ``dataset/pending/survey.json`` (counts for every repository, lists only
for public ones) and ``local/pending/survey-local.json`` (lists and read time of
non-public repositories). Run from the repository root:
``uv run python .dev/estimation/tools/survey.py``.

The claim search is ``gh search issues sc:issue:claim --match comments --repo <r>``
(the unquoted form; a quoted ``"sc:issue:claim"`` is rejected by the CLI).
Task 4 scans the comments themselves for the marker; the search is the survey.
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from superclaude.cli.estimate import visibility

OWNER = "IronbellyOrg"
KNOWN_POSITIVE = ("IronbellyOrg/IronClaude", 721)
MARKER = "sc:issue:claim"
SEARCH_CAP = 1000
REPO_LIST_LIMIT = (
    200  # repositories asked of `gh repo list`; a longer list would be cut
)
SEARCH_PAUSE_SECONDS = 2.5  # the search API allows 30 requests a minute


class SurveyError(Exception):
    """Base class of named survey stops."""


class RecallCheckFailed(SurveyError):
    """The known claim of issue 721 was not found; a zero count cannot be trusted."""


class NoInScopeRepositories(SurveyError):
    """No repository holds a claim comment."""


def _run_gh(args):
    try:
        proc = subprocess.run(args, capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.SubprocessError) as exc:
        return 1, str(exc)
    return proc.returncode, proc.stdout if proc.returncode == 0 else (
        proc.stderr or proc.stdout
    )


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def retry_bound(root=visibility.ROOT):
    policy = json.loads((Path(root) / "policy.json").read_text(encoding="utf-8"))
    return int(policy["acquisition_retry_bound"]["illustration"])


class Gh:
    """Bounded-retry wrapper around a runner; every failure is an exception here."""

    def __init__(self, runner, sleeper, bound):
        self.runner, self.sleeper, self.bound = runner, sleeper, max(1, bound)

    def json(self, args, pause=0.0):
        last = ""
        for attempt in range(self.bound):
            if pause:
                self.sleeper(pause)
            rc, out = self.runner(args)
            if rc == 0:
                try:
                    return json.loads(out)
                except ValueError:
                    last = "invalid JSON"
            else:
                last = (out or "").strip()[:200] or f"exit {rc}"
            if attempt + 1 < self.bound:
                self.sleeper(2**attempt)
        raise SurveyError(last)


def list_repositories(gh):
    data = gh.json(
        [
            "gh",
            "repo",
            "list",
            OWNER,
            "--limit",
            str(REPO_LIST_LIMIT),
            "--json",
            "nameWithOwner",
        ]
    )
    return sorted(r["nameWithOwner"] for r in data)


def repository_list_cap(repos):
    """``{"limit", "reached"}``: the CLI lists at most ``REPO_LIST_LIMIT`` repositories
    and does not say whether more exist, so a full list may have been cut."""
    return {"limit": REPO_LIST_LIMIT, "reached": len(repos) >= REPO_LIST_LIMIT}


def cap_warning(result):
    """One line for the operator when the repository list was cut, else None."""
    cap = result.get("repository_list_cap") or {}
    if not cap.get("reached"):
        return None
    return (
        f"warning: the owner's repository list reached its limit of {cap['limit']}; "
        "later repositories were not surveyed and the inventory may be incomplete"
    )


def search_claims(gh, repo):
    """Return (claimed items [{number,state}], cap_reached) for one repository.

    The CLI returns at most SEARCH_CAP results and does not report the real total, so
    when the cap is reached the count is a lower bound (flagged by cap_reached).
    """
    items = gh.json(
        [
            "gh",
            "search",
            "issues",
            MARKER,
            "--match",
            "comments",
            "--repo",
            repo,
            "--json",
            "number,state",
            "--limit",
            str(SEARCH_CAP),
        ],
        pause=SEARCH_PAUSE_SECONDS,
    )
    return [{"number": i["number"], "state": i["state"]} for i in items], len(
        items
    ) >= SEARCH_CAP


def closed_issue_counts(gh, repo):
    """Return (closed_numbers, typed_count) from the GraphQL closed-issue connection."""
    owner, name = repo.split("/")
    numbers, typed, after = [], 0, None
    while True:
        cursor = f', after: "{after}"' if after else ""
        query = (
            f'query {{ repository(owner: "{owner}", name: "{name}") {{ issues(states: CLOSED, '
            f"first: 100{cursor}) {{ nodes {{ number issueType {{ name }} }} "
            f"pageInfo {{ hasNextPage endCursor }} }} }} }}"
        )
        data = gh.json(["gh", "api", "graphql", "-f", f"query={query}"])
        conn = data["data"]["repository"]["issues"]
        for node in conn["nodes"]:
            numbers.append(node["number"])
            typed += 1 if node.get("issueType") else 0
        if not conn["pageInfo"]["hasNextPage"]:
            return numbers, typed
        after = conn["pageInfo"]["endCursor"]


def field_values(gh, repo, number):
    return gh.json(
        [
            "gh",
            "api",
            f"repos/{repo}/issues/{number}/issue-field-values",
            "--method",
            "GET",
        ]
    )


def has_complexity(values):
    return any(v.get("issue_field_name") == "Complexity" for v in values)


def check_complexity_endpoint(gh):
    """VERIFIED when the issue-field-values endpoint answers a GET with a list."""
    try:
        values = field_values(gh, KNOWN_POSITIVE[0], KNOWN_POSITIVE[1])
    except SurveyError:
        return "UNVERIFIED"
    return "VERIFIED" if isinstance(values, list) else "UNVERIFIED"


def recall_check(gh):
    items, _ = search_claims(gh, KNOWN_POSITIVE[0])
    return (
        "found" if any(i["number"] == KNOWN_POSITIVE[1] for i in items) else "not_found"
    )


def survey_repository(gh, repo, visibility_value, endpoint_ok, now):
    entry = {"repository": repo, "visibility": visibility_value}
    try:
        items, cap = search_claims(gh, repo)
        numbers, typed = closed_issue_counts(gh, repo)
        closed_claims = sorted(i["number"] for i in items if i["state"] == "closed")
        filled = None
        if items and endpoint_ok:
            filled = sum(
                1 for n in numbers if has_complexity(field_values(gh, repo, n))
            )
    except SurveyError as exc:
        entry["error"] = str(exc)
        return entry, [], now()
    entry.update(
        {
            "claim_issues": len(items),
            "claim_issues_closed": len(closed_claims),
            "closed_issues": len(numbers),
            "typed_closed_issues": typed,
            "complexity_field_filled": filled,
            "cap_reached": cap,
        }
    )
    return entry, closed_claims, now()


def run(runner=_run_gh, sleeper=time.sleep, now=_now, root=visibility.ROOT, bound=None):
    root = Path(root)
    gh = Gh(runner, sleeper, retry_bound(root) if bound is None else bound)
    endpoint = check_complexity_endpoint(
        gh
    )  # first act: does the field endpoint answer a GET?
    try:
        recall = recall_check(gh)
    except SurveyError as exc:
        raise RecallCheckFailed(f"recall check could not run: {exc}") from exc
    if recall != "found":
        raise RecallCheckFailed(
            f"the search did not find the known claim of issue {KNOWN_POSITIVE[1]} in "
            f"{KNOWN_POSITIVE[0]}; zero hits cannot be read as no claims"
        )
    repos = list_repositories(gh)
    local_lists, stamps = [], {"public": None, "non_public": None}
    entries = []
    for repo in repos:
        vis = visibility.classify(repo, runner)
        entry, closed_claims, stamp = survey_repository(
            gh, repo, vis, endpoint == "VERIFIED", now
        )
        stamps[vis] = stamp
        if vis == visibility.PUBLIC and "error" not in entry:
            entry["claim_issue_numbers"] = closed_claims
        if vis != visibility.PUBLIC and "error" not in entry and entry["claim_issues"]:
            local_lists.append(
                {"repository": repo, "claim_issue_numbers": closed_claims}
            )
        entries.append(entry)
    ok = [e for e in entries if "error" not in e]
    in_scope = [e["repository"] for e in ok if e["claim_issues"] > 0]
    if not in_scope:
        raise NoInScopeRepositories("no repository holds a claim comment")
    # A non-public repository with no claim, or one that could not be read, has no place
    # in the public file by name (its error text is free text, too): the public file
    # holds only how many there are, and the local file holds the rows.
    unlisted = [
        e
        for e in entries
        if e["visibility"] != visibility.PUBLIC
        and ("error" in e or e["claim_issues"] == 0)
    ]
    listed = [e for e in entries if e not in unlisted]
    listed_ok = [e for e in listed if "error" not in e]
    doc = {
        "schema_version": "1",
        "owner": OWNER,
        "recall_check": recall,
        "complexity_endpoint": endpoint,
        "claim_marker": MARKER,
        "search_form": "gh search issues sc:issue:claim --match comments --repo <owner>/<repo> --json number,state --limit 1000",
        "repository_list_cap": repository_list_cap(repos),
        "in_scope": in_scope,
        "out_of_scope": [
            {"repository": e["repository"], "claim_issues": 0}
            for e in listed_ok
            if e["claim_issues"] == 0
        ],
        "unreadable": [
            {"repository": e["repository"], "error": e["error"]}
            for e in listed
            if "error" in e
        ],
        "non_public_not_listed": {
            "without_claims": sum("error" not in e for e in unlisted),
            "unreadable": sum("error" in e for e in unlisted),
        },
        "repositories": listed,
    }
    if stamps[visibility.PUBLIC]:
        doc["read_time"] = stamps[visibility.PUBLIC]
    visibility.write_record(
        visibility.PUBLIC,
        root / "dataset" / "pending" / "survey.json",
        _dump(doc),
        root,
    )
    local = {
        "schema_version": "1",
        "read_time": stamps[visibility.NON_PUBLIC],
        "repositories": local_lists,
        # the rows the public file leaves out (names and error texts stay on this host)
        "not_listed_in_public": unlisted,
    }
    visibility.write_record(
        visibility.NON_PUBLIC,
        root / "local" / "pending" / "survey-local.json",
        _dump(local),
        root,
    )
    return doc


def _dump(obj):
    return json.dumps(obj, indent=2, sort_keys=True) + "\n"


if __name__ == "__main__":
    result = run()
    print(
        f"in scope: {len(result['in_scope'])}, out of scope: {len(result['out_of_scope'])}, "
        f"unreadable: {len(result['unreadable'])}, recall check: {result['recall_check']}, "
        f"complexity endpoint: {result['complexity_endpoint']}"
    )
    if cap_warning(result):
        print(cap_warning(result), file=sys.stderr)
