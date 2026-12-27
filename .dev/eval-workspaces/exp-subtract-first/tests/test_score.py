"""Tests of score.py and of the commands score, report and chances. Every result line here is made up."""

import json
import random
import re

import cases as past
import freeze
import pytest
import run
import score

SCENARIOS = {"accept": 0.75, "better_cut": 0.3, "cut_spread": 0.35, "better_tokens": 0.95, "token_spread": 0.2,
             "link": 0.5}
PLAN = {"allowance": 1, "size_over": "both-accepted", "planned_pairs": 24, "scenarios": SCENARIOS,
        "no_product_change": {"scored": 3, "pilot": 1}, "differences": ["first difference", "second difference"]}
CASES = {"scored": [f"P{i:02}/T1" for i in range(12)], "pilot": ["Q1/T1", "Q2/T1"],
         "reserve": ["R1/T1", "R2/T1", "R3/T1"], "replaced": []}


def line(case, side, repeat=1, accepted=True, total=10, tokens=100, **more):
    return {"case": case, "side": side, "repeat": repeat, "state": "valid", "reason": "", "accepted": accepted,
            "added": {"total": total, "code": total, "tests": 0}, "seconds": 1.5,
            "tokens": {"input": tokens, "cache_write": 0, "cache_read": 0, "output": 0}, **more}


def broken(case, side, repeat=1, reason="service error", **more):
    return {"case": case, "side": side, "repeat": repeat, "state": "broken", "reason": reason, **more}


def pair(i, a=True, b=True, at=10, bt=5, atok=100, btok=100):
    """Both valid lines of planned pair number `i` (0 to 23); by default both accepted and a win for B."""
    case, repeat = CASES["scored"][i // 2], i % 2 + 1
    return [line(case, "A", repeat, a, at, atok), line(case, "B", repeat, b, bt, btok)]


def pairs_of(count, start=0, **how):
    return [x for i in range(start, start + count) for x in pair(i, **how)]


def plan_file(folder, values=PLAN, text=None):
    path = folder / "PLAN.md"
    path.write_text(text if text is not None else "# Plan\n\nnot frozen\n\n```json\n" + json.dumps(values) + "\n```\n")
    return path


def without(values, key):
    return {k: v for k, v in values.items() if k != key}


def test_plan_values_returns_the_object_of_the_json_block(tmp_path):
    assert score.plan_values(plan_file(tmp_path)) == PLAN


@pytest.mark.parametrize(("values", "key"), [
    ({**PLAN, "allowance": 2}, "allowance"),
    ({**PLAN, "allowance": True}, "allowance"),
    (without(PLAN, "allowance"), "allowance"),
    ({**PLAN, "size_over": "all pairs"}, "size_over"),
    ({**PLAN, "planned_pairs": 0}, "planned_pairs"),
    ({**PLAN, "planned_pairs": 23}, "planned_pairs"),
    ({**PLAN, "scenarios": without(SCENARIOS, "link")}, "scenarios.link"),
    ({**PLAN, "scenarios": {**SCENARIOS, "cut_spread": float("inf")}}, "scenarios.cut_spread"),
    ({**PLAN, "scenarios": {**SCENARIOS, "better_cut": float("-inf")}}, "scenarios.better_cut"),
    (without(PLAN, "no_product_change"), "no_product_change"),
    ({**PLAN, "no_product_change": {"scored": 3, "pilot": -1}}, "no_product_change"),
    (without(PLAN, "differences"), "differences"),
    ({**PLAN, "differences": []}, "differences"),
    ({**PLAN, "differences": ["one", ""]}, "differences"),
])
def test_plan_values_names_the_missing_or_wrong_key(tmp_path, values, key):
    with pytest.raises(ValueError, match=key):
        score.plan_values(plan_file(tmp_path, values))


@pytest.mark.parametrize("text", ["# Plan\n\nno block here\n", "```json\n[1, 2]\n```\n", "```json\n{not json\n```\n"])
def test_plan_values_refuses_a_file_without_a_json_object_block(tmp_path, text):
    with pytest.raises(ValueError, match="json"):
        score.plan_values(plan_file(tmp_path, text=text))


def replaced(*entries, **more):
    return {**CASES, "replaced": [{"case": c, "by": b, "reason": "tests cannot run"} for c, b in entries], **more}


def test_planned_cases_without_a_replacement_are_the_scored_list():
    assert score.planned_cases(CASES) == CASES["scored"]


def test_planned_cases_swap_a_case_for_its_reserve_at_the_same_place():
    got = score.planned_cases(replaced(("P03/T1", "R1/T1")))
    assert got[3] == "R1/T1" and got[:3] + got[4:] == CASES["scored"][:3] + CASES["scored"][4:]


def test_planned_cases_follow_a_chain_to_its_end():
    assert score.planned_cases(replaced(("P03/T1", "R1/T1"), ("R1/T1", "R2/T1")))[3] == "R2/T1"


def test_planned_cases_ignore_an_entry_for_a_pilot_case():
    assert score.planned_cases(replaced(("Q1/T1", "R1/T1"))) == CASES["scored"]


@pytest.mark.parametrize("cases", [
    {**CASES, "scored": [*CASES["scored"][:11], "P00/T1"]},  # a case named twice in scored
    {**CASES, "replaced": [{"case": "P03/T1", "by": "R1/T1"}]},  # no reason
    replaced(("Z9/T1", "R1/T1")),  # the case is not planned
    replaced(("P03/T1", "R1/T1"), ("P03/T1", "R2/T1")),  # the same case replaced twice
    replaced(("P03/T1", "Z9/T1")),  # by is not a reserve
    replaced(("P03/T1", "P04/T1"), reserve=[*CASES["reserve"], "P04/T1"]),  # by is already a scored case
    replaced(("P03/T1", "R1/T1"), ("P04/T1", "R1/T1")),  # one reserve used twice
])
def test_planned_cases_refuse_a_wrong_case_file(cases):
    with pytest.raises(ValueError):
        score.planned_cases(cases)


@pytest.mark.parametrize("cases", [  # valid JSON whose lists are no lists, or hold something that is no text
    {**CASES, "scored": None},
    {**CASES, "pilot": 5},
    {**CASES, "scored": [["P00/T1"], *CASES["scored"][1:]]},
    {**CASES, "replaced": None},
    {**CASES, "scored": [True, *CASES["scored"][1:]]},
    {**CASES, "scored": [0, *CASES["scored"][1:]]},  # a number beside texts cannot be sorted with them
    replaced(("P03/T1", "R1/T1"), reserve=7),
])
def test_planned_cases_refuse_a_list_that_is_no_list_of_case_names(cases):
    with pytest.raises(ValueError, match="is not a list"):
        score.planned_cases(cases)


def test_planned_cases_give_the_pilot_list_after_a_chain():
    got = score.planned_cases(replaced(("Q2/T1", "R1/T1"), ("R1/T1", "R3/T1")), pilot=True)
    assert got == ["Q1/T1", "R3/T1"]


@pytest.mark.parametrize("cases", [
    replaced(("Q1/T1", "R1/T1"), ("P03/T1", "R1/T1")),  # one reserve for a pilot case and then a scored case
    replaced(("P03/T1", "Q1/T1"), reserve=[*CASES["reserve"], "Q1/T1"]),  # by is a pilot case
])
def test_planned_cases_refuse_a_reserve_used_across_the_two_lists(cases):
    with pytest.raises(ValueError):
        score.planned_cases(cases, pilot=True)


def test_pairs_refuse_a_plan_whose_pair_count_is_not_twice_the_cases():
    with pytest.raises(ValueError, match="planned_pairs"):
        score.pairs([], {**PLAN, "planned_pairs": 22}, CASES)


def test_pairs_sort_lines_into_complete_half_and_waiting():
    lines = [*pair(0), line("P01/T1", "A"), broken("P02/T1", "B"), line("P02/T1", "B"), broken("P03/T1", "A")]
    got = score.pairs(lines, PLAN, CASES)
    assert [(p["case"], p["repeat"]) for p in got["complete"]] == [("P00/T1", 1)]
    assert got["complete"][0]["A"] is lines[0] and got["complete"][0]["B"] is lines[1]
    # only its A line: half, neither complete nor left out, still open
    assert got["half"][0] == {"case": "P01/T1", "repeat": 1, "A": lines[2]}
    assert got["left_out"] == [] and got["open"] == 23
    # one broken line and then a valid line: the side is in, and the broken line is listed
    assert got["half"][1] == {"case": "P02/T1", "repeat": 1, "B": lines[4]}
    assert {"case": "P02/T1", "side": "B", "repeat": 1, "reason": "service error"} in got["broken"]
    # one broken line only: not yet in
    assert all(p["case"] != "P03/T1" for p in got["half"] + got["complete"]) and len(got["broken"]) == 2


def test_pairs_leave_a_pair_out_when_a_side_broke_twice():
    kept = line("P00/T1", "A")
    lines = [kept, broken("P00/T1", "B", reason="first"), broken("P00/T1", "B", reason="second")]
    got = score.pairs(lines, PLAN, CASES)
    assert got["left_out"] == [{"case": "P00/T1", "repeat": 1, "sides": ["B"], "reason": ["first", "second"],
                                "kept": kept}]
    assert got["complete"] == [] and got["half"] == [] and got["open"] == 23


def test_pairs_keep_a_pair_left_out_when_a_valid_line_comes_late():
    late = line("P00/T1", "B")
    got = score.pairs([line("P00/T1", "A"), broken("P00/T1", "B"), broken("P00/T1", "B"), late], PLAN, CASES)
    assert len(got["left_out"]) == 1 and got["late"] == [late] and got["complete"] == []


def test_pairs_name_both_sides_when_both_broke_twice():
    lines = [broken("P00/T1", side) for side in "AABB"]
    got = score.pairs(lines, PLAN, CASES)["left_out"]
    assert len(got) == 1 and got[0]["sides"] == ["A", "B"] and got[0]["kept"] is None


@pytest.mark.parametrize("second", [broken("P00/T1", "A"), line("P00/T1", "A")])
def test_pairs_refuse_a_further_line_after_the_valid_line_of_a_side(second):
    with pytest.raises(ValueError, match="after"):
        score.pairs([line("P00/T1", "A"), second], PLAN, CASES)


def test_pairs_drop_superseded_lines_before_any_check():
    kept = [*pair(0), line("P01/T1", "A", superseded=False)]  # false is the same as no such field
    old = [{"superseded": True, "case": "not planned", "side": "C", "tokens": "many"},
           line("P00/T1", "A", superseded=True)]
    got = score.pairs([*kept[:2], *old, kept[2]], PLAN, CASES)
    assert got == score.pairs(kept, PLAN, CASES)
    assert len(got["complete"]) == 1 and got["half"] == [{"case": "P01/T1", "repeat": 1, "A": kept[2]}]


@pytest.mark.parametrize("value", ["true", 1])
def test_pairs_refuse_a_superseded_mark_that_is_not_true_or_false(value):
    with pytest.raises(ValueError, match="superseded"):
        score.pairs([line("P00/T1", "A", superseded=value)], PLAN, CASES)


def changed(kind="valid", **fields):
    """One valid or broken line of P00/T1 with top-level fields replaced; a value of ... removes the field."""
    base = line("P00/T1", "A") if kind == "valid" else broken("P00/T1", "A")
    return {k: v for k, v in {**base, **fields}.items() if v is not ...}


def part(name, **fields):
    """The `added` or `tokens` object of a valid line with fields replaced; a value of ... removes the field."""
    return {k: v for k, v in {**line("P00/T1", "A")[name], **fields}.items() if v is not ...}


@pytest.mark.parametrize("bad", [
    changed(case=...),
    changed(case="Q1/T1"),  # a pilot case of the case file
    changed(side="C"),
    changed(repeat=3), changed(repeat=True), changed(repeat=1.0), changed(repeat="1"),
    changed(state="done"),
    changed(accepted="false"), changed(accepted=1),
    changed(added=part("added", code=...)), changed(added=part("added", tests=...)),
    changed(tokens=part("tokens", output=...)),
    changed(seconds=...),
    changed(added=part("added", total=-1)),
    changed(seconds=-0.5),
    changed("broken", tokens={"input": -1}),
    changed(reason=...),
    changed("broken", reason=None),
])
def test_pairs_refuse_a_line_with_a_missing_or_wrong_field(bad):
    with pytest.raises(ValueError):
        score.pairs([bad], PLAN, CASES)


@pytest.mark.parametrize("extra", [
    [line("P11/T1", "A", 3), line("P11/T1", "B", 3)],  # a pair of repeat 3
    [line("Z9/T1", "A"), line("Z9/T1", "B")],  # a pair of a case that is not planned
])
def test_pairs_never_count_an_added_pair_towards_the_24(extra):
    with pytest.raises(ValueError):
        score.pairs([*pairs_of(23), *extra], PLAN, CASES)


def rule(lines, **values):
    return score.pass_rule(lines, {**PLAN, **values}, CASES)


def can(lines):
    return score.reachable(lines, PLAN, CASES)


def out(i, side="B"):
    """Two broken lines of one side of planned pair number `i`: the pair is left out."""
    case, repeat = CASES["scored"][i // 2], i % 2 + 1
    return [broken(case, side, repeat), broken(case, side, repeat)]


def sized(*sizes):
    """One both-accepted pair per (lines added by A, lines added by B)."""
    return [x for i, (a, b) in enumerate(sizes) for x in pair(i, at=a, bt=b)]


def spent(a_tokens, b_tokens):
    return [x for i, (a, b) in enumerate(zip(a_tokens, b_tokens, strict=True)) for x in pair(i, atok=a, btok=b)]


@pytest.mark.parametrize(("n", "wins", "met"), [(10, 8, True), (10, 7, False), (24, 17, True), (24, 16, False),
                                                (9, 9, False)])
def test_size_line_needs_ten_pairs_and_seventeen_wins_in_twenty_four(n, wins, met):
    got = rule(pairs_of(wins) + pairs_of(n - wins, wins, bt=10))
    assert (got["n"], got["w"], got["lines"]["size"]["met"]) == (n, wins, met)


def test_a_pair_where_only_b_is_accepted_is_listed_and_is_never_a_win():
    got = rule(pair(0, a=False, bt=1) + pairs_of(3, 1))
    assert got["b_only"] == [{"case": "P00/T1", "repeat": 1}]
    assert (got["n"], got["w"], got["accepted"]) == (3, 3, {"A": 3, "B": 4})


@pytest.mark.parametrize(("sizes", "met"), [
    ([(5, 4)] * 24, True),  # a median of exactly one fifth
    ([(1000, 801)] * 24, False),
    ([(0, 0)] * 13 + [(10, 5)] * 11, False),  # a pair with A at zero counts as 0
    ([(10, 10), (10, 9), (10, 7), (10, 5)], True),  # middle cuts 1/10 and 3/10: the mean is exactly 1/5
    ([(100, 100), (100, 90), (100, 71), (100, 50)], False),  # middle cuts 1/10 and 29/100: the mean is 39/200
])
def test_line_cut_line_takes_the_exact_median(sizes, met):
    assert rule(sized(*sizes))["lines"]["line_cut"]["met"] is met


@pytest.mark.parametrize(("a_tokens", "b_tokens", "met"), [
    ([100] * 4, [100] * 4, True),
    ([100] * 3, [100, 101, 101], False),  # the median of B is one token higher
    ([101] * 4, [1, 100, 103, 500], False),  # middle sums 100 and 103: the median of B is 101.5
])
def test_token_line_compares_the_two_medians(a_tokens, b_tokens, met):
    assert rule(spent(a_tokens, b_tokens))["lines"]["tokens"]["met"] is met


@pytest.mark.parametrize(("allowance", "behind", "met"), [(1, 1, True), (1, 2, False), (0, 1, False), (0, 0, True)])
def test_acceptance_line_allows_the_planned_number_of_pairs(allowance, behind, met):
    got = rule(pairs_of(24 - behind) + pairs_of(behind, 24 - behind, b=False), allowance=allowance)
    assert got["open"] == 0 and got["accepted"] == {"A": 24, "B": 24 - behind}
    assert got["lines"]["acceptance"]["met"] is met


def test_a_left_out_pair_counts_on_neither_side():
    got = rule([line("P00/T1", "A"), *out(0), *pairs_of(2, 1)])
    assert got["accepted"] == {"A": 2, "B": 2} and got["left_out"] == 1


def test_more_than_three_left_out_pairs_give_no_verdict():
    lines = [x for i in range(4) for x in out(i)] + pairs_of(8, 4, bt=10)
    assert rule(lines)["verdict"] == "incomplete" and can(lines) is True
    three = [x for i in range(3) for x in out(i)] + pairs_of(21, 3)
    assert rule(three)["verdict"] in ("PASS", "FAIL") and rule(three)["left_out"] == 3


def test_a_valid_line_after_two_broken_ones_never_becomes_a_win():
    late = [line("P11/T1", "A", 2), *out(23), line("P11/T1", "B", 2, total=1)]
    got = rule(pairs_of(16) + pairs_of(7, 16, bt=10) + late)
    assert (got["n"], got["w"], got["left_out"], got["verdict"]) == (23, 16, 1, "FAIL")
    assert got["lines"]["size"]["met"] is False and "384 against 391" in got["lines"]["size"]["number"]


def test_no_pass_before_every_planned_pair_is_in():
    assert rule(pairs_of(24))["verdict"] == "PASS"
    assert all(rule(pairs_of(k))["verdict"] != "PASS" for k in range(24))


def test_stop_when_the_share_is_out_of_reach_and_not_one_pair_earlier():
    seven, eight = pairs_of(7, bt=10), pairs_of(8, bt=10)
    assert can(seven) is True and rule(seven)["verdict"] == "incomplete"
    assert can(eight) is False and rule(eight)["verdict"] == "FAIL"
    assert set(rule(eight)["lines"]) == {"acceptance", "size", "line_cut", "tokens"}


def test_stop_when_ten_both_accepted_pairs_are_out_of_reach():
    assert can(pairs_of(14, a=False, b=False)) is True and can(pairs_of(15, a=False, b=False)) is False


def test_stop_counts_a_left_out_pair_as_gone():
    assert can(out(0) + pairs_of(6, 1, bt=10)) is True and can(out(0) + pairs_of(7, 1, bt=10)) is False


def test_stop_reads_the_finished_side_of_a_half_run_pair():
    seven, half = pairs_of(7, bt=10), [broken("P04/T1", "B")]
    assert can(seven + [line("P04/T1", "A", accepted=False), *half]) is False
    assert can(seven + [line("P04/T1", "A"), *half]) is True


def test_stop_knows_a_half_run_pair_with_nothing_added_by_a_cannot_win():
    nothing = [line("P07/T1", "A", total=0)]
    assert can(pairs_of(7, bt=10) + nothing) is False
    assert can(pairs_of(14, a=False, b=False) + nothing) is True


@pytest.mark.parametrize("lines", [[], pairs_of(2, a=False)])
def test_every_pass_line_has_its_number_also_without_a_both_accepted_pair(lines):
    got = rule(lines)["lines"]
    assert all(type(got[name]["met"]) is bool and got[name]["number"] for name in ("acceptance", "size", "line_cut",
                                                                                   "tokens"))


SURE = {"accept": 1, "better_cut": 0.9, "cut_spread": 0.01, "better_tokens": 0.5, "token_spread": 0.01, "link": 0.5}
FIGURES = [(kind, how) for kind in ("better", "equal") for how in ("independent", "linked")]


def chances(runs=2000, **values):
    return score.simulate({**PLAN, **values}, runs)


def test_simulate_gives_the_same_figures_for_the_same_call():
    first = chances()
    assert first == chances() and all(0 <= first[kind][how] <= 1 for kind, how in FIGURES)
    assert set(first) == {"better", "equal", "runs", "seed", "scenarios"}
    assert (first["runs"], first["seed"], first["scenarios"]) == (2000, 1670, SCENARIOS)


def test_simulate_passes_a_sure_winner_always_and_a_token_loser_never():
    assert chances(200, scenarios=SURE)["better"] == {"independent": 1.0, "linked": 1.0}
    assert chances(200, scenarios={**SURE, "better_tokens": 2})["better"] == {"independent": 0.0, "linked": 0.0}


def test_simulate_passes_a_better_b_more_often_and_an_allowance_never_lowers_a_figure():
    one, none = chances(), chances(allowance=0)
    assert all(one["better"][how] > one["equal"][how] for how in ("independent", "linked"))
    assert all(one[kind][how] >= none[kind][how] for kind, how in FIGURES)


def test_trial_links_the_two_pairs_of_a_case_only_when_asked():
    def same(link, linked):
        rows = score.trial(random.Random(7), {**PLAN, "scenarios": {**SCENARIOS, "link": link}}, True, linked)
        assert len(rows) == 24
        return [rows[i] == rows[i + 1] for i in range(0, 24, 2)]

    assert all(same(1.0, True)) and not all(same(0.0, True)) and not all(same(1.0, False))


def test_simulate_takes_the_number_of_pairs_from_the_plan_values():
    got = chances(200, scenarios=SURE, planned_pairs=4)  # n cannot reach 10
    assert all(got[kind][how] == 0.0 for kind, how in FIGURES)


def test_simulate_writes_nothing(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "kept.txt").write_text("x")
    before = sorted(tmp_path.rglob("*"))
    chances(50)
    assert sorted(tmp_path.rglob("*")) == before and (tmp_path / "kept.txt").read_text() == "x"


LINE_NAMES = ("acceptance line", "size line", "line-cut line", "token line")
PLAIN = " | not recorded | 100 | 0 | 0 | 0 | 1.5 | not recorded | not recorded | "  # a run row with nothing extra


def told(lines, cases=CASES):
    return score.report(lines, PLAN, cases)


def last(text):
    return text.splitlines()[-1]


def test_report_of_a_passing_run_shows_every_run_every_pair_and_ends_in_pass():
    text = told(pairs_of(24))
    assert last(text) == "PASS" and text.endswith("\nPASS\n")
    for case in CASES["scored"]:
        for repeat in (1, 2):
            assert text.count(f"| {case} | {repeat} | A | accepted | - | 10 (10/0)") == 1
            assert text.count(f"| {case} | {repeat} | B | accepted | - | 5 (5/0)") == 1
            assert text.count(f"| {case} | {repeat} | yes | yes | 1/2 (50%) |") == 1
    assert all(f"- {name}: met (" in text for name in LINE_NAMES)
    assert "| case | repeat | both accepted | win | cut |" in text
    assert "- line-cut line: met (median cut 1/2 (50%) over 24 pairs, at least 1/5 (20%))" in text


def test_report_shows_large_decimals_in_full_and_refuses_seconds_that_are_no_number():
    lines = pair(0)
    lines[0]["seconds"] = 123456.5
    assert "| 123456.5 |" in told(lines)
    assert "| P00/T1 | 1 | no | no | -1/2 (-50%) |" in told(pair(0, a=False, at=10, bt=15))
    for bad in (float("inf"), float("nan")):
        lines[0]["seconds"] = bad
        with pytest.raises(ValueError):
            told(lines)


def whole_text(text, lines, cases=CASES):
    """The report ends in the verdict of the pass rule and can be written as a UTF-8 file."""
    assert last(text) == score.pass_rule(lines, PLAN, cases)["verdict"] and text.encode("utf-8")
    return text


def test_report_is_written_for_values_of_any_size_and_shape():
    big, digits = 10 ** 5000, "1" + "0" * 5000  # built here: pytest would try to print a parameter this long
    fields = ("case", "side", "repeat", "state", "reason")
    old = [{**line("P00/T1", "A", superseded=True), **dict.fromkeys(fields, big)},
           {**line("P00/T1", "A", superseded=True, tokens=0), "repeat": -big},
           {**line("P00/T1", "A", superseded=True), **dict(zip(fields, (None, 1.5, True, [], {}), strict=True))},
           line("P00/T1", "A", superseded=True, tokens=big)]
    text = whole_text(told(old), old)
    assert all(f"{key} {digits}" in text for key in fields) and f"repeat -{digits}" in text
    assert "- case not recorded, side not recorded, repeat not recorded, state not recorded, reason not recorded" in text
    assert f"Tokens of superseded lines: A {digits}, B 0." in text

    huge = pair(0) + pair(1)
    for x in huge:
        x["seconds"], x["added"] = big, {"total": big, "code": big, "tests": big, "chars": big}
        x["tokens"], x["rulings"] = dict.fromkeys(score.KINDS, big), {"not_keep": big, "came_back": big}
    text = whole_text(told(huge), huge)
    assert f"| {digits} ({digits}/{digits}) | {digits} | {digits} | {digits} | {digits} | {digits} | {digits} |" in text
    assert f"not keep {digits}, came back {digits}" in text and f"- seconds of A: smallest {digits}," in text

    slow = pair(0) + pair(1)
    for x in slow:
        x["seconds"] = 1.7e308
    total = score.show(2 * score.Fraction(1.7e308))  # above what a float holds: the sum is exact
    assert len(total) == 309 and f"Seconds of all runs that are not superseded: A {total}, B {total}." in whole_text(
        told(slow), slow)

    odd = pair(0)
    odd[0]["reason"] = "a\r\nb\u2028c|d\ud800"
    assert "| P00/T1 | 1 | A | accepted | a b c/d? | 10 (10/0) |" in whole_text(told(odd), odd)


def test_report_of_a_failing_run_names_the_line_that_failed_with_its_number():
    lines = pairs_of(24, bt=10)
    text = told(lines)
    assert last(text) == "FAIL"
    assert f"- size line: not met ({rule(lines)['lines']['size']['number']})" in text and "0 wins in 24" in text


def test_report_with_four_left_out_pairs_is_incomplete_and_lists_them():
    lines = [line("P00/T1", "A", total=77, tokens=4321), broken("P00/T1", "B", reason="wrong served model"),
             broken("P00/T1", "B", reason="service error"), *(x for i in range(1, 4) for x in out(i))]
    text = told(lines)
    assert last(text) == "incomplete"
    assert "- P00/T1 repeat 1: side B broke twice; reasons: wrong served model; service error" in text
    assert all(f"- {case} repeat {repeat}: side B broke twice" in text for case, repeat in (("P00/T1", 2), ("P01/T1", 1),
                                                                                            ("P01/T1", 2)))
    assert all(f"- {name}: " in text for name in LINE_NAMES)
    kept = text.index("count on neither side")
    assert text.index("| P00/T1 | 1 | A | accepted | - | 77 (77/0) | not recorded | 4321 | 0 | 0 | 0 |") > kept


def test_report_run_row_shows_reason_token_kinds_models_repair_and_rulings():
    a = line("P00/T1", "A", accepted=False, reason="hidden check 3 failed", served=["m-1", "m-2", "m-1"], repair=True)
    a["tokens"], a["added"] = {"input": 11, "cache_write": 22, "cache_read": 33, "output": 44}, {**a["added"], "chars": 321}
    b = line("P00/T1", "B", total=5, rulings={"not_keep": 2, "came_back": 1}, repair=False)
    b["added"]["chars"] = -1
    bare = pair(1)
    bare[1]["rulings"] = "two"
    text = told([a, b, *bare])
    assert ("| P00/T1 | 1 | A | not accepted | hidden check 3 failed | 10 (10/0) | 321 | 11 | 22 | 33 | 44 | 1.5 | "
            "m-1, m-2 | yes | - |") in text
    assert ("| P00/T1 | 1 | B | accepted | - | 5 (5/0) | not recorded | 100 | 0 | 0 | 0 | 1.5 | not recorded | no | "
            "not keep 2, came back 1 |") in text
    assert f"| P00/T1 | 2 | A | accepted | - | 10 (10/0){PLAIN}- |" in text
    assert f"| P00/T1 | 2 | B | accepted | - | 5 (5/0){PLAIN}not recorded |" in text


def test_report_lists_broken_late_b_only_replaced_and_not_run():
    cases = replaced(("P03/T1", "R1/T1"))
    lines = [*pair(0, a=False, bt=1), broken("P01/T1", "A", reason="wrong served model"), *out(4),
             line("P02/T1", "B"), line("R1/T1", "A")]
    text = told(lines, cases)
    assert "- P01/T1 repeat 1 side A: wrong served model" in text
    assert "- P02/T1 repeat 1 side B, valid: " in text
    assert "B accepted and A not accepted (these pairs are not wins): P00/T1 repeat 1" in text
    assert "| P00/T1 | 1 | no | no | 9/10 (90%) |" in text
    assert "- P03/T1 replaced by R1/T1: tests cannot run" in text
    assert "- R1/T1 repeat 1 (side A is in)" in text and "- P11/T1 repeat 2\n" in text and "- P00/T1 repeat 2\n" in text
    with pytest.raises(ValueError):
        told([line("P03/T1", "A")], cases)


def test_report_shows_the_finished_side_of_a_pair_that_did_not_finish():
    lines = pairs_of(7, bt=10) + [line("P04/T1", "A", accepted=False, reason="judge found a blocking fault"),
                                  broken("P04/T1", "B")]
    text = told(lines)
    row = f"| P04/T1 | 1 | A | not accepted | judge found a blocking fault | 10 (10/0){PLAIN}- |"
    assert text.index("## Runs of pairs that did not finish") < text.index("count in no pass line") < text.index(row)
    assert last(text) == "FAIL"


def test_report_spread_and_token_totals_on_known_values():
    lines = sized((10, 5), (20, 5), (30, 5), (40, 5), (50, 5)) + [broken("P10/T1", "A", tokens={"input": 7})]
    text = told(lines)
    assert "- lines added by A: smallest 10, lower quartile 20, median 30, upper quartile 40, largest 50" in text
    assert "- cut: smallest 1/2 (50%), lower quartile 3/4 (75%), median 5/6 (83.3333%), upper quartile 7/8 (87.5%)" in text
    assert "Tokens of all runs that are not superseded: A 507, B 500." in text


def test_report_takes_the_median_of_the_ratios_not_the_ratio_of_the_medians():
    assert "(B divided by A): 2\n" in told(spent([1, 100, 100], [2, 50, 300]))


def test_report_lists_superseded_lines_and_keeps_them_out_of_the_pass_lines():
    old = [line("P00/T1", "A", superseded=True), broken("P00/T1", "B", reason="first", superseded=True,
                                                          tokens={"input": 40}),
           broken("P00/T1", "B", reason="second", superseded=True),
           {"superseded": True, "side": "C", "tokens": "many"}]
    text = told(old + pair(0))
    assert "- case P00/T1, side B, repeat 1, state broken, reason first" in text
    assert "- case P00/T1, side B, repeat 1, state broken, reason second" in text
    assert "- case not recorded, side C, repeat not recorded, state not recorded, reason not recorded" in text
    assert "Tokens of superseded lines: A 100, B 40." in text
    assert rule(old + pair(0)) == rule(pair(0))
    three = told([broken("P00/T1", "A", tokens={"input": 10})] * 3)
    assert "Tokens of all runs that are not superseded: A 30, B 0." in three


NO_PAIR = "no both-accepted pair"
MEASURES = ("lines added by A", "lines added by B", "cut", "tokens of A", "tokens of B", "seconds of A", "seconds of B")
ONE_PAIR = ("10", "5", "1/2 (50%)", "100", "100", "1.5", "1.5")  # the seven measures of `pair(0)`


def five_times(value):
    return f"smallest {value}, lower quartile {value}, median {value}, upper quartile {value}, largest {value}"


@pytest.mark.parametrize(("lines", "needles"), [
    ([], ["- P00/T1 repeat 1\n", "- P11/T1 repeat 2\n"]),
    ([broken("P00/T1", "A")], ["- P00/T1 repeat 1 side A: service error"]),
    (pairs_of(2, a=False), [*(f"- {name}: {NO_PAIR}\n" for name in MEASURES), "(B divided by A): none\n",
                            "where B is smaller: none."]),
    (pair(0), [f"- {name}: {five_times(value)}\n" for name, value in zip(MEASURES, ONE_PAIR, strict=True)]),
    (pair(0, atok=0), ["(B divided by A): none (1 pair skipped: A spent no tokens)"]),
    (pairs_of(2, b=False), ["Tokens per accepted result: A 100, B no accepted run."]),
    (pair(0) + pairs_of(15, 1, a=False, b=False), ["\nFAIL\n"]),
])
def test_report_is_written_in_the_thin_cases(lines, needles):
    text = told(lines)
    assert last(text) == rule(lines)["verdict"] and all(needle in text for needle in needles)
    assert rule([])["verdict"] == "incomplete" and told([]).count(" repeat ") == 24


def test_report_states_the_unjudged_facts_and_the_claim():
    text = told(pairs_of(24))
    assert ("Cases that changed no file under src/, scripts/ or plugins/: 3 of the scored cases, 1 of the pilot "
            "cases.") in text
    assert "## Differences from today's live step\n\n- first difference\n- second difference\n" in text
    assert ("This result covers code tasks with tests that failed review twice, under the frozen configuration "
            "only.") in text
    assert "Later attempts and easy tasks: not tested." in text and "A PASS adopts nothing." in text
    assert "24 pairs are less evidence than 24 separate cases" in text


def test_report_opens_in_plain_words_and_holds_no_checkbox():
    rows = told(pairs_of(3)).splitlines()
    assert rows.index("## In plain words") < 3
    assert all(any(row.startswith(label) for row in rows[:8]) for label in ("Background:", "Risks:"))
    assert "What each answer does: No answer needed." in rows[:8]
    assert not any(row.lstrip().startswith(("- [", "* [")) for row in rows)


@pytest.fixture(autouse=True)
def as_frozen(monkeypatch):
    """The made-up folders pass the freeze check; `tests/test_freeze.py` tests the check itself."""
    monkeypatch.setattr(freeze, "verify", lambda folder: [])


def folder(tmp_path, lines, text=None):
    """An experiment folder under tmp_path: plan file, case file, a freeze and, unless `lines` is None, the result
    lines."""
    plan_file(tmp_path)
    (tmp_path / "frozen").mkdir()
    (tmp_path / "frozen/cases.json").write_text(json.dumps(CASES))
    (tmp_path / "frozen/manifest.json").write_text(json.dumps({"overall": "made-up"}))
    (tmp_path / "results.freeze").write_text("made-up\n")
    if lines is not None:
        (tmp_path / "results.jsonl").write_text(text or "".join(json.dumps(x) + "\n" for x in lines))
    return tmp_path


def files(where):
    return {p.relative_to(where).as_posix(): p.read_bytes() for p in where.rglob("*") if p.is_file()}


def test_score_command_prints_the_pass_lines_and_the_verdict_and_writes_nothing(tmp_path, capsys):
    before = files(folder(tmp_path, pairs_of(24)))
    assert run.verdict(tmp_path) == 0
    out = capsys.readouterr().out
    assert all(f"{name}: met (" in out for name in LINE_NAMES) and last(out) == "PASS"
    assert "planned 24, complete 24, left out 0, open 0" in out and "stop:" not in out
    assert "accepted: A 24, B 24; both-accepted pairs (n) 24, wins (w) 24" in out
    assert files(tmp_path) == before


def test_score_command_names_the_stop_when_pass_cannot_be_reached(tmp_path, capsys):
    folder(tmp_path, pairs_of(8, bt=10))  # eight both-accepted pairs that are no wins
    assert run.verdict(tmp_path) == 0
    out = capsys.readouterr().out
    assert "stop: PASS cannot be reached" in out.splitlines() and last(out) == "FAIL"
    assert "size line: not met (" in out


def test_score_command_names_the_unmet_lines_and_no_stop_when_every_pair_is_in(tmp_path, capsys):
    folder(tmp_path, pairs_of(24, bt=10))  # all 24 pairs ran and none is a win: nothing is left to stop
    assert run.verdict(tmp_path) == 0
    out = capsys.readouterr().out
    assert "stop:" not in out and "Pass lines not met: size, line_cut." in out and last(out) == "FAIL"


@pytest.mark.parametrize("mark", ["\u2028", "\u2029", "\u0085"])
def test_result_line_with_a_unicode_line_separator_in_a_text_is_read_as_one_line(tmp_path, capsys, mark):
    lines = pairs_of(24)
    lines[0]["reason"] = f"first{mark}second"  # valid JSON when written unescaped; only the newline ends a record
    folder(tmp_path, lines, text="".join(json.dumps(x, ensure_ascii=False) + "\n" for x in lines))
    assert run.loaded(tmp_path)[1] == lines
    assert run.verdict(tmp_path) == 0 and last(capsys.readouterr().out) == "PASS"
    assert run.write_report(tmp_path) == 0


def test_chances_command_refuses_scenario_values_too_large_to_simulate(tmp_path, capsys):
    plan_file(tmp_path, {**PLAN, "scenarios": {**SCENARIOS, "token_spread": 10 ** 400}})
    assert run.chances(tmp_path, runs=5) == 2
    got = capsys.readouterr()
    assert got.out == "" and "too large" in got.err and len(got.err.splitlines()) == 1


def test_report_command_writes_the_file_with_the_verdict_that_score_prints(tmp_path, capsys):
    folder(tmp_path, pairs_of(24, bt=10))
    assert run.verdict(tmp_path) == 0
    word = last(capsys.readouterr().out)
    assert run.write_report(tmp_path) == 0
    assert last((tmp_path / "results.md").read_text()) == word == "FAIL"
    assert capsys.readouterr().out.strip() == f"{tmp_path / 'results.md'}: FAIL"


def test_report_command_writes_an_incomplete_report_for_no_lines(tmp_path):
    folder(tmp_path, [], text="\n")
    assert run.write_report(tmp_path) == 0
    assert last((tmp_path / "results.md").read_text()) == "incomplete"


def test_chances_command_prints_four_percentages_the_assumption_and_the_limits(tmp_path, capsys):
    plan_file(tmp_path)  # no result lines and no case file are needed
    before = files(tmp_path)
    assert run.main(["chances", "--runs", "500"]) == 0  # the real folder: the parser takes the option
    assert "runs 500, seed 1670" in capsys.readouterr().out
    assert run.chances(tmp_path, runs=500) == 0
    out = capsys.readouterr().out
    assert len(re.findall(r"\d+\.\d%", out)) == 4 and "runs 500, seed 1670" in out
    assert "assumed, not measured" in out and all(f"{key} {value}" in out for key, value in SCENARIOS.items())
    assert "hold only for the assumed values" in out and "left-out pairs and the stop are not simulated" in out
    assert "24 pairs are less evidence than 24 separate cases" in out
    assert files(tmp_path) == before
    assert run.chances(tmp_path, runs=0) == 2


@pytest.mark.parametrize(("lines", "text", "plan", "word"), [
    (None, None, True, "results.jsonl"),
    ([], None, False, "PLAN.md"),
    ([], "not json\n", True, "line 1"),
    ([], "[1, 2]\n", True, "no object"),
    ([line("Q1/T1", "A")], None, True, "not planned"),
])
def test_commands_return_two_with_a_message_and_write_nothing(tmp_path, capsys, lines, text, plan, word):
    folder(tmp_path, lines, text)
    if not plan:
        (tmp_path / "PLAN.md").unlink()
    before = files(tmp_path)
    for command in (run.verdict, run.write_report):
        assert command(tmp_path) == 2
        got = capsys.readouterr()
        assert got.out == "" and word in got.err and len(got.err.splitlines()) == 1
    assert files(tmp_path) == before and not (tmp_path / "results.md").exists()


def test_commands_return_two_for_a_case_file_whose_list_is_no_list(tmp_path, capsys):
    folder(tmp_path, [])
    (tmp_path / "frozen/cases.json").write_text('{"scored": null}')
    for command in (run.verdict, run.write_report):
        assert command(tmp_path) == 2
        got = capsys.readouterr()
        assert got.out == "" and "scored" in got.err and len(got.err.splitlines()) == 1
    assert not (tmp_path / "results.md").exists()


DIFFERENCES = ["A scripted program replays the step instead of a live session.",
               "Every seat uses one fixed model id instead of the session's models.",
               "There is no fourth and no fifth attempt.",
               "Adviser b is claude-opus-5-5, chosen by the owner; its trial call was served under that id, so the fallback is not used."]


def real():
    return score.plan_values(run.HERE / "PLAN.md"), json.loads((run.HERE / "frozen/cases.json").read_text())


def test_the_real_plan_file_holds_the_approved_values():
    plan, drawn = real()
    assert (plan["allowance"], plan["size_over"], plan["planned_pairs"]) == (1, "both-accepted", 24)
    assert plan["planned_pairs"] == 2 * len(score.planned_cases(drawn)) and plan["differences"] == DIFFERENCES
    assert plan["scenarios"] == SCENARIOS
    text = (run.HERE / "PLAN.md").read_text()
    assert "not frozen" in text.split("## In plain words")[0]
    assert '"1670 - your recommendation is approved. one fewer pairs"' in text and "2026-12-25 21:16 UTC" in text


def test_the_real_plan_file_counts_the_cases_that_changed_no_product_file():
    plan, drawn = real()
    recorded = {f"{r['pkg']}/T{r['task']}": r["files"] for r in past.census(past.ROOT)}

    def unchanged(ids):
        assert not (lost := [i for i in ids if i not in recorded]), f"no ledger row for {lost}"
        return sum(not any(path.startswith(("src/", "scripts/", "plugins/")) for path in recorded[i]) for i in ids)

    assert plan["no_product_change"] == {"scored": unchanged(score.planned_cases(drawn)),
                                         "pilot": unchanged(score.planned_cases(drawn, pilot=True))}
