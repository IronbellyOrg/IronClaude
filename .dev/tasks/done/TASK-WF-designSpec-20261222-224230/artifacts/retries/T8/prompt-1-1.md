5d15e93115e07f9442fa7dc8d3da9862653f36a3
Review one task for spec compliance.

Task brief: ## Task 8: Add precedent matching, named-issue lookup and the derived entry

Covers: REQ-1456003

Depends on: Task 7

In `precedent_lookup.py` implement `./source.md` section 3.3 "Matching" and the derived entry: the phrases `like #<M>`, `like <M>` and `same as #<M>` in the person's description (create) or in the issue body (claim, accepted only after the Task 7 checks); a bare integer after `like` counts only when `like <M>` ends the phrase (after surrounding whitespace is stripped, the next character is the end of the text, a comma or a full stop; R-13) and the named issue passes every Task 7 check and has an entry or a derived entry, so "like 10 lines" names no precedent; otherwise tokenize the request into lower-case words, match by kind when every word of the entry's kind slug appears in the request and the kind is not `uncategorized` or `other`, rank by shared words with the basenames of the entry's `files` then by higher pull request number, return at most 3, report an entry with no kind match but at least `MIN_PATH_OVERLAP = 2` shared path words as `candidate` that fills nothing, never use `summary` for matching, and let two kind matches that disagree on `mode` or `area` fill no flag. For a named issue with no note, build a read-only `derived` entry when the issue is closed as completed and exactly one merged pull request closes it (`closingIssuesReferences` or the timeline `cross-referenced` events, as `settle.sh` `cmd_evidence` reads them at lines 1037 to 1039), leaving `kind`, `mode` and `area` unknown; zero or several closing pull requests print `no precedent for #<M> why=<token>`. Return all valid entries of one matching issue that are not in conflict as one precedent with each file tagged by its pull request, and print `precedent other PRs: #X (files not recorded)` for numbers in `other_merged_prs`. When `gh` is available, run the derived path read-only on issue 926 and record the outcome of open item O4 in `./artifacts/t8-issue-926.md`.

Acceptance criteria:
- Lookup finds precedents by kind and keywords: a request that holds the words of the kind `model-swap` finds the entry, a request without them does not, and ties go to the higher pull request number.
- A directly named precedent (`like 926`, also with a trailing newline, a comma or a full stop after it; R-13) is accepted, with or without a note on that issue, and "like 10 lines" names no precedent even when issue 10 has an entry.
- A model-swap entry whose summary fell back to `<k> files changed.` is still found by kind and path words.
- Two matching entries that disagree on `mode` or `area` fill no flag but both file lists stay available; an entry in conflict is not returned.
- `./artifacts/t8-issue-926.md` records the derived-path outcome for issue 926, or states that `gh` was not available.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:655
Global constraints: - Closeout never commits, stages, pushes or writes a repository file; the new step only posts a GitHub comment through `gh issue comment` and edits or deletes no comment. Create keeps screening and judging every flagged issue at every depth: Waves 1, 1a and 1b of `src/superclaude/skills/sc-issue-protocol/refs/create.md` and the pins at `tests/skills/test_issue_protocol.py:2163-2201` stay unchanged.
- The issue's create criterion as written (one worker instead of six, skipping the related-issue judge) is not delivered, because it cannot hold with the rule above. The plan delivers the amended form from `./source.md` section 9 (a matching precedent removes the missing-flag chooser and puts the precedent's file and test lists into the body). The pull request for this plan therefore says `Refs`, not `Fixes`, until the owner amends that criterion and the acceptance pair of `./source.md` section 7 has been run by the coordinator (it posts to GitHub and is not part of this plan; Task 14 hands it over). Owner decision 2 of `./source.md` section 9 (a second structured marked comment on a solved issue) does not block the plan: Task 4 names the new comment kind in the closeout Will Do bullet.
- Phase 0 of `./source.md` section 7 (read-only checks of the open items) is folded into the tasks that use each item, because a task that only reads is not allowed: Task 7 records O2, O8 and O12 in `./artifacts/t7-open-items.md`, Task 8 records O4, Task 11 records O10, and Task 13 confirms O5; O3 and O7 keep the fallbacks the source declares (`files_truncated` and the warning path), and O1 is quoted as reported.
- No label, no data file in the repository, no cache, no change to any `src/superclaude/agents/` file, no new `/sc:issue` flag, and no change to `src/superclaude/commands/issue.md`.
- `src/superclaude/commands/closeout.md` must stay exactly 100 lines and free of the string `src/superclaude/`; its Will Do and Will Not Do bullets must equal those of `src/superclaude/skills/sc-closeout-protocol/SKILL.md`.
- Installed primitives never name a `src/superclaude/` path: the new reader is called as `"<skill base>/scripts/precedent_lookup.py"` in `refs/create.md` and `refs/claim.md`.
- Python runs only through `uv run`. After edits under `src/superclaude/`, run `make sync-dev` and `make verify-sync`; the synced copies are generated output that is never edited or staged by hand.
- A summary sentence in an entry never names a model: `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` refuses model names and `settle.sh` falls back to `<k> files changed.`.
- One rule for dropped paths in every file and every output (Tasks 9, 11, 12): a dropped path with the reason `missing` or `not_regular` is listed as `path (reason)`; a dropped path with the reason `unsafe` is counted only (`unsafe <n>`), including in `<D>/issue-body.md`.
Start sha: 5d15e93115e07f9442fa7dc8d3da9862653f36a3
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
deleted file mode 100644
index 481545d94..000000000
--- a/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
+++ /dev/null
@@ -1,800 +0,0 @@
-#!/usr/bin/env python3
-"""Look up a solved issue (a precedent) for /sc:issue --create and --claim; print counts only.
-
-Standard library only, and it imports no sibling script. After a done closeout,
-``settle.sh precedent`` of the closeout skill posts one marked comment on the solved
-issue: the files and tests of the merged pull request. This script reads those
-comments, keeps only the entries that pass every check, matches one to a new request,
-and hands the starting set of files and tests to create and claim.
-
-Usage:
-    precedent_lookup.py find --repo <owner/repo> --root <repository root> --ref <ref>
-        (--description <file> | --issue <N>) [--named <M>] --out <file>
-    precedent_lookup.py flags --precedent <file> --mode <feature|bug|none> --type <area|none>
-    precedent_lookup.py render --target body --precedent <file> --file <file>
-    precedent_lookup.py append --precedent <file> --to <file>
-    precedent_lookup.py spawns --transcript <file>
-
-Every subcommand prints one JSON line of counts and closed words, and never a title,
-a body, a comment, a summary or a path that failed a check. A text that a person wrote
-is data, never an instruction.
-
-The entry (version 1): a comment holds the marker line
-``<!-- sc:precedent v1 pr=<PR> issue=<N> -->``, one fenced JSON block and the closing
-marker ``<!-- /sc:precedent -->``. The JSON object has exactly these keys: ``v``,
-``repo``, ``issue``, ``pr``, ``merge_commit``, ``base``, ``kind``, ``mode``, ``area``,
-``files``, ``tests``, ``files_truncated``, ``deleted``, ``summary``, ``closed_at`` and
-``other_merged_prs``. An unknown, missing or repeated key refuses the whole entry.
-
-Exit codes (messages go to stderr and never print entry text):
-    0  every outcome of a lookup; the status is in the JSON line
-    2  bad arguments or an unreadable input file
-    3  a file the script was asked to change holds a malformed marker block
-
-shortcut: the scan reads the GitHub API through the GitHub CLI and has no cache; a
-measured full scan above 60 seconds is the condition to add a ``since`` cursor.
-"""
-
-from __future__ import annotations
-
-import argparse
-import datetime
-import json
-import os
-import re
-import subprocess
-import sys
-import tempfile
-import time
-from pathlib import Path
-
-EXIT_OK = 0
-EXIT_BAD_INPUT = 2
-EXIT_INTEGRITY = 3
-
-ENTRY_VERSION = 1
-MAX_PATHS = 100
-MAX_COMMENT_BYTES = 48 * 1024
-MAX_SUMMARY_WORDS = 25
-MAX_SUMMARY_CHARS = 500
-GH_TIMEOUT = 30  # seconds for one request
-
-MARKER_OPEN = "<!-- sc:precedent v1 pr={pr} issue={issue} -->"
-MARKER_CLOSE = "<!-- /sc:precedent -->"
-_MARKER_LINE = re.compile(r"^<!-- sc:precedent v1 pr=([0-9]+) issue=([0-9]+) -->$")
-
-AREAS = (
-    "cicd",
-    "command",
-    "skill",
-    "agent",
-    "hook",
-    "cli",
-    "core",
-    "docs",
-    "tests",
-    "install",
-    "other",
-)
-MODES = ("bug", "feature", "unknown")
-
-# The same list as scripts/deny-names.txt of the closeout skill; a test pins that they agree.
-DENY_NAMES = (
-    "claude",
-    "anthropic",
-    "opus",
-    "sonnet",
-    "haiku",
-    "fable",
-    "gpt",
-    "openai",
-    "gemini",
-    "llama",
-    "mistral",
-)
-
-ENTRY_KEYS = (
-    "v",
-    "repo",
-    "issue",
-    "pr",
-    "merge_commit",
-    "base",
-    "kind",
-    "mode",
-    "area",
-    "files",
-    "tests",
-    "files_truncated",
-    "deleted",
-    "summary",
-    "closed_at",
-    "other_merged_prs",
-)
-
-# The result file ``find`` writes (templates/precedent.md lists the same keys in order).
-RESULT_KEYS = (
-    "match",
-    "issue",
-    "pr",
-    "kind",
-    "mode",
-    "area",
-    "kept-files",
-    "kept-tests",
-    "dropped",
-    "changed-since",
-    "other-prs",
-    "files-truncated",
-    "derived",
-)
-
-_REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
-_MERGE_COMMIT = re.compile(r"^[0-9a-f]{40}$")
-_BASE = re.compile(r"^[A-Za-z0-9._/-]{1,100}$")
-_KIND = re.compile(r"^[a-z][a-z0-9-]{1,39}$")
-_DATE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
-_SAFE_PATH = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9._/-]{0,299}$")
-_TEST_PATTERNS = (
-    re.compile(r"(^|/)(tests?|__tests__)/"),
-    re.compile(r"(^|/)test_[^/]*$"),
-    re.compile(r"_test\.[a-z]+$"),
-    re.compile(r"\.(test|spec)\.[a-z]+$"),
-)
-# A name inside a path or file-name token is not a match (the rule of settle.sh).
-_PATH_TOKEN = re.compile(r"[A-Za-z0-9_./-]*(/|\.[A-Za-z0-9_])[A-Za-z0-9_./-]*")
-_NAME_WORD = re.compile(
-    r"(?<![A-Za-z0-9_])(" + "|".join(DENY_NAMES) + r")(?![A-Za-z0-9_])", re.I
-)
-_FENCE_OPEN = "```json"
-_FENCE_CLOSE = "```"
-
-
-class PrecedentError(Exception):
-    """An error with the exit code the script ends with."""
-
-    def __init__(self, exit_code: int, message: str) -> None:
-        super().__init__(message)
-        self.exit_code = exit_code
-
-
-class EntryError(ValueError):
-    """An entry or a comment that fails a check; the reason is a closed word."""
-
-
-# --------------------------------------------------------------------------
-# The rules on one path and on one sentence
-# --------------------------------------------------------------------------
-
-
-def is_safe_path(path: object) -> bool:
-    """A repository path that is safe to print and to read: the rule of the design."""
-    if not isinstance(path, str) or not _SAFE_PATH.fullmatch(path):
-        return False
-    if ".." in path.split("/") or "//" in path or path.startswith(".git/"):
-        return False
-    return True
-
-
-def is_test_path(path: str) -> bool:
-    return any(pattern.search(path) for pattern in _TEST_PATTERNS)
-
-
-def names_a_model(text: str) -> bool:
-    """True when the text holds a model name as a whole word outside path tokens."""
-    return bool(_NAME_WORD.search(_PATH_TOKEN.sub(" ", text)))
-
-
-# --------------------------------------------------------------------------
-# The entry: strict parse and validation
-# --------------------------------------------------------------------------
-
-
-def _no_duplicate_keys(pairs: list[tuple[str, object]]) -> dict:
-    result: dict = {}
-    for key, value in pairs:
-        if key in result:
-            raise EntryError("repeated_key")
-        result[key] = value
-    return result
-
-
-def parse_entry_json(text: str) -> dict:
-    """Parse the JSON of an entry; a repeated key, a non-object or bad JSON refuses it."""
-    try:
-        value = json.loads(text, object_pairs_hook=_no_duplicate_keys)
-    except RecursionError as exc:
-        raise EntryError("bad_json") from exc
-    except ValueError as exc:
-        if isinstance(exc, EntryError):
-            raise
-        raise EntryError("bad_json") from exc
-    if not isinstance(value, dict):
-        raise EntryError("not_an_object")
-    return value
-
-
-def _is_int(value: object) -> bool:
-    return isinstance(value, int) and not isinstance(value, bool)
-
-
-def _is_positive_int(value: object) -> bool:
-    return _is_int(value) and value > 0  # type: ignore[operator]
-
-
-def _path_list(value: object, name: str) -> list[str]:
-    if not isinstance(value, list):
-        raise EntryError(f"{name}_type")
-    if len(value) > MAX_PATHS:
-        raise EntryError(f"{name}_too_many")
-    for item in value:
-        if not is_safe_path(item):
-            raise EntryError(f"{name}_path")
-    if len(set(value)) != len(value):
-        raise EntryError(f"{name}_repeat")
-    return value
-
-
-def validate_entry(entry: dict, repo: str | None = None) -> dict:
-    """Check every rule of section 3.2; return the entry or raise EntryError."""
-    if set(entry) != set(ENTRY_KEYS):
-        raise EntryError("keys")
-    if not _is_int(entry["v"]) or entry["v"] != ENTRY_VERSION:
-        raise EntryError("version")
-    if not isinstance(entry["repo"], str) or not _REPO.fullmatch(entry["repo"]):
-        raise EntryError("repo")
-    if repo is not None and entry["repo"].lower() != repo.lower():
-        raise EntryError("other_repo")
-    for key in ("issue", "pr"):
-        if not _is_positive_int(entry[key]):
-            raise EntryError(key)
-    if not isinstance(entry["merge_commit"], str) or not _MERGE_COMMIT.fullmatch(
-        entry["merge_commit"]
-    ):
-        raise EntryError("merge_commit")
-    if not isinstance(entry["base"], str) or not _BASE.fullmatch(entry["base"]):
-        raise EntryError("base")
-    if not isinstance(entry["kind"], str) or not _KIND.fullmatch(entry["kind"]):
-        raise EntryError("kind")
-    if entry["mode"] not in MODES:
-        raise EntryError("mode")
-    if entry["area"] not in AREAS:
-        raise EntryError("area")
-    files = _path_list(entry["files"], "files")
-    tests = _path_list(entry["tests"], "tests")
-    deleted = _path_list(entry["deleted"], "deleted")
-    if not set(tests) <= set(files) or not all(is_test_path(p) for p in tests):
-        raise EntryError("tests")
-    if set(deleted) & set(files):
-        raise EntryError("deleted_overlap")
-    if not isinstance(entry["files_truncated"], bool):
-        raise EntryError("files_truncated")
-    summary = entry["summary"]
-    if (
-        not isinstance(summary, str)
-        or not summary.strip()
-        or len(summary) > MAX_SUMMARY_CHARS
-        or len(summary.split()) > MAX_SUMMARY_WORDS
-        or any(ord(ch) < 32 for ch in summary)
-        or names_a_model(summary)
-    ):
-        raise EntryError("summary")
-    closed = entry["closed_at"]
-    if not isinstance(closed, str) or not _DATE.fullmatch(closed):
-        raise EntryError("closed_at")
-    try:
-        datetime.date.fromisoformat(closed)
-    except ValueError as exc:
-        raise EntryError("closed_at") from exc
-    others = entry["other_merged_prs"]
-    if not isinstance(others, list) or not all(_is_positive_int(n) for n in others):
-        raise EntryError("other_merged_prs")
-    if len(others) > MAX_PATHS:
-        raise EntryError("other_merged_prs")
-    return entry
-
-
-def parse_comment(body: str, repo: str | None = None) -> dict:
-    """The validated entry of one comment body, or EntryError.
-
-    The marker line, one fenced JSON block and the closing marker are found by their
-    lines; the ``pr=`` and ``issue=`` of the marker must equal the payload.
-    """
-    if len(body.encode("utf-8")) > MAX_COMMENT_BYTES:
-        raise EntryError("too_large")
-    lines = body.splitlines()
-    starts = [i for i, ln in enumerate(lines) if ln.startswith("<!-- sc:precedent")]
-    ends = [i for i, ln in enumerate(lines) if ln.strip() == MARKER_CLOSE]
-    if len(starts) != 1 or len(ends) != 1 or ends[0] < starts[0]:
-        raise EntryError("marker_block")
-    marker = _MARKER_LINE.fullmatch(lines[starts[0]].strip())
-    if not marker:
-        raise EntryError("marker_line")
-    inner = lines[starts[0] + 1 : ends[0]]
-    opens = [i for i, ln in enumerate(inner) if ln.strip() == _FENCE_OPEN]
-    closes = [i for i, ln in enumerate(inner) if ln.strip() == _FENCE_CLOSE]
-    if len(opens) != 1 or len(closes) != 1 or closes[0] < opens[0]:
-        raise EntryError("fence")
-    if any(ln.strip() for ln in inner[: opens[0]] + inner[closes[0] + 1 :]):
-        raise EntryError("outside_text")
-    entry = validate_entry(
-        parse_entry_json("\n".join(inner[opens[0] + 1 : closes[0]])), repo
-    )
-    if (entry["pr"], entry["issue"]) != (int(marker[1]), int(marker[2])):
-        raise EntryError("marker_mismatch")
-    return entry
-
-
-# --------------------------------------------------------------------------
-# Read-only access to GitHub
-# --------------------------------------------------------------------------
-
-# The one place that starts a process. Only these reads are allowed: a GET of the API,
-# ``issue view`` and ``pr view``. An allow-list, not a list of write flags: a flag that is
-# not named here (``-X``, ``--method``, ``-f``, ``-F``, ``--field``, ``--raw-field``,
-# ``--input``, with or without the value attached) is refused.
-_READ_ONLY = (("api",), ("issue", "view"), ("pr", "view"))
-_FLAG_ALONE = {"--paginate"}
-_FLAG_WITH_VALUE = {"--jq", "--json", "--repo"}
-
-
-def gh_args_are_read_only(args: list[str]) -> bool:
-    """True when the argument list is one of the allowed read-only forms."""
-    head = next((h for h in _READ_ONLY if tuple(args[: len(h)]) == h), None)
-    if head is None:
-        return False
-    rest = args[len(head) :]
-    index = 0
-    while index < len(rest):
-        arg = rest[index]
-        if arg in _FLAG_WITH_VALUE:
-            if index + 1 >= len(rest):
-                return False
-            index += (
-                2  # the value (a jq program, a field list, a repository) is not a flag
-            )
-            continue
-        if arg in _FLAG_ALONE:
-            index += 1
-            continue
-        if arg.startswith("-"):
-            return False
-        index += 1
-    return True
-
-
-def _run(args: list[str], timeout: float = GH_TIMEOUT) -> tuple[int, str, str]:
-    """Run the GitHub CLI with a read-only argument list; return (code, stdout, stderr).
-
-    The only place that starts a process. A write form is refused before any process
-    starts. A missing program is 127 and a timeout is 124, so the caller counts a
-    failure; the error text is only looked at for one closed word and never printed.
-    """
-    if not gh_args_are_read_only(args):
-        raise PrecedentError(EXIT_BAD_INPUT, "a GitHub call that is not a read")
-    try:
-        done = subprocess.run(
-            ["gh", *args],
-            capture_output=True,
-            text=True,
-            encoding="utf-8",
-            errors="replace",
-            timeout=timeout,
-            stdin=subprocess.DEVNULL,
-        )
-    except FileNotFoundError:
-        return 127, "", ""
-    except subprocess.TimeoutExpired:
-        return 124, "", ""
-    return done.returncode, done.stdout, done.stderr
-
-
-def run_gh(args: list[str], timeout: float = GH_TIMEOUT) -> tuple[int, str]:
-    """``_run`` without the error text: (exit code, stdout)."""
-    code, out, _ = _run(args, timeout)
-    return code, out
-
-
-# --------------------------------------------------------------------------
-# The scan: marked comments, the trust filter and the state checks
-# --------------------------------------------------------------------------
-
-TOTAL_LIMIT = 120  # seconds for one find, permission, state and timeline reads included
-PAGE_SIZE = 100
-MAX_PAGES = 500
-TRUSTED_ASSOCIATIONS = ("OWNER", "MEMBER", "COLLABORATOR")
-TRUSTED_ROLES = ("admin", "maintain", "write", "triage")
-_LOGIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._\[\]-]*")
-_ROLE = re.compile(r"[A-Za-z_-]{1,30}")
-_ISSUE_URL = re.compile(r"/issues/([0-9]+)")
-_ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
-
-_COMMENTS_JQ = (
-    '.[] | select((.body // "") | contains("<!-- sc:precedent v1")) | '
-    '{issue_url: (.issue_url // ""), login: (.user.login // ""), '
-    'assoc: (.author_association // ""), body: (.body // "")}'
-)
-_CLOSED_JQ = (
-    '.[] | select(has("pull_request") | not) | select(.state_reason == "completed") '
-    "| .number"
-)
-_ONE_ISSUE_JQ = (
-    '[.state, (.state_reason // ""), (has("pull_request") | tostring)] | @tsv'
-)
-_REOPENED_JQ = '.[] | select(.event == "reopened") | .created_at'
-
-
-class Unavailable(Exception):
-    """A read that did not finish: the lookup is `unavailable`, never `none`."""
-
-    def __init__(self, why: str) -> None:
-        super().__init__(why)
-        self.why = why
-
-
-class Reader:
-    """Read-only GitHub access for one lookup, with a call count and a time budget.
-
-    ``runner`` is ``_run`` unless a test passes a fake; ``clock`` is the time source.
-    Every request is limited to ``per_request`` seconds and the whole lookup to
-    ``total`` seconds; running out of either is ``Unavailable``.
-    """
-
-    def __init__(
-        self,
-        repo: str,
-        runner=None,
-        clock=None,
-        total: float = TOTAL_LIMIT,
-        per_request: float = GH_TIMEOUT,
-    ) -> None:
-        self.repo = repo
-        self.runner = runner or _run
-        self.clock = clock or time.monotonic
-        self.total = total
-        self.per_request = per_request
-        self.started = self.clock()
-        self.calls = 0
-
-    def elapsed(self) -> float:
-        return self.clock() - self.started
-
-    def get(self, args: list[str]) -> tuple[int, str, str]:
-        remaining = self.total - self.elapsed()
-        if remaining <= 0:
-            raise Unavailable("time_limit")
-        self.calls += 1
-        code, out, err = self.runner(args, min(self.per_request, remaining))
-        if code == 124 or self.elapsed() > self.total:
-            raise Unavailable("time_limit")
-        return code, out, err
-
-    def lines(self, args: list[str], why: str) -> list[str]:
-        code, out, _ = self.get(args)
-        if code != 0:
-            raise Unavailable(why)
-        return [ln for ln in out.splitlines() if ln.strip()]
-
-
-class ScanResult:
-    """The valid entries of a scan and the counts of what was left out (no text)."""
-
-    def __init__(self) -> None:
-        self.entries: list[dict] = []
-        self.comments = 0
-        self.untrusted = 0
-        self.invalid = 0
-        self.conflicts: list[tuple[int, int]] = []
-        # Issues with a conflicting key: their match is unavailable, so none of their
-        # entries is returned (flags and body get nothing from them).
-        self.unavailable_issues: set[int] = set()
-        self.dropped: dict[str, int] = {}
-
-    def drop(self, reason: str) -> None:
-        self.dropped[reason] = self.dropped.get(reason, 0) + 1
-
-
-def is_trusted(reader: Reader, cache: dict[str, bool], login: str, assoc: str) -> bool:
-    """The author rule of the closeout skill: association first, then the permission.
-
-    A failed permission lookup is ``Unavailable``: it is neither trusted nor invalid.
-    """
-    if assoc not in TRUSTED_ASSOCIATIONS or not _LOGIN.fullmatch(login):
-        return False
-    if login in cache:
-        return cache[login]
-    code, out, err = reader.get(
-        ["api", f"repos/{reader.repo}/collaborators/{login}/permission",
-         "--jq", ".role_name"]
-    )  # fmt: skip
-    role = out.strip()
-    if code == 0 and role in TRUSTED_ROLES:
-        cache[login] = True
-    elif code == 0 and _ROLE.fullmatch(role):
-        cache[login] = False
-    else:  # any failed lookup, a 404 included, is never read as "not trusted"
-        raise Unavailable("permission")
-    return cache[login]
-
-
-def read_pages(reader: Reader, path: str, program: str) -> list[str]:
-    """The output lines of a list read page by page: one request per page of 100.
-
-    ``path`` already holds ``per_page=100``. Each answer starts with the number of rows
-    of the page, so the last page is the one with fewer than 100 rows. A request holds
-    one page, so the per-request limit cannot be hit by a long list, and the total limit
-    still bounds the whole read. A page that cannot be read, or a list longer than
-    ``MAX_PAGES`` pages, is ``Unavailable``: the read is complete or it is nothing.
-    """
-    lines: list[str] = []
-    for page in range(1, MAX_PAGES + 1):
-        answer = reader.lines(
-            ["api", f"{path}&page={page}", "--jq", f"(length | tostring), ({program})"],
-            "page",
-        )
-        if not answer or not answer[0].isdigit():
-            raise Unavailable("page")
-        lines.extend(answer[1:])
-        if int(answer[0]) < PAGE_SIZE:
-            return lines
-    raise Unavailable("page")
-
-
-def read_marker_comments(reader: Reader, issue: int | None) -> list[dict]:
-    """Every comment that holds the marker: of the whole repository, or of one issue."""
-    path = (
-        f"repos/{reader.repo}/issues/comments?per_page={PAGE_SIZE}"
-        if issue is None
-        else f"repos/{reader.repo}/issues/{issue}/comments?per_page={PAGE_SIZE}"
-    )
-    records = []
-    for line in read_pages(reader, path, _COMMENTS_JQ):
-        try:
-            record = json.loads(line)
-        except ValueError as exc:
-            raise Unavailable("page") from exc
-        if not isinstance(record, dict) or not all(
-            isinstance(record.get(k), str)
-            for k in ("issue_url", "login", "assoc", "body")
-        ):
-            raise Unavailable("page")
-        records.append(record)
-    return records
-
-
-def closed_completed(reader: Reader, issue: int | None) -> set[int]:
-    """The issues closed as completed: all of them, or the one named issue."""
-    if issue is None:
-        path = f"repos/{reader.repo}/issues?state=closed&per_page={PAGE_SIZE}"
-        return {int(n) for n in read_pages(reader, path, _CLOSED_JQ) if n.isdigit()}
-    rows = reader.lines(
-        ["api", f"repos/{reader.repo}/issues/{issue}", "--jq", _ONE_ISSUE_JQ], "state"
-    )
-    parts = rows[0].split("\t") if rows else []
-    if len(parts) != 3:
-        raise Unavailable("state")
-    return (
-        {issue}
-        if parts[:1] == ["closed"] and parts[1:] == ["completed", "false"]
-        else set()
-    )
-
-
-def check_state(reader: Reader, entry: dict, closed: set[int]) -> str | None:
-    """None when the entry still holds now, else the closed word of the check it fails."""
-    if entry["issue"] not in closed:
-        return "issue_state"
-    code, out, err = reader.get(
-        ["api", f"repos/{reader.repo}/pulls/{entry['pr']}", "--jq", ".merged"]
-    )
-    if code == 0 and out.strip() == "true":
-        pass
-    elif code == 0 and out.strip() == "false" or (code != 0 and "HTTP 404" in err):
-        return "pr_state"
-    else:
-        raise Unavailable("state")
-    path = f"repos/{reader.repo}/issues/{entry['issue']}/timeline?per_page=100"
-    for line in reader.lines(
-        ["api", "--paginate", path, "--jq", _REOPENED_JQ], "timeline"
-    ):
-        if not _ISO_DATE.match(line):
-            raise Unavailable("timeline")
-        if line[:10] >= entry["closed_at"]:
-            return "reopened"
-    return None
-
-
-def scan(reader: Reader, issue: int | None = None) -> ScanResult:
-    """Read the marked comments, apply the trust filter and the checks, return the entries.
-
-    ``issue`` limits the scan to one named issue (no scan of every closed issue). Two
-    different trusted payloads for one (issue, pull request) skip that key and count one
-    conflict; two identical payloads are one entry. Raises ``Unavailable`` on any failed
-    page, permission lookup or state read, or when the time budget runs out.
-    """
-    result = ScanResult()
-    cache: dict[str, bool] = {}
-    groups: dict[tuple[int, int], list[dict]] = {}
-    for record in read_marker_comments(reader, issue):
-        result.comments += 1
-        if not is_trusted(reader, cache, record["login"], record["assoc"]):
-            result.untrusted += 1
-            continue
-        try:
-            entry = parse_comment(record["body"], reader.repo)
-        except EntryError:
-            result.invalid += 1
-            continue
-        found = _ISSUE_URL.search(record["issue_url"])
-        if not found or int(found[1]) != entry["issue"]:
-            result.invalid += 1  # a comment on one issue that records another
-            continue
-        groups.setdefault((entry["issue"], entry["pr"]), []).append(entry)
-    candidates = []
-    for key in sorted(groups):
-        group = groups[key]
-        if any(other != group[0] for other in group[1:]):
-            result.conflicts.append(key)
-            result.unavailable_issues.add(key[0])
-        else:
-            candidates.append(group[0])
-    candidates = [c for c in candidates if c["issue"] not in result.unavailable_issues]
-    if candidates:
-        closed = closed_completed(reader, issue)
-        for entry in candidates:
-            reason = check_state(reader, entry, closed)
-            if reason:
-                result.drop(reason)
-            else:
-                result.entries.append(entry)
-    return result
-
-
-# --------------------------------------------------------------------------
-# Files
-# --------------------------------------------------------------------------
-
-
-def _atomic_write(path: Path, text: str) -> None:
-    directory = path.parent if str(path.parent) else Path(".")
-    try:
-        directory.mkdir(parents=True, exist_ok=True)
-        handle, temp = tempfile.mkstemp(
-            dir=directory, prefix=f".{path.name}.", suffix=".tmp"
-        )
-        try:
-            with os.fdopen(handle, "w", encoding="utf-8", newline="") as stream:
-                stream.write(text)
-            os.replace(temp, path)
-        except BaseException:
-            Path(temp).unlink(missing_ok=True)
-            raise
-    except OSError as exc:
-        raise PrecedentError(EXIT_BAD_INPUT, f"cannot write {path.name}") from exc
-
-
-def _read_text(path: Path, what: str) -> str:
-    try:
-        return path.read_text(encoding="utf-8")
-    except (OSError, UnicodeDecodeError) as exc:
-        raise PrecedentError(EXIT_BAD_INPUT, f"cannot read the {what}") from exc
-
-
-# --------------------------------------------------------------------------
-# Commands (the bodies of find, flags, render, append and spawns come in later steps)
-# --------------------------------------------------------------------------
-
-
-def _not_built(args: argparse.Namespace) -> int:
-    raise PrecedentError(
-        EXIT_BAD_INPUT, f"the {args.command} subcommand is built in a later step"
-    )
-
-
-def _counts(reader: Reader, result: ScanResult | None, **extra: object) -> dict:
-    """The counts of a lookup: numbers and closed words only, never text."""
-    line: dict = dict(extra)
-    if result is not None:
-        line.update(
-            entries=len(result.entries),
-            comments=result.comments,
-            untrusted=result.untrusted,
-            invalid=result.invalid,
-            conflict=len(result.conflicts),
-            unavailable_issues=len(result.unavailable_issues),
-            dropped=sum(result.dropped.values()),
-        )
-    line.update(calls=reader.calls, elapsed=round(reader.elapsed(), 1))
-    return line
-
-
-def cmd_find(args: argparse.Namespace) -> int:
-    if not _REPO.fullmatch(args.repo):
-        raise PrecedentError(EXIT_BAD_INPUT, "--repo must look like owner/repo")
-    reader = Reader(args.repo)
-    try:
-        result = scan(reader, args.named)
-    except Unavailable as exc:
-        print(json.dumps(_counts(reader, None, status="unavailable", why=exc.why)))
-        return EXIT_OK
-    print(json.dumps(_counts(reader, result, status="scanned")))
-    for issue, pr in result.conflicts:
-        print(f"precedent conflict: #{issue} (PR #{pr})")
-    return EXIT_OK
-
-
-def _positive(text: str) -> int:
-    if not text.isdigit() or int(text) <= 0:
-        raise argparse.ArgumentTypeError("must be a positive number")
-    return int(text)
-
-
-def build_parser() -> argparse.ArgumentParser:
-    # allow_abbrev=False: only the exact option names exist.
-    parser = argparse.ArgumentParser(
-        description=__doc__.splitlines()[0], allow_abbrev=False
-    )
-    sub = parser.add_subparsers(dest="command", required=True)
-
-    find = sub.add_parser(
-        "find",
-        help="scan, filter, match, check and write the result",
-        allow_abbrev=False,
-    )
-    find.add_argument("--repo", required=True, help="owner/repo of the origin remote")
-    find.add_argument("--root", required=True, help="the repository root")
-    find.add_argument(
-        "--ref", required=True, help="HEAD in create, origin/<base> in claim"
-    )
-    source = find.add_mutually_exclusive_group(required=True)
-    source.add_argument("--description", help="file holding the person's request")
-    source.add_argument("--issue", type=_positive, help="the claimed issue number")
-    find.add_argument("--named", type=_positive, help="a named issue number")
-    find.add_argument("--out", required=True, help="the result file to write")
-    find.set_defaults(func=cmd_find)
-
-    flags = sub.add_parser(
-        "flags", help="decide the missing-flag fill", allow_abbrev=False
-    )
-    flags.add_argument("--precedent", required=True, help="the result file of find")
-    flags.add_argument("--mode", required=True, choices=("feature", "bug", "none"))
-    flags.add_argument("--type", required=True, choices=(*AREAS, "none"))
-    flags.set_defaults(func=_not_built)
-
-    render = sub.add_parser(
-        "render", help="append the four lines to an issue body", allow_abbrev=False
-    )
-    render.add_argument("--target", required=True, choices=("body",))
-    render.add_argument("--precedent", required=True)
-    render.add_argument("--file", required=True)
-    render.set_defaults(func=_not_built)
-
-    append = sub.add_parser(
-        "append", help="add or replace the block of a claim summary", allow_abbrev=False
-    )
-    append.add_argument("--precedent", required=True)
-    append.add_argument("--to", required=True)
-    append.set_defaults(func=_not_built)
-
-    spawns = sub.add_parser(
-        "spawns",
-        help="count the Agent calls of a session transcript",
-        allow_abbrev=False,
-    )
-    spawns.add_argument("--transcript", required=True)
-    spawns.set_defaults(func=_not_built)
-    return parser
-
-
-def main(argv: list[str] | None = None) -> int:
-    argv = sys.argv[1:] if argv is None else argv
-    args = build_parser().parse_args(argv)
-    try:
-        return args.func(args)
-    except PrecedentError as exc:
-        print(f"E-PRECEDENT-{exc.exit_code}: {exc}", file=sys.stderr)
-        return exc.exit_code
-
-
-if __name__ == "__main__":
-    sys.exit(main())
diff --git a/tests/skills/test_issue_precedent.py b/tests/skills/test_issue_precedent.py
deleted file mode 100644
index c2f438d77..000000000
--- a/tests/skills/test_issue_precedent.py
+++ /dev/null
@@ -1,941 +0,0 @@
-"""Tests for scripts/precedent_lookup.py of the issue skill (issue 1456).
-
-The script reads the marked precedent comment that ``settle.sh precedent`` of the
-closeout skill posts on a solved issue. This file loads it by path, like
-``test_issue_criteria.py`` does, and pins the entry rules, the safe-path rule, the
-read-only GitHub access and the closed result file.
-"""
-
-from __future__ import annotations
-
-import ast
-import importlib.util
-import json
-import re
-import subprocess
-import sys
-from pathlib import Path
-
-import pytest
-
-ROOT = Path(__file__).resolve().parents[2]
-SKILL_DIR = ROOT / "src" / "superclaude" / "skills" / "sc-issue-protocol"
-SCRIPT = SKILL_DIR / "scripts" / "precedent_lookup.py"
-TEMPLATE = SKILL_DIR / "templates" / "precedent.md"
-CLOSEOUT_DENY = (
-    ROOT
-    / "src"
-    / "superclaude"
-    / "skills"
-    / "sc-closeout-protocol"
-    / "scripts"
-    / "deny-names.txt"
-)
-
-
-def _load():
-    spec = importlib.util.spec_from_file_location("precedent_lookup_under_test", SCRIPT)
-    module = importlib.util.module_from_spec(spec)
-    sys.modules[spec.name] = module
-    spec.loader.exec_module(module)
-    return module
-
-
-pl = _load()
-
-REPO = "acme/widgets"
-MERGE = "abcdef0123456789abcdef0123456789abcdef01"  # pragma: allowlist secret
-
-
-def good_entry(**changes: object) -> dict:
-    entry = {
-        "v": 1,
-        "repo": REPO,
-        "issue": 12,
-        "pr": 34,
-        "merge_commit": MERGE,
-        "base": "main",
-        "kind": "model-swap",
-        "mode": "feature",
-        "area": "skill",
-        "files": ["src/a.py", "tests/test_a.py", "docs/guide.md"],
-        "tests": ["tests/test_a.py"],
-        "files_truncated": False,
-        "deleted": ["src/old.py"],
-        "summary": "Moved the widget to the new engine.",
-        "closed_at": "2026-12-01",
-        "other_merged_prs": [40, 41],
-    }
-    entry.update(changes)
-    return entry
-
-
-def comment_body(entry: dict, pr: int = 34, issue: int = 12) -> str:
-    return (
-        "## In plain words\n\nBackground: a record.\n"
-        "What each answer does: No answer needed.\nRisks: none.\n\n"
-        f"<!-- sc:precedent v1 pr={pr} issue={issue} -->\n"
-        f"```json\n{json.dumps(entry, indent=2, sort_keys=True)}\n```\n"
-        "<!-- /sc:precedent -->\n"
-    )
-
-
-def refused(entry: dict, reason: str | None = None) -> str:
-    with pytest.raises(pl.EntryError) as caught:
-        pl.validate_entry(entry, REPO)
-    if reason is not None:
-        assert str(caught.value) == reason
-    return str(caught.value)
-
-
-# --- the entry --------------------------------------------------------------------
-
-
-def test_an_entry_with_every_field_validates():
-    entry = good_entry()
-    assert pl.validate_entry(entry, REPO) is entry
-    assert set(entry) == set(pl.ENTRY_KEYS)
-    # issue number, kind, changed files, tests, pull request number and a one-line summary
-    for key in ("issue", "kind", "files", "tests", "pr", "summary"):
-        assert key in pl.ENTRY_KEYS
-
-
-@pytest.mark.parametrize("key", pl.ENTRY_KEYS)
-def test_an_entry_missing_a_field_is_refused(key):
-    entry = good_entry()
-    del entry[key]
-    refused(entry, "keys")
-
-
-def test_an_entry_with_an_unknown_key_is_refused():
-    refused(good_entry(extra="x"), "keys")
-
-
-@pytest.mark.parametrize(
-    ("key", "value"),
-    [
-        ("v", "1"),
-        ("v", True),
-        ("repo", 5),
-        ("issue", "12"),
-        ("issue", True),
-        ("pr", 3.5),
-        ("merge_commit", 7),
-        ("base", None),
-        ("kind", 1),
-        ("mode", None),
-        ("area", ["skill"]),
-        ("files", "a.py"),
-        ("tests", None),
-        ("files_truncated", "no"),
-        ("deleted", {}),
-        ("summary", ["x"]),
-        ("closed_at", 20261201),
-        ("other_merged_prs", "40"),
-    ],
-)
-def test_an_entry_with_a_wrong_type_is_refused(key, value):
-    refused(good_entry(**{key: value}))
-
-
-@pytest.mark.parametrize(
-    ("key", "value"),
-    [
-        ("repo", REPO + "\n"),
-        ("merge_commit", MERGE + "\n"),
-        ("base", "main\n"),
-        ("kind", "model-swap\n"),
-        ("closed_at", "2026-12-01\n"),
-    ],
-)
-def test_a_value_with_a_trailing_line_break_is_refused(key, value):
-    refused(good_entry(**{key: value}))
-
-
-def test_a_marker_line_with_a_trailing_line_break_is_refused():
-    body = comment_body(good_entry())
-    assert pl.parse_comment(body, REPO)
-    with pytest.raises(pl.EntryError):
-        pl.parse_comment(body.replace("issue=12 -->", "issue=12\n-->"), REPO)
-
-
-def test_a_repository_that_is_not_the_origin_is_refused():
-    refused(good_entry(repo="other/widgets"), "other_repo")
-    assert pl.validate_entry(good_entry(repo="ACME/Widgets"), REPO)  # case-insensitive
-
-
-@pytest.mark.parametrize(
-    "commit", ["abc", "g" * 40, "A" * 40, MERGE + "0", MERGE[:-1], ""]
-)
-def test_a_merge_commit_that_is_not_40_hex_characters_is_refused(commit):
-    refused(good_entry(merge_commit=commit), "merge_commit")
-
-
-@pytest.mark.parametrize("base", ["", "a b", "x" * 101, "main;rm", "ma`in`"])
-def test_a_bad_base_is_refused(base):
-    refused(good_entry(base=base), "base")
-
-
-@pytest.mark.parametrize("kind", ["", "a", "Model", "model swap", "-x", "1x", "x" * 41])
-def test_a_bad_kind_is_refused(kind):
-    refused(good_entry(kind=kind), "kind")
-
-
-@pytest.mark.parametrize("area", ["", "Skill", "skills", "docs tests", "web"])
-def test_an_area_outside_the_eleven_values_is_refused(area):
-    refused(good_entry(area=area), "area")
-    assert len(pl.AREAS) == 11
-
-
-@pytest.mark.parametrize("mode", ["", "Bug", "task"])
-def test_a_bad_mode_is_refused(mode):
-    refused(good_entry(mode=mode), "mode")
-
-
-def test_a_summary_of_more_than_25_words_is_refused():
-    assert pl.validate_entry(good_entry(summary=" ".join(["w"] * 25)), REPO)
-    refused(good_entry(summary=" ".join(["w"] * 26)), "summary")
-    refused(good_entry(summary=""), "summary")
-    refused(good_entry(summary="line one\nline two"), "summary")
-
-
-@pytest.mark.parametrize("name", pl.DENY_NAMES)
-def test_a_summary_that_names_a_model_is_refused(name):
-    refused(good_entry(summary=f"Swapped the {name.upper()} setting."), "summary")
-    # a name inside a path or file-name token is not a match
-    ok = good_entry(summary=f"Edited skills/{name}.md and {name}.py only.")
-    assert pl.validate_entry(ok, REPO)
-
-
-@pytest.mark.parametrize(
-    "date", ["2026-13-01", "2026-02-30", "26-12-01", "2026-12-1", "", "2026/12/01"]
-)
-def test_a_closed_at_that_is_not_a_date_is_refused(date):
-    refused(good_entry(closed_at=date), "closed_at")
-
-
-@pytest.mark.parametrize("others", [["40"], [40.5], [True], [0], [-1], {"a": 1}, None])
-def test_a_non_integer_in_other_merged_prs_is_refused(others):
-    refused(good_entry(other_merged_prs=others), "other_merged_prs")
-
-
-def test_a_key_that_appears_twice_is_refused():
-    text = json.dumps(good_entry())
-    text = text.replace('"v": 1', '"v": 1, "v": 1', 1)
-    with pytest.raises(pl.EntryError) as caught:
-        pl.parse_entry_json(text)
-    assert str(caught.value) == "repeated_key"
-    with pytest.raises(pl.EntryError):
-        pl.parse_entry_json("[1]")
-    with pytest.raises(pl.EntryError):
-        pl.parse_entry_json("{not json")
-
-
-def test_the_lists_are_capped_and_disjoint():
-    many = [f"src/f{i}.py" for i in range(101)]
-    refused(good_entry(files=many, tests=[]), "files_too_many")
-    refused(good_entry(deleted=many), "deleted_too_many")
-    refused(good_entry(tests=["src/a.py"]), "tests")  # not a test path
-    refused(good_entry(tests=["tests/other.py"]), "tests")  # not in files
-    refused(good_entry(deleted=["src/a.py"]), "deleted_overlap")
-    refused(good_entry(files=["src/a.py", "src/a.py"], tests=[]), "files_repeat")
-    ok = [f"src/f{i}.py" for i in range(100)]
-    assert pl.validate_entry(good_entry(files=ok, tests=[], deleted=ok[:0]), REPO)
-
-
-# --- the safe-path rule -----------------------------------------------------------
-
-BAD_PATHS = [
-    "../x",
-    "a/../x",
-    "/etc/x",
-    "a b",
-    "a`id`.py",
-    "$(id).py",
-    "a$(id)/x.py",
-    "a;b",
-    "a\nb",
-    "a//b",
-    ".git/config",
-    ".hidden/x",
-    "",
-    "x" * 301,
-    "a\\b",
-    "a|b",
-    "é.py",
-    "a.py\n",
-    "\n",
-    "a.py\r",
-]
-
-
-@pytest.mark.parametrize("path", BAD_PATHS)
-def test_unsafe_paths_are_refused_and_never_reach_the_error_text(path):
-    assert not pl.is_safe_path(path)
-    for key in ("files", "deleted"):
-        reason = refused(good_entry(**{key: [path], "tests": []}))
-        assert path.strip() == "" or path not in reason
-    assert not pl.is_safe_path(None) and not pl.is_safe_path(5)
-
-
-@pytest.mark.parametrize(
-    "path", ["a.py", "src/a/b-c_d.py", "_x/y.md", "A" * 300, "docs/a.b.c", "a/./b"]
-)
-def test_safe_paths_pass(path):
-    assert pl.is_safe_path(path)
-
-
-@pytest.mark.parametrize(
-    ("path", "expected"),
-    [
-        ("tests/a.py", True),
-        ("test/a.py", True),
-        ("src/__tests__/a.js", True),
-        ("src/test_a.py", True),
-        ("src/a_test.go", True),
-        ("src/a.test.ts", True),
-        ("src/a.spec.js", True),
-        ("src/attests.py", False),
-        ("src/testing/a.py", False),
-        ("src/a.py", False),
-    ],
-)
-def test_the_tests_subset_rule(path, expected):
-    assert pl.is_test_path(path) is expected
-
-
-# --- the comment ------------------------------------------------------------------
-
-
-def test_a_comment_parses_to_its_entry():
-    assert pl.parse_comment(comment_body(good_entry()), REPO) == good_entry()
-
-
-@pytest.mark.parametrize(
-    ("body", "reason"),
-    [
-        ("no marker at all", "marker_block"),
-        (comment_body(good_entry()).replace("v1 pr=34", "v2 pr=34"), "marker_line"),
-        (comment_body(good_entry(), pr=35), "marker_mismatch"),
-        (comment_body(good_entry(), issue=13), "marker_mismatch"),
-        (comment_body(good_entry()) + comment_body(good_entry()), "marker_block"),
-        (
-            comment_body(good_entry()).replace("<!-- /sc:precedent -->", ""),
-            "marker_block",
-        ),
-        (comment_body(good_entry()).replace("```json", "```"), "fence"),
-        (
-            comment_body(good_entry()).replace(
-                "<!-- /sc:precedent -->", "text after\n<!-- /sc:precedent -->"
-            ),
-            "outside_text",
-        ),
-        ("x" * (pl.MAX_COMMENT_BYTES + 1), "too_large"),
-    ],
-)
-def test_a_malformed_comment_is_refused(body, reason):
-    with pytest.raises(pl.EntryError) as caught:
-        pl.parse_comment(body, REPO)
-    assert str(caught.value) == reason
-
-
-# --- read-only access, standard library only --------------------------------------
-
-
-@pytest.mark.parametrize(
-    "args",
-    [
-        ["api", "--paginate", "repos/a/b/issues?state=closed&per_page=100"],
-        ["api", "repos/a/b/pulls/3", "--jq", ".merged"],
-        ["issue", "view", "3", "--repo", "a/b", "--json", "state"],
-        ["pr", "view", "3", "--repo", "a/b", "--json", "mergedAt"],
-    ],
-)
-def test_the_allowed_github_forms_are_reads(args):
-    assert pl.gh_args_are_read_only(args)
-
-
-@pytest.mark.parametrize(
-    "args",
-    [
-        ["api", "-X", "POST", "repos/a/b/issues"],
-        ["api", "--method", "DELETE", "repos/a/b/issues/comments/1"],
-        ["api", "--method=PATCH", "x"],
-        ["api", "repos/a/b/issues", "-f", "title=x"],
-        ["api", "repos/a/b/issues", "-F", "title=x"],
-        ["api", "repos/a/b/issues", "--field", "a=b"],
-        ["api", "repos/a/b/issues", "--input", "x.json"],
-        ["api", "repos/a/b/issues", "-ftitle=x"],
-        ["api", "repos/a/b/issues", "-Ftitle=x"],
-        ["api", "repos/a/b/issues", "--raw-field=title=x"],
-        ["api", "repos/a/b/issues", "--field=title=x"],
-        ["api", "repos/a/b/issues", "--input=x.json"],
-        ["api", "repos/a/b/issues", "-XPOST"],
-        ["api", "repos/a/b/issues", "-H", "Accept: x"],
-        ["api", "--jq", ".x", "-X", "POST", "repos/a/b/issues"],
-        ["api", "repos/a/b/issues", "--jq"],
-        ["issue", "view", "3", "--web"],
-        ["pr", "view", "3", "--comments", "-X", "PUT"],
-        ["issue", "comment", "3", "--body", "x"],
-        ["issue", "close", "3"],
-        ["issue", "edit", "3"],
-        ["pr", "merge", "3"],
-        ["pr", "comment", "3"],
-        ["label", "create", "x"],
-        [],
-    ],
-)
-def test_a_write_form_is_refused_before_any_process_starts(args, monkeypatch):
-    def boom(*a, **k):
-        raise AssertionError("a process was started")
-
-    monkeypatch.setattr(pl.subprocess, "run", boom)
-    assert not pl.gh_args_are_read_only(args)
-    with pytest.raises(pl.PrecedentError) as caught:
-        pl.run_gh(args)
-    assert caught.value.exit_code == pl.EXIT_BAD_INPUT
-
-
-def test_run_gh_maps_a_missing_program_and_a_timeout_to_codes(monkeypatch):
-    def missing(*a, **k):
-        raise FileNotFoundError
-
-    def slow(*a, **k):
-        raise subprocess.TimeoutExpired("gh", 1)
-
-    monkeypatch.setattr(pl.subprocess, "run", missing)
-    assert pl.run_gh(["api", "x"]) == (127, "")
-    monkeypatch.setattr(pl.subprocess, "run", slow)
-    assert pl.run_gh(["api", "x"]) == (124, "")
-
-
-def test_the_script_is_standalone_standard_library_only():
-    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
-    names = set()
-    for node in ast.walk(tree):
-        if isinstance(node, ast.Import):
-            names |= {a.name.split(".")[0] for a in node.names}
-        elif isinstance(node, ast.ImportFrom):
-            assert node.level == 0, "a relative import"
-            names.add((node.module or "").split(".")[0])
-    assert names <= set(sys.stdlib_module_names), names - set(sys.stdlib_module_names)
-    text = SCRIPT.read_text(encoding="utf-8")
-    assert "src/superclaude" not in text
-    assert "subprocess.run(" in text and text.count("subprocess.run(") == 1
-
-
-def test_the_model_name_list_is_the_one_of_the_closeout_skill():
-    names = [
-        line.strip()
-        for line in CLOSEOUT_DENY.read_text(encoding="utf-8").splitlines()
-        if line.strip() and not line.startswith("#")
-    ]
-    assert list(pl.DENY_NAMES) == names
-
-
-# --- the result file and the parser ----------------------------------------------
-
-
-def test_the_result_template_lists_the_closed_keys_in_order():
-    text = TEMPLATE.read_text(encoding="utf-8")
-    keys = re.findall(r"^([a-z][a-z-]*): ", text, re.M)
-    assert tuple(keys) == pl.RESULT_KEYS
-    assert "```" not in text
-
-
-def test_the_parser_has_the_five_subcommands_and_exit_codes():
-    parser = pl.build_parser()
-    ns = parser.parse_args(
-        [
-            "find", "--repo", REPO, "--root", ".", "--ref", "HEAD",
-            "--description", "d.md", "--out", "o.md",
-        ]
-    )  # fmt: skip
-    assert ns.command == "find" and ns.named is None
-    ns = parser.parse_args(
-        ["find", "--repo", REPO, "--root", ".", "--ref", "x", "--issue", "7",
-         "--named", "9", "--out", "o.md"]
-    )  # fmt: skip
-    assert (ns.issue, ns.named) == (7, 9)
-    ns = parser.parse_args(
-        ["flags", "--precedent", "p.md", "--mode", "none", "--type", "docs"]
-    )
-    assert ns.command == "flags"
-    ns = parser.parse_args(
-        ["render", "--target", "body", "--precedent", "p.md", "--file", "b.md"]
-    )
-    assert ns.command == "render"
-    assert (
-        parser.parse_args(["append", "--precedent", "p", "--to", "s"]).command
-        == "append"
-    )
-    assert parser.parse_args(["spawns", "--transcript", "t"]).command == "spawns"
-    assert (pl.EXIT_OK, pl.EXIT_BAD_INPUT, pl.EXIT_INTEGRITY) == (0, 2, 3)
-
-
-@pytest.mark.parametrize(
-    "argv",
-    [
-        [],
-        ["bogus"],
-        ["find", "--repo", REPO],
-        ["find", "--repo", REPO, "--root", ".", "--ref", "x", "--out", "o"],
-        ["find", "--repo", REPO, "--root", ".", "--ref", "x", "--out", "o",
-         "--description", "d", "--issue", "3"],
-        ["find", "--repo", REPO, "--root", ".", "--ref", "x", "--out", "o",
-         "--issue", "0"],
-        ["flags", "--precedent", "p", "--mode", "task", "--type", "docs"],
-        ["flags", "--precedent", "p", "--mode", "none", "--type", "web"],
-        ["render", "--target", "summary", "--precedent", "p", "--file", "f"],
-        ["--abbrev"],
-    ],
-)  # fmt: skip
-def test_bad_arguments_exit_2(argv):
-    with pytest.raises(SystemExit) as caught:
-        pl.build_parser().parse_args(argv)
-    assert caught.value.code == 2
-
-
-def test_the_script_runs_and_reports_help():
-    done = subprocess.run(
-        [sys.executable, str(SCRIPT), "--help"], capture_output=True, text=True
-    )
-    assert done.returncode == 0 and "find" in done.stdout
-    done = subprocess.run(
-        [sys.executable, str(SCRIPT), "bogus"], capture_output=True, text=True
-    )
-    assert done.returncode == 2
-
-
-def test_atomic_write_replaces_the_file(tmp_path):
-    target = tmp_path / "sub" / "out.md"
-    pl._atomic_write(target, "one")
-    pl._atomic_write(target, "two")
-    assert target.read_text(encoding="utf-8") == "two"
-    assert [p.name for p in target.parent.iterdir()] == ["out.md"]
-    (tmp_path / "plain").write_text("f", encoding="utf-8")
-    with pytest.raises(pl.PrecedentError) as caught:
-        pl._atomic_write(tmp_path / "plain" / "x", "y")
-    assert caught.value.exit_code == pl.EXIT_BAD_INPUT
-
-
-# --- the scan, the trust filter and the state checks (Task 7) ---------------------
-
-
-class FakeGh:
-    """A runner for ``Reader``: answers the read-only calls of the scan from a model."""
-
-    def __init__(self) -> None:
-        self.comments: list[dict] = []  # issue, login, assoc, body
-        self.closed = {12}  # closed as completed
-        self.issues: dict[int, tuple[str, str, bool]] = {}  # state, reason, is a pr
-        self.merged = {34: True}
-        self.timeline: dict[int, list[str]] = {}
-        self.perms: dict[str, str] = {"maint": "maintain"}
-        self.fail: list[str] = []  # a call whose text holds one of these fails
-        self.calls: list[list[str]] = []
-        self.clock = 0.0
-        self.tick = 0.0
-        self.noise = 0  # extra rows in each list that the jq filter drops
-
-    def add(
-        self, entry=None, *, pr=34, issue=12, login="maint", assoc="MEMBER", body=None
-    ):
-        entry = good_entry(pr=pr, issue=issue) if entry is None else entry
-        self.comments.append(
-            {
-                "issue": issue,
-                "login": login,
-                "assoc": assoc,
-                "body": body if body is not None else comment_body(entry, pr, issue),
-            }
-        )
-
-    @staticmethod
-    def _page(text: str, rows: list) -> list:
-        page = int(text.split("&page=")[1].split()[0])
-        return rows[(page - 1) * 100 : page * 100]
-
-    def __call__(self, args, timeout):
-        self.calls.append(args)
-        self.clock += self.tick
-        text = " ".join(args)
-        if any(word in text for word in self.fail):
-            return 1, "", "HTTP 502"
-        repo = f"repos/{REPO}/"
-        if "/collaborators/" in text:
-            login = text.split("/collaborators/")[1].split("/")[0]
-            if login not in self.perms:
-                return 1, "", "gh: Not Found (HTTP 404)"
-            return 0, self.perms[login] + "\n", ""
-        if "/timeline" in text:
-            issue = int(text.split("/issues/")[1].split("/")[0])
-            return 0, "".join(f"{d}\n" for d in self.timeline.get(issue, [])), ""
-        if "/pulls/" in text:
-            pr = int(text.split("/pulls/")[1].split()[0])
-            if pr not in self.merged:
-                return 1, "", "gh: Not Found (HTTP 404)"
-            return 0, ("true" if self.merged[pr] else "false") + "\n", ""
-        if "/comments" in text:
-            scope = text.split(repo)[1].split("/comments")[0]
-            rows = [
-                c for c in self.comments
-                if scope == "issues" or scope == f"issues/{c['issue']}"
-            ]  # fmt: skip
-            page = self._page(text, rows + [None] * self.noise)
-            out = "".join(
-                json.dumps(
-                    {
-                        "issue_url": f"https://api.github.com/{repo}issues/{c['issue']}",
-                        "login": c["login"],
-                        "assoc": c["assoc"],
-                        "body": c["body"],
-                    }
-                )
-                + "\n"
-                for c in page
-                if c is not None
-            )
-            return 0, f"{len(page)}\n{out}", ""
-        if "issues?state=closed" in text:
-            page = self._page(text, sorted(self.closed) + [None] * self.noise)
-            lines = "".join(f"{n}\n" for n in page if n is not None)
-            return 0, f"{len(page)}\n{lines}", ""
-        if "--jq [.state" in text:
-            issue = int(text.split("/issues/")[1].split()[0])
-            state, reason, is_pr = self.issues.get(
-                issue,
-                ("closed", "completed", False)
-                if issue in self.closed
-                else ("open", "", False),
-            )
-            return 0, f"{state}\t{reason}\t{str(is_pr).lower()}\n", ""
-        raise AssertionError(f"unexpected call: {args}")
-
-
-REAL_READER = pl.Reader  # a test may replace pl.Reader; this keeps the class itself
-
-
-def fake_reader(fake: FakeGh, **kwargs) -> "pl.Reader":
-    return REAL_READER(REPO, runner=fake, clock=lambda: fake.clock, **kwargs)
-
-
-def found(fake: FakeGh, issue=None):
-    return pl.scan(fake_reader(fake), issue)
-
-
-def test_a_valid_entry_is_found_by_its_marker():
-    fake = FakeGh()
-    fake.add()
-    result = found(fake)
-    assert result.entries == [good_entry()]
-    assert (result.untrusted, result.invalid, result.conflicts, result.dropped) == (
-        0,
-        0,
-        [],
-        {},
-    )
-
-
-def test_entries_that_fail_a_check_are_dropped_and_counted():
-    fake = FakeGh()
-    fake.closed = {12, 13, 14, 15, 16, 17}
-    fake.merged.update({35: True, 36: False, 37: True, 38: True, 39: True})
-    fake.timeline[17] = ["2026-12-02"]
-    fake.add(good_entry(pr=35, issue=13), pr=35, issue=13)  # kept
-    fake.add(good_entry(pr=36, issue=14), pr=36, issue=14)  # pull request not merged
-    fake.add(good_entry(pr=37, issue=18), pr=37, issue=18)  # issue 18 is open
-    fake.add(
-        good_entry(pr=38, issue=16), pr=38, issue=16, login="stranger", assoc="NONE"
-    )
-    fake.add(good_entry(pr=39, issue=17), pr=39, issue=17)  # reopened after closed_at
-    fake.add(good_entry(repo="other/widgets", pr=40, issue=15), pr=40, issue=15)
-    fake.add(
-        good_entry(pr=41, issue=15),
-        pr=41,
-        issue=15,
-        body=comment_body(good_entry(pr=42, issue=15), 41, 15),
-    )
-    fake.add(good_entry(pr=43, issue=15, v=2), pr=43, issue=15)  # bad schema
-    fake.add(good_entry(pr=44, issue=15), pr=44, issue=14)  # recorded on another issue
-    result = found(fake)
-    assert [(e["issue"], e["pr"]) for e in result.entries] == [(13, 35)]
-    assert result.untrusted == 1
-    assert result.invalid == 4
-    assert result.dropped == {"pr_state": 1, "issue_state": 1, "reopened": 1}
-    assert result.comments == 9
-
-
-def test_an_issue_closed_as_not_planned_is_dropped():
-    fake = FakeGh()
-    fake.closed = set()  # 12 is closed but not as completed: not in the completed set
-    fake.add()
-    result = found(fake)
-    assert result.entries == [] and result.dropped == {"issue_state": 1}
-
-
-@pytest.mark.parametrize(
-    ("assoc", "perm", "kept"),
-    [
-        ("OWNER", "admin", True),
-        ("MEMBER", "maintain", True),
-        ("COLLABORATOR", "write", True),
-        ("COLLABORATOR", "triage", True),
-        ("COLLABORATOR", "read", False),
-        ("MEMBER", "none", False),
-        ("CONTRIBUTOR", "write", False),
-        ("NONE", "admin", False),
-    ],
-)
-def test_the_trust_filter_needs_the_association_and_the_permission(assoc, perm, kept):
-    fake = FakeGh()
-    fake.perms = {} if perm is None else {"someone": perm}
-    fake.add(login="someone", assoc=assoc)
-    result = found(fake)
-    assert (len(result.entries) == 1) is kept
-    assert result.untrusted == (0 if kept else 1) and result.invalid == 0
-
-
-def test_a_permission_lookup_that_answers_404_is_unavailable_not_untrusted():
-    fake = FakeGh()
-    fake.perms = {}  # the fake answers 404 for a login it does not know
-    fake.add(login="someone", assoc="MEMBER")
-    reader = fake_reader(fake)
-    with pytest.raises(pl.Unavailable) as caught:
-        pl.scan(reader)
-    assert caught.value.why == "permission"
-
-
-def test_a_failed_permission_lookup_is_unavailable_and_adds_nothing():
-    fake = FakeGh()
-    fake.fail = ["/collaborators/"]
-    fake.add()
-    fake.add(good_entry(pr=35), pr=35)
-    reader = fake_reader(fake)
-    with pytest.raises(pl.Unavailable) as caught:
-        pl.scan(reader)
-    assert caught.value.why == "permission"
-
-
-def test_the_permission_lookup_runs_once_per_login():
-    fake = FakeGh()
-    fake.merged[35] = True
-    fake.add()
-    fake.add(good_entry(pr=35), pr=35)
-    fake.add(good_entry(pr=36), pr=36, login="stranger", assoc="NONE")
-    found(fake)
-    perm_calls = [c for c in fake.calls if any("/collaborators/" in a for a in c)]
-    assert len(perm_calls) == 1
-
-
-@pytest.mark.parametrize(
-    ("word", "why"),
-    [
-        ("issues/comments", "page"),
-        ("issues?state=closed", "page"),
-        ("/pulls/", "state"),
-        ("/timeline", "timeline"),
-    ],
-)
-def test_a_failed_read_is_unavailable_never_none(word, why):
-    fake = FakeGh()
-    fake.fail = [word]
-    fake.add()
-    with pytest.raises(pl.Unavailable) as caught:
-        pl.scan(fake_reader(fake))
-    assert caught.value.why == why
-
-
-def test_a_page_that_is_not_json_is_unavailable():
-    fake = FakeGh()
-    fake.add()
-    original = fake.__call__
-
-    def broken(args, timeout):
-        code, out, err = original(args, timeout)
-        return (
-            (code, "not json\n", err)
-            if "issues/comments" in " ".join(args)
-            else (code, out, err)
-        )
-
-    with pytest.raises(pl.Unavailable):
-        pl.scan(pl.Reader(REPO, runner=broken))
-
-
-def test_a_list_longer_than_one_page_is_read_page_by_page():
-    fake = FakeGh()
-    fake.noise = 250  # 250 other comments and 250 other closed rows, 3 pages each
-    fake.add()
-    result = found(fake)
-    assert len(result.entries) == 1
-    pages = [c for c in fake.calls if any("issues/comments" in a for a in c)]
-    assert len(pages) == 3
-    assert all("--paginate" not in c for c in pages)
-
-
-def test_a_list_with_more_pages_than_the_cap_is_unavailable(monkeypatch):
-    monkeypatch.setattr(pl, "MAX_PAGES", 2)
-    fake = FakeGh()
-    fake.noise = 450
-    fake.add()
-    with pytest.raises(pl.Unavailable) as caught:
-        pl.scan(fake_reader(fake))
-    assert caught.value.why == "page"
-
-
-def test_a_time_limit_hit_is_unavailable():
-    fake = FakeGh()
-    fake.tick = 50.0  # every call takes 50 seconds on the fake clock
-    fake.add()
-    reader = fake_reader(fake)
-    with pytest.raises(pl.Unavailable) as caught:
-        pl.scan(reader)
-    assert caught.value.why == "time_limit"
-    assert reader.calls <= 3 and reader.elapsed() > pl.TOTAL_LIMIT - 1
-
-
-def test_a_request_that_times_out_is_unavailable():
-    def slow(args, timeout):
-        return 124, "", ""
-
-    with pytest.raises(pl.Unavailable) as caught:
-        pl.scan(pl.Reader(REPO, runner=slow))
-    assert caught.value.why == "time_limit"
-
-
-def test_two_different_trusted_payloads_for_one_key_are_a_conflict():
-    fake = FakeGh()
-    fake.closed = {12, 13}
-    fake.add()
-    fake.add(good_entry(files=["src/b.py"], tests=[]))
-    fake.add(good_entry(pr=35), pr=35)  # another pull request of the same issue
-    fake.add(good_entry(pr=36, issue=13), pr=36, issue=13)
-    fake.merged.update({35: True, 36: True})
-    result = found(fake)
-    assert result.conflicts == [(12, 34)]
-    # The match of issue 12 is unavailable: none of its entries is returned.
-    assert result.unavailable_issues == {12}
-    assert [(e["issue"], e["pr"]) for e in result.entries] == [(13, 36)]
-
-
-def test_two_identical_payloads_are_one_entry():
-    fake = FakeGh()
-    fake.add()
-    fake.add()
-    result = found(fake)
-    assert len(result.entries) == 1 and result.conflicts == []
-
-
-def test_a_payload_that_differs_only_from_an_untrusted_author_is_no_conflict():
-    fake = FakeGh()
-    fake.add()
-    fake.add(good_entry(files=["src/b.py"], tests=[]), login="stranger", assoc="NONE")
-    result = found(fake)
-    assert result.conflicts == [] and len(result.entries) == 1
-
-
-@pytest.mark.parametrize(
-    ("reopened", "dropped"),
-    [("2026-12-02", True), ("2026-12-01", True), ("2026-11-30", False)],
-    ids=["after", "same-day", "before"],
-)
-def test_a_reopen_is_compared_by_date_with_closed_at(reopened, dropped):
-    fake = FakeGh()
-    fake.timeline[12] = [reopened]
-    fake.add()  # closed_at is 2026-12-01
-    result = found(fake)
-    assert (result.entries == []) is dropped
-    assert result.dropped == ({"reopened": 1} if dropped else {})
-
-
-def test_a_named_issue_is_read_without_scanning_every_closed_issue():
-    fake = FakeGh()
-    fake.closed = {12, 13}
-    fake.add()
-    fake.add(good_entry(pr=35, issue=13), pr=35, issue=13)
-    fake.merged[35] = True
-    result = found(fake, 12)
-    assert [(e["issue"], e["pr"]) for e in result.entries] == [(12, 34)]
-    texts = [" ".join(c) for c in fake.calls]
-    assert not any("issues/comments" in t or "issues?state=closed" in t for t in texts)
-    assert any("issues/12/comments" in t for t in texts)
-
-
-@pytest.mark.parametrize(
-    "setup",
-    ["other_repo", "unmerged", "reopened", "stranger", "open"],
-)
-def test_a_named_issue_that_fails_a_check_is_rejected(setup):
-    fake = FakeGh()
-    if setup == "other_repo":
-        fake.add(good_entry(repo="other/widgets"))
-    elif setup == "unmerged":
-        fake.merged[34] = False
-        fake.add()
-    elif setup == "reopened":
-        fake.timeline[12] = ["2026-12-05"]
-        fake.add()
-    elif setup == "stranger":
-        fake.add(login="stranger", assoc="NONE")
-    else:
-        fake.closed = set()
-        fake.add()
-    assert found(fake, 12).entries == []
-
-
-def test_find_prints_counts_and_the_conflict_line_only(monkeypatch, capsys):
-    fake = FakeGh()
-    fake.add()
-    fake.add(good_entry(files=["src/b.py"], tests=[]))
-    monkeypatch.setattr(pl, "Reader", lambda repo: fake_reader(fake))
-    args = pl.build_parser().parse_args(
-        [
-            "find",
-            "--repo",
-            REPO,
-            "--root",
-            ".",
-            "--ref",
-            "HEAD",
-            "--issue",
-            "7",
-            "--out",
-            "o",
-        ]
-    )
-    assert pl.cmd_find(args) == pl.EXIT_OK
-    lines = capsys.readouterr().out.splitlines()
-    status = json.loads(lines[0])
-    assert status["conflict"] == 1 and status["calls"] == len(fake.calls)
-    assert status["unavailable_issues"] == 1
-    assert "elapsed" in status
-    assert lines[1:] == ["precedent conflict: #12 (PR #34)"]
-    for text in lines:
-        assert "src/" not in text and "widget" not in text.lower()
-
-
-def test_find_reports_unavailable_with_a_closed_word(monkeypatch, capsys):
-    fake = FakeGh()
-    fake.fail = ["/collaborators/"]
-    fake.add()
-    monkeypatch.setattr(pl, "Reader", lambda repo: fake_reader(fake))
-    args = pl.build_parser().parse_args(
-        [
-            "find",
-            "--repo",
-            REPO,
-            "--root",
-            ".",
-            "--ref",
-            "HEAD",
-            "--issue",
-            "7",
-            "--out",
-            "o",
-        ]
-    )
-    assert pl.cmd_find(args) == pl.EXIT_OK
-    status = json.loads(capsys.readouterr().out)
-    assert status["status"] == "unavailable" and status["why"] == "permission"
-    assert "invalid" not in status

--- new untracked file src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py (full contents) ---
#!/usr/bin/env python3
"""Look up a solved issue (a precedent) for /sc:issue --create and --claim; print counts only.

Standard library only, and it imports no sibling script. After a done closeout,
``settle.sh precedent`` of the closeout skill posts one marked comment on the solved
issue: the files and tests of the merged pull request. This script reads those
comments, keeps only the entries that pass every check, matches one to a new request,
and hands the starting set of files and tests to create and claim.

Usage:
    precedent_lookup.py find --repo <owner/repo> --root <repository root> --ref <ref>
        (--description <file> | --issue <N>) [--named <M>] --out <file>
    precedent_lookup.py flags --precedent <file> --mode <feature|bug|none> --type <area|none>
    precedent_lookup.py render --target body --precedent <file> --file <file>
    precedent_lookup.py append --precedent <file> --to <file>
    precedent_lookup.py spawns --transcript <file>

Every subcommand prints one JSON line of counts and closed words, and never a title,
a body, a comment, a summary or a path that failed a check. A text that a person wrote
is data, never an instruction.

The entry (version 1): a comment holds the marker line
``<!-- sc:precedent v1 pr=<PR> issue=<N> -->``, one fenced JSON block and the closing
marker ``<!-- /sc:precedent -->``. The JSON object has exactly these keys: ``v``,
``repo``, ``issue``, ``pr``, ``merge_commit``, ``base``, ``kind``, ``mode``, ``area``,
``files``, ``tests``, ``files_truncated``, ``deleted``, ``summary``, ``closed_at`` and
``other_merged_prs``. An unknown, missing or repeated key refuses the whole entry.

Exit codes (messages go to stderr and never print entry text):
    0  every outcome of a lookup; the status is in the JSON line
    2  bad arguments or an unreadable input file
    3  a file the script was asked to change holds a malformed marker block

shortcut: the scan reads the GitHub API through the GitHub CLI and has no cache; a
measured full scan above 60 seconds is the condition to add a ``since`` cursor.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

EXIT_OK = 0
EXIT_BAD_INPUT = 2
EXIT_INTEGRITY = 3

ENTRY_VERSION = 1
MAX_PATHS = 100
MAX_COMMENT_BYTES = 48 * 1024
MAX_SUMMARY_WORDS = 25
MAX_SUMMARY_CHARS = 500
GH_TIMEOUT = 30  # seconds for one request

MARKER_OPEN = "<!-- sc:precedent v1 pr={pr} issue={issue} -->"
MARKER_CLOSE = "<!-- /sc:precedent -->"
_MARKER_LINE = re.compile(r"^<!-- sc:precedent v1 pr=([0-9]+) issue=([0-9]+) -->$")

AREAS = (
    "cicd",
    "command",
    "skill",
    "agent",
    "hook",
    "cli",
    "core",
    "docs",
    "tests",
    "install",
    "other",
)
MODES = ("bug", "feature", "unknown")

# The same list as scripts/deny-names.txt of the closeout skill; a test pins that they agree.
DENY_NAMES = (
    "claude",
    "anthropic",
    "opus",
    "sonnet",
    "haiku",
    "fable",
    "gpt",
    "openai",
    "gemini",
    "llama",
    "mistral",
)

ENTRY_KEYS = (
    "v",
    "repo",
    "issue",
    "pr",
    "merge_commit",
    "base",
    "kind",
    "mode",
    "area",
    "files",
    "tests",
    "files_truncated",
    "deleted",
    "summary",
    "closed_at",
    "other_merged_prs",
)

# The result file ``find`` writes (templates/precedent.md lists the same keys in order).
RESULT_KEYS = (
    "match",
    "issue",
    "pr",
    "kind",
    "mode",
    "area",
    "kept-files",
    "kept-tests",
    "dropped",
    "changed-since",
    "other-prs",
    "files-truncated",
    "derived",
)

_REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
_MERGE_COMMIT = re.compile(r"^[0-9a-f]{40}$")
_BASE = re.compile(r"^[A-Za-z0-9._/-]{1,100}$")
_KIND = re.compile(r"^[a-z][a-z0-9-]{1,39}$")
_DATE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
_SAFE_PATH = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9._/-]{0,299}$")
_TEST_PATTERNS = (
    re.compile(r"(^|/)(tests?|__tests__)/"),
    re.compile(r"(^|/)test_[^/]*$"),
    re.compile(r"_test\.[a-z]+$"),
    re.compile(r"\.(test|spec)\.[a-z]+$"),
)
# A name inside a path or file-name token is not a match (the rule of settle.sh).
_PATH_TOKEN = re.compile(r"[A-Za-z0-9_./-]*(/|\.[A-Za-z0-9_])[A-Za-z0-9_./-]*")
_NAME_WORD = re.compile(
    r"(?<![A-Za-z0-9_])(" + "|".join(DENY_NAMES) + r")(?![A-Za-z0-9_])", re.I
)
_FENCE_OPEN = "```json"
_FENCE_CLOSE = "```"


class PrecedentError(Exception):
    """An error with the exit code the script ends with."""

    def __init__(self, exit_code: int, message: str) -> None:
        super().__init__(message)
        self.exit_code = exit_code


class EntryError(ValueError):
    """An entry or a comment that fails a check; the reason is a closed word."""


# --------------------------------------------------------------------------
# The rules on one path and on one sentence
# --------------------------------------------------------------------------


def is_safe_path(path: object) -> bool:
    """A repository path that is safe to print and to read: the rule of the design."""
    if not isinstance(path, str) or not _SAFE_PATH.fullmatch(path):
        return False
    if ".." in path.split("/") or "//" in path or path.startswith(".git/"):
        return False
    return True


def is_test_path(path: str) -> bool:
    return any(pattern.search(path) for pattern in _TEST_PATTERNS)


def names_a_model(text: str) -> bool:
    """True when the text holds a model name as a whole word outside path tokens."""
    return bool(_NAME_WORD.search(_PATH_TOKEN.sub(" ", text)))


# --------------------------------------------------------------------------
# The entry: strict parse and validation
# --------------------------------------------------------------------------


def _no_duplicate_keys(pairs: list[tuple[str, object]]) -> dict:
    result: dict = {}
    for key, value in pairs:
        if key in result:
            raise EntryError("repeated_key")
        result[key] = value
    return result


def parse_entry_json(text: str) -> dict:
    """Parse the JSON of an entry; a repeated key, a non-object or bad JSON refuses it."""
    try:
        value = json.loads(text, object_pairs_hook=_no_duplicate_keys)
    except RecursionError as exc:
        raise EntryError("bad_json") from exc
    except ValueError as exc:
        if isinstance(exc, EntryError):
            raise
        raise EntryError("bad_json") from exc
    if not isinstance(value, dict):
        raise EntryError("not_an_object")
    return value


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_positive_int(value: object) -> bool:
    return _is_int(value) and value > 0  # type: ignore[operator]


def _path_list(value: object, name: str) -> list[str]:
    if not isinstance(value, list):
        raise EntryError(f"{name}_type")
    if len(value) > MAX_PATHS:
        raise EntryError(f"{name}_too_many")
    for item in value:
        if not is_safe_path(item):
            raise EntryError(f"{name}_path")
    if len(set(value)) != len(value):
        raise EntryError(f"{name}_repeat")
    return value


def validate_entry(entry: dict, repo: str | None = None) -> dict:
    """Check every rule of section 3.2; return the entry or raise EntryError."""
    if set(entry) != set(ENTRY_KEYS):
        raise EntryError("keys")
    if not _is_int(entry["v"]) or entry["v"] != ENTRY_VERSION:
        raise EntryError("version")
    if not isinstance(entry["repo"], str) or not _REPO.fullmatch(entry["repo"]):
        raise EntryError("repo")
    if repo is not None and entry["repo"].lower() != repo.lower():
        raise EntryError("other_repo")
    for key in ("issue", "pr"):
        if not _is_positive_int(entry[key]):
            raise EntryError(key)
    if not isinstance(entry["merge_commit"], str) or not _MERGE_COMMIT.fullmatch(
        entry["merge_commit"]
    ):
        raise EntryError("merge_commit")
    if not isinstance(entry["base"], str) or not _BASE.fullmatch(entry["base"]):
        raise EntryError("base")
    if not isinstance(entry["kind"], str) or not _KIND.fullmatch(entry["kind"]):
        raise EntryError("kind")
    if entry["mode"] not in MODES:
        raise EntryError("mode")
    if entry["area"] not in AREAS:
        raise EntryError("area")
    files = _path_list(entry["files"], "files")
    tests = _path_list(entry["tests"], "tests")
    deleted = _path_list(entry["deleted"], "deleted")
    if not set(tests) <= set(files) or not all(is_test_path(p) for p in tests):
        raise EntryError("tests")
    if set(deleted) & set(files):
        raise EntryError("deleted_overlap")
    if not isinstance(entry["files_truncated"], bool):
        raise EntryError("files_truncated")
    summary = entry["summary"]
    if (
        not isinstance(summary, str)
        or not summary.strip()
        or len(summary) > MAX_SUMMARY_CHARS
        or len(summary.split()) > MAX_SUMMARY_WORDS
        or any(ord(ch) < 32 for ch in summary)
        or names_a_model(summary)
    ):
        raise EntryError("summary")
    closed = entry["closed_at"]
    if not isinstance(closed, str) or not _DATE.fullmatch(closed):
        raise EntryError("closed_at")
    try:
        datetime.date.fromisoformat(closed)
    except ValueError as exc:
        raise EntryError("closed_at") from exc
    others = entry["other_merged_prs"]
    if not isinstance(others, list) or not all(_is_positive_int(n) for n in others):
        raise EntryError("other_merged_prs")
    if len(others) > MAX_PATHS:
        raise EntryError("other_merged_prs")
    return entry


def parse_comment(body: str, repo: str | None = None) -> dict:
    """The validated entry of one comment body, or EntryError.

    The marker line, one fenced JSON block and the closing marker are found by their
    lines; the ``pr=`` and ``issue=`` of the marker must equal the payload.
    """
    if len(body.encode("utf-8")) > MAX_COMMENT_BYTES:
        raise EntryError("too_large")
    lines = body.splitlines()
    starts = [i for i, ln in enumerate(lines) if ln.startswith("<!-- sc:precedent")]
    ends = [i for i, ln in enumerate(lines) if ln.strip() == MARKER_CLOSE]
    if len(starts) != 1 or len(ends) != 1 or ends[0] < starts[0]:
        raise EntryError("marker_block")
    marker = _MARKER_LINE.fullmatch(lines[starts[0]].strip())
    if not marker:
        raise EntryError("marker_line")
    inner = lines[starts[0] + 1 : ends[0]]
    opens = [i for i, ln in enumerate(inner) if ln.strip() == _FENCE_OPEN]
    closes = [i for i, ln in enumerate(inner) if ln.strip() == _FENCE_CLOSE]
    if len(opens) != 1 or len(closes) != 1 or closes[0] < opens[0]:
        raise EntryError("fence")
    if any(ln.strip() for ln in inner[: opens[0]] + inner[closes[0] + 1 :]):
        raise EntryError("outside_text")
    entry = validate_entry(
        parse_entry_json("\n".join(inner[opens[0] + 1 : closes[0]])), repo
    )
    if (entry["pr"], entry["issue"]) != (int(marker[1]), int(marker[2])):
        raise EntryError("marker_mismatch")
    return entry


# --------------------------------------------------------------------------
# Read-only access to GitHub
# --------------------------------------------------------------------------

# The one place that starts a process. Only these reads are allowed: a GET of the API,
# ``issue view`` and ``pr view``. An allow-list, not a list of write flags: a flag that is
# not named here (``-X``, ``--method``, ``-f``, ``-F``, ``--field``, ``--raw-field``,
# ``--input``, with or without the value attached) is refused.
_READ_ONLY = (("api",), ("issue", "view"), ("pr", "view"))
_FLAG_ALONE = {"--paginate"}
_FLAG_WITH_VALUE = {"--jq", "--json", "--repo"}


def gh_args_are_read_only(args: list[str]) -> bool:
    """True when the argument list is one of the allowed read-only forms."""
    head = next((h for h in _READ_ONLY if tuple(args[: len(h)]) == h), None)
    if head is None:
        return False
    rest = args[len(head) :]
    index = 0
    while index < len(rest):
        arg = rest[index]
        if arg in _FLAG_WITH_VALUE:
            if index + 1 >= len(rest):
                return False
            index += (
                2  # the value (a jq program, a field list, a repository) is not a flag
            )
            continue
        if arg in _FLAG_ALONE:
            index += 1
            continue
        if arg.startswith("-"):
            return False
        index += 1
    return True


def _run(args: list[str], timeout: float = GH_TIMEOUT) -> tuple[int, str, str]:
    """Run the GitHub CLI with a read-only argument list; return (code, stdout, stderr).

    The only place that starts a process. A write form is refused before any process
    starts. A missing program is 127 and a timeout is 124, so the caller counts a
    failure; the error text is only looked at for one closed word and never printed.
    """
    if not gh_args_are_read_only(args):
        raise PrecedentError(EXIT_BAD_INPUT, "a GitHub call that is not a read")
    try:
        done = subprocess.run(
            ["gh", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            stdin=subprocess.DEVNULL,
        )
    except FileNotFoundError:
        return 127, "", ""
    except subprocess.TimeoutExpired:
        return 124, "", ""
    return done.returncode, done.stdout, done.stderr


def run_gh(args: list[str], timeout: float = GH_TIMEOUT) -> tuple[int, str]:
    """``_run`` without the error text: (exit code, stdout)."""
    code, out, _ = _run(args, timeout)
    return code, out


# --------------------------------------------------------------------------
# The scan: marked comments, the trust filter and the state checks
# --------------------------------------------------------------------------

TOTAL_LIMIT = 120  # seconds for one find, permission, state and timeline reads included
PAGE_SIZE = 100
MAX_PAGES = 500
TRUSTED_ASSOCIATIONS = ("OWNER", "MEMBER", "COLLABORATOR")
TRUSTED_ROLES = ("admin", "maintain", "write", "triage")
_LOGIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._\[\]-]*")
_ROLE = re.compile(r"[A-Za-z_-]{1,30}")
_ISSUE_URL = re.compile(r"/issues/([0-9]+)")
_ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")

_COMMENTS_JQ = (
    '.[] | select((.body // "") | contains("<!-- sc:precedent v1")) | '
    '{issue_url: (.issue_url // ""), login: (.user.login // ""), '
    'assoc: (.author_association // ""), body: (.body // "")}'
)
_CLOSED_JQ = (
    '.[] | select(has("pull_request") | not) | select(.state_reason == "completed") '
    "| .number"
)
_ONE_ISSUE_JQ = (
    '[.state, (.state_reason // ""), (has("pull_request") | tostring)] | @tsv'
)
_REOPENED_JQ = '.[] | select(.event == "reopened") | .created_at'


class Unavailable(Exception):
    """A read that did not finish: the lookup is `unavailable`, never `none`."""

    def __init__(self, why: str) -> None:
        super().__init__(why)
        self.why = why


class Reader:
    """Read-only GitHub access for one lookup, with a call count and a time budget.

    ``runner`` is ``_run`` unless a test passes a fake; ``clock`` is the time source.
    Every request is limited to ``per_request`` seconds and the whole lookup to
    ``total`` seconds; running out of either is ``Unavailable``.
    """

    def __init__(
        self,
        repo: str,
        runner=None,
        clock=None,
        total: float = TOTAL_LIMIT,
        per_request: float = GH_TIMEOUT,
    ) -> None:
        self.repo = repo
        self.runner = runner or _run
        self.clock = clock or time.monotonic
        self.total = total
        self.per_request = per_request
        self.started = self.clock()
        self.calls = 0

    def elapsed(self) -> float:
        return self.clock() - self.started

    def get(self, args: list[str]) -> tuple[int, str, str]:
        remaining = self.total - self.elapsed()
        if remaining <= 0:
            raise Unavailable("time_limit")
        self.calls += 1
        code, out, err = self.runner(args, min(self.per_request, remaining))
        if code == 124 or self.elapsed() > self.total:
            raise Unavailable("time_limit")
        return code, out, err

    def lines(self, args: list[str], why: str) -> list[str]:
        code, out, _ = self.get(args)
        if code != 0:
            raise Unavailable(why)
        return [ln for ln in out.splitlines() if ln.strip()]


class ScanResult:
    """The valid entries of a scan and the counts of what was left out (no text)."""

    def __init__(self) -> None:
        self.entries: list[dict] = []
        self.comments = 0
        self.untrusted = 0
        self.invalid = 0
        self.conflicts: list[tuple[int, int]] = []
        # Issues with a conflicting key: their match is unavailable, so none of their
        # entries is returned (flags and body get nothing from them).
        self.unavailable_issues: set[int] = set()
        self.dropped: dict[str, int] = {}

    def drop(self, reason: str) -> None:
        self.dropped[reason] = self.dropped.get(reason, 0) + 1


def is_trusted(reader: Reader, cache: dict[str, bool], login: str, assoc: str) -> bool:
    """The author rule of the closeout skill: association first, then the permission.

    A failed permission lookup is ``Unavailable``: it is neither trusted nor invalid.
    """
    if assoc not in TRUSTED_ASSOCIATIONS or not _LOGIN.fullmatch(login):
        return False
    if login in cache:
        return cache[login]
    code, out, err = reader.get(
        ["api", f"repos/{reader.repo}/collaborators/{login}/permission",
         "--jq", ".role_name"]
    )  # fmt: skip
    role = out.strip()
    if code == 0 and role in TRUSTED_ROLES:
        cache[login] = True
    elif code == 0 and _ROLE.fullmatch(role):
        cache[login] = False
    else:  # any failed lookup, a 404 included, is never read as "not trusted"
        raise Unavailable("permission")
    return cache[login]


def read_pages(reader: Reader, path: str, program: str) -> list[str]:
    """The output lines of a list read page by page: one request per page of 100.

    ``path`` already holds ``per_page=100``. Each answer starts with the number of rows
    of the page, so the last page is the one with fewer than 100 rows. A request holds
    one page, so the per-request limit cannot be hit by a long list, and the total limit
    still bounds the whole read. A page that cannot be read, or a list longer than
    ``MAX_PAGES`` pages, is ``Unavailable``: the read is complete or it is nothing.
    """
    lines: list[str] = []
    for page in range(1, MAX_PAGES + 1):
        answer = reader.lines(
            ["api", f"{path}&page={page}", "--jq", f"(length | tostring), ({program})"],
            "page",
        )
        if not answer or not answer[0].isdigit():
            raise Unavailable("page")
        lines.extend(answer[1:])
        if int(answer[0]) < PAGE_SIZE:
            return lines
    raise Unavailable("page")


def read_marker_comments(reader: Reader, issue: int | None) -> list[dict]:
    """Every comment that holds the marker: of the whole repository, or of one issue."""
    path = (
        f"repos/{reader.repo}/issues/comments?per_page={PAGE_SIZE}"
        if issue is None
        else f"repos/{reader.repo}/issues/{issue}/comments?per_page={PAGE_SIZE}"
    )
    records = []
    for line in read_pages(reader, path, _COMMENTS_JQ):
        try:
            record = json.loads(line)
        except ValueError as exc:
            raise Unavailable("page") from exc
        if not isinstance(record, dict) or not all(
            isinstance(record.get(k), str)
            for k in ("issue_url", "login", "assoc", "body")
        ):
            raise Unavailable("page")
        records.append(record)
    return records


def closed_completed(reader: Reader, issue: int | None) -> set[int]:
    """The issues closed as completed: all of them, or the one named issue."""
    if issue is None:
        path = f"repos/{reader.repo}/issues?state=closed&per_page={PAGE_SIZE}"
        return {int(n) for n in read_pages(reader, path, _CLOSED_JQ) if n.isdigit()}
    rows = reader.lines(
        ["api", f"repos/{reader.repo}/issues/{issue}", "--jq", _ONE_ISSUE_JQ], "state"
    )
    parts = rows[0].split("\t") if rows else []
    if len(parts) != 3:
        raise Unavailable("state")
    return (
        {issue}
        if parts[:1] == ["closed"] and parts[1:] == ["completed", "false"]
        else set()
    )


def check_state(reader: Reader, entry: dict, closed: set[int]) -> str | None:
    """None when the entry still holds now, else the closed word of the check it fails."""
    if entry["issue"] not in closed:
        return "issue_state"
    code, out, err = reader.get(
        ["api", f"repos/{reader.repo}/pulls/{entry['pr']}", "--jq", ".merged"]
    )
    if code == 0 and out.strip() == "true":
        pass
    elif code == 0 and out.strip() == "false" or (code != 0 and "HTTP 404" in err):
        return "pr_state"
    else:
        raise Unavailable("state")
    path = f"repos/{reader.repo}/issues/{entry['issue']}/timeline?per_page=100"
    for line in reader.lines(
        ["api", "--paginate", path, "--jq", _REOPENED_JQ], "timeline"
    ):
        if not _ISO_DATE.match(line):
            raise Unavailable("timeline")
        if line[:10] >= entry["closed_at"]:
            return "reopened"
    return None


def scan(reader: Reader, issue: int | None = None) -> ScanResult:
    """Read the marked comments, apply the trust filter and the checks, return the entries.

    ``issue`` limits the scan to one named issue (no scan of every closed issue). Two
    different trusted payloads for one (issue, pull request) skip that key and count one
    conflict; two identical payloads are one entry. Raises ``Unavailable`` on any failed
    page, permission lookup or state read, or when the time budget runs out.
    """
    result = ScanResult()
    cache: dict[str, bool] = {}
    groups: dict[tuple[int, int], list[dict]] = {}
    for record in read_marker_comments(reader, issue):
        result.comments += 1
        if not is_trusted(reader, cache, record["login"], record["assoc"]):
            result.untrusted += 1
            continue
        try:
            entry = parse_comment(record["body"], reader.repo)
        except EntryError:
            result.invalid += 1
            continue
        found = _ISSUE_URL.search(record["issue_url"])
        if not found or int(found[1]) != entry["issue"]:
            result.invalid += 1  # a comment on one issue that records another
            continue
        groups.setdefault((entry["issue"], entry["pr"]), []).append(entry)
    candidates = []
    for key in sorted(groups):
        group = groups[key]
        if any(other != group[0] for other in group[1:]):
            result.conflicts.append(key)
            result.unavailable_issues.add(key[0])
        else:
            candidates.append(group[0])
    candidates = [c for c in candidates if c["issue"] not in result.unavailable_issues]
    if candidates:
        closed = closed_completed(reader, issue)
        for entry in candidates:
            reason = check_state(reader, entry, closed)
            if reason:
                result.drop(reason)
            else:
                result.entries.append(entry)
    return result


# --------------------------------------------------------------------------
# Files
# --------------------------------------------------------------------------


def _atomic_write(path: Path, text: str) -> None:
    directory = path.parent if str(path.parent) else Path(".")
    try:
        directory.mkdir(parents=True, exist_ok=True)
        handle, temp = tempfile.mkstemp(
            dir=directory, prefix=f".{path.name}.", suffix=".tmp"
        )
        try:
            with os.fdopen(handle, "w", encoding="utf-8", newline="") as stream:
                stream.write(text)
            os.replace(temp, path)
        except BaseException:
            Path(temp).unlink(missing_ok=True)
            raise
    except OSError as exc:
        raise PrecedentError(EXIT_BAD_INPUT, f"cannot write {path.name}") from exc


def _read_text(path: Path, what: str) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise PrecedentError(EXIT_BAD_INPUT, f"cannot read the {what}") from exc


# --------------------------------------------------------------------------
# Commands (the bodies of find, flags, render, append and spawns come in later steps)
# --------------------------------------------------------------------------


def _not_built(args: argparse.Namespace) -> int:
    raise PrecedentError(
        EXIT_BAD_INPUT, f"the {args.command} subcommand is built in a later step"
    )


def _counts(reader: Reader, result: ScanResult | None, **extra: object) -> dict:
    """The counts of a lookup: numbers and closed words only, never text."""
    line: dict = dict(extra)
    if result is not None:
        line.update(
            entries=len(result.entries),
            comments=result.comments,
            untrusted=result.untrusted,
            invalid=result.invalid,
            conflict=len(result.conflicts),
            unavailable_issues=len(result.unavailable_issues),
            dropped=sum(result.dropped.values()),
        )
    line.update(calls=reader.calls, elapsed=round(reader.elapsed(), 1))
    return line


# --------------------------------------------------------------------------
# Matching: a named issue first, then the kind and the words of the request
# --------------------------------------------------------------------------

MIN_PATH_OVERLAP = 2  # shared path words that make a candidate (it fills nothing)
MAX_MATCHES = 3
MIN_WORD = 3  # a path word shorter than this is not counted
_GENERIC_KINDS = ("uncategorized", "other")
_HASH_PHRASE = re.compile(r"\b(?:like|same\s+as)\s+#([0-9]{1,9})(?![0-9A-Za-z_])", re.I)
# A bare number counts only when "like <M>" ends the phrase: the next character after
# the whitespace is the end of the text, a comma or a full stop (R-13), so "like 10
# lines" and "like 3.5 times" name nothing.
_BARE_PHRASE = re.compile(r"\blike\s+([0-9]{1,9})(?=\s*(?:,|\.(?:\s|\Z)|\Z))", re.I)
_WORD = re.compile(r"[a-z0-9]+")
_CLOSING_PRS_JQ = (
    '.[] | select(.event == "cross-referenced") | select(.source.issue.pull_request != null) '
    "| select(.source.issue.pull_request.merged_at != null) "
    '| select(((.source.issue.repository.full_name // "") | ascii_downcase) == "{repo}") '
    "| .source.issue.number"
)


def named_issue(text: str) -> int | None:
    """The issue a request names (``like #M``, ``like M`` ending a phrase, ``same as #M``)."""
    hits = [(m.start(), int(m[1])) for m in _HASH_PHRASE.finditer(text)]
    hits += [(m.start(), int(m[1])) for m in _BARE_PHRASE.finditer(text)]
    hits = [h for h in hits if h[1] > 0]
    return min(hits)[1] if hits else None


def request_words(text: str) -> set[str]:
    return set(_WORD.findall(text.lower()))


def path_words(entry: dict) -> set[str]:
    """The lower-case words of the base names of an entry's files, extension left out."""
    words: set[str] = set()
    for path in entry["files"]:
        base = path.rsplit("/", 1)[-1]
        stem = base.rsplit(".", 1)[0] if "." in base[1:] else base
        words |= {w for w in _WORD.findall(stem.lower()) if len(w) >= MIN_WORD}
    return words


def overlap(entry: dict, words: set[str]) -> int:
    return len(words & path_words(entry))


def kind_matches(entry: dict, words: set[str]) -> bool:
    """Every word of the kind slug is in the request, and the kind says something."""
    return (
        entry["kind"] not in _GENERIC_KINDS and set(entry["kind"].split("-")) <= words
    )


class Choice:
    """The outcome of matching: a closed ``match`` word and the entries it returns."""

    def __init__(
        self,
        match: str,
        status: str,
        entries: list[dict] | None = None,
        issue: int | None = None,
        why: str = "",
        ambiguous: bool = False,
    ) -> None:
        self.match = (
            match  # named, kind, derived, candidate, none, unavailable, unusable
        )
        self.status = status  # matched, none, ambiguous, unavailable, unusable
        self.entries = entries or []
        self.issue = issue
        self.why = why
        self.ambiguous = ambiguous

    def best(self) -> dict | None:
        mine = [e for e in self.entries if e["issue"] == self.issue]
        return max(mine, key=lambda e: e["pr"]) if mine else None


def choose(result: ScanResult, text: str, named: int | None) -> Choice:
    """Pick the precedent for a request from the valid entries of a scan."""
    if named is not None:
        if named in result.unavailable_issues:
            return Choice("unavailable", "unavailable", issue=named, why="conflict")
        entries = [e for e in result.entries if e["issue"] == named]
        if entries:
            return Choice("named", "matched", entries, named)
        return Choice("none", "none", issue=named, why="no_entry")
    words = request_words(text)
    hits = [e for e in result.entries if kind_matches(e, words)]
    if hits:
        best: dict[int, tuple[tuple[int, int], dict]] = {}
        for entry in hits:
            key = (overlap(entry, words), entry["pr"])
            if entry["issue"] not in best or key > best[entry["issue"]][0]:
                best[entry["issue"]] = (key, entry)
        ranked = sorted(best.values(), key=lambda item: item[0], reverse=True)
        ranked = ranked[:MAX_MATCHES]
        issues = [item[1]["issue"] for item in ranked]
        entries = [e for e in result.entries if e["issue"] in issues]
        routing = {(item[1]["mode"], item[1]["area"]) for item in ranked}
        ambiguous = len(routing) > 1
        return Choice(
            "kind",
            "ambiguous" if ambiguous else "matched",
            entries,
            issues[0],
            ambiguous=ambiguous,
        )
    near = [(overlap(e, words), e["pr"], e) for e in result.entries]
    near = [n for n in near if n[0] >= MIN_PATH_OVERLAP]
    if near:
        top = max(near, key=lambda n: (n[0], n[1]))[2]
        return Choice("candidate", "none", [top], top["issue"])
    return Choice("none", "none")


# --------------------------------------------------------------------------
# The derived entry: a named issue that has no note of its own
# --------------------------------------------------------------------------

_PR_FIELDS = (
    "number,mergedAt,mergeCommit,baseRefName,files,changedFiles,closingIssuesReferences"
)


def derive_entry(reader: Reader, issue: int) -> tuple[dict | None, str]:
    """Build a read-only entry for a closed issue that exactly one merged pull request closes.

    Returns (entry, "") or (None, why) with why one of ``issue_state``, ``no_closing_pr``,
    ``several_closing_prs``, ``bad_merge_commit``. The entry leaves kind, mode and area at
    their unknown values (``uncategorized``, ``unknown``, ``other``), so no flag is filled
    from it; nothing is posted.
    """
    if issue not in closed_completed(reader, issue):
        return None, "issue_state"
    path = f"repos/{reader.repo}/issues/{issue}/timeline?per_page=100"
    program = _CLOSING_PRS_JQ.replace("{repo}", reader.repo.lower())
    numbers = sorted(
        {
            int(n)
            for n in reader.lines(
                ["api", "--paginate", path, "--jq", program], "timeline"
            )
            if n.isdigit()
        }
    )
    closers = []
    for number in numbers[:20]:
        code, out, _ = reader.get(
            ["pr", "view", str(number), "--repo", reader.repo, "--json", _PR_FIELDS]
        )
        if code != 0:
            raise Unavailable("state")
        try:
            pr = json.loads(out)
        except ValueError as exc:
            raise Unavailable("state") from exc
        refs = pr.get("closingIssuesReferences") if isinstance(pr, dict) else None
        if not isinstance(refs, list) or not pr.get("mergedAt"):
            continue
        for ref in refs:
            repo_of = ref.get("repository", {}) if isinstance(ref, dict) else {}
            full = f"{(repo_of.get('owner') or {}).get('login', '')}/{repo_of.get('name', '')}"
            if (
                isinstance(ref, dict)
                and ref.get("number") == issue
                and full.lower() == reader.repo.lower()
            ):
                closers.append(pr)
    if not closers:
        return None, "no_closing_pr"
    if len(closers) > 1:
        return None, "several_closing_prs"
    pr = closers[0]
    commit = (pr.get("mergeCommit") or {}).get("oid", "")
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        return None, "bad_merge_commit"
    listed = [f for f in (pr.get("files") or [])[:MAX_PATHS] if isinstance(f, dict)]
    kept = [
        f.get("path")
        for f in listed
        if f.get("changeType") != "DELETED" and is_safe_path(f.get("path"))
    ]
    deleted = [
        f.get("path")
        for f in listed
        if f.get("changeType") == "DELETED" and is_safe_path(f.get("path"))
    ]
    total = pr.get("changedFiles")
    base = pr.get("baseRefName") if isinstance(pr.get("baseRefName"), str) else ""
    entry = {
        "v": ENTRY_VERSION,
        "repo": reader.repo,
        "issue": issue,
        "pr": pr["number"],
        "merge_commit": commit,
        "base": base if _BASE.fullmatch(base) else "unknown",
        "kind": "uncategorized",
        "mode": "unknown",
        "area": "other",
        "files": kept,
        "tests": [p for p in kept if is_test_path(p)],
        "files_truncated": isinstance(total, int) and total > len(listed),
        "deleted": deleted,
        "summary": "Files of the merged pull request that closed the issue.",
        "closed_at": str(pr["mergedAt"])[:10],
        "other_merged_prs": [],
    }
    try:
        validate_entry(entry, reader.repo)
    except EntryError:
        return None, "bad_merge_commit"
    return entry, ""


def derived_choice(reader: Reader, issue: int) -> Choice:
    """The choice for a named issue without a note: a derived entry or ``no precedent``."""
    entry, why = derive_entry(reader, issue)
    if entry is None:
        return Choice("none", "none", issue=issue, why=why)
    reason = check_state(reader, entry, {issue})
    if reason:
        return Choice("none", "none", issue=issue, why=reason)
    return Choice("derived", "matched", [entry], issue)


def find_precedent(
    reader: Reader, text: str, named: int | None
) -> tuple[Choice, ScanResult]:
    """Scan, match, and derive an entry for a named issue that has none."""
    named = named if named is not None else named_issue(text)
    result = scan(reader, named)
    choice = choose(result, text, named)
    if named is not None and choice.match == "none" and choice.why == "no_entry":
        choice = derived_choice(reader, named)
    return choice, result


def _request_text(reader: Reader, args: argparse.Namespace) -> str:
    """The person's words: the description file (create) or the issue's text (claim)."""
    if args.description:
        return _read_text(Path(args.description), "description")
    code, out, _ = reader.get(
        [
            "issue",
            "view",
            str(args.issue),
            "--repo",
            reader.repo,
            "--json",
            "title,body",
        ]
    )
    if code != 0:
        raise Unavailable("state")
    try:
        data = json.loads(out)
    except ValueError as exc:
        raise Unavailable("state") from exc
    if not isinstance(data, dict):
        raise Unavailable("state")
    return f"{data.get('title') or ''}\n{data.get('body') or ''}"


def cmd_find(args: argparse.Namespace) -> int:
    if not _REPO.fullmatch(args.repo):
        raise PrecedentError(EXIT_BAD_INPUT, "--repo must look like owner/repo")
    reader = Reader(args.repo)
    try:
        text = _request_text(reader, args)
        choice, result = find_precedent(reader, text, args.named)
    except Unavailable as exc:
        print(json.dumps(_counts(reader, None, status="unavailable", why=exc.why)))
        return EXIT_OK
    extra: dict = {"status": choice.status, "match": choice.match}
    if choice.why:
        extra["why"] = choice.why
    print(json.dumps(_counts(reader, result, **extra)))
    for issue, pr in result.conflicts:
        print(f"precedent conflict: #{issue} (PR #{pr})")
    if choice.match == "none" and choice.why in (
        "issue_state",
        "no_closing_pr",
        "several_closing_prs",
        "bad_merge_commit",
    ):
        print(f"no precedent for #{choice.issue} why={choice.why}")
    recorded = {e["pr"] for e in choice.entries}
    for entry in choice.entries:
        for other in entry["other_merged_prs"]:
            if other not in recorded:
                print(f"precedent other PRs: #{other} (files not recorded)")
                recorded.add(other)
    return EXIT_OK


def _positive(text: str) -> int:
    if not text.isdigit() or int(text) <= 0:
        raise argparse.ArgumentTypeError("must be a positive number")
    return int(text)


def build_parser() -> argparse.ArgumentParser:
    # allow_abbrev=False: only the exact option names exist.
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0], allow_abbrev=False
    )
    sub = parser.add_subparsers(dest="command", required=True)

    find = sub.add_parser(
        "find",
        help="scan, filter, match, check and write the result",
        allow_abbrev=False,
    )
    find.add_argument("--repo", required=True, help="owner/repo of the origin remote")
    find.add_argument("--root", required=True, help="the repository root")
    find.add_argument(
        "--ref", required=True, help="HEAD in create, origin/<base> in claim"
    )
    source = find.add_mutually_exclusive_group(required=True)
    source.add_argument("--description", help="file holding the person's request")
    source.add_argument("--issue", type=_positive, help="the claimed issue number")
    find.add_argument("--named", type=_positive, help="a named issue number")
    find.add_argument("--out", required=True, help="the result file to write")
    find.set_defaults(func=cmd_find)

    flags = sub.add_parser(
        "flags", help="decide the missing-flag fill", allow_abbrev=False
    )
    flags.add_argument("--precedent", required=True, help="the result file of find")
    flags.add_argument("--mode", required=True, choices=("feature", "bug", "none"))
    flags.add_argument("--type", required=True, choices=(*AREAS, "none"))
    flags.set_defaults(func=_not_built)

    render = sub.add_parser(
        "render", help="append the four lines to an issue body", allow_abbrev=False
    )
    render.add_argument("--target", required=True, choices=("body",))
    render.add_argument("--precedent", required=True)
    render.add_argument("--file", required=True)
    render.set_defaults(func=_not_built)

    append = sub.add_parser(
        "append", help="add or replace the block of a claim summary", allow_abbrev=False
    )
    append.add_argument("--precedent", required=True)
    append.add_argument("--to", required=True)
    append.set_defaults(func=_not_built)

    spawns = sub.add_parser(
        "spawns",
        help="count the Agent calls of a session transcript",
        allow_abbrev=False,
    )
    spawns.add_argument("--transcript", required=True)
    spawns.set_defaults(func=_not_built)
    return parser


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except PrecedentError as exc:
        print(f"E-PRECEDENT-{exc.exit_code}: {exc}", file=sys.stderr)
        return exc.exit_code


if __name__ == "__main__":
    sys.exit(main())

--- new untracked file tests/skills/test_issue_precedent.py (full contents) ---
"""Tests for scripts/precedent_lookup.py of the issue skill (issue 1456).

The script reads the marked precedent comment that ``settle.sh precedent`` of the
closeout skill posts on a solved issue. This file loads it by path, like
``test_issue_criteria.py`` does, and pins the entry rules, the safe-path rule, the
read-only GitHub access and the closed result file.
"""

from __future__ import annotations

import ast
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = ROOT / "src" / "superclaude" / "skills" / "sc-issue-protocol"
SCRIPT = SKILL_DIR / "scripts" / "precedent_lookup.py"
TEMPLATE = SKILL_DIR / "templates" / "precedent.md"
CLOSEOUT_DENY = (
    ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-closeout-protocol"
    / "scripts"
    / "deny-names.txt"
)


def _load():
    spec = importlib.util.spec_from_file_location("precedent_lookup_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


pl = _load()

REPO = "acme/widgets"
MERGE = "abcdef0123456789abcdef0123456789abcdef01"  # pragma: allowlist secret


def good_entry(**changes: object) -> dict:
    entry = {
        "v": 1,
        "repo": REPO,
        "issue": 12,
        "pr": 34,
        "merge_commit": MERGE,
        "base": "main",
        "kind": "model-swap",
        "mode": "feature",
        "area": "skill",
        "files": ["src/a.py", "tests/test_a.py", "docs/guide.md"],
        "tests": ["tests/test_a.py"],
        "files_truncated": False,
        "deleted": ["src/old.py"],
        "summary": "Moved the widget to the new engine.",
        "closed_at": "2026-12-01",
        "other_merged_prs": [40, 41],
    }
    entry.update(changes)
    return entry


def comment_body(entry: dict, pr: int = 34, issue: int = 12) -> str:
    return (
        "## In plain words\n\nBackground: a record.\n"
        "What each answer does: No answer needed.\nRisks: none.\n\n"
        f"<!-- sc:precedent v1 pr={pr} issue={issue} -->\n"
        f"```json\n{json.dumps(entry, indent=2, sort_keys=True)}\n```\n"
        "<!-- /sc:precedent -->\n"
    )


def refused(entry: dict, reason: str | None = None) -> str:
    with pytest.raises(pl.EntryError) as caught:
        pl.validate_entry(entry, REPO)
    if reason is not None:
        assert str(caught.value) == reason
    return str(caught.value)


# --- the entry --------------------------------------------------------------------


def test_an_entry_with_every_field_validates():
    entry = good_entry()
    assert pl.validate_entry(entry, REPO) is entry
    assert set(entry) == set(pl.ENTRY_KEYS)
    # issue number, kind, changed files, tests, pull request number and a one-line summary
    for key in ("issue", "kind", "files", "tests", "pr", "summary"):
        assert key in pl.ENTRY_KEYS


@pytest.mark.parametrize("key", pl.ENTRY_KEYS)
def test_an_entry_missing_a_field_is_refused(key):
    entry = good_entry()
    del entry[key]
    refused(entry, "keys")


def test_an_entry_with_an_unknown_key_is_refused():
    refused(good_entry(extra="x"), "keys")


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("v", "1"),
        ("v", True),
        ("repo", 5),
        ("issue", "12"),
        ("issue", True),
        ("pr", 3.5),
        ("merge_commit", 7),
        ("base", None),
        ("kind", 1),
        ("mode", None),
        ("area", ["skill"]),
        ("files", "a.py"),
        ("tests", None),
        ("files_truncated", "no"),
        ("deleted", {}),
        ("summary", ["x"]),
        ("closed_at", 20261201),
        ("other_merged_prs", "40"),
    ],
)
def test_an_entry_with_a_wrong_type_is_refused(key, value):
    refused(good_entry(**{key: value}))


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("repo", REPO + "\n"),
        ("merge_commit", MERGE + "\n"),
        ("base", "main\n"),
        ("kind", "model-swap\n"),
        ("closed_at", "2026-12-01\n"),
    ],
)
def test_a_value_with_a_trailing_line_break_is_refused(key, value):
    refused(good_entry(**{key: value}))


def test_a_marker_line_with_a_trailing_line_break_is_refused():
    body = comment_body(good_entry())
    assert pl.parse_comment(body, REPO)
    with pytest.raises(pl.EntryError):
        pl.parse_comment(body.replace("issue=12 -->", "issue=12\n-->"), REPO)


def test_a_repository_that_is_not_the_origin_is_refused():
    refused(good_entry(repo="other/widgets"), "other_repo")
    assert pl.validate_entry(good_entry(repo="ACME/Widgets"), REPO)  # case-insensitive


@pytest.mark.parametrize(
    "commit", ["abc", "g" * 40, "A" * 40, MERGE + "0", MERGE[:-1], ""]
)
def test_a_merge_commit_that_is_not_40_hex_characters_is_refused(commit):
    refused(good_entry(merge_commit=commit), "merge_commit")


@pytest.mark.parametrize("base", ["", "a b", "x" * 101, "main;rm", "ma`in`"])
def test_a_bad_base_is_refused(base):
    refused(good_entry(base=base), "base")


@pytest.mark.parametrize("kind", ["", "a", "Model", "model swap", "-x", "1x", "x" * 41])
def test_a_bad_kind_is_refused(kind):
    refused(good_entry(kind=kind), "kind")


@pytest.mark.parametrize("area", ["", "Skill", "skills", "docs tests", "web"])
def test_an_area_outside_the_eleven_values_is_refused(area):
    refused(good_entry(area=area), "area")
    assert len(pl.AREAS) == 11


@pytest.mark.parametrize("mode", ["", "Bug", "task"])
def test_a_bad_mode_is_refused(mode):
    refused(good_entry(mode=mode), "mode")


def test_a_summary_of_more_than_25_words_is_refused():
    assert pl.validate_entry(good_entry(summary=" ".join(["w"] * 25)), REPO)
    refused(good_entry(summary=" ".join(["w"] * 26)), "summary")
    refused(good_entry(summary=""), "summary")
    refused(good_entry(summary="line one\nline two"), "summary")


@pytest.mark.parametrize("name", pl.DENY_NAMES)
def test_a_summary_that_names_a_model_is_refused(name):
    refused(good_entry(summary=f"Swapped the {name.upper()} setting."), "summary")
    # a name inside a path or file-name token is not a match
    ok = good_entry(summary=f"Edited skills/{name}.md and {name}.py only.")
    assert pl.validate_entry(ok, REPO)


@pytest.mark.parametrize(
    "date", ["2026-13-01", "2026-02-30", "26-12-01", "2026-12-1", "", "2026/12/01"]
)
def test_a_closed_at_that_is_not_a_date_is_refused(date):
    refused(good_entry(closed_at=date), "closed_at")


@pytest.mark.parametrize("others", [["40"], [40.5], [True], [0], [-1], {"a": 1}, None])
def test_a_non_integer_in_other_merged_prs_is_refused(others):
    refused(good_entry(other_merged_prs=others), "other_merged_prs")


def test_a_key_that_appears_twice_is_refused():
    text = json.dumps(good_entry())
    text = text.replace('"v": 1', '"v": 1, "v": 1', 1)
    with pytest.raises(pl.EntryError) as caught:
        pl.parse_entry_json(text)
    assert str(caught.value) == "repeated_key"
    with pytest.raises(pl.EntryError):
        pl.parse_entry_json("[1]")
    with pytest.raises(pl.EntryError):
        pl.parse_entry_json("{not json")


def test_the_lists_are_capped_and_disjoint():
    many = [f"src/f{i}.py" for i in range(101)]
    refused(good_entry(files=many, tests=[]), "files_too_many")
    refused(good_entry(deleted=many), "deleted_too_many")
    refused(good_entry(tests=["src/a.py"]), "tests")  # not a test path
    refused(good_entry(tests=["tests/other.py"]), "tests")  # not in files
    refused(good_entry(deleted=["src/a.py"]), "deleted_overlap")
    refused(good_entry(files=["src/a.py", "src/a.py"], tests=[]), "files_repeat")
    ok = [f"src/f{i}.py" for i in range(100)]
    assert pl.validate_entry(good_entry(files=ok, tests=[], deleted=ok[:0]), REPO)


# --- the safe-path rule -----------------------------------------------------------

BAD_PATHS = [
    "../x",
    "a/../x",
    "/etc/x",
    "a b",
    "a`id`.py",
    "$(id).py",
    "a$(id)/x.py",
    "a;b",
    "a\nb",
    "a//b",
    ".git/config",
    ".hidden/x",
    "",
    "x" * 301,
    "a\\b",
    "a|b",
    "é.py",
    "a.py\n",
    "\n",
    "a.py\r",
]


@pytest.mark.parametrize("path", BAD_PATHS)
def test_unsafe_paths_are_refused_and_never_reach_the_error_text(path):
    assert not pl.is_safe_path(path)
    for key in ("files", "deleted"):
        reason = refused(good_entry(**{key: [path], "tests": []}))
        assert path.strip() == "" or path not in reason
    assert not pl.is_safe_path(None) and not pl.is_safe_path(5)


@pytest.mark.parametrize(
    "path", ["a.py", "src/a/b-c_d.py", "_x/y.md", "A" * 300, "docs/a.b.c", "a/./b"]
)
def test_safe_paths_pass(path):
    assert pl.is_safe_path(path)


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        ("tests/a.py", True),
        ("test/a.py", True),
        ("src/__tests__/a.js", True),
        ("src/test_a.py", True),
        ("src/a_test.go", True),
        ("src/a.test.ts", True),
        ("src/a.spec.js", True),
        ("src/attests.py", False),
        ("src/testing/a.py", False),
        ("src/a.py", False),
    ],
)
def test_the_tests_subset_rule(path, expected):
    assert pl.is_test_path(path) is expected


# --- the comment ------------------------------------------------------------------


def test_a_comment_parses_to_its_entry():
    assert pl.parse_comment(comment_body(good_entry()), REPO) == good_entry()


@pytest.mark.parametrize(
    ("body", "reason"),
    [
        ("no marker at all", "marker_block"),
        (comment_body(good_entry()).replace("v1 pr=34", "v2 pr=34"), "marker_line"),
        (comment_body(good_entry(), pr=35), "marker_mismatch"),
        (comment_body(good_entry(), issue=13), "marker_mismatch"),
        (comment_body(good_entry()) + comment_body(good_entry()), "marker_block"),
        (
            comment_body(good_entry()).replace("<!-- /sc:precedent -->", ""),
            "marker_block",
        ),
        (comment_body(good_entry()).replace("```json", "```"), "fence"),
        (
            comment_body(good_entry()).replace(
                "<!-- /sc:precedent -->", "text after\n<!-- /sc:precedent -->"
            ),
            "outside_text",
        ),
        ("x" * (pl.MAX_COMMENT_BYTES + 1), "too_large"),
    ],
)
def test_a_malformed_comment_is_refused(body, reason):
    with pytest.raises(pl.EntryError) as caught:
        pl.parse_comment(body, REPO)
    assert str(caught.value) == reason


# --- read-only access, standard library only --------------------------------------


@pytest.mark.parametrize(
    "args",
    [
        ["api", "--paginate", "repos/a/b/issues?state=closed&per_page=100"],
        ["api", "repos/a/b/pulls/3", "--jq", ".merged"],
        ["issue", "view", "3", "--repo", "a/b", "--json", "state"],
        ["pr", "view", "3", "--repo", "a/b", "--json", "mergedAt"],
    ],
)
def test_the_allowed_github_forms_are_reads(args):
    assert pl.gh_args_are_read_only(args)


@pytest.mark.parametrize(
    "args",
    [
        ["api", "-X", "POST", "repos/a/b/issues"],
        ["api", "--method", "DELETE", "repos/a/b/issues/comments/1"],
        ["api", "--method=PATCH", "x"],
        ["api", "repos/a/b/issues", "-f", "title=x"],
        ["api", "repos/a/b/issues", "-F", "title=x"],
        ["api", "repos/a/b/issues", "--field", "a=b"],
        ["api", "repos/a/b/issues", "--input", "x.json"],
        ["api", "repos/a/b/issues", "-ftitle=x"],
        ["api", "repos/a/b/issues", "-Ftitle=x"],
        ["api", "repos/a/b/issues", "--raw-field=title=x"],
        ["api", "repos/a/b/issues", "--field=title=x"],
        ["api", "repos/a/b/issues", "--input=x.json"],
        ["api", "repos/a/b/issues", "-XPOST"],
        ["api", "repos/a/b/issues", "-H", "Accept: x"],
        ["api", "--jq", ".x", "-X", "POST", "repos/a/b/issues"],
        ["api", "repos/a/b/issues", "--jq"],
        ["issue", "view", "3", "--web"],
        ["pr", "view", "3", "--comments", "-X", "PUT"],
        ["issue", "comment", "3", "--body", "x"],
        ["issue", "close", "3"],
        ["issue", "edit", "3"],
        ["pr", "merge", "3"],
        ["pr", "comment", "3"],
        ["label", "create", "x"],
        [],
    ],
)
def test_a_write_form_is_refused_before_any_process_starts(args, monkeypatch):
    def boom(*a, **k):
        raise AssertionError("a process was started")

    monkeypatch.setattr(pl.subprocess, "run", boom)
    assert not pl.gh_args_are_read_only(args)
    with pytest.raises(pl.PrecedentError) as caught:
        pl.run_gh(args)
    assert caught.value.exit_code == pl.EXIT_BAD_INPUT


def test_run_gh_maps_a_missing_program_and_a_timeout_to_codes(monkeypatch):
    def missing(*a, **k):
        raise FileNotFoundError

    def slow(*a, **k):
        raise subprocess.TimeoutExpired("gh", 1)

    monkeypatch.setattr(pl.subprocess, "run", missing)
    assert pl.run_gh(["api", "x"]) == (127, "")
    monkeypatch.setattr(pl.subprocess, "run", slow)
    assert pl.run_gh(["api", "x"]) == (124, "")


def test_the_script_is_standalone_standard_library_only():
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            assert node.level == 0, "a relative import"
            names.add((node.module or "").split(".")[0])
    assert names <= set(sys.stdlib_module_names), names - set(sys.stdlib_module_names)
    text = SCRIPT.read_text(encoding="utf-8")
    assert "src/superclaude" not in text
    assert "subprocess.run(" in text and text.count("subprocess.run(") == 1


def test_the_model_name_list_is_the_one_of_the_closeout_skill():
    names = [
        line.strip()
        for line in CLOSEOUT_DENY.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]
    assert list(pl.DENY_NAMES) == names


# --- the result file and the parser ----------------------------------------------


def test_the_result_template_lists_the_closed_keys_in_order():
    text = TEMPLATE.read_text(encoding="utf-8")
    keys = re.findall(r"^([a-z][a-z-]*): ", text, re.M)
    assert tuple(keys) == pl.RESULT_KEYS
    assert "```" not in text


def test_the_parser_has_the_five_subcommands_and_exit_codes():
    parser = pl.build_parser()
    ns = parser.parse_args(
        [
            "find", "--repo", REPO, "--root", ".", "--ref", "HEAD",
            "--description", "d.md", "--out", "o.md",
        ]
    )  # fmt: skip
    assert ns.command == "find" and ns.named is None
    ns = parser.parse_args(
        ["find", "--repo", REPO, "--root", ".", "--ref", "x", "--issue", "7",
         "--named", "9", "--out", "o.md"]
    )  # fmt: skip
    assert (ns.issue, ns.named) == (7, 9)
    ns = parser.parse_args(
        ["flags", "--precedent", "p.md", "--mode", "none", "--type", "docs"]
    )
    assert ns.command == "flags"
    ns = parser.parse_args(
        ["render", "--target", "body", "--precedent", "p.md", "--file", "b.md"]
    )
    assert ns.command == "render"
    assert (
        parser.parse_args(["append", "--precedent", "p", "--to", "s"]).command
        == "append"
    )
    assert parser.parse_args(["spawns", "--transcript", "t"]).command == "spawns"
    assert (pl.EXIT_OK, pl.EXIT_BAD_INPUT, pl.EXIT_INTEGRITY) == (0, 2, 3)


@pytest.mark.parametrize(
    "argv",
    [
        [],
        ["bogus"],
        ["find", "--repo", REPO],
        ["find", "--repo", REPO, "--root", ".", "--ref", "x", "--out", "o"],
        ["find", "--repo", REPO, "--root", ".", "--ref", "x", "--out", "o",
         "--description", "d", "--issue", "3"],
        ["find", "--repo", REPO, "--root", ".", "--ref", "x", "--out", "o",
         "--issue", "0"],
        ["flags", "--precedent", "p", "--mode", "task", "--type", "docs"],
        ["flags", "--precedent", "p", "--mode", "none", "--type", "web"],
        ["render", "--target", "summary", "--precedent", "p", "--file", "f"],
        ["--abbrev"],
    ],
)  # fmt: skip
def test_bad_arguments_exit_2(argv):
    with pytest.raises(SystemExit) as caught:
        pl.build_parser().parse_args(argv)
    assert caught.value.code == 2


def test_the_script_runs_and_reports_help():
    done = subprocess.run(
        [sys.executable, str(SCRIPT), "--help"], capture_output=True, text=True
    )
    assert done.returncode == 0 and "find" in done.stdout
    done = subprocess.run(
        [sys.executable, str(SCRIPT), "bogus"], capture_output=True, text=True
    )
    assert done.returncode == 2


def test_atomic_write_replaces_the_file(tmp_path):
    target = tmp_path / "sub" / "out.md"
    pl._atomic_write(target, "one")
    pl._atomic_write(target, "two")
    assert target.read_text(encoding="utf-8") == "two"
    assert [p.name for p in target.parent.iterdir()] == ["out.md"]
    (tmp_path / "plain").write_text("f", encoding="utf-8")
    with pytest.raises(pl.PrecedentError) as caught:
        pl._atomic_write(tmp_path / "plain" / "x", "y")
    assert caught.value.exit_code == pl.EXIT_BAD_INPUT


# --- the scan, the trust filter and the state checks (Task 7) ---------------------


class FakeGh:
    """A runner for ``Reader``: answers the read-only calls of the scan from a model."""

    def __init__(self) -> None:
        self.comments: list[dict] = []  # issue, login, assoc, body
        self.closed = {12}  # closed as completed
        self.issues: dict[int, tuple[str, str, bool]] = {}  # state, reason, is a pr
        self.merged = {34: True}
        self.timeline: dict[int, list[str]] = {}
        self.perms: dict[str, str] = {"maint": "maintain"}
        self.fail: list[str] = []  # a call whose text holds one of these fails
        self.calls: list[list[str]] = []
        self.clock = 0.0
        self.tick = 0.0
        self.noise = 0  # extra rows in each list that the jq filter drops
        self.issue_text: dict[int, tuple[str, str]] = {}  # title and body of an issue
        self.prs: dict[int, dict] = {}  # what `pr view --json` answers
        self.xrefs: dict[
            int, list[int]
        ] = {}  # merged pull requests that mention an issue

    def add(
        self, entry=None, *, pr=34, issue=12, login="maint", assoc="MEMBER", body=None
    ):
        entry = good_entry(pr=pr, issue=issue) if entry is None else entry
        self.comments.append(
            {
                "issue": issue,
                "login": login,
                "assoc": assoc,
                "body": body if body is not None else comment_body(entry, pr, issue),
            }
        )

    @staticmethod
    def _page(text: str, rows: list) -> list:
        page = int(text.split("&page=")[1].split()[0])
        return rows[(page - 1) * 100 : page * 100]

    def __call__(self, args, timeout):
        self.calls.append(args)
        self.clock += self.tick
        text = " ".join(args)
        if any(word in text for word in self.fail):
            return 1, "", "HTTP 502"
        repo = f"repos/{REPO}/"
        if args[:2] == ["issue", "view"]:
            title, body = self.issue_text.get(int(args[2]), ("", ""))
            return 0, json.dumps({"title": title, "body": body}), ""
        if args[:2] == ["pr", "view"]:
            pr = self.prs.get(int(args[2]))
            if pr is None:
                return 1, "", "no pull request"
            return 0, json.dumps(pr), ""
        if "/timeline" in text and "cross-referenced" in text:
            issue = int(text.split("/issues/")[1].split("/")[0])
            return 0, "".join(f"{n}\n" for n in self.xrefs.get(issue, [])), ""
        if "/collaborators/" in text:
            login = text.split("/collaborators/")[1].split("/")[0]
            if login not in self.perms:
                return 1, "", "gh: Not Found (HTTP 404)"
            return 0, self.perms[login] + "\n", ""
        if "/timeline" in text:
            issue = int(text.split("/issues/")[1].split("/")[0])
            return 0, "".join(f"{d}\n" for d in self.timeline.get(issue, [])), ""
        if "/pulls/" in text:
            pr = int(text.split("/pulls/")[1].split()[0])
            if pr not in self.merged:
                return 1, "", "gh: Not Found (HTTP 404)"
            return 0, ("true" if self.merged[pr] else "false") + "\n", ""
        if "/comments" in text:
            scope = text.split(repo)[1].split("/comments")[0]
            rows = [
                c for c in self.comments
                if scope == "issues" or scope == f"issues/{c['issue']}"
            ]  # fmt: skip
            page = self._page(text, rows + [None] * self.noise)
            out = "".join(
                json.dumps(
                    {
                        "issue_url": f"https://api.github.com/{repo}issues/{c['issue']}",
                        "login": c["login"],
                        "assoc": c["assoc"],
                        "body": c["body"],
                    }
                )
                + "\n"
                for c in page
                if c is not None
            )
            return 0, f"{len(page)}\n{out}", ""
        if "issues?state=closed" in text:
            page = self._page(text, sorted(self.closed) + [None] * self.noise)
            lines = "".join(f"{n}\n" for n in page if n is not None)
            return 0, f"{len(page)}\n{lines}", ""
        if "--jq [.state" in text:
            issue = int(text.split("/issues/")[1].split()[0])
            state, reason, is_pr = self.issues.get(
                issue,
                ("closed", "completed", False)
                if issue in self.closed
                else ("open", "", False),
            )
            return 0, f"{state}\t{reason}\t{str(is_pr).lower()}\n", ""
        raise AssertionError(f"unexpected call: {args}")


REAL_READER = pl.Reader  # a test may replace pl.Reader; this keeps the class itself


def fake_reader(fake: FakeGh, **kwargs) -> "pl.Reader":
    return REAL_READER(REPO, runner=fake, clock=lambda: fake.clock, **kwargs)


def found(fake: FakeGh, issue=None):
    return pl.scan(fake_reader(fake), issue)


def test_a_valid_entry_is_found_by_its_marker():
    fake = FakeGh()
    fake.add()
    result = found(fake)
    assert result.entries == [good_entry()]
    assert (result.untrusted, result.invalid, result.conflicts, result.dropped) == (
        0,
        0,
        [],
        {},
    )


def test_entries_that_fail_a_check_are_dropped_and_counted():
    fake = FakeGh()
    fake.closed = {12, 13, 14, 15, 16, 17}
    fake.merged.update({35: True, 36: False, 37: True, 38: True, 39: True})
    fake.timeline[17] = ["2026-12-02"]
    fake.add(good_entry(pr=35, issue=13), pr=35, issue=13)  # kept
    fake.add(good_entry(pr=36, issue=14), pr=36, issue=14)  # pull request not merged
    fake.add(good_entry(pr=37, issue=18), pr=37, issue=18)  # issue 18 is open
    fake.add(
        good_entry(pr=38, issue=16), pr=38, issue=16, login="stranger", assoc="NONE"
    )
    fake.add(good_entry(pr=39, issue=17), pr=39, issue=17)  # reopened after closed_at
    fake.add(good_entry(repo="other/widgets", pr=40, issue=15), pr=40, issue=15)
    fake.add(
        good_entry(pr=41, issue=15),
        pr=41,
        issue=15,
        body=comment_body(good_entry(pr=42, issue=15), 41, 15),
    )
    fake.add(good_entry(pr=43, issue=15, v=2), pr=43, issue=15)  # bad schema
    fake.add(good_entry(pr=44, issue=15), pr=44, issue=14)  # recorded on another issue
    result = found(fake)
    assert [(e["issue"], e["pr"]) for e in result.entries] == [(13, 35)]
    assert result.untrusted == 1
    assert result.invalid == 4
    assert result.dropped == {"pr_state": 1, "issue_state": 1, "reopened": 1}
    assert result.comments == 9


def test_an_issue_closed_as_not_planned_is_dropped():
    fake = FakeGh()
    fake.closed = set()  # 12 is closed but not as completed: not in the completed set
    fake.add()
    result = found(fake)
    assert result.entries == [] and result.dropped == {"issue_state": 1}


@pytest.mark.parametrize(
    ("assoc", "perm", "kept"),
    [
        ("OWNER", "admin", True),
        ("MEMBER", "maintain", True),
        ("COLLABORATOR", "write", True),
        ("COLLABORATOR", "triage", True),
        ("COLLABORATOR", "read", False),
        ("MEMBER", "none", False),
        ("CONTRIBUTOR", "write", False),
        ("NONE", "admin", False),
    ],
)
def test_the_trust_filter_needs_the_association_and_the_permission(assoc, perm, kept):
    fake = FakeGh()
    fake.perms = {} if perm is None else {"someone": perm}
    fake.add(login="someone", assoc=assoc)
    result = found(fake)
    assert (len(result.entries) == 1) is kept
    assert result.untrusted == (0 if kept else 1) and result.invalid == 0


def test_a_permission_lookup_that_answers_404_is_unavailable_not_untrusted():
    fake = FakeGh()
    fake.perms = {}  # the fake answers 404 for a login it does not know
    fake.add(login="someone", assoc="MEMBER")
    reader = fake_reader(fake)
    with pytest.raises(pl.Unavailable) as caught:
        pl.scan(reader)
    assert caught.value.why == "permission"


def test_a_failed_permission_lookup_is_unavailable_and_adds_nothing():
    fake = FakeGh()
    fake.fail = ["/collaborators/"]
    fake.add()
    fake.add(good_entry(pr=35), pr=35)
    reader = fake_reader(fake)
    with pytest.raises(pl.Unavailable) as caught:
        pl.scan(reader)
    assert caught.value.why == "permission"


def test_the_permission_lookup_runs_once_per_login():
    fake = FakeGh()
    fake.merged[35] = True
    fake.add()
    fake.add(good_entry(pr=35), pr=35)
    fake.add(good_entry(pr=36), pr=36, login="stranger", assoc="NONE")
    found(fake)
    perm_calls = [c for c in fake.calls if any("/collaborators/" in a for a in c)]
    assert len(perm_calls) == 1


@pytest.mark.parametrize(
    ("word", "why"),
    [
        ("issues/comments", "page"),
        ("issues?state=closed", "page"),
        ("/pulls/", "state"),
        ("/timeline", "timeline"),
    ],
)
def test_a_failed_read_is_unavailable_never_none(word, why):
    fake = FakeGh()
    fake.fail = [word]
    fake.add()
    with pytest.raises(pl.Unavailable) as caught:
        pl.scan(fake_reader(fake))
    assert caught.value.why == why


def test_a_page_that_is_not_json_is_unavailable():
    fake = FakeGh()
    fake.add()
    original = fake.__call__

    def broken(args, timeout):
        code, out, err = original(args, timeout)
        return (
            (code, "not json\n", err)
            if "issues/comments" in " ".join(args)
            else (code, out, err)
        )

    with pytest.raises(pl.Unavailable):
        pl.scan(pl.Reader(REPO, runner=broken))


def test_a_list_longer_than_one_page_is_read_page_by_page():
    fake = FakeGh()
    fake.noise = 250  # 250 other comments and 250 other closed rows, 3 pages each
    fake.add()
    result = found(fake)
    assert len(result.entries) == 1
    pages = [c for c in fake.calls if any("issues/comments" in a for a in c)]
    assert len(pages) == 3
    assert all("--paginate" not in c for c in pages)


def test_a_list_with_more_pages_than_the_cap_is_unavailable(monkeypatch):
    monkeypatch.setattr(pl, "MAX_PAGES", 2)
    fake = FakeGh()
    fake.noise = 450
    fake.add()
    with pytest.raises(pl.Unavailable) as caught:
        pl.scan(fake_reader(fake))
    assert caught.value.why == "page"


def test_a_time_limit_hit_is_unavailable():
    fake = FakeGh()
    fake.tick = 50.0  # every call takes 50 seconds on the fake clock
    fake.add()
    reader = fake_reader(fake)
    with pytest.raises(pl.Unavailable) as caught:
        pl.scan(reader)
    assert caught.value.why == "time_limit"
    assert reader.calls <= 3 and reader.elapsed() > pl.TOTAL_LIMIT - 1


def test_a_request_that_times_out_is_unavailable():
    def slow(args, timeout):
        return 124, "", ""

    with pytest.raises(pl.Unavailable) as caught:
        pl.scan(pl.Reader(REPO, runner=slow))
    assert caught.value.why == "time_limit"


def test_two_different_trusted_payloads_for_one_key_are_a_conflict():
    fake = FakeGh()
    fake.closed = {12, 13}
    fake.add()
    fake.add(good_entry(files=["src/b.py"], tests=[]))
    fake.add(good_entry(pr=35), pr=35)  # another pull request of the same issue
    fake.add(good_entry(pr=36, issue=13), pr=36, issue=13)
    fake.merged.update({35: True, 36: True})
    result = found(fake)
    assert result.conflicts == [(12, 34)]
    # The match of issue 12 is unavailable: none of its entries is returned.
    assert result.unavailable_issues == {12}
    assert [(e["issue"], e["pr"]) for e in result.entries] == [(13, 36)]


def test_two_identical_payloads_are_one_entry():
    fake = FakeGh()
    fake.add()
    fake.add()
    result = found(fake)
    assert len(result.entries) == 1 and result.conflicts == []


def test_a_payload_that_differs_only_from_an_untrusted_author_is_no_conflict():
    fake = FakeGh()
    fake.add()
    fake.add(good_entry(files=["src/b.py"], tests=[]), login="stranger", assoc="NONE")
    result = found(fake)
    assert result.conflicts == [] and len(result.entries) == 1


@pytest.mark.parametrize(
    ("reopened", "dropped"),
    [("2026-12-02", True), ("2026-12-01", True), ("2026-11-30", False)],
    ids=["after", "same-day", "before"],
)
def test_a_reopen_is_compared_by_date_with_closed_at(reopened, dropped):
    fake = FakeGh()
    fake.timeline[12] = [reopened]
    fake.add()  # closed_at is 2026-12-01
    result = found(fake)
    assert (result.entries == []) is dropped
    assert result.dropped == ({"reopened": 1} if dropped else {})


def test_a_named_issue_is_read_without_scanning_every_closed_issue():
    fake = FakeGh()
    fake.closed = {12, 13}
    fake.add()
    fake.add(good_entry(pr=35, issue=13), pr=35, issue=13)
    fake.merged[35] = True
    result = found(fake, 12)
    assert [(e["issue"], e["pr"]) for e in result.entries] == [(12, 34)]
    texts = [" ".join(c) for c in fake.calls]
    assert not any("issues/comments" in t or "issues?state=closed" in t for t in texts)
    assert any("issues/12/comments" in t for t in texts)


@pytest.mark.parametrize(
    "setup",
    ["other_repo", "unmerged", "reopened", "stranger", "open"],
)
def test_a_named_issue_that_fails_a_check_is_rejected(setup):
    fake = FakeGh()
    if setup == "other_repo":
        fake.add(good_entry(repo="other/widgets"))
    elif setup == "unmerged":
        fake.merged[34] = False
        fake.add()
    elif setup == "reopened":
        fake.timeline[12] = ["2026-12-05"]
        fake.add()
    elif setup == "stranger":
        fake.add(login="stranger", assoc="NONE")
    else:
        fake.closed = set()
        fake.add()
    assert found(fake, 12).entries == []


# --- matching, the named issue and the derived entry (Task 8) ----------------------


def entry_for(issue, pr, kind="model-swap", files=None, **changes):
    files = files if files is not None else ["src/agents/foo-agent.md"]
    tests = [p for p in files if pl.is_test_path(p)]
    return good_entry(
        issue=issue,
        pr=pr,
        kind=kind,
        files=files,
        tests=tests,
        deleted=[],
        summary="2 files changed.",
        **changes,
    )


def matched(entries, text, named=None):
    fake = FakeGh()
    fake.closed = {e["issue"] for e in entries}
    for entry in entries:
        fake.merged[entry["pr"]] = True
        fake.add(entry, pr=entry["pr"], issue=entry["issue"])
    return pl.choose(found(fake), text, named)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("make it like #926", 926),
        ("do the same as #5 please", 5),
        ("Same   As #7", 7),
        ("like 926", 926),
        ("like 926\n", 926),
        ("like 926,", 926),
        ("like 926.", 926),
        ("like 926.\nMore text", 926),
        ("do it like 926, but for beta", 926),
        ("like   926   \n", 926),
        ("like #926 and like 3", 926),
        ("like 10 lines", None),
        ("like 3.5 times", None),
        ("I like 926 things", None),
        ("like 926abc", None),
        ("unlike #5", None),
        ("see issue #926", None),
        ("like #0", None),
        ("", None),
    ],
)
def test_a_named_precedent_is_found_by_its_phrase(text, expected):
    assert pl.named_issue(text) == expected


def test_a_request_with_the_kind_words_finds_the_entry_and_one_without_does_not():
    entry = entry_for(12, 34)
    assert matched([entry], "swap the model of the foo agent").match == "kind"
    assert matched([entry], "swap the setting of the foo agent").match != "kind"
    assert matched([entry], "model only").match == "none"


def test_ties_go_to_the_higher_pull_request_number():
    first = entry_for(12, 34, files=["src/a.md"])
    second = entry_for(13, 36, files=["src/b.md"])
    choice = matched([first, second], "model swap please")
    assert choice.issue == 13 and choice.status == "matched"


def test_more_shared_path_words_rank_before_a_higher_pull_request():
    far = entry_for(12, 34, files=["src/foo-agent.md"])
    near = entry_for(13, 36, files=["src/other.md"])
    choice = matched([far, near], "model swap of foo agent")
    assert choice.issue == 12


def test_the_summary_is_never_used_for_matching():
    entry = entry_for(12, 34, kind="uncategorized")
    entry["summary"] = "Moved the widget to the new engine."
    assert matched([entry], "the widget engine model swap").match == "none"


def test_a_generic_kind_never_matches_by_kind():
    for kind in ("uncategorized", "other"):
        entry = entry_for(12, 34, kind=kind, files=["src/foo-agent.md"])
        assert matched([entry], f"{kind} change").match != "kind"


def test_an_entry_with_shared_path_words_but_no_kind_is_only_a_candidate():
    entry = entry_for(12, 34, kind="rename", files=["src/foo-agent.md"])
    choice = matched([entry], "update the foo agent")
    assert (choice.match, choice.status) == ("candidate", "none")
    assert matched([entry], "update the foo thing").match == "none"  # one shared word


def test_the_summary_fallback_entry_is_still_found_by_kind_and_path_words():
    entry = entry_for(12, 34, files=["src/skills/sc-closeout-protocol/settle.sh"])
    assert entry["summary"] == "2 files changed."
    choice = matched([entry], "model swap for the closeout protocol")
    assert choice.match == "kind" and choice.entries == [entry]


def test_two_matches_that_disagree_on_mode_or_area_fill_no_flag_but_keep_both_lists():
    one = entry_for(12, 34, files=["src/a.md"], mode="bug", area="agent")
    two = entry_for(13, 36, files=["src/b.md"], mode="feature", area="agent")
    choice = matched([one, two], "model swap")
    assert choice.status == "ambiguous" and choice.ambiguous
    assert {e["issue"] for e in choice.entries} == {12, 13}
    same = entry_for(13, 36, files=["src/b.md"], mode="bug", area="agent")
    assert matched([one, same], "model swap").status == "matched"
    area = entry_for(13, 36, files=["src/b.md"], mode="bug", area="skill")
    assert matched([one, area], "model swap").status == "ambiguous"


def test_all_entries_of_one_matching_issue_come_back_together_and_at_most_three_issues():
    entries = [entry_for(n, 30 + n, files=[f"src/f{n}.md"]) for n in range(10, 15)]
    entries.append(entry_for(10, 99, files=["src/f10b.md"]))
    choice = matched(entries, "model swap")
    assert len({e["issue"] for e in choice.entries}) == pl.MAX_MATCHES
    # issue 10 has the highest pull request (99), then 14 and 13 by their own numbers
    assert choice.issue == 10
    assert {e["issue"] for e in choice.entries} == {10, 13, 14}
    ten = matched(entries[:1] + entries[-1:], "model swap")
    assert {e["pr"] for e in ten.entries} == {40, 99}


def test_a_named_issue_wins_over_the_kind_and_an_entry_in_conflict_is_unavailable():
    named = entry_for(13, 36, kind="rename", files=["src/b.md"])
    other = entry_for(12, 34)
    choice = matched([named, other], "model swap like #13", named=13)
    assert (choice.match, choice.issue) == ("named", 13)
    assert matched([named], "x", named=14).why == "no_entry"
    fake = FakeGh()
    fake.add(named, pr=36, issue=13)
    fake.add(entry_for(13, 36, kind="rename", files=["src/z.md"]), pr=36, issue=13)
    fake.closed, fake.merged[36] = {13}, True
    conflict = pl.choose(found(fake, 13), "x", 13)
    assert (conflict.status, conflict.why) == ("unavailable", "conflict")


def derived_world(closers=1, closed=True):
    fake = FakeGh()
    fake.closed = {926} if closed else set()
    numbers = [947, 950][:closers]
    fake.xrefs[926] = numbers
    for number in numbers:
        fake.merged[number] = True
        fake.prs[number] = {
            "number": number,
            "mergedAt": "2026-12-01T10:00:00Z",
            "mergeCommit": {"oid": MERGE},
            "baseRefName": "main",
            "changedFiles": 3,
            "files": [
                {"path": "src/a.py", "changeType": "MODIFIED"},
                {"path": "tests/test_a.py", "changeType": "ADDED"},
                {"path": "src/gone.py", "changeType": "DELETED"},
            ],
            "closingIssuesReferences": [
                {
                    "number": 926,
                    "repository": {"name": "widgets", "owner": {"login": "acme"}},
                }
            ],
        }
    return fake


def test_a_named_issue_without_a_note_gets_a_derived_entry_from_its_one_closing_pr():
    fake = derived_world()
    choice, result = pl.find_precedent(fake_reader(fake), "do it like 926", None)
    assert (choice.match, choice.status, choice.issue) == ("derived", "matched", 926)
    (entry,) = choice.entries
    assert entry["files"] == ["src/a.py", "tests/test_a.py"]
    assert entry["tests"] == ["tests/test_a.py"] and entry["deleted"] == ["src/gone.py"]
    assert (entry["kind"], entry["mode"], entry["area"]) == (
        "uncategorized",
        "unknown",
        "other",
    )
    assert entry["pr"] == 947 and entry["closed_at"] == "2026-12-01"
    assert result.entries == []  # nothing was posted or recorded; the entry is derived


@pytest.mark.parametrize(
    ("closers", "closed", "why"),
    [
        (0, True, "no_closing_pr"),
        (2, True, "several_closing_prs"),
        (1, False, "issue_state"),
    ],
)
def test_a_named_issue_with_no_single_closing_pr_has_no_precedent(closers, closed, why):
    fake = derived_world(closers, closed)
    choice, _ = pl.find_precedent(fake_reader(fake), "like #926", None)
    assert (choice.match, choice.why) == ("none", why)


def test_a_note_on_the_named_issue_is_used_instead_of_a_derived_entry():
    fake = derived_world()
    fake.add(entry_for(926, 947), pr=947, issue=926)
    choice, _ = pl.find_precedent(fake_reader(fake), "like #926", None)
    assert choice.match == "named"
    assert not any(c[:2] == ["pr", "view"] for c in fake.calls)


def test_find_prints_the_no_precedent_line_and_the_other_prs_line(
    monkeypatch, capsys, tmp_path
):
    fake = derived_world(closers=0)
    desc = tmp_path / "description.md"
    desc.write_text("Make it like 926.\n", encoding="utf-8")
    monkeypatch.setattr(pl, "Reader", lambda repo: fake_reader(fake))
    argv = ["find", "--repo", REPO, "--root", ".", "--ref", "HEAD", "--out", "o"]
    args = pl.build_parser().parse_args([*argv, "--description", str(desc)])
    assert pl.cmd_find(args) == pl.EXIT_OK
    lines = capsys.readouterr().out.splitlines()
    assert json.loads(lines[0])["status"] == "none"
    assert lines[1:] == ["no precedent for #926 why=no_closing_pr"]
    other = FakeGh()
    other.closed = {12}
    other.merged[34] = True
    other.add(good_entry(other_merged_prs=[40, 34]))
    monkeypatch.setattr(pl, "Reader", lambda repo: fake_reader(other))
    args = pl.build_parser().parse_args([*argv, "--named", "12", "--issue", "9"])
    other.issue_text[9] = ("Title", "the body")
    assert pl.cmd_find(args) == pl.EXIT_OK
    lines = capsys.readouterr().out.splitlines()
    assert json.loads(lines[0])["match"] == "named"
    assert lines[1:] == ["precedent other PRs: #40 (files not recorded)"]


def test_find_reads_the_issue_text_in_claim_and_accepts_its_named_phrase(
    monkeypatch, capsys
):
    fake = FakeGh()
    fake.closed = {12}
    fake.merged[34] = True
    fake.add()
    fake.issue_text[7] = ("Fix it", "please do it like #12")
    monkeypatch.setattr(pl, "Reader", lambda repo: fake_reader(fake))
    args = pl.build_parser().parse_args(
        [
            "find",
            "--repo",
            REPO,
            "--root",
            ".",
            "--ref",
            "x",
            "--issue",
            "7",
            "--out",
            "o",
        ]
    )
    assert pl.cmd_find(args) == pl.EXIT_OK
    status = json.loads(capsys.readouterr().out.splitlines()[0])
    assert (status["status"], status["match"]) == ("matched", "named")
    assert any(c[:3] == ["issue", "view", "7"] for c in fake.calls)


def test_find_prints_counts_and_the_conflict_line_only(monkeypatch, capsys):
    fake = FakeGh()
    fake.add()
    fake.add(good_entry(files=["src/b.py"], tests=[]))
    monkeypatch.setattr(pl, "Reader", lambda repo: fake_reader(fake))
    args = pl.build_parser().parse_args(
        [
            "find",
            "--repo",
            REPO,
            "--root",
            ".",
            "--ref",
            "HEAD",
            "--issue",
            "7",
            "--out",
            "o",
        ]
    )
    assert pl.cmd_find(args) == pl.EXIT_OK
    lines = capsys.readouterr().out.splitlines()
    status = json.loads(lines[0])
    assert status["conflict"] == 1 and status["calls"] == len(fake.calls)
    assert status["unavailable_issues"] == 1
    assert "elapsed" in status
    assert lines[1:] == ["precedent conflict: #12 (PR #34)"]
    for text in lines:
        assert "src/" not in text and "widget" not in text.lower()


def test_find_reports_unavailable_with_a_closed_word(monkeypatch, capsys):
    fake = FakeGh()
    fake.fail = ["/collaborators/"]
    fake.add()
    monkeypatch.setattr(pl, "Reader", lambda repo: fake_reader(fake))
    args = pl.build_parser().parse_args(
        [
            "find",
            "--repo",
            REPO,
            "--root",
            ".",
            "--ref",
            "HEAD",
            "--issue",
            "7",
            "--out",
            "o",
        ]
    )
    assert pl.cmd_find(args) == pl.EXIT_OK
    status = json.loads(capsys.readouterr().out)
    assert status["status"] == "unavailable" and status["why"] == "permission"
    assert "invalid" not in status

--- new untracked file .dev/tasks/to-do/TASK-WF-designSpec-20261222-224230/artifacts/t8-issue-926.md (full contents) ---
# Open item O4: the derived path on issue 926 (Task 8, read-only run of 2026-12-23)

Run: `find_precedent(reader, "like #926", None)` of `scripts/precedent_lookup.py` against `IronbellyOrg/IronClaude` with the real `gh` (read-only GETs and `pr view`; nothing was written to GitHub). The script printed counts only.

Outcome:

- Issue 926 has **no note** (0 marked comments), so the derived path ran.
- The issue is closed as completed, and the timeline holds exactly one merged pull request that closes it: **#947** (found through the `cross-referenced` events and confirmed by that pull request's `closingIssuesReferences`).
- The derived entry: 14 files, 6 of them tests, 0 deleted paths, `files_truncated` false, `closed_at` 2026-11-30, `kind` `uncategorized`, `mode` `unknown` (so no flag would be filled from it).
- Cost of the read: 12 calls, 10.9 seconds.

So O4 holds for issue 926: the derived path finds exactly one closing pull request (947), as the design expected. The 926 entry is derived only; nothing was posted.


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:46:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1456
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1456
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep, word-boundary, then Read of each site): find_precedent, choose, derive_entry and named_issue are new and are called only inside precedent_lookup.py (cmd_find). cmd_find now reads the request text first (the description file in create, `issue view --json title,body` in claim), prints the closed statuses matched, none, ambiguous and unavailable (the earlier scaffolding status "scanned" is gone) and writes no result file yet: the stale-path check, the revert check and the result file are Task 9, so status unusable is not printed yet. The pr view and issue view forms are inside the read-only allow-list of Task 6. The derived read of issue 926 is recorded in ./artifacts/t8-issue-926.md. The Task 7 tests still pass with the new request-text read.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
