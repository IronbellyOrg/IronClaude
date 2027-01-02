#!/usr/bin/env python3
"""Find our earlier related comment on an issue without showing any comment text.

    find_related_comment.py --repo <owner/repo> --issue <M> --description <file>

Wave 5 step 0 of ``--create`` posts or edits a "related" comment on an existing issue.
To edit rather than duplicate it must find its own earlier comment, and the comments
of that issue can be written by anyone who may comment on it. A model that holds a
shell must not read them, so this script lists the comments through the GitHub CLI
(read-only, every page), matches our comment itself and prints one line only:

    comment id: <number>     (the highest id among the matches)
    comment id: none

A comment matches when it was written by the signed-in user, holds the marker
``<!-- sc:issue:create-related -->`` and holds the line ``Source: /sc:issue --create
<16 hex>``, where the hex is the first 16 characters of the sha256 of the text of the
description file. A failed read prints ``comment lookup failed: <reason>`` (a fixed
phrase, never comment text) and exits 1; bad arguments exit 2. Standard library only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

MARKER = "<!-- sc:issue:create-related -->"
REPO_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/(?!\.{1,2}$)[A-Za-z0-9._-]{1,100}")
TIMEOUT = 120


def run_gh(args: list[str]) -> tuple[int, str]:
    """The only process start: the GitHub CLI with a list of arguments, no shell."""
    try:
        done = subprocess.run(
            ["gh", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=TIMEOUT,
            check=False,
        )
    except FileNotFoundError:
        return 127, ""
    except subprocess.TimeoutExpired:
        return 124, ""
    return done.returncode, done.stdout


def source_line(description: str) -> str:
    digest = hashlib.sha256(description.encode("utf-8")).hexdigest()[:16]
    return f"Source: /sc:issue --create {digest}"


def matching_id(comments: list[dict], login: str, source: str) -> int | None:
    """Highest id of a comment of ``login`` that holds the marker and the source line."""
    found = [
        c["id"]
        for c in comments
        if isinstance(c.get("id"), int)
        and (c.get("user") or {}).get("login") == login
        and isinstance(c.get("body"), str)
        and MARKER in c["body"]
        and source in c["body"].splitlines()
    ]
    return max(found) if found else None


def read_comments(repo: str, issue: int) -> list[dict] | None:
    code, out = run_gh(
        ["api", "--paginate", f"repos/{repo}/issues/{issue}/comments", "--jq", ".[]"]
    )
    if code != 0:
        return None
    comments = []
    for line in out.splitlines():
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except ValueError:
            return None
        if isinstance(item, dict):
            comments.append(item)
    return comments


def current_login() -> str | None:
    code, out = run_gh(["api", "user", "-q", ".login"])
    login = out.strip()
    return login if code == 0 and login else None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", required=True)
    parser.add_argument("--issue", required=True, type=int)
    parser.add_argument("--description", required=True)
    args = parser.parse_args(argv)
    if not REPO_RE.fullmatch(args.repo) or args.issue < 1:
        parser.error("--repo must be owner/repo and --issue a positive number")
    try:
        description = Path(args.description).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        parser.error("--description could not be read")
    login = current_login()
    comments = read_comments(args.repo, args.issue) if login else None
    if comments is None:
        print("comment lookup failed: the comments could not be read")
        return 1
    found = matching_id(comments, login, source_line(description))
    print(f"comment id: {found if found is not None else 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
