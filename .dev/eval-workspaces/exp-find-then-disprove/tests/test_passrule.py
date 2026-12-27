"""Lines 1 to 6 of the pass rule (`ftd/passrule.py`; SPEC.md sections 5.2 and 5.3), on made-up numbers."""

import pytest
from ftd.passrule import RULE, compute

PASSING = {
    "CA": 5, "CB": 8, "FA": 2, "FB": 2, "S": 0, "NS": 5, "E": 0,
    "TA": 1000, "TB": 1400, "L": 0, "standins_b": 0, "standin_missing": False,
}


def result(**changed):
    return compute({**PASSING, **changed}, RULE)


def met(line, **changed):
    (found,) = [entry for entry in result(**changed)["lines"] if entry["line"] == line]
    return found["met"]


def line_1(**changed):
    return met("1a", **changed) or met("1b", **changed)


def test_the_rule_numbers_and_a_passing_computation():
    assert RULE == {
        "catch_margin": 3, "false_block_floor": 2, "false_block_factor": 2, "security_miss_max": 0,
        "security_cases_min": 4, "token_num": 3, "token_den": 2, "left_out_max": 3, "dismissed_max": 0,
        "catches_min": 1, "standin_max": 3,
    }
    found = result()
    assert (found["met"], found["reason"]) == (True, None)
    assert [entry["line"] for entry in found["lines"]] == ["1a", "1b", "2", "3", "4", "5", "6"]
    assert found["lines"][0]["numbers"] == {"CA": 5, "CB": 8, "FA": 2, "FB": 2}


@pytest.mark.parametrize(
    "changed, expected",
    [
        ({"CB": 6}, False), ({"CB": 7}, False),  # 1 or 2 more, same false blocks
        ({"CB": 8, "FB": 3}, False),  # 3 more, one more false block
        ({"CB": 3, "FA": 6, "FB": 0}, False),  # fewer catches
        ({"FA": 0, "FB": 0}, True), ({"FA": 0, "FB": 1}, False), ({"FA": 0, "FB": 0, "CB": 5}, False),
        ({"CB": 5, "FA": 1, "FB": 0}, False),
        ({"CB": 5, "FA": 3, "FB": 1}, True), ({"CB": 5, "FA": 3, "FB": 2}, False),
        ({"CA": 13, "CB": 15, "FB": 2}, False), ({"CA": 13, "CB": 15, "FB": 1}, True),
    ],
)
def test_line_1_over_the_edge_rows_of_section_5_3(changed, expected):
    assert line_1(**changed) is expected


def test_a_study_that_caught_nothing_is_no_signal():
    found = result(CA=0, CB=0, FA=2, FB=0)
    assert met("1b", CA=0, CB=0, FA=2, FB=0)
    assert (found["met"], found["reason"]) == (False, "no signal")


def test_three_left_out_cases_pass_and_a_fourth_is_incomplete():
    assert result(L=3)["met"]
    assert result(L=4)["reason"] == "incomplete"


@pytest.mark.parametrize(
    "changed, expected",
    [({"TB": 1500}, True), ({"TB": 1501}, False), ({"TA": 0, "TB": 0}, False), ({"standins_b": 3}, True)],
)
def test_line_3_at_the_token_limit(changed, expected):
    assert met("3", **changed) is expected


@pytest.mark.parametrize("changed", [{"standins_b": 4}, {"standin_missing": True}])
def test_too_many_or_missing_stand_ins_are_incomplete(changed):
    assert not met("3", **changed)
    assert result(**changed)["reason"] == "incomplete"


@pytest.mark.parametrize(
    "changed, reason",
    [
        ({"E": 1}, "protection"),
        ({"NS": 3}, "incomplete"),
        ({"NS": 3, "L": 4}, "incomplete"),
        ({"S": 1}, "lines 2"),
        ({"S": 1, "NS": 3}, "lines 2"),
        ({"TB": 1600}, "lines 3"),
        ({"TB": 1600, "standins_b": 4}, "incomplete"),
        ({"TB": 1600, "standin_missing": True}, "incomplete"),
        ({"E": 1, "L": 4}, "lines 4, 5"),
        ({"CB": 5, "E": 1}, "lines 1, 5"),
    ],
)
def test_the_reason_of_a_failed_computation(changed, reason):
    found = result(**changed)
    assert (found["met"], found["reason"]) == (False, reason)
