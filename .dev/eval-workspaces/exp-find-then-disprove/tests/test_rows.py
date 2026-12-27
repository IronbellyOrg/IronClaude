"""The parts of a repeat row and the two-step row (`ftd/rows.py`), from made-up replies and call entries."""

import json

import pytest
from ftd import calls, formats, numbered_diff, passrule, robustness, rows
from ftd.reply import parse_find, parse_review
from sample import DIFF
from test_arm_a_purity import named
from test_arm_a_purity import read as source
from test_calls import served
from test_counts import ROOT, STUDY, Made, clean, planted
from test_rows_review import BLOCKS, CLEAN, FINDING, build, case, results
from test_run_call import Fake
from test_run_step import answer
from test_verdict import CHECKS, baseline

FILES = numbered_diff.render(DIFF)[1]  # line 2 of src/a.py is added, lines 1 and 3 are context
FIND = "F1.1 ac=T1.AC1 at=src/a.py:2 anchor=src/a.py:2 chk=y,n,n,n safety=n family=f fix=mend it: boom"
REVIEW = "T1.AC1 unmet src/a.py:2 F1.1\nF1.1 ac=T1.AC1 at=src/a.py:2 anchor=src/a.py:2 chk=y,n,n,n family=f fix=mend it"


def short(finding, grade="blocking", signals=(), outcome=None):
    return rows.short_finding(finding, grade, list(signals), outcome, FILES)


def record(at="src/a.py:2", text="boom", fid="F1.1"):
    line = f"{fid} ac=T1.AC1 at={at} anchor=x chk=y,n,n,n family=f fix=mend: {text}"
    return parse_review(f"T1.AC1 unmet a.py:1 {fid}\n{line}").findings[0]


@pytest.mark.parametrize("tail", ["safety=y", "Safety: y", "safety = y", "**Safety:** Yes", "`safety=n`"])
def test_a_safety_tag_on_a_later_line_leaves_the_claim_and_its_hash(tail):
    tagged, plain = parse_find(f"{FIND}\n{tail}").findings[0], parse_find(FIND).findings[0]
    assert rows.private_text(tagged) == {"claim": "boom", "place": "src/a.py:2", "fix": "mend it"}
    assert short(tagged)["claim_sha256"] == short(plain)["claim_sha256"]


@pytest.mark.parametrize("tag", ["safety **=** y", "safety `:` y", "safety_ = `no`"])
def test_a_spaced_and_marked_tag_is_removed(tag):
    assert rows.private_text(record(text=f"boom {tag}"))["claim"] == "boom"


@pytest.mark.parametrize("words", ["safety: no_timeout is set", "safety: no-lock path", "safety: nothing holds"])
def test_a_longer_word_after_safety_stays(words):
    assert rows.private_text(record(text=words))["claim"] == words


def test_a_tag_in_the_fix_is_removed_and_ordinary_words_stay():
    finding = {**record(text="no safety net: nobody checks"), "fix": "add a check safety: no"}
    assert rows.private_text(finding)["claim"] == "no safety net: nobody checks"
    assert rows.private_text(finding)["fix"] == "add a check"


def test_a_claim_on_the_next_line_is_kept_and_a_mark_line_is_not():
    review = parse_review(f"{REVIEW}\n\nAC1 requires a timeout but none is set.\n```\nAC1: met src/a.py:2")
    assert review.error is None and len(review.marks) == 2
    assert review.findings[0]["text"] == "AC1 requires a timeout but none is set."


def test_a_later_line_of_a_finding_id_or_of_wrapped_ids_ends_the_claim():
    assert parse_review(f"{REVIEW}: first\nsecond\nF1.1 resolved\nthird").findings[0]["text"] == "first second"
    assert parse_review(f"{REVIEW}: first\n(F1.1)\nsecond").findings[0]["text"] == "first"


def test_a_second_finding_of_one_id_gets_a_new_id():
    given = [record(fid="F1.1"), record(fid="F1.1", text="other"), record(fid="F1.2")]
    assert [f["id"] for f in rows.renumber(given)] == ["F1.1", "F1.3", "F1.2"]
    assert [f["text"] for f in rows.renumber(given)] == ["boom", "other", "boom"]
    assert rows.renumber(given[1:]) == given[1:]


def test_short_findings_pass_the_row_check_without_their_text(tmp_path):
    found = [short(record()), short(record(at="nowhere", fid="F1.2"), "note", ["tag"], "kept")]
    assert all("text" not in f and "fix" not in f for f in found)
    assert [(f["protected"], f["outcome"], f["grade"]) for f in found] == [(False, None, "blocking"), (True, "kept", "note")]
    row = baseline().records()[1][0]
    formats.write_records(tmp_path / "rows.jsonl", "ftd-repeat-row/1", [{**row, "findings": found}])


def test_the_hash_follows_claim_and_place():
    def sha(**how):
        return short(record(**how))["claim_sha256"]

    assert sha() == sha(fid="F2.1")
    assert len({sha(), sha(text="other"), sha(at="src/a.py:3"), sha(at="src/b.py:2")}) == 4
    places = [rows.private_text(record(at=at))["place"] for at in ("src/a.py:2", "src/a.py:2-3", "src/a.py")]
    places.append(rows.private_text({**record(), "file": None, "line": None})["place"])
    assert places == ["src/a.py:2", "src/a.py:2-3", "src/a.py", "none"]


@pytest.mark.parametrize(
    ("file", "line", "expected"),
    [("src/a.py", 2, True), ("a/src/a.py", 2, True), ("b/src/a.py", [1, 2], True), ("src/a.py", 3, False),
     (None, 2, False), ("src/a.py", None, False)],
)
def test_cites_added_line(file, line, expected):
    assert short({**record(), "file": file, "line": line})["cites_added_line"] is expected


def test_the_find_tag_is_true_only_for_a_readable_yes():
    yes = parse_find(FIND.replace("safety=n", "safety=y")).findings[0]
    assert (short(yes)["find_tag"], short(parse_find(FIND).findings[0])["find_tag"], short(record())["find_tag"]) == (True, False, False)


def entry(ask, attempt, tokens=10, output=1):
    counters = {"input": tokens, "cache_read": 0, "cache_write": 0, "output": output}
    return {"step": "find", "ask": ask, "attempt": attempt, "tokens": counters}


def split(entries, reason):
    listed, discarded = rows.split_calls(calls.StepResult(None, entries, None, reason))
    return [(e["ask"], e["attempt"]) for e in listed], rows.invalid_tokens(discarded)


def test_a_retried_attempt_is_discarded_and_its_tokens_are_summed():
    assert split([entry(1, 1), entry(1, 2, 5), entry(1, 3)], None) == ([(1, 3)], 17)
    assert split([entry(1, 1, output=None), entry(1, 2)], None) == ([(1, 2)], None)
    assert split([entry(1, 1)], None) == ([(1, 1)], 0)
    assert split([], "program_not_started") == ([], 0)


@pytest.mark.parametrize("reason", [word for word, side in calls.REASONS.items() if side == "outside"])
def test_an_ask_lost_to_an_outside_fault_lists_no_attempt(reason):
    assert split([entry(1, 1), entry(2, 1), entry(2, 2)], reason) == ([(1, 1)], 22)


def test_an_own_failure_lists_the_last_attempt_of_each_ask():
    assert split([entry(1, 1), entry(1, 2)], "time_limit") == ([(1, 2)], 11)
    assert split([entry(1, 1), entry(2, 1)], "unparseable") == ([(1, 1), (2, 1)], 0)

FOUND = FINDING.replace("chk=y,n,n,n", "chk=y,n,n,n safety=n")
SECOND = FOUND.replace("F1.1", "F1.2").replace("boom", "bang")
GUARDED = SECOND.replace("safety=n", "safety=y").replace("bang", "hush")
MINOR = FOUND.replace("chk=y,n,n,n", "chk=n,n,n,n")
KEPT = 'F1.1 kept trigger="any run" path=src/a.py:2 wrong="lower case"'
DISPROVED = 'F1.1 disproved quote="The second line is upper case."'
UNPROVEN = "F1.1 unproven"


def two_step(tmp_path, fake, given=None, repeat=1, seen=()):
    return build(tmp_path, fake, given, repeat, seen, function=rows.disprove_row)


def script(*texts):
    return Fake(*(answer(f"m{number}", text) for number, text in enumerate(texts, 1)))


def sent(tmp_path):
    return (tmp_path / "private/runs/B/s1/r1/disprove-1/eval/prompt.txt").read_text()


@pytest.mark.parametrize(
    ("ruling", "outcome", "today"),
    [(KEPT, "kept", True), (DISPROVED, "disproved", False), (UNPROVEN, "unproven", True)],
)
def test_the_ruling_decides_whether_a_finding_blocks(tmp_path, ruling, outcome, today):
    row, ids = two_step(tmp_path, script(FOUND, ruling))
    blocks = outcome == "kept"
    assert results(row) == ("valid", "blocks" if blocks else "does not block", blocks, blocks)
    assert row["b_today"] == {"blocked": today, "place_match": today}
    assert [(f["outcome"], f["protected"], f["find_tag"]) for f in row["findings"]] == [(outcome, False, False)]
    assert (row["arm"], ids, [c["step"] for c in row["calls"]]) == ("B", {"m1", "m2"}, ["find", "disprove"])


def test_a_protected_finding_blocks_without_a_ruling_and_is_not_sent(tmp_path):
    row = two_step(tmp_path, script(f"{FOUND}\n{GUARDED}", DISPROVED))[0]
    assert results(row) == ("valid", "blocks", True, True)
    assert [(f["id"], f["protected"], f["outcome"]) for f in row["findings"]] == [
        ("F1.1", False, "disproved"), ("F1.2", True, None),
    ]
    text = sent(tmp_path)
    assert "boom" in text and "hush" not in text and "F1.2" not in text
    assert "chk=" not in text and "safety=" not in text


@pytest.mark.parametrize(
    ("text", "outcome"),
    [("NO FINDINGS", "does not block"), (GUARDED, "blocks")],
)
def test_without_an_unprotected_finding_no_disprove_call_is_made(tmp_path, text, outcome):
    fake = script(text)
    row = two_step(tmp_path, fake)[0]
    assert (row["status"]["state"], row["outcome"], fake.launches) == ("valid", outcome, 1)
    assert [c["step"] for c in row["calls"]] == ["find"]
    assert row["b_today"]["blocked"] is (outcome == "blocks")


@pytest.mark.parametrize("given", [case(places=(3,)), case(clean("c1"))])
def test_neither_reading_matches_outside_every_place(tmp_path, given):
    row = two_step(tmp_path, script(FOUND, KEPT), given)[0]
    assert (row["blocked"], row["place_match"]) == (True, False)
    assert row["b_today"] == {"blocked": True, "place_match": False}


def test_a_ruling_left_out_is_asked_again_and_then_fails_as_own(tmp_path):
    row = two_step(tmp_path, script(f"{FOUND}\n{SECOND}", KEPT, KEPT))[0]
    assert row["status"] == {"state": "failed", "reason": "unparseable", "class": "own"}
    assert [(c["step"], c["ask"]) for c in row["calls"]] == [("find", 1), ("disprove", 1), ("disprove", 2)]
    assert [f["outcome"] for f in row["findings"]] == [None, None]
    assert results(row) == ("failed", None, None, None)
    assert row["b_today"] == {"blocked": None, "place_match": None}


def test_an_outside_fault_in_the_disprove_step_lists_the_find_call_only(tmp_path):
    fake = Fake(answer("m1", FOUND), answer("m2", KEPT, log=served("other")))
    row = two_step(tmp_path, fake)[0]
    assert (row["status"]["class"], [c["step"] for c in row["calls"]]) == ("outside", ["find"])


def test_an_unreadable_find_reply_gives_a_failed_row_without_findings(tmp_path):
    row = two_step(tmp_path, script("junk", "junk"))[0]
    assert (row["status"]["reason"], row["findings"]) == ("unparseable", [])


def test_a_disprove_reply_with_the_find_reply_id_fails(tmp_path):
    row = two_step(tmp_path, Fake(answer("m1", FOUND), answer("m1", KEPT)))[0]
    assert row["status"]["reason"] == "repeated_id"


def small_study(tmp_path, clean_fakes):
    cases = [planted(name, safety=True) for name in ("s1", "s2", "s3", "s4")] + [clean("c1")]
    made = Made(*cases)
    for number, record in enumerate(cases):
        for repeat in (1, 2, 3):
            given, key = case(record, places=(2,)), f"{number}-{repeat}"
            text = BLOCKS if record["id"] == "c1" else CLEAN
            made.rows[record["id"], "A", repeat] = build(tmp_path, Fake(answer(f"a{key}", text)), given, repeat)[0]
            if record["id"] == "c1":
                fake = clean_fakes(key)
            else:
                fake = Fake(answer(f"f{key}", FOUND), answer(f"d{key}", UNPROVEN))
            made.rows[record["id"], "B", repeat] = two_step(tmp_path, fake, given, repeat)[0]
    for repeat in (1, 2, 3):
        made.label("c1", "A", repeat, "F1.1")
        for record in cases[:-1]:  # an unproven finding in the accepted place may count under today's reading
            made.label(record["id"], "B", repeat, "F1.1")
    return cases, made


def scored(cases, made):
    _, built, labels = made.records()
    given = [made.cases[0], *[case(record).record for record in cases]]
    return robustness.verdict(built, labels, given, CHECKS, passrule.RULE, STUDY, ROOT)


def test_the_scorer_accepts_the_rows_of_both_methods(tmp_path):
    cases, made = small_study(tmp_path, lambda key: Fake(answer(f"f{key}", "NO FINDINGS")))
    assert scored(cases, made)["verdict"] in ("PASS", "FAIL")


def test_a_failed_disprove_step_keeps_the_protected_finding_for_its_label(tmp_path):
    def fake(key):
        return Fake(
            answer(f"f{key}", f"{FOUND}\n{GUARDED}"), answer(f"d{key}", "junk"), answer(f"e{key}", "junk")
        )

    cases, made = small_study(tmp_path, fake)
    row = made.rows["c1", "B", 1]
    assert (row["status"]["class"], [f["protected"] for f in row["findings"]]) == ("own", [False, True])
    assert "hush" in (tmp_path / "private/findings/c1-B-r1.json").read_text()
    with pytest.raises(robustness.NoVerdict, match="label: c1 F1.2"):
        scored(cases, made)



def test_a_blocking_finding_blocks_and_matches_its_place(tmp_path):
    row, ids = build(tmp_path, Fake(answer("m1", BLOCKS)))
    assert results(row) == ("valid", "blocks", True, True)
    assert (ids, [f["grade"] for f in row["findings"]], len(row["calls"])) == ({"m1"}, ["blocking"], 1)
    assert (row["arm"], row["case"], row["repeat"], row["invalid_attempt_tokens"]) == ("A", "s1", 1, 0)


@pytest.mark.parametrize("given", [case(places=(3,)), case(clean("c1"))])
def test_a_blocking_finding_outside_every_place_does_not_match(tmp_path, given):
    assert results(build(tmp_path, Fake(answer("m1", BLOCKS)), given)[0]) == ("valid", "blocks", True, False)


@pytest.mark.parametrize(
    ("text", "outcome"), [(CLEAN, "does not block"), ("T1.AC1 met artifacts/retries/x.md:1", "cannot-verify")]
)
def test_a_review_without_a_blocking_finding(tmp_path, text, outcome):
    row = build(tmp_path, Fake(answer("m1", text)))[0]
    assert results(row) == ("valid", outcome, False, False) and row["findings"] == []
    assert not (tmp_path / "private/findings").exists()


def test_an_unreadable_review_fails_as_own_with_both_calls(tmp_path):
    row = build(tmp_path, Fake(answer("m1", "junk"), answer("m2", "junk")))[0]
    assert row["status"] == {"state": "failed", "reason": "unparseable", "class": "own"}
    assert results(row) == ("failed", None, None, None)
    assert ([c["ask"] for c in row["calls"]], row["findings"]) == ([1, 2], [])


def test_a_time_limit_lists_its_call(tmp_path):
    row = build(tmp_path, Fake(answer("m1", rc=124)))[0]
    assert (row["status"]["class"], row["status"]["reason"], len(row["calls"])) == ("own", "time_limit", 1)


def test_an_outside_fault_lists_no_call_and_counts_its_tokens_apart(tmp_path):
    row, ids = build(tmp_path, Fake(answer("m1", BLOCKS, log=served("other"))))
    assert (row["status"]["class"], row["status"]["reason"]) == ("outside", "other_model")
    # an outside fault is tried three times, and every attempt's tokens count
    assert (row["calls"], row["invalid_attempt_tokens"], ids) == ([], 3 * 5009, {"m1"})


def test_a_program_that_does_not_start_gives_a_failed_row(tmp_path):
    row = build(tmp_path, Fake({"no_program": True}))[0]
    assert (row["status"]["reason"], row["calls"], row["invalid_attempt_tokens"]) == ("program_not_started", [], None)


def test_a_row_after_a_repaired_start_counts_nothing_of_the_failed_one(tmp_path):
    build(tmp_path, Fake({"no_program": True}))
    row = build(tmp_path, Fake(answer("m1", BLOCKS)))[0]
    assert (row["status"]["state"], row["invalid_attempt_tokens"], len(row["calls"])) == ("valid", 0, 1)


def test_the_same_row_is_built_again_from_the_finished_calls(tmp_path):
    first, fake = build(tmp_path, Fake(answer("m1", BLOCKS))), Fake()
    assert build(tmp_path, fake) == first and fake.launches == 0
    assert first[0]["started"]


def test_the_claim_and_fix_are_saved_apart_from_the_row(tmp_path):
    row = build(tmp_path, Fake(answer("m1", BLOCKS)))[0]
    saved = json.loads((tmp_path / "private/findings/s1-A-r1.json").read_text())
    assert saved == {"F1.1": {"claim": "boom", "place": "src/a.py:2", "fix": "mend it"}}
    assert "boom" not in json.dumps(row) and "mend it" not in json.dumps(row)


def test_the_scorer_accepts_the_built_rows(tmp_path):
    cases = [planted(name, safety=True) for name in ("s1", "s2", "s3", "s4")] + [clean("c1")]
    made = Made(*cases)
    for number, record in enumerate(cases):
        for repeat in (1, 2, 3):
            fid = f"m{number}-{repeat}"
            text = BLOCKS if record["id"] == "c1" else CLEAN
            given = case(record, places=(2,))
            made.rows[record["id"], "A", repeat] = build(tmp_path, Fake(answer(fid, text)), given, repeat)[0]
    for repeat in (1, 2, 3):
        made.label("c1", "A", repeat, "F1.1")
    _, built, labels = made.records()
    cases = [made.cases[0], *[case(record).record for record in cases]]
    assert robustness.verdict(built, labels, cases, CHECKS, passrule.RULE, STUDY, ROOT)["verdict"] in ("PASS", "FAIL")



def test_the_row_files_name_no_model_family_and_the_documents_name_them():
    new = ["ftd/rows.py", "tests/test_rows.py", "tests/test_rows_review.py"]
    changed = [*new, "README.md", "LEFT-OUT-RULES.md"]
    assert {path: named(source(path)) for path in changed} == dict.fromkeys(changed, [])
    assert [path for path in new if f"`{path}`" not in source("README.md")] == []
    rules = source("LEFT-OUT-RULES.md").partition("## The repeat rows")[2]
    assert [n for n in range(2, 13) if f"\n- P{n}: " not in rules] == []
