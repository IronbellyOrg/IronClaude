"""``scripts/ci_selection.py lane``: the pytest words of one lane, behind ``make ci-lane`` (issue 1420)."""

from __future__ import annotations

import json
import shlex

import pytest
import yaml

SERIAL = "tests/cli/test_verify_sync_hooks.py"


def test_the_four_lanes_give_the_words_of_their_workflow_commands(cli, capsys):
    expected = {
        "big": ["tests", f"--ignore={SERIAL}"],
        "swarm-imm": ["tests/swarm", "-m", "imm"],
        "swarm-inv": ["tests/swarm", "-m", "inv"],
        "lint-serial": [SERIAL],
    }
    for name, words in expected.items():
        assert cli.main(["lane", "--name", name]) == 0
        assert shlex.split(capsys.readouterr().out) == words


def test_json_prints_the_words_as_a_list(cli, capsys):
    assert cli.main(["lane", "--name", "swarm-imm", "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == ["tests/swarm", "-m", "imm"]


def test_an_unknown_lane_exits_2_and_names_the_lanes(cli, capsys):
    assert cli.main(["lane", "--name", "nope"]) == 2
    assert "big, swarm-imm, swarm-inv, lint-serial" in capsys.readouterr().err


def table(tmp_path, selection):
    path = tmp_path / "lanes.yaml"
    path.write_text(
        yaml.safe_dump(
            {
                "exclusions": [{"path": SERIAL, "kind": "serial-only"}],
                "shards": None,
                "lanes": [
                    {
                        "name": "x",
                        "trigger": "per-push",
                        "runs_on_event": ["push"],
                        "selection": selection,
                        "artifact": "ci-record-x",
                        "approved_assignment": [],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    return str(path)


@pytest.mark.parametrize("selection", [{}, {"paths": []}, {"marker_expression": "imm"}])
def test_a_lane_that_selects_no_path_exits_1_because_pytest_would_run_everything(
    cli, capsys, tmp_path, selection
):
    assert cli.main(["lane", "--name", "x", "--lanes", table(tmp_path, selection)]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""  # no command is printed, so nothing can run
    assert "whole suite" in captured.err
    assert cli.lane_words(cli.lanes.load_lanes(table(tmp_path, selection)), "x") is None


def test_a_marker_expression_with_spaces_stays_one_word(cli, capsys, tmp_path):
    lanes_file = table(
        tmp_path, {"paths": ["tests/a"], "marker_expression": "imm and not slow"}
    )
    assert cli.main(["lane", "--name", "x", "--lanes", lanes_file]) == 0
    assert shlex.split(capsys.readouterr().out) == ["tests/a", "-m", "imm and not slow"]
