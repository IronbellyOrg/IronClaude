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


def test_result_block_next_is_none_only_for_complete_and_names_no_post_release_line():
    text = _text()
    assert "`next` is `none` only when the status is `complete`" in text
    assert "which is `none` only when the status is `complete`" in text
    assert "/sc:post-release vX.Y.Z" not in text
    assert "the post-release line" not in text
    # The old intro clause promised the post-release line after every stop.
    assert "ending with `next: /sc:post-release vX.Y.Z`" not in text
    assert "also after a stop" in text


def _outputs() -> str:
    return _text().split("## Outputs", 1)[1].split("\n## ", 1)[0]


def test_outputs_names_the_four_statuses_and_the_reason_in_next():
    outputs = _outputs()
    for status in ("`complete`", "`partial`", "`stopped`", "`checked`"):
        assert status in outputs, status
    assert "the reason after a stop or a failed read is printed in `next`" in outputs
    assert "`stop:` is null after a failed read" in outputs
    assert (
        "the Return contract of `~/.claude/skills/sc-release-protocol/SKILL.md`"
        in outputs
    )
    assert ".claude/skills/sc-release-protocol/SKILL.md" in outputs.replace(
        "~/.claude/skills/sc-release-protocol/SKILL.md", ""
    )


def test_outputs_puts_the_decision_needed_line_after_the_result_block():
    outputs = _outputs()
    assert "the last line of the chat message starts with `DECISION NEEDED:`" in outputs
    assert "the go prompt and both REVIEW hand-offs, after the result block" in outputs
    skill = SKILL.read_text(encoding="utf-8")
    assert (
        "one `DECISION NEEDED:` line follows it as the last line of the chat message"
        in skill
    )


def test_relayed_go_wording_matches_the_skill_word_for_word():
    text = _text()
    clause = (
        "quotes the person's own go text word for word and names this scope "
        "(the version and the sha8)"
    )
    assert clause in text
    assert clause in SKILL.read_text(encoding="utf-8")
    assert "go merge-back X.Y.Z at <sha8>" in text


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


EXCEPTION = "only the one `DECISION NEEDED:` line of an owner hand-off follows it"


def test_outputs_says_only_the_decision_line_follows_the_result_block():
    outputs = _outputs()
    assert "printed after everything else the run prints" in outputs
    assert EXCEPTION in outputs
    assert "as the last line of the chat message" in outputs
    assert "printed last" not in outputs


def test_the_intro_sentence_says_only_the_decision_line_follows_the_result_block():
    sentence = next(
        line for line in _text().splitlines() if line.startswith("Only a person may")
    )
    assert "result block after everything else" in sentence
    assert EXCEPTION in sentence
    assert "block last" not in sentence


def test_user_guide_result_block_paragraph_says_only_the_decision_line_follows_it():
    guide = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
    paragraph = next(
        p
        for p in guide.split("\n\n")
        if p.startswith("**The result block:** one fixed YAML block")
    )
    assert "printed after everything else the run prints" in paragraph
    assert EXCEPTION in paragraph
    assert "printed last" not in paragraph


def test_the_related_commands_row_says_post_release_has_no_part_in_a_release():
    related = _text().split("## Related Commands", 1)[1]
    (row,) = [
        ln for ln in related.splitlines() if ln.startswith("| `/sc:post-release`")
    ]
    assert "Has no part in a release; it only repairs the docs after a tag" in row
    assert "ends by naming it" not in row
