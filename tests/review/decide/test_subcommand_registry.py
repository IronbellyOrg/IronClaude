"""`superclaude review decide` registers the fourteen plan 2 subcommands (Task 2) and the
commands issue 1720 added.

The test never requires a name to still be a stub (M03): a task that builds one replaces the
function in its own module and edits neither `commands.py` nor this file.
"""

from __future__ import annotations

import importlib

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review.decide.commands import _NEW_COMMANDS, decide_group

NEW_NAMES = (
    "contract",
    "legend",
    "evidence",
    "deps",
    "claims",
    "pack",
    "render",
    "blind-score",
    "answer",
    "record-plan",
    "preflight",
    "shadow-tally",
    "models-ledger",
    "quick-run",
    "debate",  # issue 1720
    "sensitivity",  # issue 1720
)
PLAN_1_NAMES = ("intake", "finalize", "eval")
NOT_REGISTERED = (
    "from-relay",
    "reply-text",
    "shadow-pair",
    "shadow-record",
    "shadow-table",
)


def run(*args: str):
    return CliRunner().invoke(main, ["review", "decide", *args])


def test_there_are_sixteen_new_names():
    assert len(NEW_NAMES) == 16 == len(set(NEW_NAMES))
    assert [entry[0] for entry in _NEW_COMMANDS] == list(NEW_NAMES)


def test_help_lists_the_new_names_and_the_plan_1_names():
    out = run("--help")
    assert out.exit_code == 0, out.output
    listed = [
        line.split()[0]
        for line in out.output.split("Commands:")[1].splitlines()
        if line.strip()
    ]
    for name in (*NEW_NAMES, *PLAN_1_NAMES):
        assert name in listed, name


@pytest.mark.parametrize("name", NEW_NAMES)
def test_every_new_name_is_registered_on_the_group(name):
    assert name in decide_group.commands


@pytest.mark.parametrize("name", NEW_NAMES)
def test_a_name_that_still_prints_not_built_exits_1(name):
    out = run(name)
    if "not built" in out.output:
        assert out.exit_code == 1, out.output
        assert name in out.output


@pytest.mark.parametrize("name,module,func,summary", _NEW_COMMANDS)
def test_each_name_forwards_to_a_named_function_of_its_own_module(
    name, module, func, summary
):
    assert callable(getattr(importlib.import_module(module), func))
    assert summary and name in decide_group.commands


@pytest.mark.parametrize("name", NOT_REGISTERED)
def test_names_built_elsewhere_are_not_registered(name):
    """`from-relay` and `reply-text` are `asks decide build` and `reply-text` (issue 1623); the
    shadow commands live beside them under `asks decide`."""
    assert name not in decide_group.commands
