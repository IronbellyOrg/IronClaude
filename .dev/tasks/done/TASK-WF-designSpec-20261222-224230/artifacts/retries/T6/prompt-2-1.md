2768e1e6b58a4c5c6c03ec18616f8cdf5396ee87
Review one task for spec compliance.

Task brief: ## Task 6: Create `precedent_lookup.py` with its parser, entry validation and safe-path rule

Covers: REQ-1456001, REQ-1456006

Depends on: Task 3

Create `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py`, a standard-library script modelled on `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` (`build_parser` at line 605, `main` at line 655, exit codes, `_atomic_write` at line 464, marker blocks found by marker lines). Implement `./source.md` sections 3.2 and 3.3 for this task: the argument parser with the subcommands `find`, `flags`, `render`, `append` and `spawns` (bodies come in later tasks), exit codes 0, 2 and 3, the safe-path rule `^[A-Za-z0-9_][A-Za-z0-9._/-]{0,299}$` with no `..` segment, no `//` and no `.git/` prefix, the tests-subset rule, and a strict parser and validator for the entry JSON (version 1, exact fields, unknown or repeated keys refuse the entry, the field patterns of section 3.2, at most 100 `files`, 100 `tests` and 100 `deleted` per entry, each `deleted` path under the safe-path rule (R-07), and the 48 KiB comment cap). Create `src/superclaude/skills/sc-issue-protocol/templates/precedent.md` (the closed-schema result file with `match`, `issue`, `pr`, `kind`, `mode`, `area`, `kept-files`, `kept-tests`, `dropped`, `changed-since`, `other-prs`, `files-truncated`, `derived`). Create `tests/skills/test_issue_precedent.py` loading the script by path as `tests/skills/test_issue_criteria.py:47` does. In this task also add the rows for `scripts/precedent_lookup.py` and `templates/precedent.md` to the Files table of `src/superclaude/skills/sc-issue-protocol/SKILL.md`, so `test_every_named_path_exists_and_every_file_is_named` stays green (R-04).

Acceptance criteria:
- An entry with every field validates; an entry missing a field, holding a wrong type or an unknown key is refused, so entries record all requested fields (issue number, kind, changed files, tests, pull request number, one-line summary) and only a closed issue with a merged pull request is represented once the checks of the next task run.
- One bullet-sized test per field rule of section 3.2 refuses a violation: a repository that is not the origin, a merge commit that is not 40 hex characters, a bad `base`, `kind` or `area` pattern, an `area` outside the 11 values, a `summary` of more than 25 words or one naming a model, a `closed_at` that is not a date, a non-integer in `other_merged_prs`, and a key that appears twice.
- Paths such as `../x`, `/etc/x`, `a b` and a path with backticks or `$(...)` are refused by the safe-path rule and never reach any output, so a precedent's text is treated as data, never as instructions.
- `precedent_lookup.py` is standalone (no sibling import), prints counts only, and has no write verb in its GitHub access code path.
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
Start sha: 2768e1e6b58a4c5c6c03ec18616f8cdf5396ee87
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 48781224a..e07a45caf 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -45,6 +45,8 @@ For issues filed through `/sc:issue --create`, its four templates replace the te
 | `scripts/merge_related_issues.py` | create Wave 1b: joins the checked group replies into `<D>/related-issues.md` without any quote of an existing issue, refusing unless every flagged issue has exactly one ruling; prints a count or problem lines, never file text |
 | `scripts/find_related_comment.py` | create Wave 5 step 0: finds our earlier related comment on the chosen issue by author, marker and `Source:` line and prints only its id or `none`, never comment text |
 | `scripts/comment_scan.py` | create Wave 5 step 0: scans `related-comment.md` for secret-like text before it is posted; prints kinds, never text |
+| `scripts/precedent_lookup.py` | create Wave 1c and claim Wave 2c (`find`), create Waves 2, 4 and 5 (`flags`, `render`) and claim Wave 4 (`append`): finds a solved issue's marked precedent comment, filters it by trust and state, matches it, checks its paths against the current tree and writes `<D>/precedent.md`; prints counts and closed words only, never a title, body, comment or summary |
+| `templates/precedent.md` | `precedent.md` (both modes): the closed-schema result of `scripts/precedent_lookup.py find` |
 | `templates/scout-report.md` | `scout.md` (both modes) |
 | `templates/accuracy-check-comment.md` | `accuracy-check.md` (claim, posted) |
 | `templates/issue-summary.md` | `issue-summary.md` (claim) |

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


def run_gh(args: list[str], timeout: int = GH_TIMEOUT) -> tuple[int, str]:
    """Run the GitHub CLI with a read-only argument list; return (exit code, stdout).

    A write form is refused before any process starts. A missing program is 127 and a
    timeout is 124, so the caller counts a failure without ever seeing an error text.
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
        return 127, ""
    except subprocess.TimeoutExpired:
        return 124, ""
    return done.returncode, done.stdout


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
    find.set_defaults(func=_not_built)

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

--- new untracked file src/superclaude/skills/sc-issue-protocol/templates/precedent.md (full contents) ---
<!-- stub: written by scripts/precedent_lookup.py find, never by hand; every key stays, none is added; a value holds only numbers, closed words and safe repository paths, never a title, body, comment or summary -->
match: <named | kind | derived | candidate | none | unavailable | unusable>
issue: <number or none>
pr: <number or none>
kind: <kind slug or none>
mode: <bug | feature | unknown | none>
area: <area word or none>
kept-files: <safe paths, each tagged (PR #<n>), or none>
kept-tests: <safe paths, each tagged (PR #<n>), or none>
dropped: <path (missing | not_regular) each, then unsafe <count>, or none>
changed-since: <safe paths changed after the merge, none, or unavailable>
other-prs: <pull request numbers whose files are not recorded, or none>
files-truncated: <yes | no>
derived: <yes | no>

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


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:46:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1456
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1456
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep, word-boundary, then Read of each site): precedent_lookup.py and templates/precedent.md are new files with no caller yet (Tasks 7 to 14 add them). The issue skill's SKILL.md gained two Files-table rows; test_every_named_path_exists_and_every_file_is_named in tests/skills/test_issue_protocol.py reads that table and the folders (run and green: the whole issue test selection of tests/skills passed). The five subcommand handlers of the script are the single function _not_built until Tasks 7 to 11 replace them: that is declared scaffolding of this step, named in the Task 6 text ("bodies come in later tasks"). The DENY_NAMES tuple duplicates the closeout skill's deny-names.txt on purpose (the script must stand alone) and a test pins that the two lists agree.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
index d9fb150b2..b5dbbee40 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
@@ -168,7 +168,7 @@ class EntryError(ValueError):
 
 def is_safe_path(path: object) -> bool:
     """A repository path that is safe to print and to read: the rule of the design."""
-    if not isinstance(path, str) or not _SAFE_PATH.match(path):
+    if not isinstance(path, str) or not _SAFE_PATH.fullmatch(path):
         return False
     if ".." in path.split("/") or "//" in path or path.startswith(".git/"):
         return False
@@ -240,20 +240,20 @@ def validate_entry(entry: dict, repo: str | None = None) -> dict:
         raise EntryError("keys")
     if not _is_int(entry["v"]) or entry["v"] != ENTRY_VERSION:
         raise EntryError("version")
-    if not isinstance(entry["repo"], str) or not _REPO.match(entry["repo"]):
+    if not isinstance(entry["repo"], str) or not _REPO.fullmatch(entry["repo"]):
         raise EntryError("repo")
     if repo is not None and entry["repo"].lower() != repo.lower():
         raise EntryError("other_repo")
     for key in ("issue", "pr"):
         if not _is_positive_int(entry[key]):
             raise EntryError(key)
-    if not isinstance(entry["merge_commit"], str) or not _MERGE_COMMIT.match(
+    if not isinstance(entry["merge_commit"], str) or not _MERGE_COMMIT.fullmatch(
         entry["merge_commit"]
     ):
         raise EntryError("merge_commit")
-    if not isinstance(entry["base"], str) or not _BASE.match(entry["base"]):
+    if not isinstance(entry["base"], str) or not _BASE.fullmatch(entry["base"]):
         raise EntryError("base")
-    if not isinstance(entry["kind"], str) or not _KIND.match(entry["kind"]):
+    if not isinstance(entry["kind"], str) or not _KIND.fullmatch(entry["kind"]):
         raise EntryError("kind")
     if entry["mode"] not in MODES:
         raise EntryError("mode")
@@ -279,7 +279,7 @@ def validate_entry(entry: dict, repo: str | None = None) -> dict:
     ):
         raise EntryError("summary")
     closed = entry["closed_at"]
-    if not isinstance(closed, str) or not _DATE.match(closed):
+    if not isinstance(closed, str) or not _DATE.fullmatch(closed):
         raise EntryError("closed_at")
     try:
         datetime.date.fromisoformat(closed)
@@ -306,7 +306,7 @@ def parse_comment(body: str, repo: str | None = None) -> dict:
     ends = [i for i, ln in enumerate(lines) if ln.strip() == MARKER_CLOSE]
     if len(starts) != 1 or len(ends) != 1 or ends[0] < starts[0]:
         raise EntryError("marker_block")
-    marker = _MARKER_LINE.match(lines[starts[0]].strip())
+    marker = _MARKER_LINE.fullmatch(lines[starts[0]].strip())
     if not marker:
         raise EntryError("marker_line")
     inner = lines[starts[0] + 1 : ends[0]]
@@ -328,19 +328,37 @@ def parse_comment(body: str, repo: str | None = None) -> dict:
 # Read-only access to GitHub
 # --------------------------------------------------------------------------
 
-# The one place that starts a process. Only these reads are allowed: a GET of the API
-# (no ``-X``, ``--method``, field or input flag), ``issue view`` and ``pr view``.
+# The one place that starts a process. Only these reads are allowed: a GET of the API,
+# ``issue view`` and ``pr view``. An allow-list, not a list of write flags: a flag that is
+# not named here (``-X``, ``--method``, ``-f``, ``-F``, ``--field``, ``--raw-field``,
+# ``--input``, with or without the value attached) is refused.
 _READ_ONLY = (("api",), ("issue", "view"), ("pr", "view"))
-_WRITE_FLAGS = {"-X", "--method", "-f", "-F", "--field", "--raw-field", "--input"}
+_FLAG_ALONE = {"--paginate"}
+_FLAG_WITH_VALUE = {"--jq", "--json", "--repo"}
 
 
 def gh_args_are_read_only(args: list[str]) -> bool:
     """True when the argument list is one of the allowed read-only forms."""
-    if not any(tuple(args[: len(head)]) == head for head in _READ_ONLY):
+    head = next((h for h in _READ_ONLY if tuple(args[: len(h)]) == h), None)
+    if head is None:
         return False
-    for arg in args:
-        if arg in _WRITE_FLAGS or arg.startswith(("--method=", "--field=", "-X")):
+    rest = args[len(head) :]
+    index = 0
+    while index < len(rest):
+        arg = rest[index]
+        if arg in _FLAG_WITH_VALUE:
+            if index + 1 >= len(rest):
+                return False
+            index += (
+                2  # the value (a jq program, a field list, a repository) is not a flag
+            )
+            continue
+        if arg in _FLAG_ALONE:
+            index += 1
+            continue
+        if arg.startswith("-"):
             return False
+        index += 1
     return True
 
 
diff --git a/tests/skills/test_issue_precedent.py b/tests/skills/test_issue_precedent.py
index b8ff4cd9a..347746881 100644
--- a/tests/skills/test_issue_precedent.py
+++ b/tests/skills/test_issue_precedent.py
@@ -138,6 +138,27 @@ def test_an_entry_with_a_wrong_type_is_refused(key, value):
     refused(good_entry(**{key: value}))
 
 
+@pytest.mark.parametrize(
+    ("key", "value"),
+    [
+        ("repo", REPO + "\n"),
+        ("merge_commit", MERGE + "\n"),
+        ("base", "main\n"),
+        ("kind", "model-swap\n"),
+        ("closed_at", "2026-12-01\n"),
+    ],
+)
+def test_a_value_with_a_trailing_line_break_is_refused(key, value):
+    refused(good_entry(**{key: value}))
+
+
+def test_a_marker_line_with_a_trailing_line_break_is_refused():
+    body = comment_body(good_entry())
+    assert pl.parse_comment(body, REPO)
+    with pytest.raises(pl.EntryError):
+        pl.parse_comment(body.replace("issue=12 -->", "issue=12\n-->"), REPO)
+
+
 def test_a_repository_that_is_not_the_origin_is_refused():
     refused(good_entry(repo="other/widgets"), "other_repo")
     assert pl.validate_entry(good_entry(repo="ACME/Widgets"), REPO)  # case-insensitive
@@ -242,6 +263,9 @@ BAD_PATHS = [
     "a\\b",
     "a|b",
     "é.py",
+    "a.py\n",
+    "\n",
+    "a.py\r",
 ]
 
 
@@ -341,6 +365,17 @@ def test_the_allowed_github_forms_are_reads(args):
         ["api", "repos/a/b/issues", "-F", "title=x"],
         ["api", "repos/a/b/issues", "--field", "a=b"],
         ["api", "repos/a/b/issues", "--input", "x.json"],
+        ["api", "repos/a/b/issues", "-ftitle=x"],
+        ["api", "repos/a/b/issues", "-Ftitle=x"],
+        ["api", "repos/a/b/issues", "--raw-field=title=x"],
+        ["api", "repos/a/b/issues", "--field=title=x"],
+        ["api", "repos/a/b/issues", "--input=x.json"],
+        ["api", "repos/a/b/issues", "-XPOST"],
+        ["api", "repos/a/b/issues", "-H", "Accept: x"],
+        ["api", "--jq", ".x", "-X", "POST", "repos/a/b/issues"],
+        ["api", "repos/a/b/issues", "--jq"],
+        ["issue", "view", "3", "--web"],
+        ["pr", "view", "3", "--comments", "-X", "PUT"],
         ["issue", "comment", "3", "--body", "x"],
         ["issue", "close", "3"],
         ["issue", "edit", "3"],
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T6.AC3 at=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:171 anchor=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:136 chk=amiss=n,false=y,harm=n,constraint=n family=regex-dollar-anchor fix=Use fullmatch for every pattern and add trailing-newline fixtures first=A1 origin=new: A path or value with a trailing newline passes the patterns that end in a dollar sign.
F1.2 sev=blocking trigger=B2 ac=T6.AC4 at=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:342 anchor=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:334 chk=amiss=n,false=y,harm=n,constraint=n family=gh-write-gate-gaps fix=Allow only an explicit list of read flags and refuse every other flag first=A1 origin=new: Forms with the value attached (-ftitle=x, --raw-field=x, --input=file) pass the read-only gate.
Saved-probe re-check hit locations (may be empty): 173:    if ".." in path.split("/") or "//" in path or path.startswith(".git/"):
305:    starts = [i for i, ln in enumerate(lines) if ln.startswith("<!-- sc:precedent")]
359:        if arg.startswith("-"):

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
