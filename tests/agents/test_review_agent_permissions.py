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
