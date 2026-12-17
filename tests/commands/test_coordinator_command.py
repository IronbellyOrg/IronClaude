"""Static tests for the /sc:coordinator command file (issue 782, item C1).

Enforcement type: STATIC (command file text). The Activation section lives in the
command file, not in the skill's SKILL.md, so these tests read the command.
Each check is a function of the command and skill text, so a negative test can break
one thing and assert that the same check raises.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src/superclaude/commands/coordinator.md"
SKILL = ROOT / "src/superclaude/skills/sc-coordinator-protocol/SKILL.md"

GLOSSARY = (
    "`Coordinator` is the working branch and worktree of the coordinator, "
    "`coordinators` is its records branch, and the session is named `COORD-<RepoName>`."
)


def _command() -> str:
    return COMMAND.read_text(encoding="utf-8")


def _skill() -> str:
    return SKILL.read_text(encoding="utf-8")


def _frontmatter(text: str) -> dict:
    head = text.split("\n---\n", 1)[0]
    assert head.startswith("---\n")
    fields = {}
    for line in head[4:].splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def _bullets(text: str, start: str, end: str) -> list[str]:
    block = text.split(start, 1)[1].split(end, 1)[0]
    return [ln[2:].strip() for ln in block.splitlines() if ln.startswith("- ")]


# -- the checks --------------------------------------------------------------------


def check_frontmatter(text: str) -> None:
    fields = _frontmatter(text)
    assert fields["name"] == "coordinator"
    assert fields["version"]
    assert fields["description"]
    assert fields["category"] == "workflow"
    assert fields["complexity"]
    assert "mcp-servers" in fields
    assert "personas" in fields
    assert fields["argument-hint"] == '""'


def check_usage_stop_after_activation(text: str) -> None:
    # The repo rule loads the skill before any output, so the usage stop comes after Activation.
    stops = text.index("## STOP rules")
    assert text.index("## Activation") < stops
    rules = text[stops : text.index("\n## ", stops + 1)]
    assert "any argument" in rules
    assert "usage block" in rules and "no write" in rules


def check_activation(text: str) -> None:
    assert "\n## Activation\n" in text, "the command has no Activation section"
    activation = text.split("## Activation", 1)[1]
    assert "> Skill sc:coordinator-protocol" in activation
    assert (
        "Do NOT proceed with protocol execution using only this command file"
        in activation
    )
    assert "~/.claude/skills/sc-coordinator-protocol/SKILL.md" in activation
    assert ".claude/skills/sc-coordinator-protocol/SKILL.md" in activation


def check_boundaries(command: str, skill: str) -> None:
    will = _bullets(command, "**Will:**", "**Will Not:**")
    will_not = _bullets(command, "**Will Not:**", "## Activation")
    skill_will = _bullets(skill, "## Will Do", "## Will Not Do")
    skill_will_not = _bullets(skill, "## Will Not Do", "\n## ")
    assert will and will_not
    assert will == skill_will
    assert will_not == skill_will_not


def check_text_rules(text: str) -> None:
    assert len(text.splitlines()) <= 100
    assert "src/superclaude/" not in text
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
    assert "never a worker" in text
    assert GLOSSARY in text


# -- positive tests -----------------------------------------------------------------


def test_frontmatter_fields():
    check_frontmatter(_command())


def test_the_usage_stop_comes_after_activation():
    check_usage_stop_after_activation(_command())


def test_the_trigger_text_allows_a_script_started_session_on_recorded_authorization():
    text = _command()
    triggers = text.split("## Triggers", 1)[1].split("\n## ", 1)[0]
    assert (
        "a script starts the session on the person's recorded authorization" in triggers
    )
    assert "never a worker" in text


def test_activation_names_the_skill_and_both_paths():
    check_activation(_command())


def test_boundaries_match_the_skill_will_do_and_will_not_do():
    check_boundaries(_command(), _skill())


def test_size_paths_unattended_worker_rule_and_glossary():
    check_text_rules(_command())


def test_the_command_takes_no_flags():
    text = _command()
    usage = text.split("## Usage", 1)[1].split("\n## ", 1)[0]
    assert "/sc:coordinator\n" in usage
    assert "--" not in usage


# -- negative tests: break one thing and the check raises -----------------------------


def test_removing_the_activation_section_fails():
    text = _command()
    broken = (
        text.split("## Activation", 1)[0]
        + "## Related Commands"
        + text.split("## Related Commands", 1)[1]
    )
    with pytest.raises(AssertionError):
        check_activation(broken)


def test_changing_one_boundary_bullet_fails():
    command = _command()
    will = _bullets(command, "**Will:**", "**Will Not:**")
    broken = command.replace(will[0], will[0] + " now", 1)
    with pytest.raises(AssertionError):
        check_boundaries(broken, _skill())


def test_an_unattended_section_or_a_source_path_fails():
    with pytest.raises(AssertionError):
        check_text_rules(_command() + "\n## Unattended mode\n")
    with pytest.raises(AssertionError):
        check_text_rules(_command() + "\nsrc/superclaude/skills/x\n")


def test_a_missing_glossary_line_fails():
    with pytest.raises(AssertionError):
        check_text_rules(_command().replace(GLOSSARY, "", 1))
