"""The audit agents return their reports and the skill saves them; no agent gets looser permissions (issue 1783)."""

import re
from pathlib import Path

import pytest

_SRC = Path(__file__).resolve().parents[2] / "src/superclaude"
_READ_ONLY = ["audit-scanner", "audit-analyzer", "audit-comparator", "audit-validator"]
_SKILL = _SRC / "skills/sc-cleanup-audit-protocol"


def _agent(name):
    return (_SRC / f"agents/{name}.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("name", _READ_ONLY + ["audit-consolidator"])
def test_audit_agent_stays_in_plan_mode_and_returns_its_report(name):
    text = _agent(name)
    frontmatter = text.split("---\n", 2)[1]
    assert "permissionMode: plan\n" in frontmatter
    tools = (
        "Read, Grep, Glob, Write"
        if name == "audit-consolidator"
        else "Read, Grep, Glob"
    )
    assert f"tools: {tools}\n" in frontmatter
    assert "final message" in text
    assert not re.search(
        r"(?i)may only write|and write consolidated|save/update the output|create output file",
        text,
    )


def test_consolidator_templates_exist():
    names = re.findall(
        r"sc-cleanup-audit-protocol/templates/([\w-]+\.md)",
        _agent("audit-consolidator"),
    )
    assert names
    assert all((_SKILL / "templates" / n).is_file() for n in names)


def test_skill_says_the_orchestrator_saves_reports():
    text = (_SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert "cannot write files" in text
    assert "writes batch reports incrementally" not in text
    assert "agents write to disk" not in text
    for rules in (_SKILL / "rules").glob("*.md"):
        assert "save/update the output file" not in rules.read_text(encoding="utf-8"), (
            rules.name
        )
