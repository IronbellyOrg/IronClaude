"""Static tests for the /sc:closeout command file (design sections 3.1, 8.3 and 10.1 row 1).

Enforcement type: STATIC (command file text).
"""

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src/superclaude/commands/closeout.md"
SKILL = ROOT / "src/superclaude/skills/sc-closeout-protocol/SKILL.md"

OPTION_ROWS = ["<PR>", "--issue", "--dispatch", "--handback-clear"]
FORBIDDEN_OPTIONS = ["--repo", "--dry-run", "--close", "--unattended"]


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
    assert fields["name"] == "closeout"
    assert fields["version"]
    assert fields["description"]
    assert fields["category"] == "workflow"
    assert fields["complexity"]
    assert "mcp-servers" in fields
    assert "personas" in fields
    assert (
        fields["argument-hint"]
        == '"<PR> [--issue <N>] [--dispatch <id>] [--handback-clear]"'
    )


def test_options_table_lists_exactly_the_four_arguments():
    assert _options_first_cells() == OPTION_ROWS


def test_entry_key_option_is_gone():
    """The owner dropped the work report entry step (issue 1088): no flag for it."""
    plugins = ROOT / "plugins/superclaude"
    files = [
        COMMAND,
        SKILL,
        plugins / "commands/closeout.md",
        plugins / "skills/sc-closeout-protocol/SKILL.md",
    ]
    for path in files:
        text = path.read_text(encoding="utf-8")
        for flag in ("--entry-key", "--issue-open"):
            assert flag not in text, f"{flag} in {path.relative_to(ROOT)}"
    # An unknown flag already prints the usage block and writes nothing.
    text = _text()
    stops = text.index("## STOP rules")
    rules = text[stops : text.index("\n## ", stops + 1)]
    assert "an unknown flag" in rules


def test_no_forbidden_option_is_listed():
    cells = _options_first_cells()
    for flag in FORBIDDEN_OPTIONS:
        assert flag not in cells
    assert "--repo" not in _text()


def test_stop_rules_come_before_activation():
    text = _text()
    stops = text.index("## STOP rules")
    assert stops < text.index("## Activation")
    rules = text[stops : text.index("\n## ", stops + 1)]
    for rule in (
        "no `<PR>`",
        "neither a number nor a URL",
        "an unknown flag",
        "a flag with no value",
        "a repeated flag",
    ):
        assert rule in rules
    assert "usage block" in rules and "no write" in rules
    # The one flag that takes no value is named, so the rule does not refuse it.
    assert "`--handback-clear`" in rules


def test_command_is_at_most_100_lines():
    lines = _text().splitlines()
    assert len(lines) <= 100
    # The option row and the terminal bullet fill the budget exactly.
    assert len(lines) == 100


def test_activation_names_the_skill():
    activation = _text().split("## Activation", 1)[1]
    assert "> Skill sc:closeout-protocol" in activation
    assert "Do NOT proceed with protocol execution using only this command file" in (
        activation
    )
    assert "~/.claude/skills/sc-closeout-protocol/SKILL.md" in activation
    assert ".claude/skills/sc-closeout-protocol/SKILL.md" in activation


def test_no_unattended_mode_section():
    text = _text()
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
    assert "never a worker" in text


def test_no_source_tree_path():
    assert "src/superclaude/" not in _text()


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


def _tree(root: Path) -> set[str]:
    return {
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    }


def test_closeout_plugin_mirror_is_a_byte_copy_of_src():
    """The plugin ships the closeout command and skill as byte copies, like the
    sc-git-protocol, sc-implement-protocol and sc-workflow-protocol twins.

    plugins/superclaude/ is a hand-maintained mirror that make build-plugin copies
    verbatim, so every file of the skill (settle.sh above all) must match src.
    """
    src = ROOT / "src/superclaude/skills/sc-closeout-protocol"
    plug = ROOT / "plugins/superclaude/skills/sc-closeout-protocol"
    assert plug.is_dir()
    assert _tree(plug) == _tree(src)
    for rel in sorted(_tree(src)):
        assert (plug / rel).read_bytes() == (src / rel).read_bytes(), rel
    for script in ("settle.sh", "branch-landed.sh"):
        assert os.access(plug / "scripts" / script, os.X_OK), script
    assert (ROOT / "plugins/superclaude/commands/closeout.md").read_bytes() == (
        COMMAND.read_bytes()
    )


def test_no_nonexistent_issue_plan_flag():
    for tree in ("src/superclaude", "plugins/superclaude"):
        for name in (
            "commands/closeout.md",
            "skills/sc-closeout-protocol/refs/settle.md",
        ):
            text = (Path(__file__).resolve().parents[2] / tree / name).read_text(
                encoding="utf-8"
            )
            assert "sc:issue --plan" not in text, f"{tree}/{name}"
