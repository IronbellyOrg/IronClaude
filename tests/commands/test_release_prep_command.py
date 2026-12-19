"""Pins for the /sc:release-prep command file, cut from the closeout command pins."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src" / "superclaude" / "commands" / "release-prep.md"
SKILL = (
    ROOT / "src" / "superclaude" / "skills" / "sc-release-prep-protocol" / "SKILL.md"
)
TEXT = COMMAND.read_text(encoding="utf-8")
SKILL_TEXT = SKILL.read_text(encoding="utf-8")


def section(text: str, name: str) -> str:
    found = re.search(
        rf"^## {re.escape(name)}[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M
    )
    assert found, f"no section {name}"
    return found.group(1)


def frontmatter() -> dict:
    head = TEXT.split("---\n", 2)[1]
    return {
        key.strip(): val.strip()
        for key, _, val in (ln.partition(":") for ln in head.splitlines() if ":" in ln)
    }


def bullets(block: str) -> list[str]:
    return [ln[2:].strip() for ln in block.splitlines() if ln.startswith("- ")]


def test_frontmatter_fields():
    fields = frontmatter()
    assert fields["name"] == "release-prep"
    assert fields["version"] and fields["description"]
    assert fields["category"] == "workflow" and fields["complexity"]
    assert "mcp-servers" in fields and "personas" in fields
    assert fields["argument-hint"] == '"[X.Y.Z] [--pr <n>]"'


def test_no_model_key_because_an_alias_only_policy_applies():
    assert "model" not in frontmatter()


def test_options_table_lists_exactly_the_two_arguments():
    rows = [ln for ln in section(TEXT, "Options").splitlines() if ln.startswith("| `")]
    assert [row.split("|")[1].strip() for row in rows] == ["`[X.Y.Z]`", "`--pr <n>`"]


def test_stop_rules_come_before_activation():
    assert TEXT.index("## STOP rules") < TEXT.index("## Activation")
    stop = section(TEXT, "STOP rules")
    for case in (
        "leading `v`",
        "`--pr` with no version",
        "unknown flag",
        "flag with no value",
        "repeated flag",
    ):
        assert case in stop


def test_activation_names_the_skill_and_both_copies():
    activation = section(TEXT, "Activation")
    assert "> Skill sc:release-prep-protocol" in activation
    assert "~/.claude/skills/sc-release-prep-protocol/SKILL.md" in activation
    assert ".claude/skills/sc-release-prep-protocol/SKILL.md" in activation.replace(
        "~/", ""
    )
    assert "MANDATORY" in activation


def test_no_unattended_mode_section():
    assert "## Unattended mode" not in TEXT and "--unattended" not in TEXT


def test_the_command_says_it_is_never_a_worker():
    assert "never a worker" in TEXT


def test_no_source_tree_path():
    assert "src/superclaude/" not in TEXT


def test_boundaries_match_the_skill_will_do_and_will_not_do():
    boundaries = section(TEXT, "Boundaries")
    will, will_not = boundaries.split("**Will Not:**")
    assert bullets(will) == bullets(section(SKILL_TEXT, "Will Do"))
    assert bullets(will_not) == bullets(section(SKILL_TEXT, "Will Not Do"))


def test_the_command_will_not_block_says_it_does_not_choose_the_version_and_the_owner_types_it():
    # read from the command file alone: the equality test above passes when both copies lose the bullet
    will_not = section(TEXT, "Boundaries").split("**Will Not:**")[1]
    found = [
        b for b in bullets(will_not) if b.startswith("Choose the version for the owner")
    ]
    assert len(found) == 1
    assert "Step 1 rule of the page" in found[0]
    assert "the owner types it" in found[0]


def test_related_commands_say_release_split_is_not_this_command():
    related = section(TEXT, "Related Commands")
    assert "/sc:release-testing" in related and "/sc:post-release" in related
    assert "/sc:release-split" in related and "not this command" in related


def test_no_em_or_en_dash():
    assert "—" not in TEXT and "–" not in TEXT


def test_the_intro_and_the_outputs_paragraph_name_the_docs_update_and_the_state_values():
    intro = TEXT.split("## Triggers", 1)[0]
    assert "docs update" in intro and "second commit" in intro
    outputs = section(TEXT, "Outputs")
    assert (
        "field of the `PREP_IN_PROGRESS` line is `committed` (" in outputs
        and "or `synced` (" in outputs
    )


def test_the_related_commands_say_release_has_no_docs_step_and_post_release_is_the_repair():
    rows = {
        ln.split("|")[1].strip(): ln
        for ln in section(TEXT, "Related Commands").splitlines()
        if ln.startswith("| `")
    }
    assert "It has no docs step" in rows["`/sc:release`"]
    repair = rows["`/sc:post-release`"]
    assert "docs update this command runs itself" in repair and "repair" in repair
