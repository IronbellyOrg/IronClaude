"""Static tests for the /sc:iteration-plan command file (design sections 3 and 13, rules R1, R5, R7, R8, R14, R22).

Enforcement type: STATIC (command file text). The Activation section lives in the command file, not in the skill's SKILL.md,
so these tests read the command.
"""

import re
from pathlib import Path

from tests.skills.test_iteration_plan_protocol import DENY_BRANCHES, DENY_NAMES

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src/superclaude/commands/iteration-plan.md"
SKILL = ROOT / "src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md"

SECTIONS = [
    "Triggers",
    "Usage",
    "Options",
    "Examples",
    "Outputs",
    "Boundaries",
    "Activation",
    "STOP rules (checked after Activation)",
    "Related Commands",
]
USAGE_FLAGS = {
    "--config",
    "--iteration",
    "--resume",
    "--refresh",
    "--status",
    "--take-over",
    "--amend-config",
}
OPTIONS_HEADER = ["Flag", "Takes", "Default", "Meaning"]
COMMAND_LINE = re.compile(r"^/sc:iteration-plan(?:\s|$)")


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


def _section(text: str, heading: str) -> str:
    head = text.index(f"\n## {heading}\n") + 1
    tail = text.find("\n## ", head)
    return text[head : tail if tail != -1 else len(text)]


def _usage_flags(text: str) -> set[str]:
    block = _section(text, "Usage").split("```text", 1)[1].split("```", 1)[0]
    return set(re.findall(r"--[a-z-]+", block))


def test_frontmatter_fields():
    text = _command()
    assert text.startswith("---\n"), "the file must open with ---"
    fields = _frontmatter(text)
    assert fields["name"] == "iteration-plan"
    assert fields["version"] and fields["description"]
    assert fields["category"] == "workflow"
    assert fields["complexity"]
    assert "mcp-servers" in fields and "personas" in fields
    assert fields["argument-hint"]


def test_the_sections_are_in_the_order_of_the_coordinator_command():
    headings = re.findall(r"^## (.+)$", _command(), re.M)
    assert headings == SECTIONS, f"sections are {headings}"


def test_activation_names_the_skill_and_both_paths():
    text = _command()
    assert "\n## Activation\n" in text, "the command has no Activation section"
    activation = _section(text, "Activation")
    assert "> Skill sc:iteration-plan-protocol" in activation
    assert (
        "Do NOT proceed with protocol execution using only this command file"
        in activation
    )
    assert "~/.claude/skills/sc-iteration-plan-protocol/SKILL.md" in activation, (
        "the installed path"
    )
    assert ".claude/skills/sc-iteration-plan-protocol/SKILL.md" in activation.replace(
        "~/.claude/skills/sc-iteration-plan-protocol/SKILL.md", ""
    ), "the project path"


def test_usage_names_the_seven_flags_and_no_wave_or_unattended_flag():
    text = _command()
    block = _section(text, "Usage").split("```text", 1)[1].split("```", 1)[0]
    assert re.findall(r"^/sc:iteration-plan\b", block, re.M), (
        "usage lines start with the command"
    )
    assert set(re.findall(r"--[a-z-]+", block)) == USAGE_FLAGS, (
        "the usage block names the seven flags and no other"
    )
    assert "--wave" not in text and "--unattended" not in text, (
        "no --wave and no --unattended"
    )


def test_options_name_every_usage_flag_once_with_a_default_and_a_meaning():
    text = _command()
    lines = [ln for ln in _section(text, "Options").splitlines() if ln.startswith("|")]
    cells = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in lines]
    assert len(cells) >= 3, "the Options table has no rows"
    header, rows = cells[0], cells[2:]
    assert header == OPTIONS_HEADER, f"the Options header is {header}"
    flags = []
    for row in rows:
        assert len(row) == len(OPTIONS_HEADER), f"a row has {len(row)} cells: {row}"
        found = re.fullmatch(r"`(--[a-z-]+)`", row[0])
        assert found, f"the flag cell is not one backticked flag: {row[0]}"
        flags.append(found.group(1))
        assert row[2] and row[3], f"{row[0]} has a blank Default or Meaning"
    assert len(flags) == len(set(flags)), f"a flag is listed twice: {flags}"
    usage = _usage_flags(text)
    assert not usage - set(flags), f"dropped from Options: {sorted(usage - set(flags))}"
    assert not set(flags) - usage, f"not in Usage: {sorted(set(flags) - usage)}"
    hint = re.search(r"^argument-hint: (.*)$", text, re.M)
    assert hint, "the command has no argument-hint"
    missing = [flag for flag in flags if flag not in hint.group(1)]
    assert not missing, f"argument-hint does not list: {missing}"


def test_examples_are_command_lines_with_a_first_run_a_resume_and_a_status():
    text = _command()
    block = _section(text, "Examples").split("```text", 1)[1].split("```", 1)[0]
    lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
    assert lines, "the Examples block is empty"
    usage = _usage_flags(text)
    for line in lines:
        assert COMMAND_LINE.match(line), f"not a command line: {line}"
        flags = set(re.findall(r"--[a-z-]+", line))
        assert flags <= usage, f"flags not in Usage: {sorted(flags - usage)} in {line}"
    assert any("--resume" not in ln and "--status" not in ln for ln in lines), (
        "no first-run example"
    )
    assert any("--resume" in ln for ln in lines), "no --resume example"
    assert any("--status" in ln for ln in lines), "no --status example"


def test_the_stop_rules_come_after_activation_and_are_not_empty():
    text = _command()
    assert text.index("## Activation") < text.index("## STOP rules"), (
        "the usage stop comes after Activation"
    )
    rules = _section(text, "STOP rules (checked after Activation)")
    assert rules.split("\n", 1)[1].strip(), "the STOP rules section is empty"


def test_boundaries_match_the_skill_will_do_and_will_not_do():
    command, skill = _command(), _skill()
    will = _bullets(command, "**Will:**", "**Will Not:**")
    will_not = _bullets(command, "**Will Not:**", "## Activation")
    skill_will = _bullets(skill, "## Will Do", "## Will Not Do")
    skill_will_not = _bullets(skill, "## Will Not Do", "\n## ")
    assert will and will_not
    assert will == skill_will, "Will bullets differ from the skill's Will Do"
    assert will_not == skill_will_not, (
        "Will Not bullets differ from the skill's Will Not Do"
    )


def test_no_source_path_no_unattended_section_no_name_no_literal():
    text = _command()
    assert "src/superclaude/" not in text
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
    names = re.compile(r"\b(?:%s)\b" % "|".join(re.escape(n) for n in DENY_NAMES), re.I)
    assert not names.search(text), "a name of the deny list"
    assert not re.search(
        r"`(?:%s)`|\borigin/\w+|--repo[ =]+[\w.-]+/[\w.-]+" % "|".join(DENY_BRANCHES),
        text,
    ), "a branch or repository literal"
    assert not re.search(r"(?<![\w.-])\d{5}(?![\w.-])", text), "a run of five digits"
