"""Consensus and average aggregation of grader verdicts (issue 1438, Task 3)."""

import itertools
import json
import re
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.review.grader import MODES, GraderError, aggregate
from superclaude.cli.review.panel_cmd import aggregate_cmd

MODULE = Path(__file__).resolve().parents[2] / "src/superclaude/cli/review/grader.py"


def seats(*rows):
    """Seats s1..sN, each a mapping of claim c1..cK to a boolean."""
    return {
        f"s{i}": {f"c{j}": v for j, v in enumerate(row, 1)}
        for i, row in enumerate(rows, 1)
    }


def verdicts(result):
    return {cid: r.verdict for cid, r in result.items()}


@pytest.mark.parametrize("mode", MODES)
def test_one_seat_returns_its_own_verdict(mode):
    assert verdicts(aggregate(seats((True, False)), mode)) == {
        "c1": True,
        "c2": False,
    }


@pytest.mark.parametrize(
    "mode,expected",
    [
        ("majority", {"c1": True, "c2": False, "c3": None, "c4": None}),
        ("unanimous", {"c1": True, "c2": False, "c3": None, "c4": None}),
        ("average", {"c1": True, "c2": False, "c3": None, "c4": None}),
    ],
)
def test_two_seats_split_is_a_tie(mode, expected):
    two = seats((True, False, True, False), (True, False, False, True))
    assert verdicts(aggregate(two, mode)) == expected


@pytest.mark.parametrize(
    "mode,expected",
    [
        ("majority", {"c1": True, "c2": True, "c3": False, "c4": False}),
        ("unanimous", {"c1": True, "c2": None, "c3": None, "c4": False}),
        ("average", {"c1": True, "c2": True, "c3": False, "c4": False}),
    ],
)
def test_three_seats(mode, expected):
    three = seats(
        (True, True, False, False),
        (True, True, True, False),
        (True, False, False, False),
    )
    assert verdicts(aggregate(three, mode)) == expected


def test_score_and_votes_are_the_blocking_share():
    result = aggregate(seats((True,), (True,), (False,)), "majority")
    assert result["c1"].score == pytest.approx(2 / 3)
    assert result["c1"].votes == (2, 1)
    assert result["c1"].verdict is True


@pytest.mark.parametrize("mode", MODES)
def test_result_does_not_depend_on_seat_order(mode):
    base = seats((True, False, True), (False, False, True), (True, True, False))
    names = list(base)
    expected = aggregate(base, mode)
    for order in itertools.permutations(names):
        assert aggregate({n: base[n] for n in order}, mode) == expected


@pytest.mark.parametrize("mode", MODES)
def test_is_deterministic(mode):
    one = seats((True, False), (False, False))
    assert aggregate(one, mode) == aggregate(one, mode)


def test_claim_ids_come_back_in_sorted_order():
    swapped = {"s1": {"b": True, "a": False}}
    assert list(aggregate(swapped, "majority")) == ["a", "b"]


def test_unknown_mode_is_refused():
    with pytest.raises(GraderError, match="unknown mode"):
        aggregate(seats((True,)), "median")


def test_no_seats_is_refused():
    with pytest.raises(GraderError, match="no seats"):
        aggregate({}, "majority")


def test_seats_with_different_claim_ids_are_refused():
    with pytest.raises(GraderError, match="same claim ids"):
        aggregate({"s1": {"a": True}, "s2": {"b": True}}, "majority")
    with pytest.raises(GraderError, match="same claim ids"):
        aggregate({"s1": {"a": True, "b": True}, "s2": {"a": True}}, "majority")


def test_a_non_boolean_verdict_is_refused():
    with pytest.raises(GraderError, match="not a boolean"):
        aggregate({"s1": {"a": 1}}, "majority")


def test_the_command_keeps_every_seat_when_a_file_name_looks_generated(tmp_path):
    (tmp_path / "other").mkdir()
    files = [
        (tmp_path / "a.json", True),
        (tmp_path / "a-3.json", True),
        (tmp_path / "other" / "a.json", False),
    ]
    for path, verdict in files:
        path.write_text(json.dumps({"c": verdict}), encoding="utf-8")
    out = CliRunner().invoke(
        aggregate_cmd, ["--mode", "majority", *[str(p) for p, _ in files]]
    )
    assert out.exit_code == 0
    result = json.loads(out.output)
    assert len(result["seats"]) == 3
    assert result["claims"]["c"]["verdict"] is True


def test_module_does_not_import_the_decide_package():
    text = MODULE.read_text(encoding="utf-8")
    assert not re.search(
        r"^\s*(from|import)\s+superclaude\.cli\.review\.decide", text, re.M
    )


@pytest.mark.parametrize("value", [["c1"], 3, "c1"])
def test_aggregate_refuses_a_seat_file_that_is_not_an_object(tmp_path, value):
    good, odd = tmp_path / "good.json", tmp_path / "odd.json"
    good.write_text(json.dumps({"c1": True}))
    odd.write_text(json.dumps(value))
    out = CliRunner().invoke(aggregate_cmd, ["--mode", "majority", str(good), str(odd)])
    assert out.exit_code == 1 and "GraderError: seat odd" in out.output, out.output
