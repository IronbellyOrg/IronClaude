"""``scripts/ci_selection.py lane``: the pytest words of one lane, behind ``make ci-lane`` (issue 1420)."""

from __future__ import annotations

import json
import shlex

import pytest
import yaml

SERIAL = "tests/cli/test_verify_sync_hooks.py"


def test_the_real_lanes_give_the_words_of_their_workflow_commands(cli, capsys):
    expected = {
        "swarm-imm": ["tests/swarm", "-m", "imm"],
        "swarm-inv": ["tests/swarm", "-m", "inv"],
        "lint-serial": [SERIAL],
    }
    for name, words in expected.items():
        assert cli.main(["lane", "--name", name]) == 0
        assert shlex.split(capsys.readouterr().out) == words


def test_a_shard_lane_gives_the_files_of_its_shard_and_the_serial_ignore(cli, capsys):
    count = cli.lanes.load_lanes()["shards"]
    for index in (0, count - 1):
        assert (
            cli.main(["partition", "--shards", str(count), "--index", str(index)]) == 0
        )
        files = capsys.readouterr().out.split()
        assert files == sorted(files) and len(files) > 1
        assert cli.main(["lane", "--name", f"shard-{index}"]) == 0
        assert shlex.split(capsys.readouterr().out) == [*files, f"--ignore={SERIAL}"]


def test_the_lane_names_of_the_real_table_are_the_shards_and_three_more(cli):
    count = cli.lanes.load_lanes()["shards"]
    assert cli.lanes.lane_names() == [
        *[f"shard-{i}" for i in range(count)],
        "swarm-imm",
        "swarm-inv",
        "lint-serial",
    ]


def test_a_shard_lane_without_an_assignment_is_an_error(cli):
    table = cli.lanes.load_lanes()
    with pytest.raises(ValueError, match="shard lane"):
        cli.lane_words(table, "shard-0")


def test_json_prints_the_words_as_a_list(cli, capsys):
    assert cli.main(["lane", "--name", "swarm-imm", "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == ["tests/swarm", "-m", "imm"]


def test_an_unknown_lane_exits_2_and_names_the_lanes(cli, capsys):
    assert cli.main(["lane", "--name", "nope"]) == 2
    assert ", ".join(cli.lanes.lane_names()) in capsys.readouterr().err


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
