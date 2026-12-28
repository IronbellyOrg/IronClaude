"""The robustness checks and the verdict (`ftd/robustness.py`, SPEC.md section 5.4), on made-up records."""

import pytest
from ftd import formats, passrule, robustness
from test_counts import ROOT, STUDY, Made, call, clean, planted

NAMES = ["main", "R1", "R2", "R3", "R4"]
SECURITY = ["s1", "s2", "s3", "s4"]


def check(moment, passed=True, study=STUDY):
    record = {
        "format": "ftd-check/1", "study": study, "root_hash": ROOT, "moment": moment, "passed": passed,
        "first_differing_file": None if passed else "plan/x",
    }
    return formats.validate("ftd-check/1", record)


CHECKS = [check("start"), check("after-last-call")]


def baseline(*cases, a_catches=False):
    """A study that passes: arm B catches four security cases, by line 1a unless arm A catches them too."""
    made = Made(*[planted(name, safety=True) for name in SECURITY], *cases)
    for row in made.rows.values():
        if row["arm"] == "B":
            for one in row["calls"]:
                one["tokens"]["input"] = 5
    for name in SECURITY:
        made.find(name, "B")
        if a_catches:
            made.find(name, "A")
    return made


def verdict(made, checks=CHECKS):
    cases, rows, labels = made.records()
    return robustness.verdict(rows, labels, cases, checks, passrule.RULE, STUDY, ROOT)


def met(result):
    return [name for name in NAMES if result["computations"][name]["met"]]


def line(result, computation, number):
    return next(x for x in result["computations"][computation]["lines"] if x["line"] == number)


def test_a_study_that_meets_every_line_in_all_five_computations_passes():
    result = verdict(baseline())
    assert (result["verdict"], result["reason"], met(result)) == ("PASS", None, NAMES)
    assert list(result["computations"]) == NAMES


def test_a_failed_check_record_fails_before_anything_is_counted():
    made = baseline()
    made.rows.clear()
    made.labels.clear()
    result = verdict(made, [check("before-call", passed=False)])
    assert (result["verdict"], result["reason"], result["computations"]) == ("FAIL", "integrity", {})


@pytest.mark.parametrize("checks", [[], [check("start"), check("before-call")]])
def test_no_passing_check_after_the_last_call_gives_no_verdict(checks):
    with pytest.raises(robustness.NoVerdict):
        verdict(baseline(), checks)


def test_a_check_record_of_another_study_stops():
    with pytest.raises(robustness.ScoreError):
        verdict(baseline(), [*CHECKS, check("start", study="s2")])


def test_a_confirmed_dismissed_security_finding_fails_for_protection():
    made = baseline()
    made.find("s1", "B", repeats=(1,), claim="z", outcome="disproved")
    result = verdict(made)
    assert (result["verdict"], result["reason"]) == ("FAIL", "main: protection")


def test_a_stand_in_of_arm_a_that_line_3_needs_is_not_counted_in_r1():
    made = baseline()
    for name in SECURITY:
        for repeat in (1, 2, 3):
            made.rows[name, "B", repeat]["calls"][1]["tokens"]["input"] = 10
    made.fail("s1", "A", 1)
    made.rows["s1", "A", 1]["calls"] = [call("review", timed_out=True, known=False)]
    result = verdict(made)
    assert line(result, "main", "3")["met"] and not line(result, "R1", "3")["met"]
    assert result["reason"].startswith("R1: ")


def test_r1_gives_arm_a_no_false_block_for_its_own_failures():
    made = baseline(clean("c1"), clean("c2"), a_catches=True)
    for name in ("c1", "c2"):
        made.fail(name, "A", 1)
        made.fail(name, "A", 2)
    made.rows["c1", "A", 1]["calls"] = [call("review", timed_out=True, known=False)]
    result = verdict(made)
    assert result["computations"]["main"]["met"] and not result["computations"]["R1"]["met"]
    assert (result["verdict"], result["reason"]) == ("FAIL", "R1: lines 1")


def test_r1_gives_arm_a_the_catch_on_a_security_case_it_lost_to_its_own_failures():
    made = baseline(planted("s5", safety=True))
    made.fail("s5", "A", 1)
    made.fail("s5", "A", 2)
    result = verdict(made)
    assert result["computations"]["main"]["met"] and line(result, "R1", "2")["numbers"]["S"] == 1
    assert result["reason"].startswith("R1: ")


@pytest.mark.parametrize("arm_a, b_own", [((1, 2), ()), ((1, 2, 3), (1, 2))], ids=["b missed", "b own failures"])
def test_r2_counts_a_left_out_case_that_both_arms_had_decided(arm_a, b_own):
    made = baseline(planted("s5", safety=True))
    made.find("s5", "A", arm_a)
    for repeat in b_own:
        made.fail("s5", "B", repeat)
    made.fail("s5", "B", 3, "outside")
    result = verdict(made)
    assert met(result) == ["main", "R1", "R3"]
    assert (result["verdict"], result["reason"]) == ("FAIL", "R2: lines 2")
    main, r2 = (result["computations"][name]["lines"] for name in ("main", "R2"))
    for number, keys in (("3", ("TA", "TB")), ("4", ("L",))):
        before, after = (next(x for x in lines if x["line"] == number)["numbers"] for lines in (main, r2))
        assert [before[k] for k in keys] == [after[k] for k in keys]


def test_r2_leaves_an_undecided_case_out():
    made = baseline(planted("s5", safety=True))
    made.find("s5", "A", (1, 2))
    made.find("s5", "B", (1,))
    made.fail("s5", "A", 3, "outside")
    made.fail("s5", "B", 3, "outside")
    result = verdict(made)
    for number in ("1a", "2"):
        assert line(result, "R2", number)["numbers"] == line(result, "main", number)["numbers"]
    assert result["verdict"] == "PASS"


def test_r3_removes_the_defective_clean_cases_without_counting_them_as_left_out():
    made = baseline(clean("c1"), clean("c2"), a_catches=True)
    made.find("c1", "A")
    made.find("c2", "A")
    result = verdict(made)
    assert result["computations"]["main"]["met"]
    assert (result["verdict"], result["reason"], result["defective"]) == ("FAIL", "R3: lines 1", ["c1", "c2"])
    assert line(result, "R3", "4")["numbers"] == {"L": 0}


def test_a_case_both_left_out_and_defective_changes_no_token_sum():
    made = baseline(clean("c1"))
    made.find("c1", "A")
    made.fail("c1", "B", 1, "outside")
    result = verdict(made)
    for name in ("R3", "R4"):
        assert line(result, name, "3")["numbers"] == line(result, "main", "3")["numbers"]
        assert line(result, name, "4")["numbers"] == {"L": 1}


def test_r4_fails_on_two_accidents_that_r1_and_r3_each_let_through():
    made = baseline(clean("c1"), clean("c2"), clean("c3"), clean("c4"), a_catches=True)
    made.fail("c1", "A", 1)
    made.fail("c1", "A", 2)
    made.find("c2", "A")
    made.find("c3", "A", answer="no")
    made.find("c4", "B", answer="no")
    result = verdict(made)
    assert line(result, "main", "1b")["numbers"]["FA"] == 3 and line(result, "main", "1b")["numbers"]["FB"] == 1
    assert met(result) == ["main", "R1", "R2", "R3"]
    assert result["reason"] == "R4: lines 1"


def test_r4_takes_r1_values_into_the_left_out_cases_of_r2():
    made = baseline(planted("s5", safety=True))
    made.fail("s5", "A", 1)
    made.fail("s5", "A", 2)
    made.fail("s5", "A", 3, "outside")
    result = verdict(made)
    assert met(result) == ["main", "R1", "R2", "R3"]
    assert line(result, "R4", "2")["numbers"] == {"S": 1, "NS": 5}


def test_r4_applies_the_token_rules_of_r1_and_r3_together():
    made = baseline(clean("c1"))
    for row in made.rows.values():
        for one in row["calls"]:
            one["tokens"]["input"] = 0
    made.find("c1", "A")
    made.rows["s1", "A", 1]["calls"] = [call("review", tokens=860), call("review", tokens=40, ask=2)]
    made.rows["c1", "A", 1]["calls"] = [call("review", tokens=100)]
    made.rows["s1", "B", 1]["calls"] = [call("find", tokens=1350), call("disprove", tokens=0)]
    made.rows["c1", "B", 1]["calls"] = [call("find", tokens=50)]
    result = verdict(made)
    assert [line(result, name, "3")["met"] for name in NAMES] == [True, True, True, True, False]


def test_the_same_records_in_another_order_give_the_same_output():
    made = baseline(clean("c1"), clean("c2"), planted("p1"), planted("p2"))
    made.find("c1", "A")
    made.find("c2", "A")
    made.fail("p1", "A", 1, "outside")
    made.fail("p2", "B", 1, "outside")
    for name in ("s2", "s1"):
        made.fail(name, "A", 1)
        made.rows[name, "A", 1]["calls"] = [call("review", timed_out=True, known=False)]
    cases, rows, labels = made.records()
    forward = robustness.verdict(rows, labels, cases, CHECKS, passrule.RULE, STUDY, ROOT)
    backward = robustness.verdict(
        rows[::-1], labels[::-1], [cases[0], *cases[:0:-1]], CHECKS[::-1], passrule.RULE, STUDY, ROOT
    )
    assert forward == backward
    assert [x["case"] for x in forward["left_out"]] == ["p1", "p2"]
    assert [x["case"] for x in forward["stand_ins"]] == ["s1", "s2"] and forward["defective"] == ["c1", "c2"]
