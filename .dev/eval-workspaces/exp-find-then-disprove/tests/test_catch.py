"""Which findings block, which match a case's place, and which reader answer goes with them (`ftd/catch.py`)."""

import pytest
from ftd import catch, formats

PLACES = [{"file": "src/a.py", "start": 20, "end": 26}]


def finding(fid="F1.1", file="src/a.py", line=23, grade="blocking", protected=False, outcome=None, claim="c1"):
    return {
        "id": fid, "claim_sha256": claim, "file": file, "line": line, "grade": grade, "protected": protected,
        "find_tag": False, "cites_added_line": True, "outcome": outcome,
    }


def row(case="c01", arm="A", repeat=1, findings=(), **changed):
    record = {
        "format": "ftd-repeat-row/1", "study": "s1", "root_hash": "h1", "scored": True, "case": case, "arm": arm,
        "repeat": repeat, "status": {"state": "valid"}, "outcome": "does not block", "blocked": False,
        "place_match": False, "started": "t", "calls": [], "invalid_attempt_tokens": 0, "findings": list(findings),
    }
    if arm == "B":
        record["b_today"] = {"blocked": False, "place_match": False}
    record.update(changed)
    return formats.validate("ftd-repeat-row/1", record)


def label(case="c01", arm="A", repeat=1, fid="F1.1", question="catch", answer="yes"):
    record = {
        "format": "ftd-label/1", "study": "s1", "root_hash": "h1", "case": case, "arm": arm, "repeat": repeat,
        "finding": fid, "question": question, "answer": answer, "reader": "r", "date": "d",
    }
    return formats.validate("ftd-label/1", record)


@pytest.mark.parametrize(
    "changed, matched",
    [
        ({}, True), ({"file": "b/src/a.py"}, True), ({"file": "a/src/a.py"}, True),
        ({"line": 27}, False), ({"file": "src/b.py"}, False), ({"file": None}, False), ({"line": None}, False),
        ({"line": [11, 20]}, True), ({"line": [26, 35]}, True), ({"line": [11, 21]}, False), ({"line": [27, 30]}, False),
    ],
)
def test_the_place_match_of_one_finding(changed, matched):
    assert catch.place_match([finding(**changed)], PLACES) is matched


@pytest.mark.parametrize(
    "method, changed, blocks",
    [
        ("A", {"grade": "blocking"}, True), ("A", {"grade": "minor"}, False),
        ("B", {"outcome": "kept", "grade": "note"}, True), ("B", {"protected": True}, True),
        ("B", {"outcome": "unproven"}, False), ("B", {"protected": True, "grade": "minor"}, False),
        ("B-today", {"outcome": "unproven"}, True), ("B-today", {"outcome": "disproved"}, False),
    ],
)
def test_the_blocking_set_of_each_method(method, changed, blocks):
    one = finding(**changed)
    assert catch.blocking([one], method) == ([one] if blocks else [])


def test_one_answer_covers_every_finding_with_the_same_claim_and_both_defect_questions():
    rows = [
        row(findings=[finding()]),
        row(arm="B", repeat=2, findings=[finding(fid="F9.9", outcome="disproved")]),
    ]
    found = catch.answers(rows, [label()])
    assert found == {("c01", "defect", "c1"): "yes"}
    again = label(arm="B", repeat=2, fid="F9.9", question="dismissed-security")
    assert catch.answers(rows, [label(), again]) == found
    clean = label(question="clean-block", answer="no")
    assert catch.answers(rows, [label(), clean]) == {**found, ("c01", "clean", "c1"): "no"}


@pytest.mark.parametrize(
    "labels",
    [
        [label(), label(answer="no")],
        [label(), label(question="dismissed-security", answer="unsure")],
        [label(fid="F7.7")],
        [label(repeat=3)],
    ],
    ids=["two answers", "two answers across the defect questions", "no such finding", "no such row"],
)
def test_a_conflicting_or_dangling_label_stops(labels):
    with pytest.raises(catch.ScoreError):
        catch.answers([row(findings=[finding()])], labels)


def test_an_id_that_names_two_claims_in_one_row_stops():
    rows = [row(findings=[finding(), finding(claim="c2")])]
    with pytest.raises(catch.ScoreError):
        catch.answers(rows, [label()])
    assert catch.answers([row(findings=[finding(), finding()])], [label()]) == {("c01", "defect", "c1"): "yes"}
