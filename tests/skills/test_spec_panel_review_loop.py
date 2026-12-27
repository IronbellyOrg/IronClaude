"""Static pins for the /sc:spec-panel ``## Review Loop`` section (issue 346).

Enforcement type: STATIC - assertions over the text of the two spec-panel
copies, the two routing-guide copies and the two release guides. They prove the
text is present and in the right order, not that a reviewer obeys it.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from tests.skills.test_review_severity_rule import AT_CAP_CLAUSES, CANONICAL_CAP_TEXT

_REPO = Path(__file__).resolve().parents[2]

SPEC_PANELS = (
    "src/superclaude/commands/spec-panel.md",
    "plugins/superclaude/commands/spec-panel.md",
)
HOW_WE_WORK = (
    "src/superclaude/core/HOW-WE-WORK.md",
    "plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md",
)
RELEASE_GUIDES = ()  # the prd and tdd release guides were removed in 6.1.0
HEADING = "## Review Loop"
BULLET_NAMES = (
    "Mode",
    "Grading",
    "Verdict",
    "Cap",
    "Re-review output",
    "Reviser contract",
    "Precedence",
)
OLD_SENTENCE = "until no critical findings remain"


def _flat(text: str) -> str:
    return " ".join(text.split())


def _lines(rel: str) -> list[str]:
    return (_REPO / rel).read_text(encoding="utf-8").splitlines()


def _section_lines(rel: str) -> list[str]:
    """Raw lines between the Review Loop heading and the next ``## `` heading."""
    lines = _lines(rel)
    start = lines.index(HEADING) + 1
    end = next(
        (i for i in range(start, len(lines)) if lines[i].startswith("## ")), len(lines)
    )
    return lines[start:end]


def _section(rel: str) -> str:
    return _flat("\n".join(_section_lines(rel)))


spec_panel = pytest.mark.parametrize("rel", SPEC_PANELS)


@spec_panel
def test_t1_usage_line_names_the_re_review_flags(rel):
    usage = next(line for line in _lines(rel) if line.startswith("/sc:spec-panel "))
    assert "[--re-review <prior-findings-file> --baseline <saved-copy>]" in _flat(usage)


@spec_panel
def test_t2_section_exists_once_before_output_formats(rel):
    lines = _lines(rel)
    assert lines.count(HEADING) == 1
    assert lines.index(HEADING) < lines.index("## Output Formats")


@spec_panel
def test_t3_seven_single_line_bullets_in_order(rel):
    body = [line for line in _section_lines(rel) if line.strip()]
    bullets = [line for line in body if re.match(r"^[1-7]\. \*\*", line)]
    assert body == bullets, (
        "every non-blank line of the section must be one of the seven bullets"
    )
    assert [re.match(r"^(\d)\. \*\*([^*]+)\*\*", b).groups() for b in bullets] == [
        (str(i), name) for i, name in enumerate(BULLET_NAMES, start=1)
    ]


CAP_LITERALS = (CANONICAL_CAP_TEXT, AT_CAP_CLAUSES[1])
VOCABULARY = (
    "resolved|open|regressed",
    "origin=changed|unchanged",
    "verdict: PASS",
    "verdict: FAIL",
    "review: N of 4",
    "Reviser brief",
    "byte size before and after",
)
LOOKUP_ORDER = (
    "the project `.claude/agents/rf-qa.md` first, else `~/.claude/agents/rf-qa.md`"
)
SPEC_REVIEW_FIXES = (
    "ignores `--iterations`",
    "`regressed` = a finding the prior report marked resolved that fails again",
    "never fall back to a first review",
)
PRECEDENCE = (
    "a brief may narrow this scope; it may not widen it past the changed lines and the prior blocking findings, "
    "and may not grade a minor finding as blocking"
)


@spec_panel
@pytest.mark.parametrize("literal", CAP_LITERALS, ids=["t4-cap-text", "t4-at-cap-halt"])
def test_t4_cap(rel, literal):
    assert literal in _section(rel)


@spec_panel
@pytest.mark.parametrize(
    "literal", VOCABULARY, ids=[f"t5-{i}" for i in range(len(VOCABULARY))]
)
def test_t5_vocabulary(rel, literal):
    assert literal in _section(rel)


@spec_panel
def test_t6_project_rf_qa_lookup_comes_first(rel):
    section = _section(rel)
    assert LOOKUP_ORDER in section
    assert section.index(".claude/agents/rf-qa.md") < section.index(
        "~/.claude/agents/rf-qa.md"
    )


@spec_panel
@pytest.mark.parametrize(
    "literal",
    SPEC_REVIEW_FIXES,
    ids=["t7-iterations", "t7-regressed", "t7-no-first-review"],
)
def test_t7_spec_review_fixes(rel, literal):
    assert literal in _section(rel)


@spec_panel
def test_t8_precedence_sentence(rel):
    assert PRECEDENCE in _section(rel)


@spec_panel
def test_t9_section_names_no_source_path(rel):
    # Scoped to the section: the whole file names one such path elsewhere and must not be asserted.
    assert "src/superclaude" not in _section(rel)


PROMPT_FILES = (
    "src/superclaude/rules/prompts/document_review_loop_prompts.md",
    "plugins/superclaude/rules/prompts/document_review_loop_prompts.md",
)
RE_REVIEW_PHRASES = (
    "the hunks changed against",
    "plus the prior blocking findings",
    "read-only context that cannot widen that surface",
    "a finding outside the surface is never blocking",
    "zero is written as 0",
)
FIX_MAP_PHRASES = ("the changed hunk", "declined <id>")


def _prompt_section(rel, heading):
    # Text from "### <heading>" up to the next "### " heading, flattened.
    body = (_REPO / rel).read_text(encoding="utf-8")
    start = body.index(f"### {heading}")
    end = body.find("\n### ", start + 1)
    return _flat(body[start : end if end != -1 else len(body)])


@pytest.mark.parametrize("rel", PROMPT_FILES)
def test_t11_prompt_file_carries_the_diffgate_fold(rel):
    # Issue 1003: the shared review/revise prompts hold the same three contracts as bullets 5 and 6 above,
    # each in the section that owns it (a move into another section must fail).
    re_review = _prompt_section(rel, "RE-REVIEW prompt")
    line = "`scoped PASS: changed lines + prior blockers`"
    extension = "; <N> critical or major finding(s) deferred, demoted or withdrawn"
    assert line in re_review
    assert extension in re_review
    assert re_review.index(line) < re_review.index(extension)
    for phrase in RE_REVIEW_PHRASES:
        assert phrase in re_review, phrase
    revise = _prompt_section(rel, "REVISE prompt")
    fix_map = _prompt_section(rel, "Fix map")
    for phrase in FIX_MAP_PHRASES:
        assert phrase in revise, phrase
        assert phrase in fix_map, phrase


@pytest.mark.parametrize("rel", HOW_WE_WORK)
@pytest.mark.parametrize(
    "literal", ("--re-review", "--baseline", "save a copy of the PRD")
)
def test_t10_routing_guide_sentence_carries_the_new_flags(rel, literal):
    reporting = [line for line in _lines(rel) if "It only reports." in line]
    assert reporting, "routing guide lost the 'It only reports.' sentence"
    assert all(literal in _flat(line) for line in reporting)


@pytest.mark.parametrize("rel", HOW_WE_WORK + RELEASE_GUIDES)
def test_t10_old_sentence_is_gone(rel):
    assert OLD_SENTENCE not in _flat("\n".join(_lines(rel)))


def test_no_missing_command_and_one_review_position():
    from pathlib import Path

    for tree in ("src/superclaude", "plugins/superclaude"):
        text = (
            Path(__file__).resolve().parents[2] / tree / "commands/spec-panel.md"
        ).read_text(encoding="utf-8")
        assert "code-to-spec" not in text
        assert "**Review Order**: 6 (after Fowler at 4" in text
        assert "[--downstream roadmap]" in text
