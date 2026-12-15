"""Static tests for the /sc:iteration-clickup command file (design section 3, rules R1, R5, R7, R8, R14, R22).

Enforcement type: STATIC (command file text). The Activation section lives in the command file, not in the skill's SKILL.md,
so these tests read the command. Each check is a function of the command and skill text, so a negative test breaks one
thing in a copy of the text and asserts that the same check raises.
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
    "--status",
}
# The first column of the flags table, exactly as design section 3 lists the forms.
TABLE_FORMS = [
    "`--plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir> \\| --previous none] [--config <path>]`",
    "`--resume <run id> [--config <path>] [--refresh] [--take-over]`",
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


def _break_stop_rules(text: str, old: str, new: str) -> str:
    """Replace `old` inside the STOP rules section only (some words also occur in Outputs)."""
    rules = _section(text, STOP_HEADING)
    assert old in rules, f"the STOP rules do not hold {old!r}"
    return text.replace(rules, rules.replace(old, new, 1), 1)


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
        "the usage block names the eight flags and no other"
    )
    assert set(re.findall(r"--[a-z][a-z-]*", usage)) == USAGE_FLAGS, (
        "the Usage section names the eight flags and no other"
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


# -- positive tests -----------------------------------------------------------------


def test_frontmatter_fields():
    check_frontmatter(_command())


def test_the_title_line():
    check_title(_command())


def test_the_sections_are_in_the_order_of_the_coordinator_command():
    check_section_order(_command())


def test_activation_names_the_skill_and_both_paths():
    check_activation(_command())


def test_usage_names_the_eight_flags_and_the_table_forms():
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


# -- negative tests: break one thing and the check raises -----------------------------


def test_removing_the_activation_section_fails():
    text = _command()
    broken = (
        text.split("## Activation", 1)[0]
        + "## STOP rules"
        + text.split("## STOP rules", 1)[1]
    )
    with pytest.raises(AssertionError):
        check_activation(broken)


def test_a_missing_project_path_fails_the_activation_check():
    broken = _command().replace(
        f" (the project `.claude/skills/{SKILL_NAME}/SKILL.md` copy in a dev checkout)",
        "",
    )
    with pytest.raises(AssertionError, match="project path"):
        check_activation(broken)


def test_a_missing_installed_path_fails_the_activation_check():
    broken = _command().replace(
        f"`~/.claude/skills/{SKILL_NAME}/SKILL.md`", "`SKILL.md`"
    )
    with pytest.raises(AssertionError):
        check_activation(broken)


@pytest.mark.parametrize(
    "old",
    [
        "> Skill sc:iteration-clickup-protocol",
        "Do NOT proceed with protocol execution using only this command file.",
        "Pass the arguments unchanged.",
    ],
)
def test_dropping_an_activation_line_fails(old):
    with pytest.raises(AssertionError):
        check_activation(_command().replace(old, "x", 1))


def test_swapped_sections_fail_the_order_check():
    broken = _command().replace("## Outputs", "## Outputsx", 1)
    with pytest.raises(AssertionError, match="sections are"):
        check_section_order(broken)


def test_a_changed_title_fails():
    with pytest.raises(AssertionError, match="title"):
        check_title(_command().replace("# /sc:iteration-clickup:", "# /sc:other:", 1))


def test_changing_one_boundary_bullet_fails():
    command = _command()
    will = _bullets(command, "**Will:**", "**Will Not:**")
    with pytest.raises(AssertionError, match="Will bullets"):
        check_boundaries(command.replace(will[0], will[0] + " now", 1), _skill())
    will_not = _bullets(command, "**Will Not:**", "## Activation")
    with pytest.raises(AssertionError, match="Will Not bullets"):
        check_boundaries(
            command.replace(will_not[-1], will_not[-1] + " now", 1), _skill()
        )


def test_dropping_a_boundary_bullet_fails():
    command = _command()
    will = _bullets(command, "**Will:**", "**Will Not:**")
    with pytest.raises(AssertionError, match="Will bullets"):
        check_boundaries(command.replace(f"- {will[1]}\n", "", 1), _skill())


@pytest.mark.parametrize("key", sorted(FRONTMATTER))
def test_a_changed_frontmatter_field_fails(key):
    text = _command()
    line = next(ln for ln in text.splitlines() if ln.startswith(f"{key}:"))
    with pytest.raises(AssertionError, match=re.escape(key)):
        check_frontmatter(text.replace(line, f"{key}: changed", 1))


def test_a_frontmatter_that_does_not_open_with_dashes_fails():
    with pytest.raises(AssertionError, match="open with"):
        check_frontmatter(_command().replace("---\n", "--\n", 1))


@pytest.mark.parametrize("flag", REMOVED_FLAGS + ["--wave 3", "--step 4"])
def test_an_extra_flag_in_the_usage_block_fails(flag):
    with pytest.raises(AssertionError):
        check_usage(
            _command().replace(
                "--status <run id> [--config <path>]\n```",
                f"--status <run id> [--config <path>] {flag}\n```",
                1,
            )
        )


def test_a_dropped_flag_fails_the_usage_check():
    text = _command()
    usage = _section(text, "Usage")
    with pytest.raises(AssertionError, match="eight flags"):
        check_usage(text.replace(usage, usage.replace("--take-over", ""), 1))


def test_a_changed_table_form_fails_the_usage_check():
    text = _command()
    with pytest.raises(AssertionError, match="flags table"):
        check_usage(
            text.replace(
                "| `--status <run id> [--config <path>]` |",
                "| `--status <run id>` |",
                1,
            )
        )
    with pytest.raises(AssertionError, match="flags table"):
        check_usage(text.replace(" \\| --previous none]", "]", 1))


def test_a_dropped_table_row_fails_the_usage_check():
    text = _command()
    row = next(ln for ln in text.splitlines() if ln.startswith("| `--resume"))
    with pytest.raises(AssertionError, match="flags table"):
        check_usage(text.replace(row + "\n", "", 1))


def test_a_fourth_start_form_fails_the_usage_check():
    with pytest.raises(AssertionError, match="named list"):
        check_usage(
            _command().replace(
                "--status <run id> [--config <path>]\n```",
                "--status <run id> [--config <path>]\n/sc:iteration-clickup --resume <run id>\n```",
                1,
            )
        )


@pytest.mark.parametrize("flag", REMOVED_FLAGS)
def test_a_removed_flag_missing_from_the_stop_rules_fails(flag):
    with pytest.raises(AssertionError, match="STOP rules do not name"):
        check_removed_flag(_break_stop_rules(_command(), f"`{flag}`", "`x`"), flag)


@pytest.mark.parametrize("flag", REMOVED_FLAGS)
def test_a_removed_flag_added_to_the_usage_section_fails(flag):
    text = _command().replace(
        "Exactly one start form per call:",
        f"Exactly one start form per call, or {flag}:",
        1,
    )
    with pytest.raises(AssertionError, match="the Usage section names"):
        check_removed_flag(text, flag)


@pytest.mark.parametrize("case", USAGE_STOPS + ["E-CLK-RUN-NOT-FOUND"])
def test_dropping_a_usage_stop_fails(case):
    with pytest.raises(AssertionError, match="STOP rules lack"):
        check_stop_rules_after_activation(_break_stop_rules(_command(), case, "x"))


def test_stop_rules_before_activation_fail():
    text = _command()
    head, tail = text.split("## Activation", 1)
    stop = tail.split("## STOP rules", 1)[1].split("## Related Commands", 1)[0]
    activation = tail.split("## STOP rules", 1)[0]
    broken = (
        head
        + "## STOP rules"
        + stop
        + "## Activation"
        + activation
        + "## Related Commands"
        + tail.split("## Related Commands", 1)[1]
    )
    with pytest.raises(AssertionError, match="after Activation"):
        check_stop_rules_after_activation(broken)


def test_a_worker_stop_without_its_code_fails():
    broken = _break_stop_rules(_command(), "`E-CLK-NOT-A-PERSON-SESSION`", "`E-CLK-X`")
    with pytest.raises(AssertionError, match="worker stop code"):
        check_worker_stop(broken)


def test_a_worker_stop_that_prints_a_block_fails():
    broken = _break_stop_rules(_command(), "print no block.", "print the block.")
    with pytest.raises(AssertionError, match="prints no block"):
        check_worker_stop(broken)


def test_a_missing_worker_stop_rule_fails():
    broken = _break_stop_rules(_command(), WORKER_RULE, "- Started by anyone:")
    with pytest.raises(AssertionError, match="no worker stop rule"):
        check_worker_stop(broken)


def test_an_outputs_section_that_lets_the_worker_stop_print_a_block_fails():
    broken = _command().replace(
        "except after a usage stop and `E-CLK-NOT-A-PERSON-SESSION`", "always", 1
    )
    with pytest.raises(AssertionError):
        check_worker_stop(broken)


@pytest.mark.parametrize(
    "extra",
    [
        "\n## Unattended mode\n",
        "\nsrc/superclaude/skills/x\n",
        "\nAsk Clay first.\n",
        "\nUse `integration` as the base.\n",
        "\nrun with --repo some-org/some-repo\n",
        "\nthe list 90123 is used\n",
        "\nfirst, then " + chr(0x2014) + " next\n",
        "\n1" + chr(0x2013) + "2\n",
    ],
)
def test_an_unattended_section_a_source_path_a_literal_or_a_dash_fails(
    extra,
):
    with pytest.raises(AssertionError):
        check_text_rules(_command() + extra)


def test_a_missing_never_a_worker_line_fails():
    with pytest.raises(AssertionError):
        check_text_rules(
            _command().replace("never a worker", "free to run as anything")
        )


def test_a_missing_read_only_sentence_fails():
    with pytest.raises(AssertionError, match="read only sentence"):
        check_read_only_and_triggers(
            _command().replace("This version is read only", "This version", 1)
        )


def test_triggers_that_drop_the_recorded_authorization_fail():
    text = _command()
    triggers = _section(text, "Triggers")
    broken = text.replace(
        triggers,
        triggers.replace("on the person's recorded authorization", "freely"),
        1,
    )
    with pytest.raises(AssertionError):
        check_read_only_and_triggers(broken)


# the Examples section


def test_dropping_the_examples_section_fails_the_order_check():
    text = _command()
    block = _section(text, "Examples")
    with pytest.raises(AssertionError, match="sections are"):
        check_section_order(text.replace(block, "", 1))


def test_moving_the_examples_after_activation_fails_the_order_check():
    text = _command()
    block = _section(text, "Examples")
    moved = text.replace(block, "", 1).replace(
        "## Related Commands", block + "## Related Commands", 1
    )
    with pytest.raises(AssertionError, match="sections are"):
        check_section_order(moved)


@pytest.mark.parametrize(
    ("old", "new", "match"),
    [
        ("--resume <run id> --refresh", "--resume <run id> --unattended", "outside the flags table"),
        ("--status <run id> --config <path>", "--status <run id> --resume <run id>", "not exactly one start form"),
        ("--resume <run id> --refresh", "--plan-run <dir> --iteration <id> --refresh", "without --resume"),
        ("--status <run id> --config <path>", "--status <run id> --previous none", "without --plan-run"),
    ],
)  # fmt: skip
def test_a_bad_example_fails(old, new, match):
    with pytest.raises(AssertionError, match=match):
        check_examples(_command().replace(old, new, 1))
