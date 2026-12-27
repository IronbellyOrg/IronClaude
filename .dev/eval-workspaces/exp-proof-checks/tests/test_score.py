"""The scorer on made-up results."""

import common
import pytest

SHARED = common.load_rule(common.ROOT / "rules" / "shared.json")
MADE_UP = {"plants_caught_min": 10, "median_seconds_max": 300, "correct_repro_min": 8,
           "root_cause_lead_min": 1, "replacements_max": 2}
CHECKS = ("weaker_tests", "hook_replay", "fix_removed", "repro_first")
IDS = [f"guard.sh@c{n}" for n in range(10)]
GOOD = {"plants_caught": 10, "median_added_seconds": 300, "correct_repro_b": 8, "root_cause_a": 3,
        "root_cause_b": 4, "replacements": 0, "wrong_repro_b": 0}


@pytest.fixture
def score():
    import score

    return score


def rule_of(check):
    own = common.ROOT / "rules" / f"{check}.json"
    return {**MADE_UP, **SHARED, **(common.load_rule(own, ()) if own.is_file() else {})}


def row(case, state="ok", role="scored", seconds=1):
    return {"case": case, "state": state, "role": role, "seconds": seconds}


def places(real=3, false=0, unread=0):
    made = [{"id": f"n{n}", "case": IDS[n], "class": "new", "unread": False} for n in range(real)]
    made += [{"id": f"f{n}", "case": IDS[0], "class": "false_alarm", "unread": n < unread} for n in range(false)]
    return made


def result(score, check="weaker_tests", rows=None, locations=None, figures=None, **more):
    rows = [row("plant", role="control"), *map(row, IDS)] if rows is None else rows
    locations = places(3, 0) if locations is None else locations
    return score.score(check, rows, locations, IDS, rule_of(check), {**GOOD, **(figures or {})}, **more)


@pytest.mark.parametrize("check", CHECKS)
def test_all_three_words_print_every_line(score, check):
    good = result(score, check)
    bad = result(score, check, locations=places(0, 5), figures={"correct_repro_b": 0})
    short = result(score, check, rows=[])
    assert [r["verdict"] for r in (good, bad, short)] == ["PASS", "FAIL", "incomplete"]
    for made in (good, bad, short):
        text = score.report(made, check, rule_of(check))
        assert made["lines"] and all(line["name"] in text for line in made["lines"]) and made["verdict"] in text
        if check in ("weaker_tests", "hook_replay"):
            assert rule_of(check)["coverage"] in text and "at most 1 false alarm" in text


@pytest.mark.parametrize("false, total, verdict", [(1, 9, "FAIL"), (1, 10, "PASS"), (2, 19, "FAIL"),
                                                   (2, 20, "PASS"), (0, 0, "PASS")])
def test_the_false_alarm_limit(score, false, total, verdict):
    made = result(score, "weaker_tests", locations=[
        {"id": str(n), "case": IDS[n % 3], "class": "false_alarm" if n < false else "new", "unread": False}
        for n in range(total)])
    line = next(line for line in made["lines"] if line["name"] == "false alarms")
    assert line["ok"] == (verdict == "PASS")


def test_one_change_counts_once(score):
    ids = ["a.sh@c1", "b.sh@c1", "a.sh@c2"]
    locations = [{"id": str(n), "case": ids[n % 3], "class": "new", "unread": False} for n in range(9)]
    made = score.score("hook_replay", [row("x", role="control"), *map(row, ids)], locations, ids,
                       rule_of("hook_replay"))
    assert (made["lines"][0]["figure"], made["verdict"]) == (2, "FAIL")


def test_what_makes_a_result_incomplete(score):
    control = row("plant", role="control")
    broken = [row(i, "broken") for i in IDS[:2]]
    assert result(score, rows=[control, *broken, *map(row, IDS[2:])])["verdict"] == "incomplete"
    assert result(score, rows=[control, *broken, *map(row, IDS)])["verdict"] == "PASS"  # a later ok row counts
    assert result(score, rows=[*map(row, IDS)])["verdict"] == "incomplete"
    assert result(score, rows=[row("plant", "broken", "control"), *map(row, IDS)])["verdict"] == "incomplete"
    assert result(score, locations=places(3, 16, 2))["verdict"] == "incomplete"  # 2 unread of 19
    assert result(score, locations=places(3, 17, 2))["verdict"] != "incomplete"  # 2 of 20
    assert result(score, "repro_first", figures={"replacements": 3})["verdict"] == "incomplete"
    again = result(score, rows=[control, *map(row, IDS[1:])], rerun=True)
    assert (again["verdict"], again["label"]) == ("FAIL", "not shown") and "no row" in " ".join(again["notes"])


def test_check_two_stops_early_and_swaps_replaced_bugs(score):
    ran = [row("plant", role="control"), *map(row, IDS[:5])]
    assert result(score, "repro_first", rows=ran, figures={"wrong_repro_b": 3, "correct_repro_b": 2})["verdict"] == "FAIL"
    swapped = [row("plant", role="control"), *map(row, IDS[2:]), row("new1"), row("new2"),
               row(IDS[0], "broken"), row(IDS[1], "broken")]
    replaced = {"replaced": {IDS[0]: "new1", IDS[1]: "new2"}, "replacements": 2}
    assert result(score, "repro_first", rows=swapped, figures=replaced)["verdict"] == "PASS"


@pytest.mark.parametrize("check, locations, figures", [
    ("weaker_tests", places(2), {}), ("weaker_tests", places(3, 1), {}), ("fix_removed", None, {"plants_caught": 9}),
    ("fix_removed", None, {"median_added_seconds": 301}), ("repro_first", None, {"correct_repro_b": 7}),
    ("repro_first", None, {"root_cause_b": 3}),
])
def test_each_line_fails_on_its_own(score, check, locations, figures):
    made = result(score, check, locations=locations, figures=figures)
    assert made["verdict"] == "FAIL" and [line["ok"] for line in made["lines"]].count(False) == 1


@pytest.mark.parametrize("case, seconds, ok", [("launch-level-guard.sh@c", 200, True), ("guard.sh@c", 60, False),
                                               ("require-orca-worktree-agent.sh@c", 61, False)])
def test_the_time_line(score, case, seconds, ok):
    made = result(score, "hook_replay", rows=[row("x", role="control"), *map(row, IDS), row(case, seconds=seconds)])
    assert made["lines"][-1]["ok"] is ok


@pytest.mark.parametrize("check", CHECKS)
def test_a_missing_rule_value_stops(score, check):
    for name in score.REQUIRED[check]:
        rule = {key: value for key, value in rule_of(check).items() if key != name}
        with pytest.raises(ValueError, match=name):
            score.score(check, [], [], IDS, rule, GOOD)
    with pytest.raises(ValueError, match="plants_caught"):
        score.score("fix_removed", [], [], IDS, rule_of("fix_removed"), {})
