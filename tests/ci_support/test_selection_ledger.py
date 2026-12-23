"""``scripts/ci_selection.py ledger`` (issue 1420, Task 8)."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "ci_selection.py"
NA = "not applicable (keep)"
SAVED = {
    "measured_worker_seconds": 12.5,
    "run_links": ["https://github.com/example/actions/runs/1"],
}


def _row(action: str) -> dict:
    base = {
        "node_ids": ["tests/a/test_x.py::test_one"],
        "action": action,
        "strategy": "S-05",
        "implementer": "someone",
        "reviewer": "someone else",
        "approval_link": "https://github.com/example/pull/1",
        "triggers_affected": ["push"],
    }
    if action == "keep":
        return {
            **base,
            "destination": ["big", "swarm-imm"],
            "keep_reason_and_end": "both lanes need it until the later split lands",
            "protection_lost": NA,
            "why_roi_too_low": NA,
            "revert_path": NA,
            "approver": "pending: reviewer of this pull request",
        }
    destination = (
        {"lane": "nightly", "trigger": "scheduled"}
        if action == "move"
        else "tests/a/test_y.py::test_two"
    )
    return {
        **base,
        "destination": destination,
        "time_saved": SAVED,
        "protection_lost": "none that another test does not cover",
        "why_roi_too_low": "seconds saved far exceed the risk",
        "still_covered_by": ["tests/a/test_y.py::test_two"],
        "revert_path": "git revert the pull request",
        "approver": "owner: a name, 2026-12-23",
    }


@pytest.mark.parametrize("action", ["drop", "merge", "move", "reduce", "keep"])
def test_a_valid_sample_of_each_action_has_no_problem(cli, action):
    assert cli.validate_rows([_row(action)]) == []


def test_the_empty_ledger_and_a_comment_only_file_are_valid(cli, tmp_path):
    assert cli.validate_rows([]) == []
    comment_only = tmp_path / "ledger.yaml"
    comment_only.write_text("# only a comment\n", encoding="utf-8")
    assert cli.load_ledger(comment_only) == []
    empty_list = tmp_path / "empty.yaml"
    empty_list.write_text("[]\n", encoding="utf-8")
    assert cli.load_ledger(empty_list) == []
    assert isinstance(cli.load_ledger(), list)  # the shipped ledger


def test_unknown_action_is_named(cli):
    row = _row("drop")
    row["action"] = "vanish"
    assert any(
        "row 1" in p and "action 'vanish' is unknown" in p
        for p in cli.validate_rows([row])
    )


@pytest.mark.parametrize("field", ["keep_reason_and_end", "destination", "approver"])
def test_a_keep_row_without_its_required_field_is_rejected(cli, field):
    row = _row("keep")
    del row[field]
    problems = cli.validate_rows([row])
    assert any(field in p and "row 1" in p for p in problems)


@pytest.mark.parametrize("field", ["protection_lost", "why_roi_too_low", "revert_path"])
def test_a_keep_row_needs_the_literal_not_applicable(cli, field):
    row = _row("keep")
    row[field] = "something else"
    assert any(field in p and NA in p for p in cli.validate_rows([row]))


@pytest.mark.parametrize("action", ["drop", "merge", "move", "reduce"])
@pytest.mark.parametrize(
    "approver",
    [
        "COORD-IronClaude, 2026-12-23",
        "pending: owner",
        "pending: reviewer of this pull request",
        "some-worker",
        "owner: ",
        "owner: 2026-12-23",
        "owner: a name",
        "owner: a name 2026-12-23",
        "owner: a name, 2026-12-23 pending",
        "owner: a name, 2026-99-99",
        "owner: a name, 2026-02-30",
        5,
    ],
)
def test_only_an_owner_approver_counts_on_a_row_that_changes_a_test(
    cli, action, approver
):
    row = _row(action)
    row["approver"] = approver
    problems = cli.validate_rows([row])
    assert any("row 1" in p and "only the owner approves" in p for p in problems)


def test_a_coordinator_approver_counts_on_a_keep_row(cli):
    row = _row("keep")
    row["approver"] = "COORD-IronClaude, 2026-12-23"
    assert cli.validate_rows([row]) == []


@pytest.mark.parametrize("action", ["drop", "merge", "move", "reduce"])
@pytest.mark.parametrize(
    "field",
    [
        "protection_lost",
        "why_roi_too_low",
        "still_covered_by",
        "revert_path",
        "approver",
    ],
)
def test_a_non_keep_row_missing_a_required_field_is_rejected(cli, action, field):
    row = _row(action)
    del row[field]
    assert any(field in p and "row 1" in p for p in cli.validate_rows([row]))


@pytest.mark.parametrize("action", ["drop", "merge", "move", "reduce"])
def test_a_row_that_removes_a_test_must_state_time_saved_with_run_links(cli, action):
    for broken in (
        None,
        {"measured_worker_seconds": 3},
        {"run_links": ["x"]},
        {"measured_worker_seconds": 3, "run_links": []},
    ):
        row = _row(action)
        if broken is None:
            del row["time_saved"]
        else:
            row["time_saved"] = broken
        assert any("time_saved" in p for p in cli.validate_rows([row])), broken


def test_a_move_must_name_a_lane_and_a_later_trigger(cli):
    row = _row("move")
    row["destination"] = {"lane": "nightly", "trigger": "per-push"}
    assert any("destination of a move" in p for p in cli.validate_rows([row]))


def _run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        timeout=120,
    )


def test_the_command_exits_zero_on_the_shipped_ledger_and_one_naming_the_problem(
    tmp_path,
):
    ok = _run("ledger", "--validate")
    assert ok.returncode == 0 and "ledger ok:" in ok.stdout
    empty = tmp_path / "empty.yaml"
    empty.write_text("# only a comment\n[]\n", encoding="utf-8")
    assert (
        "ledger ok: 0 row(s)"
        in _run("ledger", "--validate", "--file", str(empty)).stdout
    )
    bad_row = _row("drop")
    del bad_row["why_roi_too_low"]
    bad = tmp_path / "bad.yaml"
    bad.write_text(yaml.safe_dump([bad_row]), encoding="utf-8")
    result = _run("ledger", "--validate", "--file", str(bad))
    assert result.returncode == 1
    assert "row 1" in result.stdout and "why_roi_too_low" in result.stdout
    as_json = json.loads(
        _run("ledger", "--validate", "--json", "--file", str(bad)).stdout
    )
    assert as_json["problems"] and as_json["rows"] == 1


def test_the_command_exits_zero_on_a_file_with_a_valid_sample_of_each_of_the_five_actions(
    tmp_path,
):
    path = tmp_path / "all-five.yaml"
    path.write_text(
        yaml.safe_dump([_row(a) for a in ("drop", "merge", "move", "reduce", "keep")]),
        encoding="utf-8",
    )
    result = _run("ledger", "--validate", "--file", str(path))
    assert result.returncode == 0 and "ledger ok: 5 row(s)" in result.stdout


def test_markdown_prints_one_table_row_per_ledger_row(tmp_path):
    path = tmp_path / "ledger.yaml"
    path.write_text(yaml.safe_dump([_row("drop"), _row("keep")]), encoding="utf-8")
    lines = _run("ledger", "--markdown", "--file", str(path)).stdout.splitlines()
    assert lines[0].startswith("| action |")
    assert len(lines) == 4
    assert "| drop |" in lines[2] and "| keep |" in lines[3]


def test_an_unreadable_ledger_is_exit_two(tmp_path):
    bad = tmp_path / "bad.yaml"
    bad.write_text("key: value\n", encoding="utf-8")  # a mapping, not a list
    assert _run("ledger", "--validate", "--file", str(bad)).returncode == 2
    assert (
        _run(
            "ledger", "--validate", "--file", str(tmp_path / "missing.yaml")
        ).returncode
        == 2
    )
