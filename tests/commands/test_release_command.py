"""Static tests for the /sc:release command file (design sections 3, 9 and 14).

Enforcement type: STATIC (command file text), modelled on test_closeout_command.py.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src/superclaude/commands/release.md"
SKILL = ROOT / "src/superclaude/skills/sc-release-protocol/SKILL.md"

OPTION_ROWS = ["<X.Y.Z>", "--check"]
FORBIDDEN_OPTIONS = [
    "--record",
    "--unattended",
    "--repo",
    "--no-tag",
    "--dry-run",
    "--yes",
]
# Verbs that change a repository or GitHub: the command text names none of them; the script and
# the skill's typed lines carry them (and are scanned by tests/skills/test_release_protocol.py).
WRITE_VERBS = (
    "git add", "git commit", "git push", "git tag", "gh pr merge", "gh pr create",
    "gh release create", "gh issue close", "gh issue comment", "--admin", "--squash",
    "--rebase", "--auto", "--delete-branch", "--force",
)  # fmt: skip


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


def test_frontmatter_fields():
    fields = _frontmatter()
    assert fields["name"] == "release"
    assert fields["version"]
    assert fields["description"]
    assert fields["category"] == "workflow"
    assert fields["complexity"]
    assert "mcp-servers" in fields
    assert "personas" in fields
    assert fields["argument-hint"] == '"<X.Y.Z> [--check]"'


def test_options_table_lists_exactly_the_version_and_check():
    assert _options_first_cells() == OPTION_ROWS


def test_no_forbidden_option_is_listed_or_mentioned():
    cells = _options_first_cells()
    text = _text()
    for flag in FORBIDDEN_OPTIONS:
        assert flag not in cells
        assert flag not in text, flag


def test_stop_rules_come_before_activation_and_print_only_the_usage():
    text = _text()
    stops = text.index("## STOP rules")
    assert stops < text.index("## Activation")
    rules = text[stops : text.index("\n## ", stops + 1)]
    for rule in (
        "no `<X.Y.Z>`",
        "three numbers joined by dots",
        "a leading `v`",
        "an unknown flag",
        "a repeated flag",
        "a flag with a value",
    ):
        assert rule in rules
    assert "usage block" in rules and "no result block" in rules and "no write" in rules


def test_command_is_at_most_100_lines():
    assert len(_text().splitlines()) <= 100


def test_activation_names_the_skill():
    activation = _text().split("## Activation", 1)[1].split("\n## ", 1)[0]
    assert "> Skill sc:release-protocol" in activation
    assert (
        "Do NOT proceed with protocol execution using only this command file"
        in activation
    )
    assert "~/.claude/skills/sc-release-protocol/SKILL.md" in activation
    assert ".claude/skills/sc-release-protocol/SKILL.md" in activation


def test_decision_needed_line_is_named():
    assert "`DECISION NEEDED:`" in _text()
    assert "DECISION NEEDED:" in SKILL.read_text(encoding="utf-8")


def test_never_a_worker_and_no_unattended_section():
    text = _text()
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
    assert "never a worker" in text
    assert "--unattended" not in text


def test_no_source_tree_path_and_no_write_verb():
    text = _text()
    assert "src/superclaude/" not in text
    assert [verb for verb in WRITE_VERBS if verb in text] == []


def test_result_block_ends_with_the_post_release_next_line():
    assert "next: /sc:post-release vX.Y.Z" in _text()


def test_boundaries_name_the_go_reply_the_skill_pins():
    text = _text()
    assert "go release X.Y.Z at <sha8>" in text
    assert "Reply exactly: go release X.Y.Z at <sha8>" in SKILL.read_text(
        encoding="utf-8"
    )


def test_will_not_names_the_one_typed_merge_back_merge_like_the_skill():
    will_not = _text().split("**Will Not:**", 1)[1].split("## Activation", 1)[0]
    assert "the script's own pinned ones and the one typed merge-back merge" in will_not
    assert "the one typed merge-back line" in SKILL.read_text(encoding="utf-8")


def test_will_not_agrees_with_the_skill_will_not_sentence():
    skill = SKILL.read_text(encoding="utf-8")
    will_not = _text().split("**Will Not:**", 1)[1].split("## Activation", 1)[0]
    for phrase in (
        "Approve a pull request",
        "use an administrator merge",
        "open the question pop-up",
        "Run `/sc:post-release`",
        "touch the Coder bump pull request",
        "retry a refused merge",
        "delete or move a tag",
    ):
        needle = phrase.lower()
        assert (
            needle in will_not.lower() or needle.replace("run ", "") in will_not.lower()
        ), phrase
        assert needle in skill.lower(), phrase
