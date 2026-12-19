"""The /sc:iteration-clickup command file: thin, loads the skill first, shows the two start forms."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMMAND = (ROOT / "src/superclaude/commands/iteration-clickup.md").read_text(
    encoding="utf-8"
)
WIDE_DASH = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
FLAGS = {"--plan-run", "--iteration", "--previous", "--config", "--resume"}


def test_the_command_loads_the_skill_first_from_the_installed_and_the_project_copy():
    assert COMMAND.index("## Activation") < COMMAND.index("## STOP rules")
    assert "> Skill sc:iteration-clickup-protocol" in COMMAND
    assert "~/.claude/skills/sc-iteration-clickup-protocol/SKILL.md" in COMMAND
    assert ".claude/skills/sc-iteration-clickup-protocol/SKILL.md" in COMMAND
    assert "allowed-tools: Skill" in COMMAND


def test_the_command_shows_only_the_two_start_forms_and_no_unattended_mode():
    usage = COMMAND.split("```text", 1)[1].split("```", 1)[0]
    assert {f for f in re.findall(r"--[a-z-]+", usage)} == FLAGS
    assert "Started as a worker: stop with `E-CLK-NOT-A-PERSON-SESSION`" in COMMAND
    assert (
        "--unattended" in COMMAND.split("## STOP rules")[1]
    )  # named only as a refused flag


def test_the_command_says_nothing_is_missing_and_uses_no_wide_dash():
    assert (
        "not built" not in COMMAND.casefold() and "read only" not in COMMAND.casefold()
    )
    assert not WIDE_DASH.search(COMMAND)
