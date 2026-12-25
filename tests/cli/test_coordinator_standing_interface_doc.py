"""Task 17 of issue 1399: the interface document quotes what the shipped verb defines."""

from __future__ import annotations

import re
from pathlib import Path

import click
import pytest

from superclaude.cli.coord_standing import branch, commands, decide

DOC = (
    Path(__file__).resolve().parents[2]
    / "docs/developer-guide/coordinator-standing-interface.md"
)
INSTALL_PATH = "/home/coder/.local/bin/superclaude"


@pytest.fixture(scope="module")
def doc() -> str:
    return DOC.read_text(encoding="utf-8")


def test_the_document_exists_and_names_the_sub_issues_and_the_script_owner(doc):
    for number in ("516", "531", "552"):
        assert number in doc
    assert "belongs to the Coder coordinator" in doc
    assert "not part of the IronClaude branch" in doc
    assert "coordinator-standing/1" in doc


def test_every_command_and_option_of_the_verb_is_quoted(doc):
    group = commands.coordinator_standing_group
    assert set(group.commands) == {
        "decide",
        "begin-create",
        "record",
        "clear",
        "owned",
        "branch-status",
        "branch-update",
    }
    for name, command in group.commands.items():
        assert f"`{name}`" in doc, name
        for param in command.params:
            if isinstance(param, click.Option):
                for opt in param.opts:
                    assert f"`{opt}`" in doc or f"`{opt} " in doc or f"{opt}`" in doc, (
                        name,
                        opt,
                    )


def test_the_user_guide_quotes_every_command_of_the_verb():
    guide = (DOC.parents[1] / "user-guide/cli-groups.md").read_text(encoding="utf-8")
    for name in commands.coordinator_standing_group.commands:
        assert f"`{name}`" in guide, name


def test_every_answer_and_reason_code_is_quoted(doc):
    for answer in decide.ANSWERS:
        assert f"`{answer}`" in doc, answer
    for reason in decide.REASONS:
        assert f"`{reason}`" in doc, reason


def test_every_branch_state_and_the_branch_schema_are_quoted(doc):
    assert f"`{branch.SCHEMA}`" in doc
    for state in branch.STATES:
        assert f"`{state}`" in doc, state


def test_every_branch_update_reason_is_quoted(doc):
    for reason in branch.REASONS:
        assert f"`{reason}`" in doc, reason


def test_every_exit_code_is_in_the_table(doc):
    for code in (
        0,
        commands.EXIT_USAGE,
        commands.EXIT_INTERNAL,
        commands.EXIT_SPENT,
        commands.EXIT_BUSY,
        commands.EXIT_BROKEN,
    ):
        assert re.search(rf"^\| {code} \|", doc, re.M), code


def test_the_alert_bound_the_spent_marker_and_the_state_files_are_stated(doc):
    for needle in (
        "COORD_WAIT_ALERT_SECS",
        "86400",
        "24 hours",
        "A failed launch keeps the marker spent",
        "`clear --marker`",
        "standing-<repo>.record.json",
        "standing-<repo>.marker",
        "standing-<repo>.state.json",
        "${HOME}/.aidev/coordinator-ensure.lock",
    ):
        assert needle in doc, needle


def test_the_create_flow_puts_the_second_decide_before_begin_create(doc):
    assert "The second `decide` comes before `begin-create`" in doc
    assert "only if it answers `create` again, call `begin-create`" in doc
    assert "only if that exits 0, launch one session" in doc


def test_the_eleven_conformance_fixtures_are_listed(doc):
    section = doc.split("## Conformance fixtures", 1)[1].split("\n## ", 1)[0]
    items = re.findall(r"^(\d+)\. ", section, re.M)
    assert items == [str(i) for i in range(1, 12)]
    assert (
        "second `decide`" in section
        and "then the second `decide` answers something else" in section
    )
    assert "unlisted value" in section and "default branch launches nothing" in section


def test_the_restart_rule_order_and_stop_cases_are_stated(doc):
    for needle in (
        "writes the handoff document from that agent's session log first, then closes the old agent itself under the restart close clause",
        "then starts the new agent",
        "the log cannot be found",
        "the document is not written",
        "several old agents are live",
        "an unsettled handoff records the handle or has a missing or unknown claim handle",
        "the close is not confirmed by a second read of the terminal list",
        "never started again for an uncertain start",
        "never attaches an existing agent or terminal to a Run",
        "`/sc:handoff`",
    ):
        assert needle in doc, needle


def test_the_follow_ups_and_open_choices_are_stated(doc):
    for needle in (
        "the script's title test is case-sensitive",
        "`COORD-Ironclaude-2`",
        "Resume is met only by Orca's own restore",
        "no idle check before the close",
        "Close it too",
        "saves its session log into a new handoff document first, at a new path beside the first one",
        "keeps the one new agent",
        "It starts no agent and sends nothing into the new agent's terminal",
        "A second agent that the run note does not tie to the old session is reported and nothing is closed",
        "The question of the ask relay's model is closed",
    ):
        assert needle in doc, needle


def test_the_ask_relay_section_names_the_tick_module_and_the_removal_command(doc):
    for needle in (
        "## The ask relay",
        "the `asks` module of the Sweep Engine tick",
        "`--from ask-relay`",
        "`superclaude asks retire-net`",
        "A missing old job is the normal state, not a lapse.",
        "shows `asks` with trigger `engine-tick` and a recent complete scan",
    ):
        assert needle in doc, needle
    for gone in (
        "session_model",
        "--reuse-session",
        "cannot be combined with --reuse-session",
        "install-net",
        "needs-migration",
    ):
        assert gone not in doc, gone
    # the unrelated worktree-missing row is untouched
    assert "cannot be combined with `--worktree-id`" in doc


def test_the_document_has_no_other_absolute_path_no_secret_and_no_staging_instruction(
    doc,
):
    assert INSTALL_PATH in doc
    stripped = doc.replace(INSTALL_PATH, "")
    assert not re.search(r"(?<![\w~$.{}-])/(home|usr|opt|tmp|etc|var|root)/", stripped)
    assert not re.search(
        r"(?i)(password|secret|api[_-]?key|bearer|ghp_|\bsk-[A-Za-z0-9])", doc
    )
    assert not re.search(r"git add[^\n]*\.claude", doc)
