"""The page ``docs/developer-guide/test-suite-and-ci.md`` names each CI selection file and command by its real name (issue 1420)."""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
PAGE = (REPO / "docs" / "developer-guide" / "test-suite-and-ci.md").read_text(
    encoding="utf-8"
)
SECTION = PAGE.split("## CI selection, recording and trials", 1)[1]

# Paths the section names; each must exist in the checkout.
PATHS = (
    "scripts/ci_selection.py",
    "tests/conftest.py",
    "tests/ci_support/record.py",
    "tests/ci_support/lanes.py",
    "tests/ci_support/lanes.yaml",
    "tests/ci_support/ledger.yaml",
    "tests/ci_support/timings.json",
    "tests/cli/test_verify_sync_hooks.py",
    ".github/workflows/ci-trial.yml",
    "tests/ci_support/trials/S-01.txt",
    "tests/ci_support/trials/S-10.txt",
    "docs/developer-guide/branch-protection.md",
)
COMMANDS = (
    "pytest --ci-record DIR",
    "CI_LANE",
    "SerialOnlyError",
    "make ci-check",
    "make ci-lane LANE=<name>",
    "trials --verify",
    "timings --from DIR",
    "ci-record-shard-",
    "ci-record-swarm-imm",
    "ci-record-swarm-inv",
    "ci-record-lint-serial",
    "workflow_dispatch",
    "`baseline`",
    "overwrite: true",
    'gh workflow run "CI trial" --repo IronbellyOrg/IronClaude --ref <the proof head branch>',
)


def _subcommands() -> list[str]:
    spec = importlib.util.spec_from_file_location(
        "ci_selection_for_docs", REPO / "scripts" / "ci_selection.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    action = next(a for a in module.build_parser()._actions if a.dest == "command")
    return sorted(action.choices)


@pytest.mark.parametrize("path", PATHS)
def test_every_path_the_section_names_exists_and_is_named_in_it(path):
    assert path in SECTION or path in PAGE
    assert (REPO / path).exists(), path


@pytest.mark.parametrize("name", COMMANDS)
def test_every_command_and_name_is_in_the_section(name):
    assert name in SECTION, name


def test_every_subcommand_of_the_tool_is_described():
    for name in _subcommands():
        assert re.search(rf"scripts/ci_selection\.py {name}\b", SECTION), (
            f"the section does not describe `ci_selection.py {name}`"
        )


def test_every_ledger_action_and_the_lanes_are_named():
    for word in ("drop", "merge", "move", "reduce", "keep"):
        assert f"`{word}`" in SECTION, word
    for lane in ("big", "swarm-imm", "swarm-inv", "lint-serial"):
        assert f"`{lane}`" in SECTION, lane


def test_the_section_describes_the_job_graph_and_the_one_place_of_the_shard_count():
    for name in (
        "Plan the shards",
        "Test shard N of K",
        "Test on Python 3.10",
        "`shards` in `tests/ci_support/lanes.yaml`",
        "make ci-lane LANE=shard-<i>",
        "staging parity",
    ):
        assert name in SECTION, name


def test_the_section_quotes_the_owners_answers_and_states_the_four_rules():
    for quote in (
        '"9) yes - we also have the capacity to spin up more runners if needed"',
        '"everything approved except 10 - hold until 80%"',
    ):
        assert quote in SECTION, quote
    for rule in (
        "at least three runs before and at least three after",
        "The total wait until every required result is in is also part",
        "only the owner approves a row that drops, merges, moves or reduces a test",
        "No test moves to a later lane without the owner's own yes",
    ):
        assert rule in SECTION, rule
    assert "five times target is not claimed as a result" in SECTION


def test_no_page_text_calls_the_split_graph_a_draft_or_not_wired():
    for text in (
        PAGE,
        (REPO / ".github" / "workflows" / "README.md").read_text(encoding="utf-8"),
    ):
        assert "reading-a-test" not in text
        assert "not wired" not in text
        assert "ci-record-big" not in text


def test_the_makefile_has_the_two_targets_the_section_describes():
    makefile = (REPO / "Makefile").read_text(encoding="utf-8")
    assert re.search(r"^ci-check:", makefile, re.M)
    assert re.search(r"^ci-lane:", makefile, re.M)
