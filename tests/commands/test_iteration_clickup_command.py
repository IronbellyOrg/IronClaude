"""Static tests for the /sc:iteration-clickup command file (design section 3, rules R1, R5, R7, R8, R14, R22).

Enforcement type: STATIC (command file text). The Activation section lives in the command file, not in the skill's SKILL.md,
so these tests read the command. Each check is a function of the command and skill text.
"""

import re
from pathlib import Path

import pytest

from tests.skills.test_iteration_plan_protocol import DENY_BRANCHES, DENY_NAMES

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src/superclaude/commands/iteration-clickup.md"
SKILL = ROOT / "src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md"

SKILL_NAME = "sc-iteration-clickup-protocol"
STOP_HEADING = "STOP rules (checked after Activation)"
SECTIONS = [
    "Triggers",
    "Usage",
    "Examples",
    "Outputs",
    "Boundaries",
    "Activation",
    STOP_HEADING,
    "Related Commands",
]
TITLE = "# /sc:iteration-clickup: Build and settle an iteration's ClickUp items"
USAGE_FLAGS = {
    "--plan-run",
    "--iteration",
    "--previous",
    "--config",
    "--resume",
    "--refresh",
    "--take-over",
    "--source",
    "--by",
    "--channel",
    "--relayed-by",
    "--at",
    "--status",
}
# The first column of the flags table, exactly as design section 3 lists the forms.
TABLE_FORMS = [
    "`--plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir> \\| --previous none] [--config <path>]`",
    '`--resume <run id> [--config <path>] [--refresh] [--take-over --source "<quoted words>" --by <person id> --channel chat\\|relay [--relayed-by <name>] --at <time>]`',
    "`--status <run id> [--config <path>]`",
]
REMOVED_FLAGS = [
    "--import-receipt",
    "--default-repo",
    "--due",
    "--list",
    "--caller",
    "--output-dir",
    "--unattended",
]
# Each usage stop as the STOP rules word it.
USAGE_STOPS = [
    "Any flag not in the table",
    "no start form or two of them",
    "`--plan-run` without `--iteration`",
    "`--iteration` or `--previous` without `--plan-run`",
    "`--refresh` or `--take-over` without `--resume`",
    "a relative `--plan-run` or `--previous` path",
    "print the usage block and stop, with no write and no block",
]
FRONTMATTER = {
    "name": "iteration-clickup",
    "version": '"1.0.0"',
    "category": "workflow",
    "complexity": "advanced",
    "mcp-servers": "[]",
    "personas": "[]",
    "argument-hint": '"--plan-run <dir> --iteration <id> | --resume <run id> | --status <run id>"',
    "allowed-tools": "Skill",
}
WORKER_RULE = "- Started as a worker:"
WIDE_DASH_RE = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
START_FLAGS = ["--plan-run", "--resume", "--status"]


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


def _table_forms(text: str) -> list[str]:
    forms = []
    for row in _section(text, "Usage").splitlines():
        if not row.startswith("| `"):
            continue
        forms.append(re.split(r"(?<!\\)\|", row)[1].strip())
    return forms


# -- the checks --------------------------------------------------------------------


def check_frontmatter(text: str) -> None:
    assert text.startswith("---\n"), "the file must open with ---"
    fields = _frontmatter(text)
    for key, value in FRONTMATTER.items():
        assert fields.get(key) == value, f"frontmatter {key} is {fields.get(key)!r}"
    assert fields["description"], "frontmatter lacks a description"


def check_title(text: str) -> None:
    assert TITLE in text.splitlines(), "the title line"


def check_section_order(text: str) -> None:
    headings = re.findall(r"^## (.+)$", text, re.M)
    assert headings == SECTIONS, f"sections are {headings}"


def check_activation(text: str) -> None:
    assert "\n## Activation\n" in text, "the command has no Activation section"
    activation = _section(text, "Activation")
    assert "> Skill sc:iteration-clickup-protocol" in activation
    assert (
        "Do NOT proceed with protocol execution using only this command file."
        in activation
    )
    assert f"~/.claude/skills/{SKILL_NAME}/SKILL.md" in activation, "the installed path"
    assert f".claude/skills/{SKILL_NAME}/SKILL.md" in activation.replace(
        f"~/.claude/skills/{SKILL_NAME}/SKILL.md", ""
    ), "the project path"
    assert "Pass the arguments unchanged." in activation


def check_usage(text: str) -> None:
    usage = _section(text, "Usage")
    block = usage.split("```text", 1)[1].split("```", 1)[0]
    lines = [ln for ln in block.splitlines() if ln.strip()]
    assert sorted(_start_flag(ln) for ln in lines) == START_FLAGS, (
        "the usage block has the start forms of the named list"
    )
    assert all(ln.startswith("/sc:iteration-clickup --") for ln in lines), (
        "usage lines start with the command"
    )
    assert set(re.findall(r"--[a-z][a-z-]*", block)) == USAGE_FLAGS, (
        "the usage block names the listed flags and no other"
    )
    assert set(re.findall(r"--[a-z][a-z-]*", usage)) == USAGE_FLAGS, (
        "the Usage section names the listed flags and no other"
    )
    assert _table_forms(text) == TABLE_FORMS, "the flags table forms"


def _start_flag(line: str) -> str:
    """The one start flag of a usage or example line, or a message when it has none or several."""
    found = [f for f in START_FLAGS if re.search(rf"(?<![\w-]){f}(?![\w-])", line)]
    return found[0] if len(found) == 1 else f"not one start flag: {line}"


def check_examples(text: str) -> None:
    examples = _section(text, "Examples")
    block = examples.split("```text", 1)[1].split("```", 1)[0]
    lines = [ln for ln in block.splitlines() if ln.strip()]
    assert lines, "the Examples block is empty"
    for line in lines:
        assert line.startswith("/sc:iteration-clickup --"), f"not a command: {line}"
        flags = set(re.findall(r"--[a-z][a-z-]*", line))
        assert flags <= USAGE_FLAGS, f"a flag outside the flags table: {line}"
        assert not flags & set(REMOVED_FLAGS), f"a removed flag: {line}"
        start = _start_flag(line)
        assert start in START_FLAGS, f"not exactly one start form: {line}"
        if start != "--plan-run":
            assert not flags & {"--iteration", "--previous"}, (
                f"--iteration or --previous without --plan-run: {line}"
            )
        if start != "--resume":
            assert not flags & {"--refresh", "--take-over"}, (
                f"--refresh or --take-over without --resume: {line}"
            )
    assert not WIDE_DASH_RE.search(block), "a dash in the Examples block"


def check_removed_flag(text: str, flag: str) -> None:
    rules = _section(text, STOP_HEADING)
    assert f"`{flag}`" in rules, f"STOP rules do not name {flag}"
    assert flag not in _section(text, "Usage"), f"the Usage section names {flag}"
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)


def check_stop_rules_after_activation(text: str) -> None:
    assert text.index("## Activation") < text.index("## STOP rules"), (
        "the usage stop comes after Activation"
    )
    rules = _section(text, STOP_HEADING)
    for needle in (*USAGE_STOPS, "E-CLK-RUN-NOT-FOUND", "E-CLK-NOT-A-PERSON-SESSION"):
        assert needle in rules, f"STOP rules lack: {needle}"


def check_worker_stop(text: str) -> None:
    rules = _section(text, STOP_HEADING)
    line = next((ln for ln in rules.splitlines() if ln.startswith(WORKER_RULE)), "")
    assert line, "no worker stop rule"
    assert "`E-CLK-NOT-A-PERSON-SESSION`" in line, "the worker stop code"
    assert line.endswith("print no block."), "the worker stop prints no block"
    outputs = _section(text, "Outputs")
    assert "except after a usage stop and `E-CLK-NOT-A-PERSON-SESSION`" in outputs


def check_boundaries(command: str, skill: str) -> None:
    will = _bullets(command, "**Will:**", "**Will Not:**")
    will_not = _bullets(command, "**Will Not:**", "## Activation")
    skill_will = _bullets(skill, "## Will Do", "## Will Not Do")
    skill_will_not = _bullets(skill, "## Will Not Do", "\n## ")
    assert will and will_not
    assert will == skill_will, "Will bullets differ from the skill's Will Do"
    assert will_not == skill_will_not, (
        "Will Not bullets differ from the skill's Will Not Do"
    )


def check_read_only_and_triggers(text: str) -> None:
    assert "This version is read only" in text, "the read only sentence"
    triggers = _section(text, "Triggers")
    assert "Explicit only" in triggers
    assert "on the person's recorded authorization" in triggers


def check_text_rules(text: str) -> None:
    assert "src/superclaude" not in text
    assert not WIDE_DASH_RE.search(text), "an em dash or an en dash"
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
    assert "never a worker" in text
    names = re.compile(r"\b(?:%s)\b" % "|".join(re.escape(n) for n in DENY_NAMES), re.I)
    assert not names.search(text), "a name of the deny list"
    assert not re.search(
        r"`(?:%s)`|\borigin/\w+|--repo[ =]+[\w.-]+/[\w.-]+" % "|".join(DENY_BRANCHES),
        text,
    ), "a branch or repository literal"
    assert not re.search(r"(?<![\w.-])\d{5}(?![\w.-])", text), "a run of five digits"


# -- tests ----------------------------------------------------------------------------


def test_frontmatter_fields():
    check_frontmatter(_command())


def test_the_title_line():
    check_title(_command())


def test_the_sections_are_in_the_order_of_the_coordinator_command():
    check_section_order(_command())


def test_activation_names_the_skill_and_both_paths():
    check_activation(_command())


def test_usage_names_the_listed_flags_and_the_table_forms():
    check_usage(_command())


@pytest.mark.parametrize("flag", REMOVED_FLAGS)
def test_each_removed_flag_is_a_usage_stop_and_not_in_usage(flag):
    check_removed_flag(_command(), flag)


def test_the_usage_stops_come_after_activation_and_name_every_case():
    check_stop_rules_after_activation(_command())


def test_the_worker_stop_names_its_code_and_prints_no_block():
    check_worker_stop(_command())


def test_boundaries_match_the_skill_will_do_and_will_not_do():
    check_boundaries(_command(), _skill())


def test_read_only_sentence_and_triggers():
    check_read_only_and_triggers(_command())


def test_dashes_worker_rule_and_no_literal():
    check_text_rules(_command())


def test_every_example_is_one_start_form_of_the_flags_table():
    check_examples(_command())
