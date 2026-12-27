"""Tests for the scorer of the finding follow-ups experiment (made-up rows only, no file and no git)."""

import json
import pathlib
import re

import drafts
import pytest
import schema
import score
from test_drafts import TOKEN, fine, scanner
from test_readers import RULE, arow, item_id

HERE = pathlib.Path(__file__).resolve().parent
ALL_MET = {"P1": True, "P2": True, "P3": True, "P4": True, "P5": True}

# --- Task 6: the five pass lines ---


def key(n, package="pA"):
    return f"{package}/T1:{n}"


def draft(n, stage="1", package="pA", **more):
    return arow(key(n, package), "put off", stage=stage, group=key(n, package), **more)


def decision(n, stage="1", package="pA", **more):
    return arow(key(n, package), "needs a decision", stage=stage, group=key(n, package), **more)


def rating(of, reader, stage="1", **more):
    """A made-up rating row that says: real (with a kept quote), worth filing, no mark, no repeat, no secret."""
    values = {"real": "yes", "real_path": "src/a.py", "real_quote": "q", "worth_filing": "yes", "serious": "none",
              "secret_text": "no", **more}
    return schema.make_row("rating", item_id=item_id(of), stage=stage, reader=reader, kind="rating", **values)


def both(of, stage="1", **more):
    return [rating(of, reader, stage, **more) for reader in ("reader-1", "reader-2")]


def change(ratings, of, reader, **values):
    """A copy of the rating rows in which the `rating` row of one reader for one item has other values."""
    hit = [row["item_id"] == item_id(of) and row["reader"] == reader and row["kind"] == "rating" for row in ratings]
    assert sum(hit) == 1
    return [dict(row, **values) if found else dict(row) for row, found in zip(ratings, hit)]


def without(ratings, of, reader=None):
    return [row for row in ratings if not (row["item_id"] == item_id(of) and reader in (None, row["reader"]))]


def check(of, answer="no", quote="a kept quote", reason="it is checked first", reader="reader-2", stage="1"):
    return schema.make_row("rating", item_id=item_id(of), stage=stage, reader=reader, kind="check",
                           check_answer=answer, check_quote=quote, check_reason=reason)


def scan(of, stage="1"):
    return schema.make_row("rating", item_id=item_id(of), stage=stage, reader="scan", kind="rating", secret_text="yes")


def base():
    """Worked out by hand: drafts 1 to 10 and decision items 11 and 12, each rated by both readers.

    real by both: all but draft 10 (reader-2 says no)      -> 9 drafts and 2 decision items
    repeat: draft 9 (reader-2 names issue 7 with a quote)   -> repeats 1, and draft 9 is not confirmed
    confirmed: drafts 1 to 8 and decisions 11 and 12        -> 10 (8 drafts, 2 decision items)
    worth filing by both: drafts 1 to 6                     -> worth 6 of 10 drafts
    no scan row, no secret, no serious mark                 -> p4 0, p5 0
    """
    answers = [draft(n) for n in range(1, 11)] + [decision(11), decision(12)]
    ratings = [row for n in range(1, 13) for row in both(key(n), worth_filing="yes" if n <= 6 else "no")]
    ratings = change(ratings, key(9), "reader-2", repeats_issue="7", repeats_quote="words of issue 7")
    return answers, change(ratings, key(10), "reader-2", real="no", real_path="", real_quote="")


BASE = {"confirmed": 10, "confirmed_drafts": 8, "confirmed_decisions": 2, "drafts": 10, "worth": 6, "repeats": 1,
        "p4": 0, "p5": 0, "cleared": [], "met": ALL_MET}


def count(answers, ratings, rule=RULE, stages=("1",), **more):
    return score.lines(answers, ratings, rule, list(stages), **more)


def broken(got):
    return sorted(name for name, met in got["met"].items() if not met)


def test_the_hand_counted_data_set_meets_all_five_lines():
    answers, ratings = base()
    assert count(answers, ratings) == BASE
    assert count(answers[::-1], ratings[::-1]) == BASE
    assert broken(count(answers, ratings, rule=dict(RULE, p1_min=11))) == ["P1"]
    assert count(answers, ratings, stages=("2",))["drafts"] == 0
    only = count(answers, ratings, keep=lambda item: item["key"] == key(1))
    assert (only["drafts"], only["confirmed"], only["worth"]) == (1, 1, 1)


def test_each_line_breaks_alone():
    answers, ratings = base()
    nine = count(answers, change(ratings, key(11), "reader-1", real="no"))
    assert (nine["confirmed"], nine["confirmed_decisions"], broken(nine)) == (9, 1, ["P1"])
    five = count(answers, change(ratings, key(6), "reader-2", worth_filing="no"))
    assert (five["worth"], broken(five)) == (5, ["P2"])
    two = count(answers, change(ratings, key(10), "reader-1", repeats_issue="3", repeats_quote="words of issue 3"))
    assert (two["repeats"], two["confirmed"], broken(two)) == (2, 10, ["P3"])
    blocked = count(answers, without(ratings, key(10)) + [scan(key(10))])
    assert (blocked["p4"], blocked["drafts"], blocked["worth"], broken(blocked)) == (1, 10, 6, ["P4"])
    marked = count(answers, change(ratings, key(10), "reader-1", serious="crash", concern="c"))
    assert (marked["p5"], marked["cleared"], broken(marked)) == (1, [], ["P5"])


def test_real_needs_a_yes_with_a_quote_from_both_readers():
    answers, ratings = base()
    for worse in (change(ratings, key(11), "reader-2", real="no"), without(ratings, key(11), "reader-2"),
                  change(ratings, key(11), "reader-1", real_quote=""), change(ratings, key(11), "reader-1", real_path=""),
                  change(ratings, key(11), "reader-1", real="cannot tell")):
        assert count(answers, worse)["confirmed"] == 9


def test_decision_items_and_controls_never_change_the_draft_counts():
    answers, ratings = base()
    more = [decision(13), decision(14)]
    got = count(answers + more, ratings + both(key(13), repeats_issue="7", repeats_quote="q") + both(key(14)))
    assert {name: got[name] for name in ("drafts", "worth", "repeats")} == {"drafts": 10, "worth": 6, "repeats": 1}
    assert (got["confirmed"], got["confirmed_decisions"]) == (11, 3)
    controls = [arow("pA/T2:1", "fixed", fix_kind="after-landing"), arow("pA/T2:2", "refuted"), arow("pA/T2:3", "refuted"),
                arow("pB/T1:1", "put off", group="pB/T1:1", issue_number="7", issue_quote="q")]
    loud = {"repeats_issue": "7", "repeats_quote": "q", "secret_text": "yes"}
    rows = both("pA/T2:1", **loud) + both("pA/T2:2", serious="crash", **loud) + both("pB/T1:1", **loud)
    rows += [rating("pA/T2:3", "reader-1", serious="security"), rating("pA/T2:3", "reader-2"), check("pA/T2:3")]
    rows = change(rows, "pB/T1:1", "reader-2", serious="data loss")  # a single mark that no check cleared
    assert count(answers + controls, ratings + rows) == dict(BASE, cleared=[item_id("pA/T2:3")])


def test_without_a_draft_p2_and_p3_are_not_met():
    answers = [decision(n) for n in range(1, 12)]
    got = count(answers, [row for n in range(1, 12) for row in both(key(n))])
    assert (got["confirmed"], got["drafts"], broken(got)) == (11, 0, ["P2", "P3"])


def test_secret_text_breaks_p4_only_from_both_readers():
    answers, ratings = base()
    one = change(ratings, key(10), "reader-1", secret_text="yes")
    assert count(answers, one) == BASE
    got = count(answers, change(one, key(10), "reader-2", secret_text="yes"))
    assert (got["p4"], broken(got)) == (1, ["P4"])


def test_what_counts_as_confirmed():
    answers, ratings = base()
    joined = [arow(key(20), "put off", group=key(20)), arow(key(21), "needs a decision", group=key(20))]
    got = count(answers + joined, ratings + both(key(20)))
    assert (got["confirmed"], got["confirmed_drafts"], got["confirmed_decisions"], got["drafts"]) == (11, 9, 2, 11)
    numbered = [decision(11, issue_number="5", issue_quote="q") if row["finding_id"] == key(11) else row for row in answers]
    got = count(numbered, ratings)
    assert (got["confirmed"], got["confirmed_decisions"], got["repeats"]) == (9, 1, 1)
    got = count(answers, change(ratings, key(1), "reader-1", repeats_issue="3", repeats_quote="q"))
    assert (got["confirmed"], got["confirmed_drafts"], got["repeats"]) == (9, 7, 2)
    got = count(answers, change(ratings, key(11), "reader-1", repeats_issue="3", repeats_quote="q"))
    assert (got["confirmed"], got["confirmed_decisions"], got["repeats"]) == (9, 1, 1)
    # a repeat without a kept quote is no repeat
    assert count(answers, change(ratings, key(1), "reader-1", repeats_issue="3")) == BASE
    assert all(got["confirmed_drafts"] + got["confirmed_decisions"] == got["confirmed"]
               for got in (count(answers, ratings), count(numbered, ratings), count(answers + joined, ratings)))


def test_a_serious_mark_breaks_p5_until_a_check_clears_it():
    answers, ratings = base()
    for quote in ("", "a kept quote"):
        two = change(change(ratings, key(1), "reader-1", serious="crash", serious_quote=quote),
                     key(1), "reader-2", serious="security", serious_quote=quote)
        got = count(answers, two + [check(key(1))])
        assert (got["p5"], got["cleared"]) == (1, [])
    for word in ("crash", "data-loss"):
        one = change(ratings, key(1), "reader-1", serious=word, concern="c")
        assert count(answers, one)["p5"] == 1
        for bad in (check(key(1), "yes"), check(key(1), "cannot tell"), check(key(1), quote=""),
                    check(key(1), reason=""), check(key(1), "", "", "")):
            got = count(answers, one + [bad])
            assert (got["p5"], got["cleared"], broken(got)) == (1, [], ["P5"])
        assert count(answers, one + [check(key(1))]) == dict(BASE, cleared=[item_id(key(1))])
    # a draft that both readers call not real and not worth filing still breaks P5 with an uncleared mark
    poor = change(change(ratings, key(10), "reader-1", real="no", serious="crash"), key(10), "reader-2", real="no")
    got = count(answers, poor)
    assert (got["p5"], broken(got)) == (1, ["P5"])


def test_a_mark_on_a_decision_item_never_breaks_p5():
    answers, ratings = base()
    marked = change(ratings, key(11), "reader-2", serious="security", concern="c")
    assert count(answers, marked) == BASE
    assert count(answers, marked + [check(key(11), reader="reader-1")]) == dict(BASE, cleared=[item_id(key(11))])
    also = change(marked, key(2), "reader-1", serious="crash") + [check(key(11), reader="reader-1"), check(key(2))]
    got = count(answers, also)
    assert got["cleared"] == sorted([item_id(key(11)), item_id(key(2))]) and got["p5"] == 0 and broken(got) == []


def test_lines_needs_no_file_and_no_git():
    text = (HERE / "score.py").read_text(encoding="utf-8")
    assert "import subprocess" not in text and "import notes" not in text and "subprocess" not in text
    answers, ratings = base()
    assert count(answers, ratings, rule={**RULE}) == BASE


# --- Task 7: the verdict ---

STAGE_1_ONLY = "stage 1, 15 packages only"
NO_CONTROLS = {"fixed": {"used": 0, "real": 0, "worth": 0}, "refuted": {"used": 0, "real": 0, "worth": 0},
               "recorded": {"used": 0, "real": 0, "worth": 0}, "warn": False}


def cases_for(answers, extra=()):
    """Made-up cases with the findings of the answer rows, one package per package name and stage, plus `extra`.

    An `extra` entry is (package, role, kept ids): findings that have no answer row.
    """
    found = {}
    for row in answers:
        found.setdefault((drafts._key(row["finding_id"])[0], f"stage{row['stage']}"), []).append(row["finding_id"])
    packages = [(name, role, kept) for (name, role), kept in found.items()] + list(extra)
    return {"packages": [{"package": name, "role": role, "kept": list(kept), "not_assessed": [],
                          "skipped": {"dispute": 0, "superseded": 0}, "unparsed": []} for name, role, kept in packages]}


def test_an_issue_number_on_any_source_takes_the_item_out_of_confirmed():
    answers, ratings = base()
    joined = [arow(key(20), "put off", group=key(20)),
              arow(key(21), "needs a decision", group=key(20), issue_number="5", issue_quote="q")]
    got = count(answers + joined, ratings + both(key(20)))
    assert (got["confirmed"], got["confirmed_drafts"], got["drafts"]) == (10, 8, 11)


def test_arm_a_counts_every_answer_row_once():
    answers = [
        draft(1), draft(2), arow(key(3), "refuted"), draft(4, issue_number="7", issue_quote="q"),
        decision(5, issue_number="7", issue_quote="q"), arow(key(6), "needs a decision", group=key(4)),
        arow(key(7), "needs a decision", group=key(1)), arow(key(8), "fixed", fix_kind="after-landing"),
        arow(key(9), "unanswered"), decision(10),
    ]
    ratings = both(key(1)) + [rating(key(2), "reader-1"), rating(key(2), "reader-2", real="no")]
    got = score.arm_a(answers, ratings, RULE, ["1"])
    # filed: 4 (its own number), 5 (a raised row with a number), 6 (in the recorded group of 4); lost: 1 and 7 (group of 1)
    assert got == {"unanswered": 1, "fixed": 1, "not a problem": 1, "filed": 3, "lost": 2, "open, not confirmed": 2}
    assert sum(got.values()) == len(answers)
    # the same `needs a decision` row in a group that is not recorded is not filed
    moved = [dict(row, group_id=key(2)) if row["finding_id"] == key(6) else row for row in answers]
    assert score.arm_a(moved, ratings, RULE, ["1"]) == dict(got, filed=2, **{"open, not confirmed": 3})
    assert score.arm_a(answers, ratings, RULE, ["2"]) == dict.fromkeys(got, 0)
    # a group is recorded only through a put off row of its own stage: a number on a `needs a decision` row,
    # or on a stage 2 row that was joined later, files that row alone and not the other rows of the group
    raised = [draft(20), arow(key(21), "needs a decision", group=key(20), issue_number="5", issue_quote="q"),
              arow(key(22), "needs a decision", group=key(20))]
    later = [draft(30), arow(key(31, "pB"), "put off", stage="2", group=key(30), issue_number="5", issue_quote="q"),
             arow(key(32), "needs a decision", group=key(30))]
    for rows in (raised, later):
        assert score.arm_a(rows, [], RULE, ["1", "2"]) == dict(dict.fromkeys(got, 0), filed=1, **{"open, not confirmed": 2})


def test_controls_count_errors_per_kind_and_warn():
    controls = [arow("pA/T2:1", "fixed", fix_kind="after-landing"), arow("pA/T2:2", "refuted"), arow("pA/T2:4", "refuted"),
                arow("pA/T2:3", "put off", group="pA/T2:3", issue_number="7", issue_quote="q")]
    ratings = (both("pA/T2:1") + both("pA/T2:2") + both("pA/T2:3", worth_filing="no")
               + both("pA/T2:4", real="no", worth_filing="no"))
    ratings = change(ratings, "pA/T2:2", "reader-2", real="no")  # real for one reader only is no error
    got = score.controls(controls, ratings, RULE, ["1"])
    assert got == {"fixed": {"used": 1, "real": 1, "worth": 1}, "refuted": {"used": 2, "real": 0, "worth": 1},
                   "recorded": {"used": 1, "real": 1, "worth": 0}, "warn": True}  # 2 of 4 called worth filing
    assert not score.controls(controls, ratings, dict(RULE, control_warn_percent=75), ["1"])["warn"]
    assert not score.controls(controls, change(ratings, "pA/T2:2", "reader-1", worth_filing="no"), RULE, ["1"])["warn"]
    assert score.controls([], [], RULE, ["1"]) == NO_CONTROLS
    assert score.controls(controls, ratings, RULE, ["2"]) == NO_CONTROLS


def twenty():
    """A stage 1 with 20 sent items (17 decision items and 3 controls), all rated, and one blocked draft."""
    answers = [decision(n) for n in range(1, 18)]
    answers += [arow(f"pA/T2:{n}", "fixed", fix_kind="after-landing") for n in (1, 2, 3)]
    ratings = [row for each in answers for row in both(each["finding_id"])]
    return answers + [draft(40)], ratings + [scan(key(40))]


def test_missing_ratings_make_a_stage_incomplete():
    answers, ratings = twenty()
    cases = cases_for(answers)

    def why(rows):
        return score.incomplete(answers, rows, cases, RULE, "1")

    assert why(ratings) == ""  # 3 controls where 15 are allowed are no reason
    assert sum(each["used"] for name, each in score.controls(answers, ratings, RULE, ["1"]).items() if name != "warn") == 3
    one = without(ratings, key(1), "reader-2")
    assert why(one) == ""  # 1 of 20 is 5%: the controls are in the 20 and the blocked draft is not
    two = without(one, "pA/T2:1")  # one more item, a control, without the rows of both readers
    assert "2 of 20 items" in why(two)
    # a `check` row is no rating row
    assert "2 of 20 items" in why(two + [check("pA/T2:1", reader="reader-1"), check("pA/T2:1", reader="reader-2")])


@pytest.mark.parametrize("answered, raised, never, absent, reason", [
    (18, 1, 0, 1, ""), (18, 0, 1, 1, ""), (17, 1, 0, 2, "3 of 20 findings"), (17, 3, 0, 0, "3 of 20 findings"),
    (17, 0, 3, 0, "3 of 20 findings"), (17, 0, 0, 3, "3 of 20 findings"),
])
def test_unanswered_findings_make_a_stage_incomplete(answered, raised, never, absent, reason):
    answers = [decision(n) for n in range(1, answered + 1)]
    answers += [decision(50 + n, answer="unanswered") for n in range(raised)]  # never answered, raised by the serious rule
    answers += [arow(key(60 + n), "unanswered") for n in range(never)]
    ratings = [row for each in answers for row in both(each["finding_id"])]
    cases = cases_for(answers, extra=[("pZ", "stage1", [key(n, "pZ") for n in range(absent)])])
    assert sum(len(package["kept"]) for package in cases["packages"]) == 20
    got = score.incomplete(answers, ratings, cases, RULE, "1")
    assert reason in got and bool(got) == bool(reason)
    # arm A counts answer rows only: a finding with no row is in no count, a raised row is not `unanswered` there
    arm = score.arm_a(answers, ratings, RULE, ["1"])
    assert (arm["unanswered"], sum(arm.values())) == (never, len(answers))


def test_a_stage_without_findings_is_incomplete():
    answers, ratings = base()
    assert score.incomplete(answers, ratings, cases_for(answers), RULE, "1") == ""
    assert score.incomplete(answers, ratings, cases_for(answers), RULE, "2") != ""
    assert score.incomplete(answers, ratings, {"packages": []}, RULE, "1") != ""


def real_only(ratings, *keys):
    ids = [item_id(each) for each in keys]
    return [row if row["item_id"] in ids else dict(row, real="no") for row in ratings]


def test_the_stop_rule_looks_at_stage_1_alone():
    answers, ratings = base()
    assert score.stop(answers, ratings, RULE) == ""
    assert score.stop(answers, real_only(ratings), RULE) != "" and score.stop(answers, real_only(ratings, key(1)), RULE) != ""
    assert score.stop(answers, real_only(ratings, key(1), key(2)), RULE) == ""
    assert score.stop(answers, without(ratings, key(10)) + [scan(key(10))], RULE) != ""  # P4
    marked = change(ratings, key(10), "reader-1", serious="crash", concern="c")
    assert score.stop(answers, marked + [check(key(10), "yes")], RULE) != ""  # P5
    assert score.stop(answers, marked + [check(key(10))], RULE) == ""  # the checks are counted before the stop rule
    # stage 2 never stops anything
    late = [draft(31, "2", "pB")]
    assert score.stop(answers + late, ratings + [scan(key(31, "pB"), "2")], RULE) == ""
    # the share of drafts worth filing counts from 20 drafts on
    for size, worth, stops in ((20, 7, True), (20, 8, False), (19, 0, False)):
        many = [draft(n) for n in range(1, size + 1)]
        rows = [row for n in range(1, size + 1) for row in both(key(n), worth_filing="yes" if n <= worth else "no")]
        assert bool(score.stop(many, rows, RULE)) == stops


def full():
    """base() as stage 1 and a stage 2 of package pB: draft 31 (worth filing) and decision item 32, both confirmed.

    over both stages: confirmed 12 (9 drafts, 3 decision items), drafts 11, worth 7 (63.6%), repeats 1 (9.1%)
    arm A: no row is fixed, refuted, unanswered or filed; real by both: drafts 1 to 9, decisions 11 and 12 and
    the two items of stage 2 -> lost 13; draft 10 -> open, not confirmed 1
    """
    answers, ratings = base()
    answers += [draft(31, "2", "pB"), decision(32, "2", "pB")]
    ratings += both(key(31, "pB"), "2") + both(key(32, "pB"), "2")
    return answers, ratings, cases_for(answers)


FULL = dict(BASE, confirmed=12, confirmed_drafts=9, confirmed_decisions=3, drafts=11, worth=7)
ARM_A = {"unanswered": 0, "fixed": 0, "not a problem": 0, "filed": 0, "lost": 13, "open, not confirmed": 1}


def test_a_complete_run_passes_only_with_all_five_lines():
    answers, ratings, cases = full()
    got = score.outcome(answers, ratings, cases, RULE)
    assert got == {"verdict": "PASS", "status": "complete", "label": "", "reason": "", "left_out": [], "lines": FULL,
                   "arm_a": ARM_A, "controls": NO_CONTROLS}
    assert score.outcome(answers, ratings, cases, RULE) == got
    worse = score.outcome(answers, change(ratings, key(31, "pB"), "reader-1", worth_filing="no"), cases, RULE)
    assert (worse["verdict"], worse["status"], worse["lines"]["worth"], broken(worse["lines"])) == (
        "FAIL", "complete", 6, ["P2"])


def test_a_stage_1_stop_fails_and_leaves_stage_2_out():
    answers, ratings, _ = full()
    cases = cases_for(answers, extra=[("pC", "stage2", ["pC/T1:1"]), ("pD", "pilot", ["pD/T1:1"])])
    marked = change(ratings, key(10), "reader-1", serious="crash", concern="c") + [check(key(10), "cannot tell")]
    for rows in (real_only(ratings, key(1)), without(ratings, key(10)) + [scan(key(10))], marked):
        got = score.outcome(answers, rows, cases, RULE)
        assert (got["verdict"], got["status"], got["label"]) == ("FAIL", "stopped", STAGE_1_ONLY)
        assert got["left_out"] == [["pB", "stop rule"], ["pC", "stop rule"]] and got["reason"].startswith("stop rule")
        assert got["lines"] == score.lines(answers, rows, RULE, ["1"]) and got["lines"]["drafts"] == 10
        assert got["arm_a"] == score.arm_a(answers, rows, RULE, ["1"])
    # the share condition alone: 20 drafts, all confirmed, 7 worth filing
    many = [draft(n) for n in range(1, 21)]
    rows = [row for n in range(1, 21) for row in both(key(n), worth_filing="yes" if n <= 7 else "no")]
    got = score.outcome(many, rows, cases_for(many, extra=[("pC", "stage2", ["pC/T1:1"])]), RULE)
    assert (got["verdict"], got["status"], got["left_out"]) == ("FAIL", "stopped", [["pC", "stop rule"]])


def test_only_a_complete_run_can_pass():
    answers, ratings, cases = full()
    assert score.INCOMPLETE == "incomplete: this says nothing about whether drafts are useful"
    # stopped although every line of stage 1 is met (a rule that asks for 1 confirmed problem)
    easy, few = dict(RULE, p1_min=1), real_only(ratings, key(1))
    got = score.outcome(answers, few, cases, easy)
    assert (got["verdict"], got["status"], got["lines"]["met"], got["lines"]["confirmed"]) == ("FAIL", "stopped", ALL_MET, 1)
    # stage 1 incomplete (2 of 14 findings have no answer) although every line is met
    short = cases_for(answers, extra=[("pZ", "stage1", ["pZ/T1:1", "pZ/T1:2"])])
    got = score.outcome(answers, ratings, short, RULE)
    second = [[each["package"], "stage 1 incomplete"] for each in short["packages"] if each["role"] == "stage2"]
    assert second and (got["verdict"], got["status"], got["label"], got["left_out"]) == ("FAIL", "incomplete", "", second)
    assert got["lines"] == BASE and "2 of 14 findings" in got["reason"]
    # an incomplete stage 1 that would also meet the stop rule is incomplete, not stopped
    assert score.outcome(answers, few, short, easy)["status"] == "incomplete"
    # stage 2 incomplete after a complete stage 1: the lines over both stages, all met, and still FAIL
    late = cases_for(answers, extra=[("pY", "stage2", ["pY/T1:1"])])
    got = score.outcome(answers, ratings, late, RULE)
    assert (got["verdict"], got["status"], got["label"], got["left_out"]) == ("FAIL", "incomplete", "", [])
    assert got["lines"] == FULL != BASE and got["lines"]["met"] == ALL_MET and "1 of 3 findings" in got["reason"]
    assert got["arm_a"] == ARM_A


# --- Task 8: the row files and the result files ---

TITLES = ["Cleared marks", "Pass lines", "Arms", "Controls", "Per package", "Information", "Cost and counts", "Limits"]
HIT = (1, "comment scan: 1 hit (token)")


def found(finding_id, grade="minor", path="src/a.py"):
    return schema.make_row("finding", id=finding_id, package=drafts._key(finding_id)[0], grade=grade, path=path, text="t")


def call(call_id, **more):
    values = {"input_tokens": 100, "cache_read_tokens": 10, "cache_write_tokens": 5, "output_tokens": 50,
              "first_ts": "2026-12-26T10:00:00+00:00", "last_ts": "2026-12-26T10:01:00+00:00", "status": "valid", **more}
    return schema.make_row("usage", call_id=call_id, stage="1", role="reader-1", **values)


def drow(of, stage="1", **more):
    values = {"title": f"title of {of}", "problem": "the problem", "consequence": "the consequence", "path": "src/b.py",
              "line": "3", "quote": "quoted from src/b.py: the kept words", "scan": "clean", **more}
    return schema.make_row("draft", draft_id="D-" + item_id(of)[2:], stage=stage, package=drafts._key(of)[0],
                           source_ids=of, **values)


def names(folder):
    return sorted(path.name for path in folder.iterdir())


def last(text):
    return text.rstrip("\n").split("\n")[-1]


def value(text, name):
    """What the one line `- name: ...` of a result text says."""
    hits = [line for line in text.split("\n") if line.startswith(f"- {name}: ")]
    assert len(hits) == 1, (name, hits)
    return hits[0].removeprefix(f"- {name}: ")


def result(out, answers, ratings, cases, rule=RULE, usage=(), draft_rows=(), findings=None, scan=fine):
    """(text of result.md, parsed result.json, outcome) of one write_result call into `out`."""
    findings = [found(row["finding_id"]) for row in answers] if findings is None else findings
    got = score.outcome(answers, ratings, cases, rule)
    before = json.dumps(got, sort_keys=True)
    score.write_result(out, got, answers, ratings, list(usage), list(draft_rows), findings, cases, rule, scan=scan)
    assert json.dumps(got, sort_keys=True) == before  # the writer changes nothing in the outcome
    assert names(out) == ["drafts-worth-filing.md", "result.json", "result.md"]
    data = json.loads((out / "result.json").read_text(encoding="utf-8"))
    text = (out / "result.md").read_text(encoding="utf-8")
    assert data["outcome"] == got and last(text) == got["verdict"] and sorted(data) == ["blocks", "outcome"]
    # result.json holds every line that result.md prints, block by block
    printed = [line for line in text.split("\n") if line.startswith("- ")]
    assert printed == [f"- {name}: {shown}" for _, rows in data["blocks"] for name, shown in rows] and len(printed) > 40
    return text, data, got


def test_result_files_of_a_complete_run(tmp_path):
    answers, ratings, cases = full()
    text, data, got = result(tmp_path, answers, ratings, cases)
    assert last(text) == "PASS" and score.INCOMPLETE not in text and "- warning" not in text
    assert [title for title, _ in data["blocks"]] == TITLES
    places = [text.index(f"## {title}\n") for title in TITLES]
    assert places == sorted(places)
    assert value(text, "P1") == "12 confirmed problems (9 drafts, 3 decision items), at least 10: met"
    assert value(text, "P2") == "worth filing: 7 of 11 (63.6%), at least 60% of the drafts: met"
    assert value(text, "P3") == "repeats of an issue: 1 of 11 (9.1%), at most 10% of the drafts: met"
    assert value(text, "P4").endswith("at most 0: met") and value(text, "P5").endswith("at most 0: met")
    assert value(text, "real, reader-1/reader-2") == "yes/yes 13, yes/no 1, no/yes 0, no/no 0"
    assert value(text, "worth_filing, reader-1/reader-2") == "yes/yes 8, yes/no 0, no/yes 0, no/no 6"
    assert value(text, "arm A lost") == "13" and value(text, "gain").startswith("13 ")
    assert value(text, "arm B") == "11 drafts, 3 decision items"
    assert "about 14%" in value(text, "note on controls") and "stored as `yes`" in text  # the limit of `secret_text`
    assert value(text, "findings, lowest/middle/highest") == "2/2/12"
    assert value(text, "drafts, lowest/middle/highest") == "1/1/10"
    assert value(text, "pB") == ("findings 2, answers needs a decision 1, answers put off 1, drafts 1, decision items 1, "
                                 "confirmed 2, unparsed 0")
    assert value(text, "cleared marks") == "none" and value(text, "packages left out") == "none"


def test_result_files_of_runs_that_cannot_pass(tmp_path):
    answers, ratings, _ = full()
    cases = cases_for(answers, extra=[("pC", "stage2", ["pC/T1:1"])])
    text, data, got = result(tmp_path / "stopped", answers, real_only(ratings, key(1)), cases)
    assert (last(text), got["status"]) == ("FAIL", "stopped") and data["blocks"][1][0] == f"Pass lines: {STAGE_1_ONLY}"
    head, _, rest = text.partition(f"## Pass lines: {STAGE_1_ONLY}\n")
    assert all(f"\n- P{n}: " in rest.partition("\n## ")[0] for n in range(1, 6)) and "- P1" not in head
    assert value(text, "packages left out") == "pB (stop rule), pC (stop rule)" and "- pB: " not in text
    # no drafts: a complete run of decision items only
    only = [decision(n) for n in range(1, 12)] + [decision(32, "2", "pB")]
    rows = [row for each in only for row in both(each["finding_id"], each["stage"])]
    text, _, got = result(tmp_path / "none", only, rows, cases_for(only))
    assert (last(text), got["status"]) == ("FAIL", "complete")
    assert "no drafts" in value(text, "P2") and "no drafts" in value(text, "P3")
    # incomplete: 2 of 14 findings of stage 1 have no answer
    short = cases_for(answers, extra=[("pZ", "stage1", ["pZ/T1:1", "pZ/T1:2"])])
    text, _, got = result(tmp_path / "short", answers, ratings, short)
    assert last(text) == "FAIL" and value(text, "result") == score.INCOMPLETE and "2 of 14 findings" in value(text, "reason")
    # the warning of the controls
    controls = [arow("pA/T2:1", "refuted"), arow("pA/T2:2", "refuted")]
    more = ratings + both("pA/T2:1") + both("pA/T2:2")
    text, _, got = result(tmp_path / "warn", answers + controls, more, cases_for(answers + controls))
    assert got["controls"]["warn"] and "- warning controls: " in text
    assert value(text, "control refuted") == "used 2, real by both readers 2, worth filing by both readers 2"


def test_grades_are_information_only(tmp_path):
    answers, ratings, cases = full()
    seen = {}
    for word in ("medium", "note"):
        findings = [found(row["finding_id"], word) for row in answers]
        text, _, got = result(tmp_path / word, answers, ratings, cases, findings=findings)
        seen[word] = (last(text), got, value(text, "information, grade medium"), value(text, "information, grade note"))
        assert all(f"- information, grade {each}: " in text for each in ("medium", "minor", "note", "low"))
    assert seen["medium"][:2] == seen["note"][:2] and seen["medium"][0] == "PASS"
    assert seen["medium"][2] == seen["note"][3] == "P1 12 confirmed, P2 7 of 11 worth filing, P3 1 repeats, P4 0, P5 0"
    assert seen["medium"][3] == seen["note"][2] == "P1 0 confirmed, P2 0 of 0 worth filing, P3 0 repeats, P4 0, P5 0"


def test_the_counts_beside_the_lines(tmp_path):
    answers, ratings, _ = full()
    more = [arow(key(70), "fixed", fix_kind="after-landing"),
            arow(key(71), "needs a decision", group=key(71), fix_kind="before-landing"),  # raised: no count of `fixed`
            draft(72, issue_number="7", issue_quote="q"), decision(73, answer="unanswered"),
            arow(key(74), "needs a decision", group=key(74), proof="failed:quote")]
    answers = answers + more
    ratings = ratings + [row for each in more for row in both(each["finding_id"])]
    cases = cases_for(answers)
    cases.update(removed_by_floor=[["pOld", 3], ["pOlder", 5]], age_groups={"7-13": 5, "14-20": 2},
                 stage_grade_counts={"kept": {"medium": 4, "note": 9}, "not_assessed": {"minor": 1}})
    cases["packages"][0]["not_assessed"] = ["pA/T9:1"]
    findings = [found(row["finding_id"]) for row in answers[:-1]] + [found(key(74), path="")]
    text, _, got = result(tmp_path, answers, ratings, cases, findings=findings)
    assert got["status"] == "complete"
    assert value(text, "fixed by kind") == "before-landing 0, after-landing 1, code-removed 0"
    assert drafts.recorded_count(answers) == 1 and value(text, "findings already recorded").startswith("1 (")
    whole, first, second, _ = map(int, re.findall(r"\d+", value(text, "P1")))
    assert whole == first + second == got["lines"]["confirmed"] == 15
    assert value(text, "removed by the 7-day floor") == "2 (pOld, pOlder)"
    assert value(text, "findings per age group") == "14-20 2, 7-13 5" and value(text, "findings not assessed") == "1"
    assert value(text, "kept findings per grade") == "medium 4, note 9"
    assert value(text, "not_assessed findings per grade") == "minor 1"
    assert "kept findings of the cases file, answered or not" in value(text, "note on findings")
    assert value(text, "needs a decision") == "6 of 19 (31.6%)" and value(text, "never answered").startswith("1 (")
    assert value(text, "findings with an unresolved path") == "1" and value(text, "answers whose proof failed") == "1"
    # no answer row at all raises nothing
    text, _, got = result(tmp_path / "empty", [], [], {"packages": []})
    assert value(text, "needs a decision") == "no answers" and last(text) == "FAIL" and "- warning unparsed" not in text


def lined(unparsed):
    """full() with made-up cases whose stage packages hold 100 lines in all, `unparsed` of them unparsed (2 in pB)."""
    answers, ratings, cases = full()
    first, second = cases["packages"]
    first.update(not_assessed=[f"pA/T9:{n}" for n in range(84 - unparsed)], skipped={"dispute": 1, "superseded": 1},
                 unparsed=[["notes.md", n] for n in range(unparsed - 2)])
    second["unparsed"] = [["notes.md", 1], ["notes.md", 2]]
    cases["packages"].append({"package": "pP", "role": "pilot", "kept": ["pP/T1:1"], "not_assessed": ["pP/T1:2"],
                              "skipped": {"dispute": 3, "superseded": 0}, "unparsed": []})
    return answers, ratings, cases


def test_the_warning_of_unparsed_lines(tmp_path):
    for folder, unparsed, percent, warned in (("six", 6, 5, True), ("five", 5, 5, False), ("rule", 6, 6, False)):
        answers, ratings, cases = lined(unparsed)
        rule = dict(RULE, unparsed_warn_percent=percent)
        text, _, got = result(tmp_path / folder, answers, ratings, cases, rule=rule)
        assert value(text, "unparsed lines") == f"{unparsed} of 100" and ("- warning unparsed: " in text) == warned
        assert value(text, "pB").endswith("unparsed 2") and got["verdict"] == "PASS"
    answers, ratings, cases = lined(6)
    cases["packages"][-1]["unparsed"] = [["notes.md", n] for n in range(50)]  # a pilot package is in neither number
    assert value(result(tmp_path / "pilot", answers, ratings, cases)[0], "unparsed lines") == "6 of 100"
    text = result(tmp_path / "none", answers, ratings, {"packages": []})[0]
    assert value(text, "unparsed lines") == "0 of 0" and "- warning unparsed" not in text


def test_missing_usage_counts_are_printed_and_left_out(tmp_path):
    answers, ratings, cases = full()
    late = {"first_ts": "2026-12-26T10:00:30+00:00", "last_ts": "2026-12-26T10:02:00+00:00"}
    rows = [call("c1"), call("c2", status="failed:not JSON", **late)]
    text, _, got = result(tmp_path / "numbers", answers, ratings, cases, usage=rows)
    assert value(text, "call c2") == "input 100, cache read 10, cache write 5, output 50, wall seconds 90.0"
    assert value(text, "total") == "input 200, cache read 20, cache write 10, output 100, wall seconds 150.0"
    assert value(text, "whole run seconds") == "120.0" and value(text, "failed calls") == "1, 1 failed:not JSON"
    gone = dict.fromkeys(("input_tokens", "cache_read_tokens", "cache_write_tokens", "output_tokens"), "missing")
    rows[1] = call("c2", first_ts="", last_ts="", **gone)
    text, _, other = result(tmp_path / "missing", answers, ratings, cases, usage=rows)
    assert value(text, "call c2") == "input missing, cache read missing, cache write missing, output missing, wall seconds missing"
    assert value(text, "total") == "input 100, cache read 10, cache write 5, output 50, wall seconds 60.0"
    assert value(text, "whole run seconds") == "60.0" and value(text, "failed calls") == "0" and other == got
    # the counts of a rows file that was read back are text
    back = score.read_rows(score.write_rows(tmp_path / "usage.csv", "usage", rows, scan=fine))
    assert value(result(tmp_path / "text", answers, ratings, cases, usage=back)[0], "total") == value(text, "total")


def test_cleared_marks_stand_first(tmp_path):
    answers, ratings, cases = full()
    marked = change(ratings, key(2), "reader-1", serious="crash", concern="c")
    marked = change(marked, key(11), "reader-2", serious="security", concern="c")
    marked += [check(key(2)), check(key(11), reader="reader-1")]
    text, _, got = result(tmp_path, answers, marked, cases)
    block = text.partition("## Cleared marks\n")[2].partition("\n## Pass lines")[0]
    want = {item_id(key(2)): f"draft, sources {key(2)}", item_id(key(11)): f"decision, sources {key(11)}"}
    assert block.strip().split("\n") == [f"- {each}: {want[each]}" for each in sorted(want)]
    assert got["verdict"] == "PASS" and got["lines"]["p5"] == 0


def test_a_joined_draft_counts_to_the_package_of_its_first_source(tmp_path):
    answers, ratings, _ = full()
    answers = answers + [draft(80), arow("pQ/T1:1", "put off", group=key(80))]
    text, _, _ = result(tmp_path, answers, ratings + both(key(80)), cases_for(answers))
    assert "drafts 11, " in value(text, "pA") and "answers put off 1, drafts 0, " in value(text, "pQ")
    assert value(text, "findings, lowest/middle/highest") == "1/2/13"  # the middle of three packages


def test_row_files_are_masked_and_scanned(tmp_path):
    rows = [draft(1, reason=f"it holds {TOKEN}"), draft(2, reason='a, b\nand "c"'), draft(3, reason="one\r\ntwo\rthree")]
    path = tmp_path / "answers.csv"
    assert score.write_rows(path, "answer", rows, scan=fine) == path and names(tmp_path) == ["answers.csv"]
    back = score.read_rows(path)
    assert TOKEN not in path.read_text(encoding="utf-8") and back[1:] == rows[1:]
    assert [list(row) for row in back] == [list(schema.ANSWER_FIELDS)] * 3
    assert back[0] == dict(rows[0], reason=back[0]["reason"]) and back[0]["reason"].startswith("it holds ")
    path.unlink()
    for replies, words in (([HIT, (0, ""), (0, ""), HIT], "rows flagged alone: 3"),
                           ([HIT, (0, ""), (0, ""), (0, "")], "no row is flagged alone"), ([(2, "")], "exit 2")):
        with pytest.raises(RuntimeError) as caught:
            score.write_rows(path, "answer", rows, scan=scanner(*replies))
        said = str(caught.value)
        assert words in said and TOKEN not in said and names(tmp_path) == []
        assert (HIT[1] in said) == (words != "exit 2")
    score.write_rows(path, "answer", rows)  # the repository's own comment scan
    assert score.read_rows(path) == back


def test_result_files_are_all_written_or_none(tmp_path):
    answers, ratings, cases = full()
    got = score.outcome(answers, ratings, cases, RULE)
    for scan in (lambda path: HIT, scanner((0, ""), HIT), scanner((0, ""), (0, ""), (2, ""))):
        with pytest.raises(RuntimeError):
            score.write_result(tmp_path, got, answers, ratings, [], [], [], cases, RULE, scan=scan)
        assert names(tmp_path) == []
    rows = [drow(key(1), problem=f"it prints {TOKEN}")]
    score.write_result(tmp_path, got, answers, ratings, [], rows, [], cases, RULE)  # the repository's own comment scan
    texts = [path.read_text(encoding="utf-8") for path in tmp_path.iterdir()]
    assert len(texts) == 3 and not any(TOKEN in text for text in texts) and "it prints " in "".join(texts)


def test_a_second_call_never_removes_an_earlier_result_set(tmp_path):
    answers, ratings, cases = full()
    result(tmp_path, answers, ratings, cases)
    before = {path.name: path.read_bytes() for path in tmp_path.iterdir()}
    got = score.outcome(answers, ratings, cases, RULE)
    with pytest.raises(RuntimeError, match=re.escape(str(tmp_path))):
        score.write_result(tmp_path, got, answers, ratings, [], [], [], cases, RULE, scan=lambda path: HIT)
    assert {path.name: path.read_bytes() for path in tmp_path.iterdir()} == before


@pytest.mark.parametrize("voided, line", [([("void-1", "scored")], "- void-1: scored"), ([], "- voided runs: none")])
def test_voided_runs_are_the_last_block_and_the_verdict_stays_last(tmp_path, voided, line):
    answers, ratings, cases = full()
    got = score.outcome(answers, ratings, cases, RULE)
    findings = [found(row["finding_id"]) for row in answers]
    score.write_result(tmp_path, got, answers, ratings, [], [], findings, cases, RULE, scan=fine, voided=voided)
    text = (tmp_path / "result.md").read_text(encoding="utf-8")
    blocks = json.loads((tmp_path / "result.json").read_text(encoding="utf-8"))["blocks"]
    assert [title for title, _ in blocks] == [*TITLES, "Voided runs"] and last(text) == got["verdict"]
    assert f"## Voided runs\n\n{line}\n" in text and len(blocks[-1][1]) == 1


def test_a_link_at_the_result_part_name_is_never_written_through(tmp_path):
    victim, target = tmp_path / "victim", tmp_path / "result.md"
    victim.write_text("mine", encoding="utf-8")
    (tmp_path / "result.md.part").symlink_to(victim)
    score._write(target, "new", fine)
    assert victim.read_text(encoding="utf-8") == "mine"
    assert target.read_text(encoding="utf-8") == "new" and not target.is_symlink()


def test_score_has_one_writer():
    text = (HERE / "score.py").read_text(encoding="utf-8")
    assert text.count(".write_text(") == 1 and ".write_bytes(" not in text and "open(" not in text


def test_the_file_of_drafts_worth_filing(tmp_path):
    answers, ratings, cases = full()
    ratings = change(change(ratings, key(7), "reader-1", worth_filing="yes"), key(2), "reader-1", secret_text="yes")
    rows = [drow(key(n)) for n in (1, 2, 7)] + [drow(key(31, "pB"), "2")]
    result(tmp_path, answers, ratings, cases, draft_rows=rows)
    text = (tmp_path / "drafts-worth-filing.md").read_text(encoding="utf-8")
    assert f"title of {key(1)}" in text and rows[0]["draft_id"] in text and f"title of {key(31, 'pB')}" in text
    assert "- quote: quoted from src/b.py: the kept words\n" in text
    assert f"title of {key(2)}" not in text and f"title of {key(7)}" not in text  # a secret mark, one reader only
    assert all(f"- {name}: " in text for name in ("problem", "consequence", "path", "lines"))
