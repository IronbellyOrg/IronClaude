#!/usr/bin/env python3
"""Read every issue of the repo for the /sc:issue --create related-issue check; print counts only.

Standard library only. Create Wave 1 runs this script so that no model that holds a
shell reads the text of other people's issues: it writes that text to files that
only the Bash-free screening and judging agents of Waves 1a and 1b read.

Usage:
    fetch_candidates.py --repo <owner/repo> --out <dir> [--search <word> ...]

Without ``--search`` it reads every issue of the repo, open and closed, with one paginated read-only GET
of ``repos/<R>/issues?state=all&per_page=100`` through the GitHub CLI, and skips the
pull requests that the same endpoint lists. That read has no search and no
limit on the number of issues: a duplicate is found by reading every issue, never by
hoping a keyword search returns it. It writes:

- ``<dir>/candidates.json``: one record per issue (``number``, ``id``, ``title``,
  ``state``, ``url``, ``body``, ``labels``), newest first.
- ``<dir>/index-<k>.txt`` (k from 1): the issues in parts of at most 100 lines, one
  line per issue, ``#<number> [<STATE>] <title> :: <start of the body> :: names:
  <files and commands it names>``. Every issue is in exactly one part, and a line
  never holds a line break, so a title cannot add a line of its own.

``--search`` is the opt-in for /sc:brainstorm, which looks for work to reuse and
accepts partial coverage. It takes 1 to 5 words and makes three read-only
searches joined with ``OR``: 40 open issues, 40 closed issues and 20 pull requests
in any state. Each record also has ``type`` (``issue`` or ``pr``), ``id`` is 0
(search returns text ids), and a pull request reads ``[PR <STATE>]`` in the index.
A returned address outside ``--repo`` counts as a failed read. It prints the
issues read, the pull requests read and the index parts.

The output is integers only; without ``--search`` they are the issues read, the
pull requests skipped and the index parts. When
the read failed it prints only ``check did not run: the issues could not be read``,
writes and deletes nothing, and exits 1: a failed read is never an empty list of
issues, so the caller must stop before it posts. It never prints a title, a body or
an error text of GitHub.
Exit 2 with a one-line message on bad arguments or a directory that cannot be written.

shortcut: the index line holds the first 500 characters of the cleaned body; the
judges of Wave 1b read the whole body of every issue the screen flags. Raise
SUMMARY_CHARS when a real duplicate is missed because its overlap starts later.
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import atomic_file  # noqa: E402

PART_SIZE = 100
SUMMARY_CHARS = 500
MAX_NAMES = 8
GH_TIMEOUT = 600
_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/(?!\.{1,2}$)[A-Za-z0-9._-]{1,100}")
_JQ = (
    ".[] | if .pull_request then {pull_request: true} else {number, id, title, state,"
    " url: .html_url, body, labels: [.labels[].name]} end"
)
# No ":" or "/", so a word can never be a qualifier such as repo: or org:.
_WORD = re.compile(r"(?!-)[A-Za-z0-9_.-]{2,40}")
_SEARCHES = (
    ("issues", "issue", ["--state", "open", "--limit", "40"]),
    ("issues", "issue", ["--state", "closed", "--limit", "40"]),
    ("prs", "pr", ["--limit", "20"]),
)
_SEARCH_FIELDS = "number,title,state,url,body,labels"
_COMMENT = re.compile(r"<!--.*?-->", re.S)
_FENCE = re.compile(r"```.*?```", re.S)
_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
# Headings, "_No response_" of the issue forms, empty checkboxes, rules and table rules.
_NOISE_LINE = re.compile(
    r"^\s*(#{1,6}\s.*|_no response_|-\s*\[[ x]\]\s*|[-*_]{3,}|\|?[-: |]+\|?)\s*$", re.I
)
_NAME = re.compile(
    r"(/sc:[a-z][a-z0-9-]*"
    r"|[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*\.(?:md|py|sh|json|ya?ml|js|ts|toml)"
    r"|`[^`\s]{3,40}`)"
)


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


def read_issues(repo: str) -> tuple[list[dict], int] | None:
    """Every issue of the repo and the number of pull requests skipped, or None."""
    code, out = run_gh(
        [
            "api", "--paginate", f"repos/{repo}/issues?state=all&per_page=100",
            "--jq", _JQ,
        ]
    )  # fmt: skip
    if code != 0:
        return None
    records: list[dict] = []
    skipped = 0
    for line in out.splitlines():
        if not line.strip():
            continue
        try:
            raw = json.loads(line)
        except json.JSONDecodeError:
            return None
        if not isinstance(raw, dict):
            return None
        if raw.get("pull_request"):
            skipped += 1
            continue
        number, ident = raw.get("number"), raw.get("id")
        if not (isinstance(number, int) and isinstance(ident, int)):
            return None
        labels = raw.get("labels") if isinstance(raw.get("labels"), list) else []
        records.append(
            {
                "number": number,
                "id": ident,
                "title": raw.get("title") if isinstance(raw.get("title"), str) else "",
                "state": str(raw.get("state", "")).upper(),
                "url": raw.get("url") if isinstance(raw.get("url"), str) else "",
                "body": raw.get("body") if isinstance(raw.get("body"), str) else "",
                "labels": [x for x in labels if isinstance(x, str)],
            }
        )
    return records, skipped


def _search_record(raw: object, kind: str, prefix: str) -> dict | None:
    """One search hit as a record, or None when it is not a hit of this repository."""
    if not isinstance(raw, dict) or type(raw.get("number")) is not int:
        return None
    url = raw.get("url")
    if not isinstance(url, str) or not url.lower().startswith(prefix):
        return None
    labels = raw.get("labels") if isinstance(raw.get("labels"), list) else []
    names = [x.get("name") for x in labels if isinstance(x, dict)]
    return {
        "number": raw["number"],
        "id": 0,
        "type": kind,
        "title": raw.get("title") if isinstance(raw.get("title"), str) else "",
        "state": str(raw.get("state", "")).upper(),
        "url": url,
        "body": raw.get("body") if isinstance(raw.get("body"), str) else "",
        "labels": [x for x in names if isinstance(x, str)],
    }


def search_issues(repo: str, words: list[str]) -> list[dict] | None:
    """The hits of the three searches for the words, or None when one failed."""
    query = [words[0]]
    for word in words[1:]:
        query += ["OR", word]
    prefix = f"https://github.com/{repo}/".lower()
    records: list[dict] = []
    for noun, kind, limits in _SEARCHES:
        code, out = run_gh(
            ["search", noun, *query, "--repo", repo, *limits, "--json", _SEARCH_FIELDS]
        )
        if code != 0:
            return None
        try:
            hits = json.loads(out)
        except json.JSONDecodeError:
            return None
        if not isinstance(hits, list):
            return None
        for raw in hits:
            record = _search_record(raw, kind, prefix)
            if record is None:
                return None
            records.append(record)
    return records


def clean(body: str) -> tuple[str, list[str]]:
    """The body as one line of plain words, and the files and commands it names."""
    text = _COMMENT.sub(" ", body or "")
    names: list[str] = []
    for match in _NAME.finditer(text):
        name = match.group(0).strip("`")
        if name not in names:
            names.append(name)
    text = _LINK.sub(r"\1", _FENCE.sub(" ", text))
    kept = [line for line in text.splitlines() if not _NOISE_LINE.match(line)]
    return " ".join(" ".join(kept).split()), names


def index_line(record: dict) -> str:
    """One line for the screen: number, state, title, start of the body, names."""
    text, names = clean(record["body"])
    title = " ".join(record["title"].split())
    state = record["state"]
    if record.get("type") == "pr":
        state = f"PR {state}"
    line = f"#{record['number']} [{state}] {title} :: {text[:SUMMARY_CHARS]}"
    named = " ".join(", ".join(names[:MAX_NAMES]).split())
    return line + (f" :: names: {named}" if named else "")


def write_parts(records: list[dict], out_dir: Path) -> int:
    """Write index-<k>.txt parts of at most PART_SIZE lines; return the part count."""
    for old in out_dir.glob("index-*.txt"):
        old.unlink()
    ordered = sorted(records, key=lambda r: r["number"])
    parts = [ordered[i : i + PART_SIZE] for i in range(0, len(ordered), PART_SIZE)]
    for k, part in enumerate(parts, start=1):
        text = "\n".join(index_line(r) for r in part) + "\n"
        atomic_file.write_text(out_dir / f"index-{k}.txt", text)
    return len(parts)


def _fail(message: str) -> None:
    print(f"fetch_candidates: {message}", file=sys.stderr)
    raise SystemExit(2)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", required=True, help="owner/repo of the origin remote")
    parser.add_argument("--out", required=True, help="directory for the output files")
    parser.add_argument("--search", nargs="+", help="opt-in: 1 to 5 search words")
    args = parser.parse_args(argv)
    words = args.search
    if words and not (len(words) <= 5 and all(map(_WORD.fullmatch, words))):
        _fail("--search takes 1 to 5 words of letters, digits, '_', '.' or '-'")
    if not _REPO.fullmatch(args.repo):
        _fail("--repo must look like owner/repo")
    out_dir = Path(args.out)
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as err:
        _fail(f"cannot create {args.out}: {err.strerror or err}")
    if words:
        hits = search_issues(args.repo, words)
        result = None if hits is None else (hits, 0)
    else:
        result = read_issues(args.repo)
    if result is None:
        # A failed read writes and deletes nothing: earlier files stay as they were.
        print("check did not run: the issues could not be read")
        return 1
    records, skipped = result
    try:
        atomic_file.write_text(out_dir / "candidates.json", json.dumps(records))
        parts = write_parts(records, out_dir)
    except OSError as err:
        _fail(f"cannot write the output files: {err.strerror or err}")
    pulls = sum(r.get("type") == "pr" for r in records)
    print(f"issues read: {len(records) - pulls}")
    if words:
        print(f"pull requests read: {pulls}")
    else:
        print(f"pull requests skipped: {skipped}")
    print(f"index parts: {parts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
