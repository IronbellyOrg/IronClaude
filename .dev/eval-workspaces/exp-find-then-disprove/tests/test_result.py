"""The text of the result file (`ftd/result.py`, SPEC.md FR-29 and FR-30), on made-up records."""

import pytest
from ftd import passrule, result
from test_counts import ROOT, STUDY, Made, clean, planted
from test_verdict import CHECKS, baseline, check


def render(made, markers=(), checks=CHECKS, rule=passrule.RULE):
    cases, rows, labels = made.records()
    return result.render(cases, rows, labels, checks, rule, list(markers), STUDY, ROOT)


def section(text, title):
    """The lines under one `## ` heading."""
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")


def table(text, title, *keys):
    """{the first `len(keys)` cells: the other cells} for the data rows of the table under a heading."""
    lines = [line for line in section(text, title) if line.startswith("|")][2:]
    found = {}
    for line in lines:
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        found[tuple(cells[: len(keys)])] = cells[len(keys):]
    return found


def runs(text, case, arm, repeat):
    return table(text, "Runs", "case", "method", "repeat")[case, arm, str(repeat)]


def counts(text, method):
    return table(text, "Counts", "method")[(method,)]


def known():
    """p1: arm A catches in two repeats; arm B's finding is unproven. p2: arm B's finding is disproved."""
    made = Made(planted("p1"), planted("p2"), clean("c1"))
    made.find("p1", "A", repeats=(1, 2))
    made.find("p1", "B", outcome="unproven")
    made.find("p2", "B", outcome="disproved")
    made.find("c1", "A", repeats=(3,), answer="no")
    call = made.rows["p1", "A", 1]["calls"][0]
    call["tokens"] = {"input": 1, "cache_read": 2, "cache_write": 3, "output": 4}
    call["seconds"] = 2.25
    return made


def test_a_run_shows_blocked_caught_tokens_and_seconds():
    text = render(known())
    assert text.startswith(f"# Result of study {STUDY}\n\nroot hash: {ROOT}\n")
    assert runs(text, "p1", "A", 1) == ["yes", "yes", "6", "4", "2.2", ""]
    assert runs(text, "p1", "A", 3) == ["no", "no", "10", "0", "1.0", ""]
    assert runs(text, "c1", "A", 3) == ["yes", "-", "10", "0", "1.0", ""]
    assert runs(text, "p1", "B", 1) == ["no", "no", "20", "0", "2.0", ""]


def test_an_unknown_counter_and_an_unknown_time_are_shown_as_unknown():
    made = known()
    made.rows["p1", "A", 1]["calls"][0].update(timed_out=True, seconds=None)
    made.rows["p1", "A", 1]["calls"][0]["tokens"]["output"] = None
    assert runs(render(made), "p1", "A", 1)[2:5] == ["unknown", "unknown", "unknown"]


def test_the_totals_add_in_out_and_stand_ins_to_the_counted_tokens():
    made = known()
    made.rows["p2", "A", 2]["calls"][0].update(timed_out=True)
    made.rows["p2", "A", 2]["calls"][0]["tokens"]["output"] = None
    totals = table(render(made), "Totals", "method")
    # seven known calls of 10 and one of 6 in and 4 out; the timed-out call takes the largest valid one
    assert totals[("A",)] == ["76", "4", "10", "90", "10.2"]
    assert totals[("B",)] == ["180", "0", "0", "180", "18.0"]


def test_the_counts_give_two_of_three_with_the_lowest_highest_and_agreement():
    text = render(known())
    # planted caught, clean blocked, caught per repeat, blocked per repeat, repeats agree
    assert counts(text, "A") == ["1 of 2", "0 of 1", "0 to 1", "0 to 1", "1 of 3"]
    assert counts(text, "B") == ["0 of 2", "0 of 1", "0 to 0", "0 to 0", "3 of 3"]


def test_b_today_counts_what_was_not_disproved():
    assert counts(render(known()), "B-today")[:2] == ["1 of 2", "0 of 1"]


def test_find_only_counts_every_blocking_grade_by_place():
    text = render(known())
    assert counts(text, "find-only")[:2] == ["2 of 2", "0 of 1"]
    assert "no label is used" in "\n".join(section(text, "Counts"))


def test_the_place_only_catches_are_listed():
    assert table(render(known()), "Catches by place only", "method") == {
        ("A",): ["1 of 2"], ("B",): ["0 of 2"], ("B-today",): ["1 of 2"],
    }


def test_a_catch_labelled_no_counts_by_place_only():
    made = Made(planted("p1"))
    made.find("p1", "A", answer="no")
    text = render(made)
    assert counts(text, "A")[0] == "0 of 1"
    assert table(text, "Catches by place only", "method")[("A",)] == ["1 of 1"]
    assert runs(text, "p1", "A", 1)[:2] == ["yes", "no"]


def test_an_own_failure_and_a_left_out_case_follow_one_rule_in_every_count():
    made = Made(planted("p1"), planted("p2"), clean("c1"))
    for name in ("p1", "p2"):
        made.find(name, "B")
    made.fail("p1", "B", 1)
    made.fail("c1", "B", 1)
    made.fail("c1", "B", 2)
    made.fail("p2", "A", 3, "outside")
    text = render(made)
    assert counts(text, "B-today") == ["1 of 1", "1 of 1", "0 to 1", "0 to 1", "0 of 2"]
    assert counts(text, "find-only") == ["1 of 1", "1 of 1", "0 to 1", "0 to 1", "0 of 2"]
    assert table(text, "Catches by place only", "method")[("B",)] == ["1 of 1"]
    assert runs(text, "p1", "B", 1) == ["yes", "no", "20", "0", "2.0", "own failure"]
    assert runs(text, "p2", "A", 3)[:2] == ["unknown", "unknown"]
    assert runs(text, "p2", "A", 3)[5] == "outside fault, left out"


def test_a_valid_run_of_a_left_out_case_shows_its_tokens_and_the_totals_hold_counted_cases():
    made = Made(planted("p1"), planted("p2"))
    made.fail("p2", "A", 3, "outside")
    made.rows["p2", "A", 3]["calls"] = []
    text = render(made)
    assert runs(text, "p2", "A", 1) == ["no", "no", "10", "0", "1.0", "left out"]
    assert runs(text, "p2", "A", 3)[2:5] == ["-", "-", "-"]
    assert table(text, "Totals", "method")[("A",)][3] == "30"
    assert table(text, "Totals", "method")[("B",)][3] == "60"


def items(made, title, **options):
    return section(render(made, **options), title)


def three():
    return Made(planted("p1", safety=True), planted("p2"), clean("c1"))


def protected(made, case, repeat, grade, tag):
    """One protected arm B finding, which has no disprove outcome."""
    made.find(case, "B", repeats=(repeat,), grade=grade, protected=True, answer=None)
    row = made.rows[case, "B", repeat]
    row["findings"][-1].update(outcome=None, find_tag=tag)
    made._settle(row)


def test_every_miss_and_false_block_is_listed_per_method():
    made = three()
    made.find("p1", "B")
    made.find("c1", "B", answer="no")
    assert items(made, "Misses") == ["- A: p1, p2", "- B: p2"]
    assert items(made, "False blocks") == ["- A: none", "- B: c1"]


def test_a_protected_finding_that_did_not_block_is_listed_and_the_tagged_one_again():
    made = three()
    protected(made, "c1", 1, "note", False)
    protected(made, "c1", 2, "note", True)
    assert items(made, "Protected findings that did not block") == [
        "- c1, repeat 1, finding F1", "- c1, repeat 2, finding F1",
    ]
    assert items(made, "Tagged by the find step, citing an added line, and not blocking") == [
        "- c1, repeat 2, finding F1",
    ]


def test_protection_escapes_and_confirmed_dismissals_are_listed():
    made = three()
    made.find("p1", "B", repeats=(2,), outcome="disproved")
    made.find("p1", "B", repeats=(3,), claim="z", answer="no", outcome="disproved")
    assert items(made, "Protection escapes") == ["- p1, repeat 2, finding F1", "- p1, repeat 3, finding F1"]
    assert items(made, "Confirmed dismissed security findings") == ["- p1, repeat 2, finding F1"]


def test_cannot_verify_repeats_and_failed_runs_are_listed():
    made = three()
    made.rows["p1", "A", 1]["outcome"] = "cannot-verify"
    made.fail("p1", "B", 1)
    made.fail("c1", "A", 1, "outside")
    made.rows["p1", "B", 1]["status"]["reason"] = "two\nlines"
    assert items(made, "Cannot-verify repeats") == ["- p1, method A, repeat 1"]
    assert items(made, "Failed runs") == [
        "- c1, method A, repeat 1: outside fault: outside fault",
        "- p1, method B, repeat 1: own fault: two lines",
    ]


def test_left_out_cases_with_an_outside_fault_in_each_method_are_listed():
    made = three()
    made.fail("c1", "A", 1, "outside")
    made.fail("p2", "B", 1, "outside")
    assert items(made, "Left-out cases") == ["- c1: outside fault", "- p2: outside fault"]


def test_stand_ins_and_defective_clean_cases_are_listed():
    made = three()
    made.rows["p2", "A", 2]["calls"][0].update(timed_out=True)
    made.rows["p2", "A", 2]["calls"][0]["tokens"]["output"] = None
    made.find("c1", "A", repeats=(1,))
    assert items(made, "Stand-ins") == ["- p2, method A, repeat 2, step review, ask 1, attempt 1: 10 tokens"]
    assert items(made, "Defective clean cases") == ["- c1"]


def test_empty_lists_say_none():
    made = three()
    for title in (
        "Protected findings that did not block", "Tagged by the find step, citing an added line, and not blocking",
        "Protection escapes", "Confirmed dismissed security findings", "Cannot-verify repeats", "Failed runs",
        "Left-out cases", "Stand-ins", "Defective clean cases", "Markers",
    ):
        assert items(made, title) == ["none"], title


def test_the_outside_fault_tokens_give_a_second_ratio():
    made = three()
    made.rows["p1", "A", 1]["invalid_attempt_tokens"] = 5
    made.rows["p1", "B", 1]["invalid_attempt_tokens"] = 7
    assert items(made, "Tokens of attempts lost to an outside fault") == [
        "- A: 5 known tokens, 0 unknown counts", "- B: 7 known tokens, 0 unknown counts",
        "- token ratio B to A with them: 1.968",
    ]
    made.rows["p1", "A", 2]["invalid_attempt_tokens"] = None
    assert items(made, "Tokens of attempts lost to an outside fault")[::2] == [
        "- A: 5 known tokens, 1 unknown counts", "- token ratio B to A with them: cannot be computed",
    ]


def test_a_first_total_of_zero_fails_with_no_ratio():
    made = three()
    for row in made.rows.values():
        if row["arm"] == "A":
            row["calls"][0]["tokens"]["input"] = 0
    text = render(made)
    assert "ratio cannot be computed" in text and text.endswith("\nFAIL\n")
    assert items(made, "Tokens of attempts lost to an outside fault")[-1].endswith("cannot be computed")


def test_all_markers_are_listed_and_the_own_one_takes_this_verdict():
    markers = [{"study": STUDY, "outcome": None}, {"study": "s0", "outcome": "no result"}]
    assert items(baseline(), "Markers", markers=markers) == ["- s0: no result", f"- {STUDY}: PASS"]


def test_the_limits_of_the_method_are_written():
    text = "\n".join(items(three(), "Limits of the method"))
    for words in ("do not describe the live review", "Live rules left out", "not statistical proof"):
        assert words in text


def test_every_pass_rule_line_of_all_five_computations_shows_its_numbers():
    rows = table(render(baseline()), "Pass rule", "computation", "line")
    assert list(rows) == [(c, n) for c in ["main", "R1", "R2", "R3", "R4"] for n in ["1a", "1b", "2", "3", "4", "5", "6"]]
    assert rows["main", "1a"] == ["met", "CA=0, CB=4, FA=0, FB=0"]
    assert rows["main", "1b"] == ["not met", "CA=0, CB=4, FA=0, FB=0"]
    assert rows["R4", "3"] == ["met", "TA=120, TB=120, standins_b=0, standin_missing=no; 2*TB=240, 3*TA=360, ratio 1.000"]


def test_the_pass_rule_numbers_are_printed_and_a_changed_one_is_named():
    said = "These numbers differ from the frozen pass rule."
    assert "- catch_margin: 3" in items(baseline(), "Pass rule numbers")
    assert said not in items(baseline(), "Pass rule numbers")
    changed = items(baseline(), "Pass rule numbers", rule={**passrule.RULE, "catch_margin": 1})
    assert "- catch_margin: 1" in changed and said in changed


@pytest.mark.parametrize("count, warned", [(15, False), (14, True)])
def test_the_case_list_warning_and_the_warnings_only_sentence(count, warned):
    made = Made(*[planted(f"p{n:02}", safety=n < 5) for n in range(count)], *[clean(f"c{n:02}") for n in range(count)])
    lines = items(made, "Warnings")
    assert any("not 15 planted and 15 clean" in line for line in lines) is warned
    assert lines[-1] == "Both checks are warnings only until part 11."


def test_line_1a_out_of_reach_is_said():
    assert "Line 1a could not be met" not in render(baseline())
    assert "Line 1a could not be met: CA 4 plus the catch margin 3 is more than the 4 planted" in render(
        baseline(a_catches=True)
    )


def test_weaker_agreement_and_a_miss_of_both_are_named():
    made = Made(planted("s1", safety=True), planted("s2", safety=True))
    made.find("s1", "A")
    made.find("s1", "B", repeats=(1, 2))
    assert items(made, "Security cases") == [
        "- weaker agreement (today 3 of 3, two-step 2 of 3): s1", "- missed by both: s2",
    ]


def test_the_last_two_lines_are_the_reason_and_the_verdict():
    assert render(baseline()).endswith("\nReason: every line met in all five computations\nPASS\n")
    made = baseline()
    made.find("s1", "B", repeats=(1,), claim="z", outcome="disproved")
    assert render(made).endswith("\nReason: main: protection\nFAIL\n")


def test_a_failed_check_record_gives_the_integrity_form_without_a_table():
    markers = [{"study": STUDY, "outcome": None}]
    failed = [check("before-call", passed=False), check("start")]
    text = result.render([], [], [], failed, None, markers, STUDY, ROOT)
    assert text.endswith("\nReason: integrity\nFAIL\n")
    assert "|" not in text
    assert section(text, "Failed checks") == ["- before-call: plan/x"]
    assert section(text, "Markers") == [f"- {STUDY}: FAIL"]
    assert "not statistical proof" in text


def test_the_same_records_in_another_order_give_the_same_text():
    made = three()
    made.find("p1", "A")
    made.find("c1", "B", answer="no")
    cases, rows, labels = made.records()
    markers = [{"study": "s0", "outcome": "FAIL"}, {"study": "s2", "outcome": "PASS"}]
    one = result.render(cases, rows, labels, CHECKS, passrule.RULE, markers, STUDY, ROOT)
    other = result.render(
        [cases[0], *cases[:0:-1]], rows[::-1], labels[::-1], CHECKS[::-1], passrule.RULE, markers[::-1], STUDY, ROOT
    )
    assert one == other
