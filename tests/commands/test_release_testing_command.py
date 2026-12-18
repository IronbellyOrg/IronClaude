"""Static tests for the /sc:release-testing command file (design sections 1, 12 item 1).

Enforcement type: STATIC (command file text). Adapted from test_closeout_command.py;
the closeout plugin-mirror test is dropped because this command has no plugin copy
(design section 12 item 9).
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src/superclaude/commands/release-testing.md"
SKILL = ROOT / "src/superclaude/skills/sc-release-testing-protocol/SKILL.md"

OPTION_ROWS = ["--commit", "--team"]
FORBIDDEN_OPTIONS = [
    "--repo",
    "--dry-run",
    "--supersede",
    "--close",
    "--unattended",
    "--assignees",
    "--development",
    "--staging",
    "--release",
]


def _text() -> str:
    return COMMAND.read_text(encoding="utf-8")


def _frontmatter() -> dict:
    head = _text().split("\n---\n", 1)[0]
    assert head.startswith("---\n")
    fields = {}
    for line in head[4:].splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def _options_first_cells() -> list[str]:
    section = _text().split("## Options", 1)[1].split("\n## ", 1)[0]
    cells = []
    for line in section.splitlines():
        if not line.startswith("| `"):
            continue
        cell = line.strip().strip("|").split("|")[0].strip().strip("`")
        cells.append(cell.split(" ")[0])
    return cells


def _bullets(text: str, start: str, end: str) -> list[str]:
    block = text.split(start, 1)[1].split(end, 1)[0]
    return [ln[2:].strip() for ln in block.splitlines() if ln.startswith("- ")]


def test_frontmatter_fields():
    fields = _frontmatter()
    assert fields["name"] == "release-testing"
    assert fields["version"]
    assert fields["description"]
    assert fields["category"] == "workflow"
    assert fields["complexity"]
    assert "mcp-servers" in fields
    assert "personas" in fields
    assert fields["argument-hint"] == '"[--commit <sha>] [--team <path>]"'


def test_no_model_is_set():
    assert "model" not in _frontmatter()
    assert not re.search(r"^model:", _text(), re.M)


def test_options_table_lists_exactly_the_two_arguments():
    assert _options_first_cells() == OPTION_ROWS


def test_no_forbidden_option_is_listed():
    cells = _options_first_cells()
    for flag in FORBIDDEN_OPTIONS:
        assert flag not in cells
    assert "--repo" not in _text()
    assert "--supersede" not in _text()


def test_options_agree_with_the_skill_text():
    """The skill's opening paragraph names the same two options."""
    skill = SKILL.read_text(encoding="utf-8")
    assert "`--commit <sha>` and `--team <path>`" in skill
    text = _text()
    assert "`--commit <sha>`" in text and "`--team <path>`" in text
    usage = text.split("## Usage", 1)[1].split("```", 2)[1]
    assert "[--commit <sha>] [--team <path>]" in usage


def test_stop_rules_come_before_activation():
    text = _text()
    stops = text.index("## STOP rules")
    assert stops < text.index("## Activation")
    rules = text[stops : text.index("\n## ", stops + 1)]
    for rule in (
        "an unknown flag",
        "a flag with no value",
        "a repeated flag",
        "a `--commit` that is not 7 to 40 hex digits",
        "a `--team` whose value starts with a dash",
        "any argument that is not a flag",
    ):
        assert rule in rules
    assert "usage block" in rules and "no write" in rules


def test_commit_rule_is_the_one_the_scripts_apply():
    """The 7 to 40 hex digit rule of the STOP line is the one of every script.

    The rule is written once, in the shared ``parse_flags`` of ``common.sh``; each script
    applies it by calling that function and holds no copy of its own.
    """
    scripts = ROOT / "src/superclaude/skills/sc-release-testing-protocol/scripts"
    common = (scripts / "common.sh").read_text(encoding="utf-8")
    parse_flags = common.split("\nparse_flags() {", 1)[1].split("\n}\n", 1)[0]
    assert "[0-9a-fA-F]{7,40}" in parse_flags
    for name in ("promote.sh", "file-tests.sh", "record.sh"):
        body = (scripts / name).read_text(encoding="utf-8")
        assert '. "$SELF_DIR/common.sh"' in body, name
        assert "\n    parse_flags " in body, name
        assert "[0-9a-fA-F]{7,40}" not in body, name


def test_activation_names_the_skill():
    activation = _text().split("## Activation", 1)[1].split("\n## ", 1)[0]
    assert "> Skill sc:release-testing-protocol" in activation
    assert "**MANDATORY**" in activation
    assert "Do NOT proceed with protocol execution using only this command file" in (
        activation
    )
    assert "~/.claude/skills/sc-release-testing-protocol/SKILL.md" in activation
    assert ".claude/skills/sc-release-testing-protocol/SKILL.md" in activation
    # The installed copy is named first, the project copy second.
    assert activation.index("~/.claude/skills/") < activation.index(
        "(the project `.claude/skills/"
    )


def test_the_skill_the_activation_names_exists_and_pairs_with_the_command():
    assert SKILL.is_file()
    assert SKILL.parent.name == "sc-release-testing-protocol"
    assert COMMAND.stem == SKILL.parent.name.removeprefix("sc-").removesuffix(
        "-protocol"
    )


def test_the_command_is_never_a_worker_and_has_no_unattended_mode():
    text = _text()
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
    assert "never a worker" in text


def test_no_source_tree_path():
    assert "src/superclaude" not in _text()


def test_no_branch_name_and_no_dash_characters():
    text = _text()
    # The names are joined from parts so that this file types none of them either.
    names = "|".join(("integr" + "ation", "mas" + "ter", "ma" + "in"))
    assert re.findall(rf"\b(?:{names})\b", text) == []
    assert chr(0x2014) not in text and chr(0x2013) not in text


def test_boundaries_match_the_skill_will_do_and_will_not_do():
    command = _text()
    skill = SKILL.read_text(encoding="utf-8")
    will = _bullets(command, "**Will:**", "**Will Not:**")
    will_not = _bullets(command, "**Will Not:**", "## Activation")
    skill_will = _bullets(skill, "## Will Do", "## Will Not Do")
    skill_will_not = _bullets(skill, "## Will Not Do", "\n## ")
    assert will and will_not
    assert will == skill_will
    assert will_not == skill_will_not


def test_the_command_names_the_one_question_and_the_resume_rule():
    text = _text()
    assert "who each issue is assigned to" in text
    assert "running the command again resumes an interrupted run" in text


def test_the_command_says_each_wait_on_the_owner_ends_with_the_decision_line():
    outputs = _text().split("## Outputs", 1)[1].split("\n## ", 1)[0]
    flat = " ".join(outputs.split())
    assert (
        "Each time the session waits on the owner (the assignee question, a pull request "
        "approval, an escalation, the follow-up question, go or no-go) it ends its message "
        "with a last line that starts exactly `DECISION NEEDED:` and holds the question, "
        "placed after the result block."
    ) in flat


def test_the_records_bullet_says_the_go_question_comes_with_the_docs_drift_list():
    text = " ".join(_text().split())
    assert (
        "asks the owner for go or no-go in chat (with the read-only list of files changed "
        "since the docs update), posts it"
    ) in text


def test_the_related_commands_name_the_read_only_drift_route_of_post_release():
    related = _text().split("## Related Commands", 1)[1]
    (row,) = [
        ln for ln in related.splitlines() if ln.startswith("| `/sc:post-release`")
    ]
    assert "Runs its read-only `drift` route at the go decision" in row


def test_the_boundaries_hold_the_drift_will_do_and_the_no_docs_update_will_not():
    will = _bullets(_text(), "**Will:**", "**Will Not:**")
    will_not = _bullets(_text(), "**Will Not:**", "## Activation")
    assert "Run `DOCS_DRIFT` once before go or no-go and show its list." in will
    assert "Run a docs update, or print a command for a person to run one." in will_not
