"""Size limit, artifact kinds, guard rules and summary header for evidence under ``.dev/``.

Pure code on the Python standard library: it reads no file and starts no process. The
caller passes a repo-relative path with forward slashes and the whole content as text.

The limits apply to generated artifacts only; planning documents and source files are
never limited.
"""

# No ``from __future__ import annotations``: with it the dataclasses below fail when a
# caller loads this file by path without adding it to ``sys.modules``.
import re
from collections.abc import Iterable
from dataclasses import dataclass
from fnmatch import fnmatchcase

LINE_LIMIT = 1000
BYTE_LIMIT = 200000

SPOOL_DIR = ".dev/evidence/"
# Guard rules in the order they are tried; X1 is the exception to H1 and E1.
RULE_IDS = ("E4", "H1", "E1", "X1")

# H1: files only ``superclaude evidence capture`` writes, and lines only a summary has.
_CAPTURE_ONLY = re.compile(r"(?:extras-[0-9]+(?:-[0-9]+)?|attempt-[0-9]+)\.md")
_HEADER_SIGNS = (f"raw: {SPOOL_DIR}", "summary: kind=", "@@ raw ")
# As in Markdown, a backtick run with a later backtick on its line is inline code.
_FENCE = re.compile(r" {0,3}(`{3,}(?![^`]*`)|~{3,})")

# Planning documents are checked first and win over every generated pattern. The folders
# do not protect logs.
PLANNING_DIRS = (".dev/brainstorms/", ".dev/design/", ".dev/research/")
PLANNING_NAMES = (
    "source.md",
    "*plan*.md",
    "plan.diff",
    "prior-findings.md",
    "progress.md",
    "merged-requirements.md",
    "spec.md",
    "*design*.md",
    "TASK-*.md",
    "*_brief-*.md",
    "*-brief*.md",
    "*-spec*.md",
)
LOG_NAMES = ("*.log", "*.jsonl")
SOURCE_NAMES = ("*.py", "*.sh", "*.js", "*.ts", "*.yaml", "*.yml", "*.toml")

# Basenames that are generated artifacts anywhere under .dev/.
GENERATED_NAMES = (
    *LOG_NAMES,
    "gate-*",  # test output
    "t*-lc*",  # test output
    "*transcript*",
    "prompt-*",  # saved prompts
    "*-prompt-*",
    "review-input-*",
    "extras-*",  # raw captures
    "attempt-*",
    "*.diff",
    "*.tsv",
)
# Also generated, but only under one of these folders.
CAPTURE_DIRS = ("artifacts", "retries")
CAPTURE_NAMES = ("*.txt", "*.out", "*.json", "*.tar", "*.tgz", "*.gz", "*.zip")

# A file with any other name is generated only when more than half of its non-blank
# lines are one of these, so a document that quotes some output is not caught.
# shortcut: wrapped lines of a transcript message do not count; widen if real
# transcripts with ordinary names get through.
_OUTPUT_LINE = re.compile(
    # test line: pytest "path::test PASSED" or "FAILED path::test"
    r"\S+::.*?\s(?:PASSED|FAILED|ERROR|SKIPPED)(?!\S)"
    r"|(?:PASSED|FAILED|ERROR)\s+\S+::"
    # log line: starts with a timestamp (optionally bracketed) or a level word
    r"|\[?\d{4}-\d\d-\d\d[T ]\d\d:\d\d:\d\d"
    r"|(?:DEBUG|INFO|WARNING|ERROR|CRITICAL)[ :\[]"
    # transcript line: starts with a speaker marker
    r"|(?:user|assistant|system|tool):"
)


def _named(name: str, patterns: tuple[str, ...]) -> bool:
    return any(fnmatchcase(name, pattern) for pattern in patterns)


def _is_authored(path: str, name: str) -> bool:
    """Source files and planning documents: no rule on content or size reaches them."""
    return (
        _named(name, SOURCE_NAMES)
        or _named(name, PLANNING_NAMES)
        or (path.startswith(PLANNING_DIRS) and not _named(name, LOG_NAMES))
    )


def _needs_header(path: str, content: str) -> bool:
    """H1: say whether the file at ``path`` must start as a valid summary.

    A summary with no header line at all, under any other name, is not noticed.
    """
    *folders, name = path.split("/")
    if not (
        path.startswith(".dev/implement/")
        or (path.startswith(".dev/tasks/") and "artifacts" in folders)
    ) or _is_authored(path, name):
        return False
    if "retries" in folders and _CAPTURE_ONLY.fullmatch(name):
        return True
    fence = ""
    for line in content.splitlines():
        mark = _FENCE.match(line)
        if fence:  # a quoted header is not a header
            if mark and mark[1].startswith(fence) and not line[mark.end() :].strip():
                fence = ""
        elif mark:
            fence = mark[1]
        elif line.startswith(_HEADER_SIGNS):
            return True
    return False


def is_generated_artifact(path: str, content: str) -> bool:
    """Say whether the file at ``path`` holding ``content`` is a generated artifact."""
    if not path.startswith(".dev/"):
        return False
    *folders, name = path.split("/")
    if _is_authored(path, name):
        return False
    if _named(name, GENERATED_NAMES) or content.startswith("diff --git "):
        return True
    if set(CAPTURE_DIRS) & set(folders) and _named(name, CAPTURE_NAMES):
        return True
    lines = [line for line in content.splitlines() if line.strip()]
    return 2 * sum(1 for line in lines if _OUTPUT_LINE.match(line)) > len(lines)


@dataclass(frozen=True)
class Fact:
    """One file of a commit: ``size`` is the byte count, ``content`` the decoded text.

    ``moved_unchanged`` is for the same blob moved by a whole-package move only; a copy
    of an old blob to a new path is not a move. A deleted file may pass ``""`` and 0.
    """

    path: str
    content: str
    size: int
    deleted: bool = False
    moved_unchanged: bool = False


@dataclass(frozen=True)
class Allow:
    pass


@dataclass(frozen=True)
class Refuse:
    rule: str
    measure: str
    limit: str


def _is_fixture_log(path: str) -> bool:
    """X1: ``.dev/releases/**/artifacts/**/fixture-*.log``, as ``.gitignore`` re-allows."""
    parts = path.split("/")
    return (
        parts[:2] == [".dev", "releases"]
        and "artifacts" in parts[2:-1]
        and fnmatchcase(parts[-1], "fixture-*.log")
    )


def decide(fact: Fact) -> Allow | Refuse:
    """Say whether one file may be committed."""
    if fact.deleted:
        return Allow()
    if fact.path.startswith(SPOOL_DIR):
        return Refuse("E4", "1 spool file", "0")
    if fact.moved_unchanged or _is_fixture_log(fact.path):
        return Allow()
    if _needs_header(fact.path, fact.content):
        header = parse_summary_header(fact.content)
        if isinstance(header, HeaderError):
            return Refuse("H1", header.reason, "")
    if not is_generated_artifact(fact.path, fact.content):
        return Allow()
    # Newlines, plus one for an unterminated last line.
    lines = fact.content.count("\n") + (fact.content[-1:] not in ("", "\n"))
    if lines > LINE_LIMIT:
        return Refuse("E1", f"{lines} lines", f"{LINE_LIMIT} lines")
    if fact.size > BYTE_LIMIT:
        return Refuse("E1", f"{fact.size} bytes", f"{BYTE_LIMIT} bytes")
    return Allow()


def decide_range(facts: Iterable[Fact]) -> list[Allow | Refuse]:
    """One verdict per file, in order; there is no budget across the range."""
    return [decide(fact) for fact in facts]


def refusal_line(path: str, refusal: Refuse) -> str:
    """The one line shown for a refused file; it never carries file content."""
    if (
        refusal.rule == "H1"
    ):  # ``measure`` is the checker's reason, and there is no limit
        return (
            f"EVIDENCE-H1: {path} summary header: {refusal.measure}; "
            "leave this file and report it; never wrap it with --from or a copy"
        )
    return (
        f"EVIDENCE-{refusal.rule}: {path} {refusal.measure} > {refusal.limit}; "
        "write raw output with 'superclaude evidence capture' and commit the summary"
    )


_NUM = r"[0-9]{1,15}"
# One segment of the raw path; no leading dot, so it cannot step out of the spool.
_PART = r"[A-Za-z0-9][A-Za-z0-9._-]*"
# The header lines of a summary, in order.
_HEADER_LINES = (
    ("argv", r"argv: (?P<argv>.+)"),
    ("exit-code", rf"exit code: (?P<exit_code>none|-?{_NUM})"),
    ("result", r"result: (?P<result>pass|fail|error|interrupted|not-run)"),
    ("complete", r"complete: (?P<complete>yes|no)"),
    (
        "summary",
        rf"summary: kind=(?P<kind>\S+) kept=(?P<kept>{_NUM}) of=(?P<of>{_NUM}) "
        r"truncated=(?P<truncated>yes|no)",
    ),
    (
        "raw",
        rf"raw: (?P<raw_path>{re.escape(SPOOL_DIR)}{_PART}/{_PART}) "
        rf"sha256=(?P<sha256>[0-9a-f]{{64}}) bytes=(?P<bytes>{_NUM}) "
        rf"lines=(?P<lines>{_NUM}) redactions=(?P<redactions>unknown|{_NUM})",
    ),
)
_BLOCK = re.compile(rf"@@ raw ({_NUM})-({_NUM}) sha256=[0-9a-f]{{64}}")


@dataclass(frozen=True)
class HeaderError:
    reason: str


def parse_summary_header(text: str) -> dict | HeaderError:
    """Read the header of a summary; ``first_lines`` holds the lines the caller kept.

    Pass the decoded bytes of the file: text-mode reading turns a CR into a line feed
    and so hides it from the check here.
    """
    if "\r" in text:
        return HeaderError("raw-carriage-return")
    if not text.endswith("\n") or text.endswith("\n\n"):
        return HeaderError("not-exactly-one-final-line-feed")
    lines = text[:-1].split("\n")
    # The header ends at its ``raw:`` line, whatever the caller kept above it.
    for end, line in enumerate(lines):
        if line.startswith(("raw: ", "@@ raw ")):
            break
    start = end + 1 - len(_HEADER_LINES)
    if start < 0 or not lines[end].startswith("raw: "):
        return HeaderError("no-header")
    header = {}
    for (name, pattern), line in zip(_HEADER_LINES, lines[start:]):
        match = re.fullmatch(pattern, line)
        if not match:
            return HeaderError(f"bad-{name}-line")
        header.update(match.groupdict())
    for key in ("exit_code", "kept", "of", "bytes", "lines", "redactions"):
        value = header[key]
        header[key] = None if value in ("none", "unknown") else int(value)
    for key in ("complete", "truncated"):
        header[key] = header[key] == "yes"

    result, code = header["result"], header["exit_code"]
    if result == "pass" and not header["complete"]:
        return HeaderError("incomplete-pass")
    if code is None and result not in ("not-run", "interrupted"):
        return HeaderError("no-exit-code")
    if header["kind"] == "pytest" and code == 5 and result != "not-run":
        return HeaderError("pytest-exit-5-is-not-run")

    body = iter(lines[end + 1 :])
    for line in body:
        if not line.startswith("@@ raw "):
            continue
        match = _BLOCK.fullmatch(line)
        if not match:
            return HeaderError("bad-block-line")
        first, last = int(match[1]), int(match[2])
        if not 1 <= first <= last:
            return HeaderError("bad-block-range")
        # Step over the copied lines: raw output may itself look like a block line.
        for _, _ in zip(range(last - first + 1), body):
            pass
    header["first_lines"] = lines[:start]
    return header


def raw_status(header: dict, raw_present: bool, raw_sha_matches: bool) -> str:
    """``available``, ``mismatch`` or ``unavailable``; the typed result plays no part."""
    if not raw_present:
        return "unavailable"
    return "available" if raw_sha_matches else "mismatch"
