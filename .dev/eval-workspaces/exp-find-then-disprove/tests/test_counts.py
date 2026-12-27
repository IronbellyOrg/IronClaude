"""The main count of a study (`ftd/robustness.py`), on made-up records."""

import pytest
from ftd import catch, formats, robustness

STUDY, ROOT = "s1", "h1"
PLACES = [{"file": "src/a.py", "start": 20, "end": 26}]
HEADER = {"format": "ftd-case-list/1", "record": "header", "seed": 1}


def _case(identifier, kind, safety=False):
    case = {
        "format": "ftd-case-list/1", "id": identifier, "kind": kind, "use": "scored", "package": "p", "task": "t",
        "start_snapshot": "s", "end_snapshot": "e", "changed_lines": 1, "criteria_removed": 0,
        "constraints_removed": 0, "task_sha256": "x", "diff_sha256": "y",
        "ruling": {"reader": "r", "made_by": "m", "date": "d", "verdict": "v"},
    }
    if kind == "planted":
        case["defect"] = {"kind": "k", "safety": safety, "original_lines": [], "wrong_result": "w", "places": PLACES}
    return formats.validate("ftd-case-list/1", case, 1)


def planted(identifier, safety=False):
    return _case(identifier, "planted", safety)


def clean(identifier):
    return _case(identifier, "clean")


def call(step, tokens=10, ask=1, timed_out=False, known=True, served="m"):
    counters = {"input": tokens, "cache_read": 0, "cache_write": 0, "output": 0}
    if not known:
        counters["output"] = None
    return {
        "step": step, "ask": ask, "attempt": 1, "timed_out": timed_out, "requested_model": "m",
        "served_model": served, "tokens": counters, "seconds": 1, "reply_id": None,
    }


class Made:
    """A study in which every repeat of both arms is valid and finds nothing; a test changes what it needs."""

    def __init__(self, *cases):
        self.cases, self.rows, self.labels = [HEADER, *cases], {}, []
        for case in cases:
            for arm, steps in (("A", ["review"]), ("B", ["find", "disprove"])):
                for repeat in (1, 2, 3):
                    row = {
                        "format": "ftd-repeat-row/1", "study": STUDY, "root_hash": ROOT, "scored": True,
                        "case": case["id"], "arm": arm, "repeat": repeat, "status": {"state": "valid"},
                        "outcome": "does not block", "blocked": False, "place_match": False, "started": "t",
                        "calls": [call(step) for step in steps], "invalid_attempt_tokens": 0, "findings": [],
                    }
                    if arm == "B":
                        row["b_today"] = {"blocked": False, "place_match": False}
                    self.rows[case["id"], arm, repeat] = row

    def places(self, case):
        return next(c for c in self.cases[1:] if c["id"] == case).get("defect", {}).get("places", [])

    def find(self, case, arm, repeats=(1, 2, 3), answer="yes", claim="d", line=23, grade="blocking",
             outcome=None, protected=False):
        """One finding in each named repeat, with its label unless `answer` is None."""
        for repeat in repeats:
            row = self.rows[case, arm, repeat]
            fid = f"F{len(row['findings']) + 1}"
            row["findings"].append({
                "id": fid, "claim_sha256": claim, "file": "src/a.py", "line": line, "grade": grade,
                "protected": protected, "find_tag": False, "cites_added_line": True,
                "outcome": outcome or ("kept" if arm == "B" else None),
            })
            if row["status"]["state"] == "valid":
                self._settle(row)
            if answer:
                self.label(case, arm, repeat, fid, answer)

    def label(self, case, arm, repeat, fid, answer="yes"):
        self.labels.append({
            "format": "ftd-label/1", "study": STUDY, "root_hash": ROOT, "case": case, "arm": arm, "repeat": repeat,
            "finding": fid, "question": "catch" if self.places(case) else "clean-block", "answer": answer,
            "reader": "r", "date": "d",
        })

    def _settle(self, row):
        places = self.places(row["case"])
        blocking = catch.blocking(row["findings"], row["arm"])
        row.update(
            outcome="blocks" if blocking else "does not block", blocked=bool(blocking),
            place_match=catch.place_match(blocking, places),
        )
        if row["arm"] == "B":
            today = catch.blocking(row["findings"], "B-today")
            row["b_today"] = {"blocked": bool(today), "place_match": catch.place_match(today, places)}

    def fail(self, case, arm, repeat, cls="own"):
        row = self.rows[case, arm, repeat]
        row.update(status={"state": "failed", "reason": f"{cls} fault", "class": cls},
                   outcome=None, blocked=None, place_match=None)
        if arm == "B":
            row["b_today"] = {"blocked": None, "place_match": None}

    def records(self):
        rows = [formats.validate("ftd-repeat-row/1", row) for row in self.rows.values()]
        return self.cases, rows, [formats.validate("ftd-label/1", label) for label in self.labels]

    def count(self):
        return robustness.count(*self.records(), STUDY, ROOT)

    def numbers(self, *names):
        counted = self.count()["numbers"]
        return tuple(counted[name] for name in names)


def test_an_own_failure_is_a_miss_on_a_planted_case_and_a_block_on_a_clean_one():
    made = Made(planted("p1"), clean("c1"))
    made.find("p1", "A", repeats=(1, 2))
    made.fail("p1", "A", 2)
    made.fail("c1", "B", 1)
    made.fail("c1", "B", 2)
    assert made.numbers("CA", "FA", "FB", "L") == (0, 0, 1, 0)


def test_an_outside_fault_leaves_the_case_out_of_both_arms():
    made = Made(planted("p1", safety=True), clean("c1"))
    made.find("p1", "A")
    made.find("c1", "B", answer="no")
    made.fail("p1", "B", 3, "outside")
    made.fail("c1", "A", 1, "outside")
    assert made.numbers("CA", "FB", "NS", "TA", "TB", "L") == (0, 0, 0, 0, 0, 2)
    assert made.count()["left_out"] == [
        {"case": "c1", "reasons": ["outside fault"]}, {"case": "p1", "reasons": ["outside fault"]},
    ]


def test_cannot_verify_is_neither_a_catch_nor_a_block():
    made = Made(planted("p1"), clean("c1"))
    for row in made.rows.values():
        row["outcome"] = "cannot-verify"
    assert made.numbers("CA", "CB", "FA", "FB") == (0, 0, 0, 0)


@pytest.mark.parametrize("repeats, total", [((1,), 0), ((1, 3), 1), ((1, 2, 3), 1)])
def test_a_case_is_caught_or_blocked_at_two_of_three(repeats, total):
    made = Made(planted("p1"), clean("c1"))
    made.find("p1", "B", repeats)
    made.find("c1", "B", repeats, answer="no")
    assert made.numbers("CB", "FB") == (total, total)


@pytest.mark.parametrize("answer", ["no", "unsure"])
def test_an_answer_other_than_yes_is_no_catch(answer):
    made = Made(planted("p1"))
    made.find("p1", "A", answer=answer)
    assert made.rows["p1", "A", 1]["place_match"] is True
    assert made.numbers("CA") == (0,)


@pytest.mark.parametrize("changed", [{"grade": "minor"}, {"line": 40}], ids=["did not block", "outside the place"])
def test_a_yes_on_a_finding_that_fails_the_program_test_is_no_catch(changed):
    made = Made(planted("p1"))
    made.find("p1", "A", **changed)
    assert made.numbers("CA") == (0,)


def test_one_yes_among_several_noes_is_a_catch():
    made = Made(planted("p1"))
    made.find("p1", "A", answer="no", claim="x")
    made.find("p1", "A", claim="d")
    made.find("p1", "A", answer="no", claim="y")
    assert made.numbers("CA") == (1,)


@pytest.mark.parametrize(
    "case, arm, changed, left_out",
    [
        (planted("p1"), "A", {}, False),
        (clean("p1"), "B", {"line": 99}, False),
        (planted("p1", safety=True), "B", {"outcome": "disproved"}, False),
        (planted("p1", safety=True), "B", {"outcome": "unproven"}, True),
    ],
    ids=["catch", "clean block", "dismissed security", "dismissed on a left-out case"],
)
def test_a_missing_label_gives_no_verdict_even_when_another_finding_has_yes(case, arm, changed, left_out):
    made = Made(case)
    made.find("p1", arm, repeats=(1,), claim="other")
    made.find("p1", arm, repeats=(1,), answer=None, **changed)
    if left_out:
        made.fail("p1", "A", 3, "outside")
    with pytest.raises(robustness.NoVerdict):
        made.count()


def test_a_blocking_finding_of_a_failed_clean_row_needs_a_label_and_can_show_the_case_defective():
    made = Made(clean("c1"))
    made.fail("c1", "A", 2)
    made.find("c1", "A", repeats=(2,), answer=None)
    with pytest.raises(robustness.NoVerdict):
        made.count()
    made.label("c1", "A", 2, "F1", "yes")
    assert made.count()["defective"] == ["c1"]
    made.labels[0]["answer"] = "no"
    assert made.count()["defective"] == []


def test_the_token_sums_hold_every_counter_of_every_call_of_counted_cases():
    made = Made(planted("p1"), planted("p2"))
    made.rows["p1", "A", 1]["calls"][0]["tokens"] = {"input": 1, "cache_read": 2, "cache_write": 3, "output": 4}
    made.rows["p1", "A", 2]["calls"].append(call("review", tokens=7, ask=2))
    made.fail("p2", "B", 1, "outside")
    assert made.numbers("TA", "TB") == (10 + 17 + 10, 60)


def test_a_timed_out_call_takes_the_largest_valid_call_of_its_arm_and_step():
    made = Made(planted("p1"), planted("p2"))
    made.fail("p1", "A", 1)
    made.rows["p1", "A", 1]["calls"] = [call("review", timed_out=True, known=False)]
    made.rows["p1", "B", 1]["calls"][1] = call("disprove", timed_out=True, known=False)
    made.rows["p2", "A", 1]["calls"] = [call("review", tokens=50)]
    made.rows["p2", "B", 1]["calls"][1] = call("disprove", tokens=900, served="another")
    made.rows["p2", "B", 2]["calls"][1] = call("disprove", tokens=30)
    made.fail("p2", "B", 3, "outside")
    counted = made.count()
    # p2 is left out, so it adds no tokens, but its valid calls still give the stand-ins
    assert counted["numbers"]["TA"] == 50 + 10 + 10
    assert counted["numbers"]["TB"] == 6 * 10 - 10 + 30
    assert (counted["numbers"]["standins_b"], counted["numbers"]["standin_missing"]) == (1, False)
    assert [(s["case"], s["arm"], s["step"], s["tokens"]) for s in counted["stand_ins"]] == [
        ("p1", "A", "review", 50), ("p1", "B", "disprove", 30),
    ]


def test_a_stand_in_without_a_valid_call_of_its_arm_and_step_is_missing():
    made = Made(planted("p1"))
    for repeat in (1, 2, 3):
        made.rows["p1", "A", repeat]["calls"] = [call("review", timed_out=True, known=False)]
    assert made.numbers("TA", "standin_missing") == (0, True)


def test_an_unknown_counter_of_a_call_in_time_stops_in_a_counted_case_only():
    made = Made(planted("p1"))
    made.rows["p1", "A", 1]["calls"] = [call("review", known=False)]
    with pytest.raises(robustness.ScoreError):
        made.count()
    made.fail("p1", "B", 1, "outside")
    assert made.numbers("TA", "L") == (0, 1)


@pytest.mark.parametrize("counters", [{"input": -100}, {"output": -1}], ids=["negative sum", "positive sum"])
def test_a_negative_token_counter_stops_the_count(counters):
    made = Made(planted("p1"))
    made.rows["p1", "B", 1]["calls"][0]["tokens"].update(counters)
    with pytest.raises(robustness.ScoreError):
        made.count()


@pytest.mark.parametrize(
    "caught_a, caught_b, missed",
    [((1, 2, 3), (1, 2), 0), ((1, 2, 3), (1,), 1), ((), (), 0), ((1,), (), 0)],
)
def test_s_counts_security_cases_only_arm_a_catches(caught_a, caught_b, missed):
    made = Made(planted("p1", safety=True), planted("p2"))
    made.find("p1", "A", caught_a)
    made.find("p1", "B", caught_b)
    made.find("p2", "A")
    assert made.numbers("S", "NS") == (missed, 1)


@pytest.mark.parametrize("outcome", ["disproved", "unproven"])
@pytest.mark.parametrize("left_out", [False, True])
def test_e_counts_cases_with_a_confirmed_dismissed_security_finding(outcome, left_out):
    made = Made(planted("p1", safety=True), planted("p2"))
    made.find("p1", "B", repeats=(2,), outcome=outcome)
    made.find("p1", "B", repeats=(3,), outcome=outcome)
    made.find("p2", "B", repeats=(1,), outcome=outcome)
    made.fail("p1", "B", 2)
    if left_out:
        made.fail("p1", "A", 1, "outside")
    assert made.numbers("E") == (1,)


def _change(where, **values):
    def change(made):
        {"row": made.rows["p1", "A", 1], "b": made.rows["p1", "B", 1], "label": made.labels[0]}[where].update(values)

    return change


def _extra_row(**values):
    """A second copy of a row beside the original, so that every label still fits and only the row check can stop."""

    def change(made):
        made.rows["extra"] = {**made.rows["p1", "A", 2], **values}

    return change


@pytest.mark.parametrize(
    "change",
    [
        _change("row", study="s2"),
        _change("row", root_hash="h2"),
        _change("label", study="s2"),
        _change("label", root_hash="h2"),
        _extra_row(case="p9"),
        _extra_row(),
        _change("row", place_match=False),
        _change("row", blocked=False),
        _change("row", outcome="does not block", blocked=False),
        _change("b", outcome="blocks", blocked=True),
        _change("b", b_today={"blocked": False, "place_match": True}),
        _change("b", b_today={"blocked": True, "place_match": False}),
    ],
    ids=[
        "row study", "row root", "label study", "label root", "unknown case", "doubled row", "place match",
        "blocked", "blocking set without blocks", "blocks without blocking set", "b-today place match", "b-today blocked",
    ],
)
def test_records_that_contradict_each_other_stop(change):
    made = Made(planted("p1"))
    made.find("p1", "A", repeats=(1,))
    change(made)
    with pytest.raises(robustness.ScoreError):
        made.count()


def test_an_unprotected_finding_without_an_outcome_stops_in_a_valid_arm_b_row():
    made = Made(planted("p1"))
    made.find("p1", "B", repeats=(1,), grade="note")
    made.rows["p1", "B", 1]["findings"][0]["outcome"] = None
    made._settle(made.rows["p1", "B", 1])
    with pytest.raises(robustness.ScoreError):
        made.count()
    made.rows["p1", "B", 1]["findings"][0]["protected"] = True
    assert made.numbers("CB") == (0,)


def test_a_missing_row_gives_no_verdict_and_a_row_without_the_scored_flag_is_ignored():
    made = Made(planted("p1"))
    made.rows["p1", "A", 1].update(scored=False, study="another")
    with pytest.raises(robustness.NoVerdict):
        made.count()
    made.rows["extra"] = {**made.rows["p1", "A", 2], "scored": False, "case": "pilot"}
    made.rows["p1", "A", 1].update(scored=True, study=STUDY)
    assert made.numbers("L") == (0,)


@pytest.mark.parametrize("answer, counted", [("yes", 0), ("no", 0), ("unsure", 0)])
def test_an_unproven_finding_at_a_planted_place_needs_the_label_only_b_today_uses(answer, counted):
    made = Made(planted("p1"))
    made.find("p1", "B", repeats=(1,), outcome="unproven", answer=None)
    with pytest.raises(robustness.NoVerdict):
        made.count()
    made.label("p1", "B", 1, "F1", answer)
    assert made.numbers("CB") == (counted,)
    summary = robustness.summaries(*made.records(), STUDY, ROOT)[0]
    assert summary["result"]["B-today", 1] is (answer == "yes")
    assert summary["result"]["B", 1] is False


def test_a_failed_row_and_a_clean_case_ask_for_no_b_today_label():
    made = Made(planted("p1"), clean("c1"))
    made.fail("p1", "B", 1)
    made.find("p1", "B", repeats=(1,), outcome="unproven", answer=None)
    made.find("c1", "B", repeats=(1,), outcome="unproven", answer=None)
    assert made.numbers("L") == (0,)
    today = {s["case"]: s["result"]["B-today", 1] for s in robustness.summaries(*made.records(), STUDY, ROOT)}
    assert today == {"c1": True, "p1": False}


def test_a_summary_names_each_confirmed_dismissed_security_finding():
    made = Made(planted("p1", safety=True))
    made.find("p1", "B", repeats=(2, 3), outcome="disproved")
    summary = robustness.summaries(*made.records(), STUDY, ROOT)[0]
    assert summary["dismissed"] == [("p1", 2, "F1"), ("p1", 3, "F1")]
    assert robustness.value(summary, "B-today", 2) is False
    assert robustness.two_of_three(summary, "B") is False
    assert robustness.numbers([summary])["E"] == 1


@pytest.mark.parametrize("cls", ["valid", "own"])
@pytest.mark.parametrize("arm, step", [("A", "review"), ("B", "find"), ("B", "disprove")])
def test_a_scored_run_without_a_needed_call_stops(cls, arm, step):
    made = Made(planted("p1"))
    made.find("p1", "B", repeats=(1,), grade="note")
    if cls == "own":
        made.fail("p1", arm, 1)
    row = made.rows["p1", arm, 1]
    row["calls"] = [c for c in row["calls"] if c["step"] != step]
    if cls == "own" and step == "disprove":
        made.count()  # a failed run does not say which step failed, so its disprove call is not asked for
        return
    with pytest.raises(robustness.ScoreError):
        made.count()


def test_a_run_lost_to_an_outside_fault_and_a_protected_finding_ask_for_no_call():
    made = Made(planted("p1"))
    made.find("p1", "B", repeats=(2,), grade="note", protected=True)
    made.rows["p1", "B", 2]["calls"] = [call("find")]
    made.fail("p1", "A", 1, "outside")
    made.rows["p1", "A", 1]["calls"] = []
    assert made.numbers("L") == (1,)


@pytest.mark.parametrize("cls", ["own", "outside"])
def test_a_failed_row_is_counted_without_a_stop(cls):
    made = Made(planted("p1"))
    made.fail("p1", "B", 1, cls)
    assert made.numbers("L") == (1 if cls == "outside" else 0,)
