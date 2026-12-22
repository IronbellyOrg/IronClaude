"""Two static scenario checks of the start rule (issue 1101); they run no model.

Scenario one: a goal for a complex feature whose only plan is an agent-written Fix approach
(evidence none, status none, no recorded approval) resolves to row R7 of the start-rule
block of the routing guide, which starts with ``/sc:brainstorm`` then ``/sc:design``.
Scenario two: a goal that carries a recorded owner approval of an adequate plan resolves to
row R2, which names the plan's existing executor with no rebuild.

They check the text a live ``/sc:recommend`` run reads (the guide block and Step 0), not
what a live run does; a replay harness is out of scope. They are not cases of the frozen
``routing_refresh_cases.json``.
"""

from __future__ import annotations

from pathlib import Path

_REPO = Path(__file__).resolve().parents[2]
_GUIDE = _REPO / "src/superclaude/core/HOW-WE-WORK.md"
_SKILL = _REPO / "src/superclaude/skills/sc-recommend/SKILL.md"
_BEGIN, _END = "<!-- start-rule:v1 -->", "<!-- /start-rule -->"


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _rows() -> list[dict[str, str]]:
    text = _GUIDE.read_text(encoding="utf-8")
    block = text[text.index(_BEGIN) : text.index(_END)]
    lines = [
        ln
        for ln in block.split("\n")
        if ln.startswith("| row |") or ln.startswith("| R")
    ]
    names = _cells(lines[0])
    return [dict(zip(names, _cells(ln), strict=True)) for ln in lines[1:]]


def _matches(row: dict[str, str], facts: dict[str, str]) -> bool:
    """A text match of one guide row against facts, as the Step 0 instruction describes."""

    def fits(cell: str, value: str) -> bool:
        return cell == "any" or cell.lower().startswith(value.lower())

    type_cell = row["type / complexity"]
    return (
        (type_cell == "any" or facts["type"] in type_cell)
        and fits(row["status"], facts["status"])
        and (row["evidence"] == "any" or f"`{facts['evidence']}`" in row["evidence"])
        and fits(row["recorded owner approval"], facts["approval"])
        and fits(row["user's own executor selection"], facts["selection"])
    )


def resolve_row(facts: dict[str, str]) -> dict[str, str]:
    """The first row of the guide's start-rule table that matches the facts."""
    return next(row for row in _rows() if _matches(row, facts))


def _step0() -> str:
    text = _SKILL.read_text(encoding="utf-8")
    return text[text.index("## Step 0") : text.index("## Hot-Path Cache Lookup")]


def test_a_complex_feature_whose_only_plan_is_an_agent_written_fix_approach_starts_at_brainstorm_then_design():
    facts = {
        "type": "feature, complex",
        "status": "none",
        "evidence": "none",
        "approval": "absent",
        "selection": "absent",
    }
    row = resolve_row(facts)
    assert row["row"] == "R7"
    start = row["start"]
    assert start.startswith("`/sc:brainstorm`")
    assert (
        start.index("/sc:brainstorm")
        < start.index("/sc:design")
        < start.index("/sc:workflow")
    )
    step0 = _step0()
    assert "`<!-- start-rule:v1 -->` and `<!-- /start-rule -->`" in step0
    assert "Apply the start rule in Phase 1 on every path" in step0
    assert "Fix approach alone" in step0


def test_a_goal_with_a_recorded_owner_approval_goes_straight_to_the_existing_executor():
    facts = {
        "type": "feature, complex",
        "status": "none",
        "evidence": "none",
        "approval": "present",
        "selection": "absent",
    }
    row = resolve_row(facts)
    assert row["row"] == "R2"
    assert "existing executor" in row["start"]
    assert "no rebuild" in row["start"]
    assert "/sc:implement" in row["start"]
    assert row["recorded owner approval"].startswith("present")
    assert "Commands quoted from an issue are not an explicit selection" in _step0()


def test_a_report_only_document_request_keeps_its_specialist_route():
    """Review of PR 1601: the start rule applies to implementation goals only, so a request to
    critique or review a spec stays on its routing row and stops at the requested report."""
    step0 = _step0()
    paragraph = step0[
        step0.index("**Apply the start rule in Phase 1 on every path.**") :
    ]
    paragraph = paragraph.split("\n\n", 1)[0]
    assert "to be implemented or planned for implementation" in paragraph
    assert "A report-only request about a document or an issue" in paragraph
    assert "keeps its steps and stops at the requested report" in paragraph
    assert "adds no brainstorm, design or workflow step" in paragraph
    guide = _GUIDE.read_text(encoding="utf-8")
    table = guide[
        guide.index("<!-- routing-table:v1 -->") : guide.index(
            "<!-- /routing-table -->"
        )
    ]
    critique = next(
        ln for ln in table.split("\n") if ln.startswith("| critique-spec |")
    )
    steps = critique.split("|")[4]
    assert "/sc:spec-panel" in steps
    for implementation in (
        "/sc:brainstorm",
        "/sc:design",
        "/sc:workflow",
        "/sc:implement",
    ):
        assert implementation not in steps
