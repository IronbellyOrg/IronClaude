"""Static tests for the /sc:post-release command file (issue 1386, findings N2 and B1).

Enforcement type: STATIC (command file text), modelled on test_release_command.py. The command is
the interface only; the protocol is in the skill, and the Boundaries of the two must agree.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src/superclaude/commands/post-release.md"
SKILL = ROOT / "src/superclaude/skills/sc-post-release-protocol/SKILL.md"

OPTION_ROWS = [
    "<version>",
    "--output",
    "--anchor <commit>",
    "--since <commit>",
    "--protect <paths>",
    "drift",
    "--manifest <path>",
    "--head <ref>",
]
# Verbs that change a repository or GitHub: the command text names none of them.
WRITE_VERBS = ("git add", "git commit", "git push", "git tag", "gh pr create")


def _text() -> str:
    return COMMAND.read_text(encoding="utf-8")


def _skill() -> str:
    return SKILL.read_text(encoding="utf-8")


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
        cells.append(line.strip().strip("|").split("|")[0].strip().strip("`"))
    return cells


def _will_not(text: str) -> str:
    return text.split("**Will Not:**", 1)[1]


def test_frontmatter_tools_are_unchanged_and_the_options_are_the_documented_ones():
    fields = _frontmatter()
    assert fields["name"] == "post-release"
    assert fields["allowed-tools"] == "Read, Glob, Grep, Skill"
    assert _options_first_cells() == OPTION_ROWS


def test_description_and_required_input_say_before_the_tag_or_as_a_repair():
    text = _text()
    description = _frontmatter()["description"]
    assert "Runs before a version is tagged, anchored on a commit" in description
    assert "`/sc:release-prep` starts it itself" in description
    assert "or after it is tagged as a repair" in description
    assert "Runs AFTER the release step tags a version" not in description
    required = text.split("## Required Input", 1)[1].split("\n## ", 1)[0]
    assert "an existing tag (the repair run)" in required
    assert "`--anchor <commit>` (the before-tag run)" in required
    assert "runs **after** the release step tags the version" not in required


def test_usage_shows_a_before_tag_run_and_a_drift_call():
    usage = _text().split("## Usage", 1)[1].split("\n## ", 1)[0]
    assert "--anchor <commit>" in usage and "--protect" in usage
    assert "/sc:post-release drift --manifest" in usage and "--head <sha>" in usage


def test_stop_rules_come_before_activation_and_name_the_four_cases():
    text = _text()
    stops = text.index("## STOP rules (checked before Activation)")
    assert stops < text.index("## Activation")
    rules = text[stops : text.index("\n## ", stops + 1)]
    for rule in (
        "no `<version>`",
        "an unknown flag",
        "a repeated flag",
        "a flag with no value",
    ):
        assert rule in rules, rule
    assert "usage block" in rules and "no write" in rules


def test_stop_rules_name_the_drift_and_anchor_cases():
    text = _text()
    stops = text.index("## STOP rules (checked before Activation)")
    rules = text[stops : text.index("\n## ", stops + 1)]
    for rule in (
        "`drift` without both `--manifest` and `--head`",
        "`--manifest` or `--head` without `drift`",
        "`--anchor`, `--since`, `--protect` or `--output` together with `drift`",
        "an `--anchor` value that is empty",
    ):
        assert rule in rules, rule


def test_behavioral_summary_says_the_anchor_route_runs_no_install():
    summary = _text().split("## Behavioral Summary", 1)[1].split("\n## ", 1)[0]
    assert "or to the `--anchor` commit before the tag" in summary
    assert "runs no install and commits nothing" in summary


def test_examples_add_a_before_tag_run_and_a_drift_call():
    examples = _text().split("## Examples", 1)[1].split("\n## ", 1)[0]
    assert "### Before-tag run" in examples and "### Drift" in examples


def test_activation_names_the_skill_and_is_blocking():
    activation = _text().split("## Activation", 1)[1].split("\n## ", 1)[0]
    assert "> Skill sc:post-release-protocol" in activation
    assert (
        "Do NOT proceed with protocol execution using only this command file"
        in activation
    )


def test_will_not_agrees_with_the_skill_by_phrase():
    skill, command = _will_not(_skill()), _will_not(_text())
    for phrase in (
        "Fabricate coverage, expected results, or an e2e pass",
        "Write source/docs/scripts before the consolidated-plan gate",
        "Commit, push, open a PR, provision a VM, or run installs against a shared/real target",
        "without confirmation",
        "Stage a host repo's machine-generated / sync-output directories",
        "retarget a PR at anything other than the repo's own `origin`",
        "Run as a worker",
        "Print a command for a person to run it",
    ):
        needle = phrase.lower()
        assert needle in command.lower(), phrase
        assert needle in skill.lower(), phrase


def test_never_a_worker_and_no_unattended_section():
    text = _text()
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
    assert "never a worker" in text
    assert "--unattended" not in text


def test_will_not_forbids_printing_a_command_for_a_person():
    will_not = _will_not(_text())
    assert (
        "Print a command for a person to run it: its callers start it themselves."
        in will_not
    )


def test_related_commands_name_the_callers_and_the_repair_role_of_release():
    related = _text().split("## Related Commands", 1)[1]
    assert "Has no docs step. Run this only as a repair after the tag" in related
    assert "`/sc:release-prep`" in related and "with `--anchor`" in related
    assert "`/sc:release-testing`" in related and "read-only `drift` route" in related
    assert "Skill sc:post-release-protocol" in related
    # `docs/testing/release/G06-pr-git-closeout.md` counts this string at least twice
    assert _text().count("Skill sc:post-release-protocol") >= 2


def test_no_source_tree_path_no_write_verb_and_no_base_flag():
    text = _text()
    assert "src/superclaude/" not in text
    assert [verb for verb in WRITE_VERBS if verb in text] == []
    assert "--base" not in text


def test_history_and_installer_internals_are_gone_from_the_command():
    text = _text()
    assert "standalone post-release-update" not in text
    assert "_has_corresponding_command" not in text
    assert "bare `sc-post-release`" not in text
