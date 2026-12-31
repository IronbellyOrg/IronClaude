"""The two review agents keep prompts on and hold only the tools a review needs (issue 1783)."""

import re
from pathlib import Path

import pytest

_AGENTS = Path(__file__).resolve().parents[2] / "src/superclaude/agents"
_TOOLS = ["Read", "Write", "Edit", "Bash", "Glob", "Grep", "SendMessage"]


@pytest.mark.parametrize("name", ["rf-qa", "rf-qa-qualitative"])
def test_review_agent_is_restricted(name):
    text = (_AGENTS / f"{name}.md").read_text(encoding="utf-8")
    _, frontmatter, body = text.split("---\n", 2)
    assert "permissionMode" not in frontmatter
    assert re.findall(r"^  - (\S+)", frontmatter, re.M) == _TOOLS
    for gone in ("tavily", "websearch", "webfetch", "task-builder/skill", ":766-775"):
        assert gone not in text.lower(), f"{name} still names {gone}"
    assert "report a claim that needs the web as unverified" in body.lower()


# Issue 465: a no-fix reviewer may still write its own report, and says when it cannot.
# The two shipped agents join _DELIVERY_FILES once their locked text may change.
_TEMPLATES = Path(__file__).resolve().parents[2] / "src/superclaude/templates/documents"
_DELIVERY_FILES = [_TEMPLATES / "agent_template_qa.md"]
_CLAUSE = (
    "2. Do not modify the reviewed material or any other file. When your prompt names a"
    " report path, your report file is your deliverable and is exempt: write and"
    " complete it there"
)
_TITLE = "## Your report file is a tool input, not a report"
_BAN = re.compile(r"do not modify any files?", re.IGNORECASE)
_REQUIRED = (
    "When your prompt names a path for your report",
    "under every `fix_authorization` value",
    "write the verdict line last",
    "A general note against writing report files that exempts files written as input"
    " to another tool does not cover this one: it is such a file.",
    "`path-conflict`",
    "do not retry",
    "another tool (Bash included), path or file name",
    "a block that only asks you to read the file first",
    "at most twice",
    "do not report completion",
    "no verdict in it counts",
    "An older report left at that path",
    "[REPORT-NOT-DELIVERED] <path>",
    "cause: forbidden-by-instruction | write-refused | write-failed | path-conflict",
    "file: missing | partial | stale | unverified",
    "reason: <one line: what stopped you and what is needed, without secret values>",
)


def _outside_fences(lines):
    """Yield (line, fenced); a fence closes only on a marker as long as its opener."""
    fence = 0
    for line in lines:
        mark = re.match(r"\s*(`{3,})(.*)$", line)
        if not fence and mark:
            fence = len(mark[1])
            yield line, True
        elif fence and mark and len(mark[1]) >= fence and not mark[2].strip():
            fence = 0
            yield line, True
        else:
            yield line, bool(fence)


def _report_section(text):
    """The report section up to the next comment or heading; "" unless there is one."""
    rows = list(_outside_fences(text.splitlines()))
    starts = [
        i for i, (line, fenced) in enumerate(rows) if line == _TITLE and not fenced
    ]
    if len(starts) != 1:
        return ""
    section = [_TITLE]
    for line, fenced in rows[starts[0] + 1 :]:
        if not fenced and line.startswith(("<!--", "## ")):
            break
        section.append(line)
    return "\n".join(section).rstrip()


def _no_fix_branch(text):
    rest = text.partition("If `fix_authorization: false`:")[2]
    return re.split(r"^(?:---|#)", rest, maxsplit=1, flags=re.MULTILINE)[0]


def _delivery_problems(text):
    """One message per broken rule of the report delivery contract."""
    problems = []
    lines = text.splitlines()
    if lines.count(_CLAUSE) != 1 or _CLAUSE not in _no_fix_branch(text).splitlines():
        problems.append("the exempting line must occur once, in the no-fix branch")
    headings = [line for line, fenced in _outside_fences(lines) if not fenced]
    if headings.count(_TITLE) != 1 or "## Parallel Partitioning" not in headings:
        problems.append("the report section must occur once")
    elif headings.index(_TITLE) > headings.index("## Parallel Partitioning"):
        problems.append("the report section must precede Parallel Partitioning")
    section = _report_section(text)
    problems += [f"section lacks: {p}" for p in _REQUIRED if p not in section]
    if _BAN.search(text):
        problems.append("the bare ban on modifying files is still there")
    return problems


@pytest.mark.parametrize("path", _DELIVERY_FILES, ids=lambda path: path.name)
def test_delivery_wording(path):
    assert _delivery_problems(path.read_text(encoding="utf-8")) == []


def test_no_bare_ban_in_document_templates():
    hits = [
        path.name
        for path in sorted(_TEMPLATES.rglob("*.md"))
        if _BAN.search(path.read_text(encoding="utf-8"))
    ]
    assert not hits, (
        f"{hits}: an agent that writes no file should use 'You write no file' wording"
    )


_BREAKS = {
    "clause removed": lambda text: text.replace(_CLAUSE + "\n", ""),
    "old ban restored": lambda text: text.replace(
        _CLAUSE, "2. Do not modify any files"
    ),
    "do not retry removed": lambda text: text.replace("do not retry", ""),
    "read-first exception widened": lambda text: text.replace(
        "a block that only asks you to read the file first",
        "a block that names a step to take first",
    ),
    "section inside an example fence": lambda text: text.replace(
        _report_section(text), f"````text\n{_report_section(text)}\n````"
    ),
}


@pytest.mark.parametrize("name", _BREAKS)
def test_broken_delivery_text_is_rejected(name):
    text = _DELIVERY_FILES[0].read_text(encoding="utf-8")
    if name == "section inside an example fence":
        assert _report_section(text), "the unchanged template has no report section"
    broken = _BREAKS[name](text)
    assert broken != text, "the change did not alter the input"
    assert _delivery_problems(broken)
