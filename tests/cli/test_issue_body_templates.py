"""The Handoff and Backlog issue body files ship as core files, and one rule
line in the distributed CLAUDE.md tells the agent to use them.

KNOWN_CORE_FILES versus the shipped set is already pinned by
test_how_we_work_install.py::test_known_core_set_matches_shipped.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from superclaude.cli import install_core

_REPO = Path(__file__).resolve().parents[2]
_CORE = _REPO / "src/superclaude/core"
_CLAUDE = _CORE / "CLAUDE.md"

_COMMON = [
    "Priority",
    "What was tried",
    "Relevant files and links",
    "Acceptance Criteria",
]
_HEADINGS = {
    "ISSUE-HANDOFF.md": [*_COMMON, "Who it is for"],
    "ISSUE-BACKLOG.md": [*_COMMON, "Pick-up note"],
}


def test_body_files_shipped_and_installed_flat(tmp_path):
    shipped = install_core.list_core_files()
    for name in _HEADINGS:
        assert name in shipped, name
    target = tmp_path / ".claude"
    ok, message = install_core.install_core_files(target_path=target, force=False)
    assert ok, message
    for name in _HEADINGS:
        assert (target / name).read_bytes() == (_CORE / name).read_bytes(), name


@pytest.mark.parametrize("name", sorted(_HEADINGS))
def test_body_file_has_exactly_its_five_headings(name):
    lines = (_CORE / name).read_text(encoding="utf-8").splitlines()
    headings = [line for line in lines if line.startswith("#")]
    assert headings == [f"## {title}" for title in _HEADINGS[name]]
    for index, line in enumerate(lines):
        if line.startswith("#"):
            below = lines[index + 1] if index + 1 < len(lines) else ""
            assert below.strip() and not below.startswith("#"), line


@pytest.mark.parametrize("name", sorted(_HEADINGS))
def test_body_file_names_no_execution_key_or_clickup(name):
    """Tripwire for AC 3 and AC 4, not proof of them."""
    text = (_CORE / name).read_text(encoding="utf-8").lower()
    assert "execution key" not in text
    assert "clickup" not in text


# Text no issue body file may carry: the watcher marker namespace, ClickUp, a repo name
# (the files are used in other repositories, so repos are <owner/repo> placeholders).
_FORBIDDEN_TEXT = (
    "<!-- sc:issue:",
    "clickup",
    "execution key",
    "superclaude-org",
    "superclaude_framework",
    "ironbellyorg",
)
_PRIORITY_LEVELS = ("Urgent", "High", "Medium", "Low")


def _last_nonempty_line(text: str) -> str:
    return [line for line in text.splitlines() if line.strip()][-1].strip()


@pytest.mark.parametrize("name", sorted(_HEADINGS))
def test_lite_stub_ends_with_its_marker_and_has_no_forbidden_text(name):
    text = (_CORE / name).read_text(encoding="utf-8")
    assert _last_nonempty_line(text) == "<!-- issue-template: lite -->"
    assert [bad for bad in _FORBIDDEN_TEXT if bad in text.lower()] == []


@pytest.mark.parametrize("name", sorted(_HEADINGS))
def test_lite_stub_carries_priority_levels_and_the_bridge_phrase(name):
    text = (_CORE / name).read_text(encoding="utf-8")
    for level in _PRIORITY_LEVELS:
        assert f"\n- {level}: " in text, level
    assert "N/A: not known: <what was searched>" in text
    assert "Priority, the plan and Acceptance Criteria are never N/A" in text
    assert "who needs it" in text
    assert "~/.claude/ISSUE-TIERS.md" in text


def test_the_two_lite_stubs_differ_only_in_their_last_section():
    backlog = (_CORE / "ISSUE-BACKLOG.md").read_text(encoding="utf-8")
    handoff = (_CORE / "ISSUE-HANDOFF.md").read_text(encoding="utf-8")
    assert backlog.split("## Pick-up note")[0] == handoff.split("## Who it is for")[0]


# The new tier files (issue 921): each is a core file that ends with its neutral marker.
_NEW_FILES = {
    "ISSUE-FULL.md": "<!-- issue-template: decision-cards -->",  # the file ends with part 2
    "ISSUE-STANDARD.md": "<!-- issue-template: standard -->",
}


@pytest.mark.parametrize("name", sorted(_NEW_FILES))
def test_new_tier_file_is_shipped_installed_and_ends_with_its_marker(name, tmp_path):
    assert name in install_core.list_core_files()
    assert name in install_core.KNOWN_CORE_FILES
    target = tmp_path / ".claude"
    ok, message = install_core.install_core_files(target_path=target, force=False)
    assert ok, message
    assert (target / name).read_bytes() == (_CORE / name).read_bytes()
    text = (_CORE / name).read_text(encoding="utf-8")
    assert _last_nonempty_line(text) == _NEW_FILES[name]
    assert [bad for bad in _FORBIDDEN_TEXT if bad in text.lower()] == []
    assert "src/superclaude/" not in text and "/home/" not in text


@pytest.mark.parametrize("name", sorted(_NEW_FILES))
def test_new_tier_file_names_priority_levels_bridge_phrase_and_tiers_file(name):
    text = (_CORE / name).read_text(encoding="utf-8")
    for level in _PRIORITY_LEVELS:
        assert f"\n- {level}: " in text, level
    assert "N/A: not known: <what was searched>" in text
    assert "Priority, the plan and Acceptance Criteria are never N/A" in text
    assert "who needs it" in text
    assert "~/.claude/ISSUE-TIERS.md" in text
    assert "typed go in chat" in text


def test_standard_file_has_a_proposal_steps_item_and_a_failing_test_check():
    text = (_CORE / "ISSUE-STANDARD.md").read_text(encoding="utf-8")
    assert "(a proposal until the owner answers)" in text
    assert "a test that fails without the change" in text
    assert "Complexity" not in text  # Complexity is a GitHub field set from the depth
    for heading in (
        "## Priority",
        "## [HUMAN]",
        "## [AGENT]",
        "## Acceptance Criteria",
        "## Pick-up note",
    ):
        assert heading in text, heading
    assert text.index("## Priority") < text.index("## [HUMAN]")


_FULL_BODY_MARKER = "<!-- issue-template: full -->"
_FULL_CARDS_MARKER = "<!-- issue-template: decision-cards -->"
_CARDS_HEADING = "## 🗳️ Decision cards D1 to D{{N}}"


def test_full_file_has_both_markers_once_body_before_cards():
    text = (_CORE / "ISSUE-FULL.md").read_text(encoding="utf-8")
    assert text.count(_FULL_BODY_MARKER) == 1
    assert text.count(_FULL_CARDS_MARKER) == 1
    assert text.index(_FULL_BODY_MARKER) < text.index(_CARDS_HEADING)
    assert text.index(_CARDS_HEADING) < text.index(_FULL_CARDS_MARKER)
    # the body marker is the last non-empty line of part 1
    body = text[: text.index(_FULL_BODY_MARKER) + len(_FULL_BODY_MARKER)]
    assert _last_nonempty_line(body) == _FULL_BODY_MARKER


def test_full_file_body_links_the_cards_by_their_exact_heading():
    text = (_CORE / "ISSUE-FULL.md").read_text(encoding="utf-8")
    heading = _CARDS_HEADING.removeprefix("## ")
    body = text[: text.index(_FULL_BODY_MARKER)]
    assert f'headed "{heading}"' in body
    cards = text[text.index(_CARDS_HEADING) :]
    assert cards.startswith(_CARDS_HEADING)


def test_full_file_guide_and_judge_changes():
    text = (_CORE / "ISSUE-FULL.md").read_text(encoding="utf-8")
    assert "the first 20,000 characters of the body" in text
    assert "who needs it" in text
    assert "(a proposal until the owner answers)" in text
    assert "For a defect, give each of these as its own row" in text
    assert "**Success measure:**" in text and "**Documentation:**" in text
    assert "no absolute home paths" in text
    metadata = next(
        line for line in text.splitlines() if line.startswith("**Metadata.**")
    )
    assert "Type:" not in metadata and "Suggested label" not in metadata
    assert "Complexity" not in text  # Complexity is a GitHub field set from the depth
    # "Acceptance Criteria" must sit inside the first 20,000 characters of an unfilled body
    # (a whole-line match, so that guide text quoting the heading cannot satisfy it)
    assert text.index("\n## Acceptance Criteria\n") < 20_000
    assert text.index("\n## Priority\n") < text.index("\n## 👤 [HUMAN]\n")


def test_full_file_gates_do_not_hard_code_one_repository_make_targets():
    """Review finding of PR 1032: other repositories have no such Makefile targets."""
    text = (_CORE / "ISSUE-FULL.md").read_text(encoding="utf-8")
    for phrase in ("make sync-dev", "make verify-sync", "make lint"):
        assert phrase not in text, phrase
    lines = text.splitlines()
    for label in ("**L2, sync:**", "**L4, lint:**"):
        gate = next(line for line in lines if label in line)
        placeholder = gate.split(label, 1)[1].strip()
        assert placeholder.startswith("{{REQUIRED."), gate
        assert "N/A:" in placeholder, gate


_FACTORS = (
    "Size",
    "Breadth",
    "Unknowns",
    "Consequence",
    "Coupling",
    "Authority",
    "Options",
)


def test_tiers_file_is_shipped_installed_and_names_no_forbidden_text(tmp_path):
    name = "ISSUE-TIERS.md"
    assert name in install_core.list_core_files()
    assert name in install_core.KNOWN_CORE_FILES
    ok, message = install_core.install_core_files(target_path=tmp_path / ".claude")
    assert ok, message
    assert (tmp_path / ".claude" / name).read_bytes() == (_CORE / name).read_bytes()
    text = (_CORE / name).read_text(encoding="utf-8")
    assert [bad for bad in _FORBIDDEN_TEXT if bad in text.lower()] == []
    assert "src/superclaude/" not in text and "/home/" not in text
    assert "<!-- issue-template:" not in text  # guidance, not a body to copy


def test_tiers_file_names_the_factors_the_tiers_and_the_templates():
    text = (_CORE / "ISSUE-TIERS.md").read_text(encoding="utf-8")
    for factor in _FACTORS:
        assert f"| {factor} |" in text, factor
    for tier in ("None", "Lite", "Standard", "Full"):
        assert f"| {tier} |" in text, tier
    for template in (
        "~/.claude/ISSUE-HANDOFF.md",
        "~/.claude/ISSUE-BACKLOG.md",
        "~/.claude/ISSUE-STANDARD.md",
        "~/.claude/ISSUE-FULL.md",
    ):
        assert template in text, template
    assert "The number of decisions never raises it." in text
    assert "go one tier up when you are unsure" in text


def test_tiers_file_table_matches_the_complexity_framework():
    """The shipped table must carry the same cutoffs as docs/reference/complexity-framework.md."""
    shipped = (_CORE / "ISSUE-TIERS.md").read_text(encoding="utf-8")
    framework = (_REPO / "docs/reference/complexity-framework.md").read_text(
        encoding="utf-8"
    )
    for condition in (
        "Sum 3 or less, and Consequence 0, and Authority 1 or less",
        "Sum 6 or less, and Consequence 1 or less, and Authority 1 or less",
        "Sum 14 or less, and Consequence 2 or less, and Authority 2 or less, and not (Options 3 and Unknowns 2 or more)",
        "Any other scores: sum 15 or more, or Consequence 3, or Authority 3, or Options 3 with Unknowns 2 or more",
    ):
        assert condition in shipped
        assert condition in framework


def test_tiers_file_keeps_the_breadth_coupling_and_full_posting_rules():
    """Review findings of PR 1032: the shipped text must not drop these framework rules."""
    text = (_CORE / "ISSUE-TIERS.md").read_text(encoding="utf-8")
    breadth = next(line for line in text.splitlines() if line.startswith("| Breadth |"))
    assert "for a decision or a question" in breadth
    assert "read or compared" in breadth
    coupling = next(
        line for line in text.splitlines() if line.startswith("| Coupling |")
    )
    assert "1: one linked issue or pull request, no shared files" in coupling
    assert (
        "2: two or three links, or a file shared with an open pull request" in coupling
    )
    assert "post that second copy as the first comment" in text
    assert "gh issue comment <number> --body-file <the cards copy>" in text


def test_tiers_file_defines_an_area():
    """Review finding of PR 1032: Breadth counts areas, so the shipped text says what one is."""
    text = (_CORE / "ISSUE-TIERS.md").read_text(encoding="utf-8")
    sentence = (
        "An area is the first folder of a path (for example `docs` or `scripts`); "
        "where one folder holds separate parts side by side (one folder per skill, "
        "module or package), each part is its own area; two files in one area count once."
    )
    assert text.count(sentence) == 1
    lines = text.splitlines()
    anchors = next(
        i for i, line in enumerate(lines) if line.startswith("Size anchors:")
    )
    assert sentence in lines[anchors]


def test_tiers_file_gh_issue_commands_name_the_repository():
    """Review finding of PR 1032: a bare gh command in a fork checkout can pick the parent repository."""
    text = (_CORE / "ISSUE-TIERS.md").read_text(encoding="utf-8")
    # Only the two spans that are commands (they carry --body-file); a bare `gh issue create` is a mention.
    commands = re.findall(r"`(gh issue (?:create|comment)[^`]*--body-file[^`]*)`", text)
    assert len(commands) == 2, commands
    for command in commands:
        assert command.endswith(" --repo <owner/repo>"), command


def test_claude_md_has_exactly_one_issue_rule_line():
    all_lines = _CLAUDE.read_text(encoding="utf-8").splitlines()
    hits = [i for i, line in enumerate(all_lines) if "gh issue create" in line]
    assert len(hits) == 1, hits
    rule = all_lines[hits[0]]
    assert rule.startswith("10. **Issues**")
    assert all_lines[hits[0] - 1].startswith("9. **Temporal**")
    assert '--title "<title>" --body-file <the copy>' in rule
    # Review finding of PR 1032: name the repository, so a fork checkout never picks the parent.
    assert '--title "<title>" --body-file <the copy> --repo <owner/repo>`' in rule
    assert "never edit the installed template" in rule
    assert "fill every section" in rule
    handoff, backlog = "~/.claude/ISSUE-HANDOFF.md", "~/.claude/ISSUE-BACKLOG.md"
    assert f"`{handoff}` for work handed to" in rule
    assert f"`{backlog}` for parked work" in rule
    assert (
        rule.index(handoff)
        < rule.index("handed")
        < rule.index(backlog)
        < rule.index("parked")
    )
    # Issue 921: the rule picks the tier by complexity and scope, and names every file.
    assert "by complexity and scope, not by how many decisions it holds" in rule
    assert "~/.claude/ISSUE-TIERS.md" in rule
    assert "tier None needs no template" in rule
    for tier, path in (
        ("Lite", "~/.claude/ISSUE-HANDOFF.md"),
        ("Standard", "~/.claude/ISSUE-STANDARD.md"),
        ("Full", "~/.claude/ISSUE-FULL.md"),
    ):
        assert f"{tier}:" in rule and path in rule, tier
    assert rule.index("~/.claude/ISSUE-TIERS.md") < rule.index(handoff)


def test_no_file_still_says_rule_10_is_unchanged():
    for path in (
        _CLAUDE,
        _REPO / "src/superclaude/commands/issue.md",
        _REPO / "src/superclaude/skills/sc-issue-protocol/SKILL.md",
        _REPO / "tests/commands/test_issue_command.py",
    ):
        # the phrase is built in two parts so that this test does not match itself
        assert "rule 10 itself is " + "unchanged" not in path.read_text(
            encoding="utf-8"
        )


def test_issue_command_and_skill_are_the_only_issue_primitives():
    """Issue #302 adds /sc:issue and sc-issue-protocol, and nothing else.

    No plugin mirror is added (design section 15, "Not changed").
    """
    src = _REPO / "src/superclaude"
    assert (src / "commands/issue.md").is_file()
    assert (src / "skills/sc-issue-protocol").is_dir()
    assert sorted(p.name for p in (src / "skills").glob("sc-issue*")) == [
        "sc-issue-protocol"
    ]
    commands = src / "commands"
    assert [p.relative_to(commands) for p in commands.rglob("issue.md")] == [
        Path("issue.md")
    ]
    plugins = _REPO / "plugins/superclaude"
    if (plugins / "skills").is_dir():
        assert not list((plugins / "skills").glob("sc-issue*"))
    if (plugins / "commands").is_dir():
        assert not list((plugins / "commands").rglob("issue.md"))
