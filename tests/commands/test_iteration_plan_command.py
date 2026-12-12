"""Static tests for the /sc:iteration-plan command file (design sections 3 and 13, rules R1, R5, R7, R8, R14, R22).

Enforcement type: STATIC (command file text). The Activation section lives in the command file, not in the skill's SKILL.md,
so these tests read the command. Each check is a function of the command and skill text, so a negative test breaks one
thing in a copy of the text and asserts that the same check raises.
"""

import re
from pathlib import Path

import pytest

from tests.skills.test_iteration_plan_protocol import DENY_BRANCHES, DENY_NAMES

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src/superclaude/commands/iteration-plan.md"
SKILL = ROOT / "src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md"

SECTIONS = [
    "Triggers",
    "Usage",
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
MAX_LINES = 100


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


# -- the checks --------------------------------------------------------------------


def check_frontmatter(text: str) -> None:
    assert text.startswith("---\n"), "the file must open with ---"
    fields = _frontmatter(text)
    assert fields["name"] == "iteration-plan"
    assert fields["version"] and fields["description"]
    assert fields["category"] == "workflow"
    assert fields["complexity"]
    assert "mcp-servers" in fields and "personas" in fields
    assert fields["argument-hint"]


def check_section_order(text: str) -> None:
    headings = re.findall(r"^## (.+)$", text, re.M)
    assert headings == SECTIONS, f"sections are {headings}"


def check_activation(text: str) -> None:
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


def check_usage(text: str) -> None:
    usage = _section(text, "Usage")
    block = usage.split("```text", 1)[1].split("```", 1)[0]
    assert re.findall(r"^/sc:iteration-plan\b", block, re.M), (
        "usage lines start with the command"
    )
    assert set(re.findall(r"--[a-z-]+", block)) == USAGE_FLAGS, (
        "the usage block names the seven flags and no other"
    )
    assert "--wave" not in text and "--unattended" not in text, (
        "no --wave and no --unattended"
    )


def check_stop_rules_after_activation(text: str) -> None:
    assert text.index("## Activation") < text.index("## STOP rules"), (
        "the usage stop comes after Activation"
    )
    rules = _section(text, "STOP rules (checked after Activation)")
    for needle in (
        "E-ITER-NOT-A-PERSON-SESSION",
        "print no block",
        "Any other flag",
        "`--refresh` or `--status` without a run id",
        "`--resume` with `--config`",
        "`--take-over` or `--amend-config` without `--resume`",
        "usage block",
        "no write",
    ):
        assert needle in rules, f"STOP rules lack: {needle}"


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


def check_text_rules(text: str) -> None:
    assert len(text.splitlines()) <= MAX_LINES, "more than 100 lines"
    assert "src/superclaude/" not in text
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
    assert "never a worker" in text
    assert "Triggers" in text and "Explicit only" in _section(text, "Triggers")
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


def test_the_sections_are_in_the_order_of_the_coordinator_command():
    check_section_order(_command())


def test_activation_names_the_skill_and_both_paths():
    check_activation(_command())


def test_usage_names_the_seven_flags_and_no_wave_or_unattended_flag():
    check_usage(_command())


def test_the_usage_stops_come_after_activation_and_name_every_case():
    check_stop_rules_after_activation(_command())


def test_boundaries_match_the_skill_will_do_and_will_not_do():
    check_boundaries(_command(), _skill())


def test_size_worker_rule_and_no_literal():
    check_text_rules(_command())


def test_the_trigger_allows_a_coordinator_on_recorded_authorization():
    triggers = _section(_command(), "Triggers")
    assert "on the person's recorded authorization" in triggers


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
        " (the project `.claude/skills/sc-iteration-plan-protocol/SKILL.md` copy in a dev checkout)",
        "",
    )
    with pytest.raises(AssertionError, match="project path"):
        check_activation(broken)


def test_a_missing_installed_path_fails_the_activation_check():
    broken = _command().replace(
        "`~/.claude/skills/sc-iteration-plan-protocol/SKILL.md`", "`SKILL.md`"
    )
    with pytest.raises(AssertionError):
        check_activation(broken)


def test_swapped_sections_fail_the_order_check():
    text = _command()
    broken = text.replace("## Outputs", "## Usagex", 1)
    with pytest.raises(AssertionError, match="sections are"):
        check_section_order(broken)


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


@pytest.mark.parametrize("flag", ["--wave 3", "--unattended"])
def test_a_wave_or_unattended_flag_fails_the_usage_check(flag):
    with pytest.raises(AssertionError):
        check_usage(
            _command().replace(
                "--status <run-id>\n```", f"--status <run-id> {flag}\n```", 1
            )
        )


def test_a_dropped_flag_fails_the_usage_check():
    with pytest.raises(AssertionError, match="seven flags"):
        check_usage(_command().replace(" [--amend-config]", "", 1))


@pytest.mark.parametrize(
    "case",
    [
        "`--refresh` or `--status` without a run id",
        "`--resume` with `--config`",
        "`--take-over` or `--amend-config` without `--resume`",
        "E-ITER-NOT-A-PERSON-SESSION",
    ],
)
def test_dropping_a_usage_stop_fails(case):
    with pytest.raises(AssertionError, match="STOP rules lack"):
        check_stop_rules_after_activation(_command().replace(case, "x", 1))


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


@pytest.mark.parametrize(
    "extra",
    [
        "\n## Unattended mode\n",
        "\nsrc/superclaude/skills/x\n",
        "\nAsk Clay first.\n",
        "\nUse `integration` as the base.\n",
        "\nrun with --repo some-org/some-repo\n",
        "\n" + "x\n" * 100,
    ],
)
def test_an_unattended_section_a_source_path_a_literal_or_a_long_file_fails(extra):
    with pytest.raises(AssertionError):
        check_text_rules(_command() + extra)


def test_a_missing_never_a_worker_line_fails():
    with pytest.raises(AssertionError):
        check_text_rules(
            _command().replace("never a worker", "free to run as anything")
        )


def test_a_frontmatter_that_does_not_open_with_dashes_fails():
    with pytest.raises(AssertionError, match="open with"):
        check_frontmatter(_command().replace("---\n", "--\n", 1))
