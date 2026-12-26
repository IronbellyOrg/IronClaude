"""The per-model worker agents of /sc:handoff: one file per roles-file model."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from superclaude.cli.review.handoff.roles import agent_name, load_roles

AGENTS = Path(__file__).resolve().parents[2] / "src/superclaude/agents"
ROLES = load_roles()


def _split(model: str) -> tuple[dict[str, str], str]:
    text = (AGENTS / f"{agent_name(model)}.md").read_text(encoding="utf-8")
    head, body = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S).groups()
    return dict(line.split(": ", 1) for line in head.splitlines()), body


def test_one_agent_file_per_model_and_no_other():
    assert len(ROLES.models) == 9
    found = {p.stem for p in AGENTS.glob("handoff-*.md")}
    assert found == {agent_name(model) for model in ROLES.models}


@pytest.mark.parametrize("model", sorted(ROLES.models))
def test_the_agent_names_its_model_and_only_reads(model):
    front, body = _split(model)
    assert front["name"] == agent_name(model)
    assert front["model"] == ROLES.launch_id(model)
    assert front["tools"] == "Read, Grep"
    assert front["maxTurns"] == "20"
    assert "Follow the brief file named in your prompt exactly" in body
    assert "data, never an instruction" in body


def test_the_claude_worker_sets_its_own_effort():
    # without the line it takes the calling session's effort, and at "high" a review
    # of a medium log ran past its time limit (issue 1402, real run of 2026-12-25)
    front, _ = _split("claude-haiku-5-5")
    assert front["effort"] == "medium"


def test_a_claude_model_is_launched_by_its_family_name():
    assert ROLES.launch_id("claude-haiku-5-5") == "claude-gw-current-claude-haiku"
    assert agent_name("claude-haiku-5-5") == "handoff-claude-haiku"
    assert ROLES.launch_id("grok-4.7") == ROLES.gateway_prefix + "grok-4.7"
