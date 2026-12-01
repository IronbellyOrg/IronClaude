#!/usr/bin/env python3
"""Fetch the related-issue candidates of /sc:issue --create and print only counts.

Standard library only. Create Wave 1 runs this script instead of letting a model
that holds a shell search GitHub and read what it finds: titles and bodies are
written by other people, so they go into ``<out>/candidates.json`` and are never
printed. Only the judging agents of Wave 1b, which have no shell, read that file.

Usage:
    fetch_candidates.py --repo <owner/repo> --description <file> --depth quick|standard|deep --out <dir>

It runs the depth's number of read-only issue searches (quick 3, standard 5, deep 8),
each limited to 30 hits and built from the description's own words, unites the hits
by issue number, then reads the body and numeric id of the hits in search order up to
the depth's cap (quick 15, standard 30, deep 45) with read-only GET calls. Every
call is a list of arguments for the ``gh`` program (no shell, no write method, no
field or input flag). ``<out>/candidates.json`` is a JSON list of objects with
``number``, ``title``, ``state``, ``url``, ``id``, ``body`` and ``found_by`` (the
1-based search that returned it).

The output is integers only (searches run and failed, candidates found, bodies
fetched, not fetched and failed), plus the single line ``check did not run:
<reason>`` with a fixed reason when no search ran or every search failed. It never
prints a title, a body or an error text of GitHub. Exit 2 with a one-line message on
bad arguments or an unreadable description; any other failure of a call is counted,
never fatal.

shortcut: the searches use the most frequent words of the description, not
semantic search; upgrade when a real duplicate is not found by them.
"""

import argparse
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

SEARCHES = {"quick": 3, "standard": 5, "deep": 8}
FETCH_CAPS = {"quick": 15, "standard": 30, "deep": 45}
SEARCH_LIMIT = 30
TITLE_TERMS = 4
TERMS_PER_QUERY = 3
GH_TIMEOUT = 60
_REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
_PATH_LIKE = re.compile(r"`([^`\n]+)`|([\w.-]+/[\w./-]+)")


def _load_overlap():
    path = Path(__file__).resolve().with_name("candidate_overlap.py")
    spec = importlib.util.spec_from_file_location("candidate_overlap", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


overlap = _load_overlap()


def run_gh(args: list[str]) -> tuple[int, str]:
    """Run the GitHub CLI with a list of arguments; return (exit code, stdout).

    The only place that starts a process. A missing program is 127 and a timeout is
    124, so the caller counts a failure without ever seeing an error text.
    """
    try:
        done = subprocess.run(
            ["gh", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=GH_TIMEOUT,
        )
    except FileNotFoundError:
        return 127, ""
    except subprocess.TimeoutExpired:
        return 124, ""
    return done.returncode, done.stdout


def queries(description: str, count: int) -> list[str]:
    """Up to ``count`` distinct search strings made of the description's own words.

    First the title line's words, then the most frequent words, then the words of
    the paths and code spans it names, then the next most frequent words in groups
    of three.
    """
    text = overlap.without_heading(description)
    lines = [line for line in text.splitlines() if line.strip()]
    ranked = overlap.ranked_terms(text)
    named = " ".join(a or b for a, b in _PATH_LIKE.findall(text))
    groups = [
        overlap.ranked_terms(lines[0])[:TITLE_TERMS] if lines else [],
        ranked[:TERMS_PER_QUERY],
        overlap.ranked_terms(named)[:TERMS_PER_QUERY],
    ]
    groups += [
        ranked[i : i + TERMS_PER_QUERY]
        for i in range(TERMS_PER_QUERY, len(ranked), TERMS_PER_QUERY)
    ]
    out: list[str] = []
    for group in groups:
        query = " ".join(group)
        if query and query not in out:
            out.append(query)
    return out[:count]


def search(repo: str, query: str) -> list[int] | None:
    """Issue numbers returned by one read-only search, or None when the call failed."""
    code, out = run_gh(
        [
            "issue", "list", "--repo", repo, "--state", "all", "--search", query,
            "--json", "number,title,state,url", "--limit", str(SEARCH_LIMIT),
        ]
    )  # fmt: skip
    if code != 0:
        return None
    try:
        rows = json.loads(out)
    except json.JSONDecodeError:
        return None
    if not isinstance(rows, list):
        return None
    return [
        r["number"]
        for r in rows
        if isinstance(r, dict)
        and isinstance(r.get("number"), int)
        and not isinstance(r.get("number"), bool)
    ]


def fetch_issue(repo: str, number: int) -> dict | None:
    """The record of one issue (number, title, state, url, id, body), or None."""
    code, out = run_gh(["api", f"repos/{repo}/issues/{number}"])
    if code != 0:
        return None
    try:
        raw = json.loads(out)
    except json.JSONDecodeError:
        return None
    if not isinstance(raw, dict) or not isinstance(raw.get("id"), int):
        return None
    return {
        "number": number,
        "title": raw.get("title") if isinstance(raw.get("title"), str) else "",
        "state": str(raw.get("state", "")).upper(),
        "url": raw.get("html_url") if isinstance(raw.get("html_url"), str) else "",
        "id": raw["id"],
        "body": raw.get("body") if isinstance(raw.get("body"), str) else "",
    }


def collect(repo: str, description: str, depth: str) -> tuple[list[dict], dict]:
    """Run the searches and fetches; return the records and the counts."""
    planned = queries(description, SEARCHES[depth])
    counts = {
        "planned": len(planned),
        "run": 0,
        "failed": 0,
        "found": 0,
        "fetched": 0,
        "not_fetched": 0,
        "fetch_failed": 0,
    }
    order: list[int] = []
    found_by: dict[int, int] = {}
    for index, query in enumerate(planned, start=1):
        counts["run"] += 1
        numbers = search(repo, query)
        if numbers is None:
            counts["failed"] += 1
            continue
        for number in numbers:
            if number not in found_by:
                found_by[number] = index
                order.append(number)
    counts["found"] = len(order)
    records: list[dict] = []
    for number in order[: FETCH_CAPS[depth]]:
        record = fetch_issue(repo, number)
        if record is None:
            counts["fetch_failed"] += 1
            continue
        record["found_by"] = found_by[number]
        records.append(record)
    counts["fetched"] = len(records)
    counts["not_fetched"] = max(0, len(order) - FETCH_CAPS[depth])
    return records, counts


def report(counts: dict) -> list[str]:
    """The output lines: integers and one fixed reason, never any issue text."""
    lines = [
        f"searches run: {counts['run']}",
        f"searches failed: {counts['failed']}",
        f"candidates found: {counts['found']}",
        f"bodies fetched: {counts['fetched']}",
        f"bodies not fetched: {counts['not_fetched']}",
        f"body fetches failed: {counts['fetch_failed']}",
    ]
    if counts["planned"] == 0:
        lines.append("check did not run: the description has no searchable word")
    elif counts["failed"] == counts["run"]:
        lines.append("check did not run: every search failed")
    return lines


def _fail(message: str) -> None:
    print(f"fetch_candidates: {message}", file=sys.stderr)
    raise SystemExit(2)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", required=True, help="owner/repo of the origin remote")
    parser.add_argument(
        "--description", required=True, help="file with the description"
    )
    parser.add_argument("--depth", required=True, choices=sorted(SEARCHES))
    parser.add_argument("--out", required=True, help="directory for candidates.json")
    args = parser.parse_args(argv)
    if not _REPO.match(args.repo):
        _fail("--repo must look like owner/repo")
    try:
        description = Path(args.description).read_text(encoding="utf-8")
    except UnicodeDecodeError:
        _fail("the description is not valid UTF-8 text")
    except OSError as err:
        _fail(f"cannot read {err.filename or 'the description'}: {err.strerror or err}")
    out_dir = Path(args.out)
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as err:
        _fail(f"cannot create {args.out}: {err.strerror or err}")
    records, counts = collect(args.repo, description, args.depth)
    try:
        (out_dir / "candidates.json").write_text(json.dumps(records), encoding="utf-8")
    except OSError as err:
        _fail(f"cannot write candidates.json: {err.strerror or err}")
    for line in report(counts):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
