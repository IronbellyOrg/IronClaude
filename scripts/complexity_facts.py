#!/usr/bin/env python3
"""Facts about closed issues and their pull requests, for the complexity framework (issue 923).

Read-only: the only GitHub calls are `gh issue view` and `gh pr view`. The pure functions
(`area_of`, `areas_of`, `paths_named`, `facts_from`) need no network; they are what the tests
cover. The area rule is the one in docs/reference/complexity-framework.md ("subsystem").

Usage:
  uv run python scripts/complexity_facts.py <NUMBER | NUMBER:PR[,PR...]>... [--repo OWNER/NAME]

Prints one JSON list with one entry per number. Without `:PR` the closing pull requests that the
issue lists (same repository only) are fetched. A pull request whose head branch is the development,
staging or release branch of `.github/branch-roles.conf` is a release pull request, not the work of
the issue: it is recorded under `pr_skipped` and never used as `pr`.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from typing import Any

from superclaude.cli.branch_roles import roles

_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_REPO = "IronbellyOrg/IronClaude"
# Areas that never count towards Breadth (the area of a test file or a root or tooling file).
NON_COUNTING = ("tests", "meta")
_META_FIRST = (".dev", "plugins")
_PATH_ROOTS = ("src/", "tests/", "docs/", "scripts/", ".github/")
ISSUE_FIELDS = "number,title,state,stateReason,issueType,labels,body,comments,closedByPullRequestsReferences"
PR_FIELDS = "number,headRefName,changedFiles,additions,deletions,commits,reviews,files"
_ISSUE_REF = re.compile(r"(?:(?<![\w/])#|/(?:issues|pull)/)(\d+)\b")
_TOKEN = re.compile(r"[^\s]+")
_LINE_SUFFIX = re.compile(r":\d+(?:-\d+)?$")
_ARG = re.compile(r"^(\d+)(?::(\d+(?:,\d+)*))?$")


def area_of(path: str) -> str:
    """Area of one repository path; `tests` or `meta` for the paths that never count."""
    parts = [p for p in path.strip().removeprefix("./").split("/") if p]
    if not parts:
        raise ValueError("empty path")
    first = parts[0]
    if first == "tests":
        return "tests"
    if first in _META_FIRST or len(parts) == 1:
        return "meta"
    if first == "src" and len(parts) >= 3 and parts[1] == "superclaude":
        rest = parts[2:]
        if len(rest) == 1:  # a file directly under src/superclaude
            return "superclaude"
        if rest[0] in ("skills", "cli") and len(rest) >= 3:
            return f"{rest[0]}/{rest[1]}"
        return rest[0]
    return first


def areas_of(paths: Iterable[str]) -> list[str]:
    """Sorted distinct counting areas of the paths (tests and meta are ignored)."""
    return sorted({a for a in map(area_of, paths) if a not in NON_COUNTING})


def paths_named(text: str) -> list[str]:
    """Repository paths a text names, in order of first appearance, without duplicates."""
    found: dict[str, None] = {}
    for token in _TOKEN.findall(text or ""):
        # strip leading wrappers only, never the dot of a path such as .github/...
        token = token.lstrip("`'\"([{<*").rstrip("`'\")]}>,;.!?*:")
        token = _LINE_SUFFIX.sub("", token).rstrip("`'\")]}>,;.!?*:")
        if "/" in token and token.startswith(_PATH_ROOTS):
            found[token] = None
    return list(found)


FACTORS = (
    "Size",
    "Breadth",
    "Unknowns",
    "Consequence",
    "Coupling",
    "Authority",
    "Options",
)
# Cutoffs fitted on the 24 fit items of the labelled set (docs/reference/complexity-framework.md, "Bands").
TRIVIAL_MAX_SUM = 3
SIMPLE_MAX_SUM = 6
MEDIUM_MAX_SUM = 14


def band(scores: Mapping[str, int]) -> str:
    """Band of the seven factor scores: Trivial, Simple, Medium or Complex (the rule of "Bands")."""
    missing = [f for f in FACTORS if f not in scores]
    if missing:
        raise ValueError(f"missing factor scores: {', '.join(missing)}")
    if any(scores[f] not in (0, 1, 2, 3) for f in FACTORS):
        raise ValueError("every factor score must be 0, 1, 2 or 3")
    total = sum(scores[f] for f in FACTORS)
    if (
        total <= TRIVIAL_MAX_SUM
        and scores["Consequence"] == 0
        and scores["Authority"] <= 1
    ):
        return "Trivial"
    if total <= SIMPLE_MAX_SUM:
        result = "Simple"
    elif total <= MEDIUM_MAX_SUM:
        result = "Medium"
    else:
        result = "Complex"
    # override: a change with Consequence 3 (data loss, security, spend, cannot be undone) is never Simple
    if scores["Consequence"] == 3 and result == "Simple":
        result = "Medium"
    return result


def referenced_issues(text: str, own: int | None = None) -> list[int]:
    """Distinct issue or pull request numbers a text refers to, own number excluded."""
    seen = {int(m) for m in _ISSUE_REF.findall(text or "")}
    seen.discard(own if own is not None else -1)
    return sorted(seen)


def closing_pr_numbers(issue: Mapping[str, Any], repo: str = DEFAULT_REPO) -> list[int]:
    """Closing pull requests the issue lists, same repository only."""
    out = []
    for ref in issue.get("closedByPullRequestsReferences") or []:
        url = str(ref.get("url") or "")
        if f"/{repo}/pull/" in url and ref.get("number") is not None:
            out.append(int(ref["number"]))
    return sorted(set(out))


def _pr_block(prs: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    files: dict[str, tuple[int, int]] = {}
    for pr in prs:
        for f in pr.get("files") or []:
            add, dele = files.get(f["path"], (0, 0))
            files[f["path"]] = (
                add + int(f.get("additions") or 0),
                dele + int(f.get("deletions") or 0),
            )
    counted = {p: v for p, v in files.items() if area_of(p) not in NON_COUNTING}
    total = sum(int(pr.get("changedFiles") or 0) for pr in prs)
    return {
        "numbers": sorted(int(pr["number"]) for pr in prs),
        "changed_files": total,
        "files_listed": len(files),
        # truncation is judged per pull request (its own list against its own changedFiles);
        # files_listed counts distinct paths, so a path shared by two pull requests is not a cut list
        "files_truncated": any(
            int(pr.get("changedFiles") or 0) > len(pr.get("files") or []) for pr in prs
        ),
        "areas": areas_of(files),
        "additions": sum(int(pr.get("additions") or 0) for pr in prs),
        "deletions": sum(int(pr.get("deletions") or 0) for pr in prs),
        "counted_additions": sum(v[0] for v in counted.values()),
        "counted_deletions": sum(v[1] for v in counted.values()),
        "commits": sum(len(pr.get("commits") or []) for pr in prs),
        "reviews": sum(len(pr.get("reviews") or []) for pr in prs),
    }


def facts_from(
    issue: Mapping[str, Any],
    prs: Mapping[str, Any] | Sequence[Mapping[str, Any]] | None = None,
    repo: str = DEFAULT_REPO,
) -> dict[str, Any]:
    """Facts dict from the JSON of `gh issue view` and of `gh pr view` (one pull request or a list)."""
    if prs is None:
        pr_list: list[Mapping[str, Any]] = []
    elif isinstance(prs, Mapping):
        pr_list = [prs]
    else:
        pr_list = list(prs)
    own = int(issue["number"])
    body = issue.get("body") or ""
    # `main` stays for the other repositories that `--repo` can select: their release
    # branch is usually `main`, which this checkout's roles file does not name.
    release_branches = set(roles(_ROOT).values()) | {"main"}
    kept = [p for p in pr_list if p.get("headRefName") not in release_branches]
    skipped = [
        {
            "number": p.get("number"),
            "head": p.get("headRefName"),
            "reason": "release pull request",
        }
        for p in pr_list
        if p.get("headRefName") in release_branches
    ]
    issue_type = issue.get("issueType")
    return {
        "number": own,
        "title": issue.get("title") or "",
        "issue_type": issue_type.get("name")
        if isinstance(issue_type, Mapping)
        else issue_type,
        "state": issue.get("state"),
        "state_reason": issue.get("stateReason"),
        "labels": sorted(str(x.get("name")) for x in issue.get("labels") or []),
        "body": body,
        "body_chars": len(body),
        "comments": len(issue.get("comments") or []),
        "referenced_issues": referenced_issues(body, own),
        "areas_named": areas_of(paths_named(body)),
        "closing_prs": closing_pr_numbers(issue, repo),
        "pr": _pr_block(kept) if kept else None,
        "pr_skipped": skipped,
    }


def _gh(args: Sequence[str]) -> Any:
    """Run a read-only gh command (issue view or pr view only) and decode its JSON."""
    if tuple(args[:2]) not in (("issue", "view"), ("pr", "view")):
        raise ValueError(
            f"gh {' '.join(args[:2])} is not allowed here: read-only issue view and pr view only"
        )
    done = subprocess.run(["gh", *args], capture_output=True, text=True, check=False)
    if done.returncode != 0:
        first = (done.stderr.strip().splitlines() or ["gh failed"])[0]
        raise RuntimeError(f"gh {args[0]} view {args[1]}: {first}")
    return json.loads(done.stdout)


def fetch_issue(repo: str, number: int) -> dict[str, Any]:
    return _gh(["issue", "view", str(number), "--repo", repo, "--json", ISSUE_FIELDS])


def fetch_pr(repo: str, number: int) -> dict[str, Any]:
    return _gh(["pr", "view", str(number), "--repo", repo, "--json", PR_FIELDS])


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="complexity_facts.py",
        description="Read-only facts of closed issues and their pull requests (gh issue view, gh pr view).",
    )
    p.add_argument(
        "items",
        nargs="+",
        metavar="NUMBER[:PR[,PR...]]",
        help="issue number, optionally with the pull request number(s) that did the work; "
        "without :PR the closing pull requests the issue lists are fetched",
    )
    p.add_argument(
        "--repo", default=DEFAULT_REPO, help=f"OWNER/NAME (default {DEFAULT_REPO})"
    )
    return p


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    parsed: list[tuple[int, list[int] | None]] = []
    for item in args.items:
        m = _ARG.match(item)
        if not m:
            parser.error(f"bad item {item!r}: use NUMBER or NUMBER:PR[,PR...]")
        parsed.append(
            (
                int(m.group(1)),
                [int(x) for x in m.group(2).split(",")] if m.group(2) else None,
            )
        )
    results: list[dict[str, Any]] = []
    failed = False
    for number, pr_numbers in parsed:
        try:
            issue = fetch_issue(args.repo, number)
            wanted = (
                pr_numbers
                if pr_numbers is not None
                else closing_pr_numbers(issue, args.repo)
            )
            results.append(
                facts_from(issue, [fetch_pr(args.repo, n) for n in wanted], args.repo)
            )
        except (RuntimeError, ValueError, json.JSONDecodeError) as exc:
            failed = True
            results.append({"number": number, "error": str(exc)})
    json.dump(results, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
