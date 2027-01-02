"""Regression tests for the `superclaude` CLI command surface (T01.26 / D-0022).

FR-G3 mandates that the cliEval harness register the `eval` Click group at
the existing CLI entry point **additively** — no pre-existing command path
may change name, help text shape, or top-level registration state.

These tests pin both halves of the contract:

1. `superclaude --help` lists `eval` as a top-level subcommand group, and
   `superclaude eval --help` lists the M1 subcommands (`list`, `describe`,
   `doctor`). Additional `eval` subcommands (`run`, …) land per their
   milestones; the M1 set is the floor.
2. Every pre-existing top-level command is still registered after the
   `eval` group landed. The expected roster is asserted as a fixed set so
   any accidental removal or rename trips the test.

The suite uses Click's :class:`CliRunner` so it can exercise the live
`main` group without spawning a subprocess.
"""

from __future__ import annotations

import copy

import click
import pytest
from click.testing import CliRunner

from superclaude.cli.main import main

# Every top-level command registered on `main` (23). The set is intentionally a
# frozen snapshot: adding, removing or renaming a top-level command must force
# a deliberate test update, so the roster test asserts equality, not a subset.
EXPECTED_TOP_LEVEL_COMMANDS: frozenset[str] = frozenset(
    {
        "asks",
        "contract",
        "coordinator",
        "coordinator-standing",
        "dev-archive",
        "doctor",
        "engine",
        "estimate",
        "eval",
        "evidence",
        "init-lite",
        "install",
        "install-skill",
        "issue-pipeline",
        "issue-watch",
        "mcp",
        "observe",
        "preflight",
        "project-setup",
        "recommend",
        "reflect",
        "review",
        "secret-scan",
        "swarm",
        "sweep",
        "update",
        "version",
    }
)


def _assert_top_level_roster(commands: dict[str, click.Command]) -> None:
    """Assert `commands` equals the expected roster; name what is missing or extra."""
    actual = frozenset(commands)
    missing = EXPECTED_TOP_LEVEL_COMMANDS - actual
    extra = actual - EXPECTED_TOP_LEVEL_COMMANDS
    assert not missing and not extra, (
        f"top-level command roster differs: missing {sorted(missing)}, "
        f"extra (not listed in EXPECTED_TOP_LEVEL_COMMANDS) {sorted(extra)}"
    )


# M1 subcommands that MUST appear under `superclaude eval` per FR-CLI2/3/4.
# Later milestones add `run` (FR-CLI1, M4); the M1 floor is asserted here.
EXPECTED_EVAL_SUBCOMMANDS_M1: frozenset[str] = frozenset({"describe", "doctor", "list"})


@pytest.fixture
def runner() -> CliRunner:
    return CliRunner()


def test_top_level_help_lists_eval_group(runner: CliRunner) -> None:
    """`superclaude --help` exposes `eval` as a subcommand group (FR-G3 AC)."""
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0, result.output
    assert "eval" in result.output
    # The group's docstring is the source-of-truth help summary; confirm a
    # stable fragment from `commands.eval_group.__doc__` is rendered so a
    # rename of the group also fails this test.
    assert "cliEval real-eval harness" in result.output


def test_eval_group_help_lists_m1_subcommands(runner: CliRunner) -> None:
    """`superclaude eval --help` lists the M1 subcommands (FR-CLI2/3/4)."""
    result = runner.invoke(main, ["eval", "--help"])
    assert result.exit_code == 0, result.output
    for name in EXPECTED_EVAL_SUBCOMMANDS_M1:
        assert name in result.output, (
            f"expected `{name}` in `eval --help` output:\n{result.output}"
        )


def test_eval_group_registers_m1_subcommands_in_click() -> None:
    """The `eval` group exposes the M1 subcommands at the Click level.

    Complements the help-text check above by reaching into Click's
    command registry, so a help-text-only stub (e.g. an alias that
    docstrings the M1 names but does not implement them) cannot pass.
    """
    eval_group = main.commands["eval"]
    actual = frozenset(eval_group.commands.keys())  # type: ignore[union-attr]
    missing = EXPECTED_EVAL_SUBCOMMANDS_M1 - actual
    assert not missing, f"missing eval subcommands: {sorted(missing)}"


def test_top_level_commands_equal_expected_roster() -> None:
    """`main.commands` holds exactly the listed commands: none missing, none extra."""
    _assert_top_level_roster(main.commands)


def test_roster_check_fails_on_unlisted_added_command() -> None:
    """A command added to the group without being listed must fail the roster check.

    Works on a copy of the group (with its own command dict), never on the real `main`.
    """
    clone = copy.copy(main)
    clone.commands = dict(main.commands)
    clone.add_command(click.Command("zz-unlisted"))
    assert "zz-unlisted" not in main.commands
    with pytest.raises(AssertionError, match=r"extra .*\['zz-unlisted'\]"):
        _assert_top_level_roster(clone.commands)


def test_roster_check_fails_on_removed_command() -> None:
    """A listed command missing from the group must still fail, and be named."""
    commands = dict(main.commands)
    del commands["version"]
    with pytest.raises(AssertionError, match=r"missing \['version'\]"):
        _assert_top_level_roster(commands)


def test_pre_existing_command_help_still_invokable(runner: CliRunner) -> None:
    """Smoke: pre-existing commands still print help with exit 0.

    Asserts the lightweight non-destructive contract that landing the
    `eval` group did not break any pre-existing command's `--help`
    plumbing.
    """
    for name in EXPECTED_TOP_LEVEL_COMMANDS - {"eval"}:
        result = runner.invoke(main, [name, "--help"])
        assert result.exit_code == 0, (
            f"`{name} --help` exited {result.exit_code}:\n{result.output}"
        )


def test_removed_prd_command_is_not_registered(runner: CliRunner) -> None:
    """The `prd` command-line pipeline was removed in 6.0.0 and must stay gone.

    The roster test above only checks that listed commands still work; this
    one checks the absence, so a stale `prd` registration cannot pass.
    """
    assert "prd" not in main.commands

    result = runner.invoke(main, ["prd"])
    assert result.exit_code != 0
    assert "No such command" in result.output

    help_result = runner.invoke(main, ["--help"])
    assert help_result.exit_code == 0, help_result.output
    assert "\n  prd " not in help_result.output


def test_top_level_help_lists_init_lite(runner: CliRunner) -> None:
    """`superclaude --help` exposes the `init-lite` command."""
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0, result.output
    assert "init-lite" in result.output


def test_init_lite_help_lists_required_flags(runner: CliRunner) -> None:
    """`superclaude init-lite --help` exposes every documented flag."""
    result = runner.invoke(main, ["init-lite", "--help"])
    assert result.exit_code == 0, result.output
    for flag in (
        "--context-optimized",
        "--project-root",
        "--output",
        "--dry-run",
        "--scaffold",
        "--force",
    ):
        assert flag in result.output, f"missing flag in init-lite --help: {flag}"
