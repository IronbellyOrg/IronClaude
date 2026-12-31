"""review-ledger/2: several reviewed files in one ledger (issue 1040)."""

from __future__ import annotations

import json

import pytest

from superclaude.cli.review import ledger as ldg
from superclaude.cli.review import ledger_files as files

# lines 0, 3 and 20 are far enough apart or close enough together for the cases below
LINES = [f"line number {i} of the file" for i in range(30)]
A = "\n".join(LINES) + "\n"
B = A.replace("of the file", "of the other")
TEXTS = {"a.py": A, "b.py": B}


def q(i, other=False):
    return f"line number {i} of the {'other' if other else 'file'}"


def finding(fid, anchor, blocking=True, **extra):
    return {
        "id": fid,
        "severity": "CRITICAL" if blocking else "MINOR",
        "blocking": blocking,
        "category": "contradiction",
        "anchor": anchor,
        "claim": f"claim {fid}",
        **extra,
    }


def rev(*found, rid="r"):
    body = "\n".join(json.dumps(f) for f in found)
    text = f"## Findings block\n\n```findings-v1\n{body}\n```\n"
    return {"reviewer_id": rid, "model": None, "report_path": rid, "text": text}


def merge(book, texts, *found, **kw):
    return ldg.merge_round(book, texts, len(book["rounds"]) + 1, [rev(*found)], **kw)


def ledger_with(*found, texts=TEXTS):
    book = ldg.new_ledger(None)
    merge(book, texts, *found)
    return book


def rows(book):
    return {r["lid"]: (r["status"], r["blocking"]) for r in book["rows"]}


def test_two_file_round_writes_one_ledger_with_a_path_per_span():
    book = ldg.new_ledger(None)
    res = merge(book, TEXTS, finding("A", q(3)), finding("B", q(3, other=True)))
    assert book["schema"] == "review-ledger/2" and res["verdict"] == "FAIL"
    assert [(r["path"], r["span"]) for r in book["rows"]] == [
        ("a.py", [3, 4]),
        ("b.py", [3, 4]),
    ]
    assert book["rounds"][0]["files"] == files.hashes(TEXTS)
    assert "reviewer coverage was not checked" in res["warnings"]
    report = ldg.render_merged_report(book, res, None, TEXTS, 1)
    assert "candidate: a.py sha256" in report and "candidate: b.py sha256" in report
    assert "- file: a.py:4-4" in report and "- file: b.py:4-4" in report
    assert ldg.capture(book, 1)["doc_sha256"] == book["rounds"][0]["doc_sha256"]


@pytest.mark.parametrize("doc", ["one text", TEXTS])
def test_a_ledger_takes_only_its_own_kind_of_round(doc):
    book = ldg.new_ledger("d.md" if not isinstance(doc, str) else None)
    with pytest.raises(ldg.LedgerError, match="does not take this kind"):
        ldg.merge_round(book, doc, 1, [rev()])


def test_v2_round_needs_every_report_valid():
    broken = {**rev(rid="t2"), "text": "no block"}
    book = ldg.new_ledger(None)
    with pytest.raises(ldg.LedgerError, match="invalid: t2"):
        ldg.merge_round(book, TEXTS, 1, [rev(), broken])
    assert book == ldg.new_ledger(None)
    one = ldg.new_ledger("d.md")
    assert ldg.merge_round(one, A, 1, [rev(), broken])["verdict"] == "PASS"


def test_missing_reviewer_report_refuses_the_round():
    book = ldg.new_ledger(None)
    with pytest.raises(ldg.LedgerError, match="no report: t2"):
        merge(book, TEXTS, expected_reviewers=["r", "t2"])
    res = merge(book, TEXTS, expected_reviewers=["r"])
    assert "reviewer coverage was not checked" not in res["warnings"]


def test_merge_lists_every_known_file():
    book = ledger_with()
    with pytest.raises(ldg.LedgerError, match="b.py is a known file"):
        merge(book, {"a.py": A})
    with pytest.raises(ldg.LedgerError, match="run `ledger revise` first"):
        merge(book, {**TEXTS, "b.py": "changed\n"})
    assert len(book["rounds"]) == 1
    assert merge(book, {**TEXTS, "c.py": A})["verdict"] == "PASS"


def test_listed_deleted_file_is_refused():
    book = ledger_with()
    book["rounds"][-1]["revised"] = {"b.py": None}
    with pytest.raises(ldg.LedgerError, match="last stored as deleted"):
        merge(book, TEXTS)
    assert merge(book, {"a.py": A})["verdict"] == "PASS"


def test_moved_file_must_be_reviewed_before_the_row_clears():
    book = ledger_with(finding("A", q(3)), texts={"a.py": A})
    book["rows"][0]["status"] = "resolved_check"
    book["rounds"][-1]["revised"] = {"a.py": None, "moved.py": ldg.sha256_text(A)}
    with pytest.raises(ldg.LedgerError, match="moved.py is a known file"):
        merge(book, {"other.py": B})


def test_minor_note_nearby_does_not_lower_a_blocker():
    book = ledger_with(finding("A", q(10)))
    res = merge(book, TEXTS, finding("B", q(13), blocking=False))
    assert rows(book) == {"L1": ("open", True), "L2": ("open", False)}
    assert res["verdict"] == "FAIL" and book["rows"][0]["span"] == [10, 11]


def test_same_quote_can_lower_a_blocker():
    book = ledger_with(finding("A", q(10)))
    assert merge(book, TEXTS, finding("B", q(10), blocking=False))["verdict"] == "PASS"


def test_new_blocker_near_a_deferred_row_blocks():
    book = ledger_with(finding("A", q(10)))
    ldg.defer(book, "L1", "later")
    res = merge(book, TEXTS, finding("B", q(10)), finding("C", q(12)))
    assert rows(book) == {"L1": ("deferred", True), "L2": ("open", True)}
    assert res["brief_ids"] == ["L2"]


def test_blocker_on_a_resolved_row_regresses_it():
    book = ledger_with(finding("A", q(10)))
    book["rows"][0]["status"] = "resolved"
    res = merge(book, TEXTS, finding("B", q(11)))
    assert rows(book) == {"L1": ("regressed", True)} and res["verdict"] == "FAIL"


def test_one_finding_between_two_rows_regresses_the_waiting_one():
    book = ledger_with(finding("A", q(10)), finding("B", q(16)))
    book["rows"][1]["status"] = "resolved_check"
    res = merge(book, TEXTS, finding("C", q(13)))
    assert rows(book) == {"L1": ("open", True), "L2": ("regressed", True)}
    assert res["cleared"] == [] and res["regressed"] == ["L2"]
    report = ldg.render_merged_report(book, res, None, TEXTS, 2)
    assert "#### L2 (reopened by r (C), recorded on L1)" in report


def test_refound_row_keeps_path_pairs_over_two_rounds():
    book = ledger_with(finding("A", q(10), anchor2=q(20, other=True)))
    row = book["rows"][0]
    assert (row["path2"], row["span2"]) == ("b.py", [20, 21])
    res = merge(book, TEXTS, finding("B", q(11), anchor2=q(25)))
    assert res["refound"] == ["L1"] and len(book["rows"]) == 1
    assert (row["path"], row["span"]) == ("a.py", [11, 12])
    assert (row["path2"], row["span2"]) == ("a.py", [25, 26])
    merge(book, TEXTS, finding("C", q(11)))
    assert (row["path2"], row["span2"]) == (None, None)


DOUBLE = "the same sentence twice over"
TWICE = {"a.py": f"{DOUBLE}\nmiddle\n{DOUBLE}\n"}


def test_ambiguous_repeat_stops_clearing():
    book = ledger_with(finding("A", "middle of nowhere"), texts=TWICE)
    book["rows"][0].update(status="resolved_check", path="a.py", span=[0, 1])
    res = merge(book, TWICE, finding("B", DOUBLE))
    assert book["rows"][0]["status"] == "regressed" and res["cleared"] == []


def test_unlocated_repeats_share_one_row():
    book = ldg.new_ledger(None)
    merge(book, TWICE, finding("A", DOUBLE), finding("B", DOUBLE, blocking=False))
    res = merge(book, TWICE, finding("C", DOUBLE, blocking=False))
    assert rows(book) == {"L1": ("open", True)} and res["refound"] == ["L1"]


def test_needs_person_is_reported():
    book = ldg.new_ledger(None)
    res = merge(book, TWICE, finding("A", DOUBLE))
    assert res["needs_person"] == ["L1"]
    report = ldg.render_merged_report(book, res, None, TWICE, 1)
    assert "needs a person: defer or locate L1" in report
    assert "## Reviser brief" not in report
    assert merge(ledger_with(), TEXTS)["needs_person"] == []


def test_a_reopening_finding_is_named_even_beside_the_rows_own():
    book = ledger_with(finding("A", q(10)), finding("B", q(16)))
    book["rows"][1].update(status="resolved_check", blocking=False)
    res = merge(book, TEXTS, finding("N", q(17), blocking=False), finding("C", q(13)))
    report = ldg.render_merged_report(book, res, None, TEXTS, 2)
    assert rows(book)["L2"] == ("regressed", True)
    assert "- also reopened by r (C), recorded on L1" in report


def test_unlocated_row_message_does_not_claim_the_quote_was_not_found():
    book = ldg.new_ledger(None)
    res = merge(book, TWICE, finding("A", DOUBLE))
    text = ldg.render_merged_report(book, res, None, TWICE, 1) + str(res["warnings"])
    assert "its file or lines are unknown" in text and "not found" not in text


# --- revision of several files ---

GONE_A = {"a.py": None, "b.py": B}


def cut(text, i):
    return text.replace(f"line number {i} of", f"changed {i} of")


def apply(book, old, new, *applied, rejected=()):
    fixmap = [{"id": lid, "action": "applied"} for lid in applied]
    fixmap += [{"id": lid, "action": "rejected"} for lid in rejected]
    return files.revise(book, old, new, fixmap)


def spans(book):
    return [(r["path"], r["span"]) for r in book["rows"]]


def two_rows():
    return ledger_with(finding("A", q(3)), finding("B", q(3, other=True)))


def test_revision_moves_only_its_own_file():
    book = two_rows()
    first = {"a.py": "new\n" + A, "b.py": B}
    apply(book, TEXTS, first)
    assert spans(book) == [("a.py", [4, 5]), ("b.py", [3, 4])]
    second = {"a.py": "newer\n" + first["a.py"], "b.py": B}
    apply(book, first, second)
    assert spans(book) == [("a.py", [5, 6]), ("b.py", [3, 4])]
    assert rows(book) == {"L1": ("open", True), "L2": ("open", True)}
    assert files.newest(book) == files.hashes(second)


def test_applied_row_waits_only_when_its_own_file_was_edited():
    book = two_rows()
    res = apply(book, TEXTS, {"a.py": cut(A, 3), "b.py": B}, "L1", "L2")
    assert res["resolved_check"] == ["L1"] and res["named_not_touched"] == ["L2"]


def test_revise_names_every_known_file_in_both_lists():
    book = two_rows()
    before = json.dumps(book)
    for old, new, message in [
        ({"a.py": A}, {"a.py": cut(A, 1), "b.py": B}, "old list"),
        (TEXTS, {"a.py": A}, "missing from the new list"),
        ({**TEXTS, "c.py": "x\n"}, {"a.py": cut(A, 1), "b.py": B}, "c.py"),
        ({"a.py": cut(A, 1), "b.py": B}, {"a.py": cut(A, 2), "b.py": B}, "a.py"),
    ]:
        with pytest.raises(ldg.LedgerError, match=message):
            apply(book, old, new, "L1")
        assert json.dumps(book) == before


def test_deleted_file_can_come_back():
    book = two_rows()
    res = apply(book, TEXTS, GONE_A)
    assert res["deleted"] == ["a.py"] and spans(book)[0] == ("a.py", [3, 4])
    res = apply(book, {"b.py": B}, TEXTS)
    assert res["added"] == ["a.py"] and spans(book)[0] == ("a.py", None)
    merge(book, TEXTS)


def test_deleted_file_stays_deleted_over_a_second_revision():
    book = two_rows()
    apply(book, TEXTS, GONE_A)
    res = apply(book, {"b.py": B}, {"a.py": None, "b.py": cut(B, 9)})
    assert res["added"] == [] and res["deleted"] == []
    assert files.newest(book)["a.py"] is None
    merge(book, {"b.py": cut(B, 9)})


def test_unlocated_row_never_becomes_waiting():
    book = ledger_with(finding("A", "no such text", anchor2=q(5)))
    res = apply(book, TEXTS, {"a.py": cut(A, 5), "b.py": B}, "L1")
    assert res["named_not_touched"] == ["L1"] and rows(book)["L1"][0] == "open"


def test_late_fix_map_entry_clears_a_row_of_a_deleted_file():
    book = two_rows()
    apply(book, TEXTS, GONE_A)
    res = apply(book, {"b.py": B}, GONE_A, "L1")
    assert res["resolved_check"] == ["L1"]


def test_unchanged_revision_records_rejections():
    book = two_rows()
    res = apply(book, TEXTS, TEXTS, "L1", rejected=["L2"])
    assert res["rejected"] == ["L2"] and res["named_not_touched"] == ["L1"]
    assert book["rounds"][-1]["revised"] == {}


@pytest.mark.parametrize(
    "new",
    [
        {"a.py": A.replace("number 3 ", "no 3 "), "b.py": B},
        GONE_A,
        {**TEXTS, "c.py": "x\n"},
    ],
)
def test_replayed_revision_is_refused(new):
    book = two_rows()
    apply(book, TEXTS, new)
    before = json.dumps(book)
    with pytest.raises(ldg.LedgerError, match="already recorded"):
        apply(book, TEXTS, new)
    assert json.dumps(book) == before


def test_a_revision_that_moves_a_file_forces_its_review():
    book = two_rows()
    moved = {"a.py": None, "b.py": B, "c.py": A}
    res = apply(book, TEXTS, moved, "L1")
    assert res["added"] == ["c.py"] and res["resolved_check"] == ["L1"]
    with pytest.raises(ldg.LedgerError, match="c.py is a known file"):
        merge(book, {"b.py": B})
    merge(book, {"b.py": B, "c.py": A}, finding("A", q(3)))
    assert [r["path"] for r in book["rows"]][-1] == "c.py"


def test_merge_lists_a_file_a_revision_changed():
    book = two_rows()
    apply(book, TEXTS, {"a.py": A, "b.py": cut(B, 9)})
    with pytest.raises(ldg.LedgerError, match="b.py is a known file"):
        merge(book, {"a.py": A})


def test_ambiguous_repeat_after_a_revision_stops_clearing():
    book = ledger_with(finding("A", q(3)))
    twice = {"a.py": A.replace(q(3), q(3) + " x\n" + q(3)), "b.py": B}
    apply(book, TEXTS, twice, "L1")
    res = merge(book, twice, finding("A", q(3)))
    assert res["verdict"] == "FAIL" and rows(book)["L1"][0] == "regressed"


def test_one_quote_regresses_both_waiting_rows_after_a_revision():
    book = ledger_with(finding("A", q(3)), finding("B", q(9)))
    new = {"a.py": cut(cut(A, 3), 9), "b.py": B}
    assert apply(book, TEXTS, new, "L1", "L2")["resolved_check"] == ["L1", "L2"]
    merge(book, new, finding("A", q(6)))
    assert [r["status"] for r in book["rows"]] == ["regressed", "regressed"]


def test_blocker_joining_a_waiting_row_regresses_it():
    book = two_rows()
    apply(book, TEXTS, GONE_A, "L1")
    back = {"a.py": A + A, "b.py": B}
    apply(book, {"b.py": B}, back)
    res = merge(book, back, finding("A", q(3)))
    assert res["verdict"] == "FAIL" and rows(book)["L1"] == ("regressed", True)


def test_renamed_file_opens_its_own_row():
    book = ledger_with(finding("A", q(3)))
    renamed = {"a.py": None, "b.py": B, "d.py": A}
    apply(book, TEXTS, renamed, "L1")
    res = merge(book, {"b.py": B, "d.py": A}, finding("A", q(3)))
    assert res["verdict"] == "FAIL" and rows(book)["L1"][0] == "resolved"
    assert book["rows"][1]["path"] == "d.py"


def test_revision_of_the_wrong_kind_is_refused():
    with pytest.raises(ldg.LedgerError, match="--old and --new"):
        apply(ldg.new_ledger("d.md"), TEXTS, TEXTS)
    with pytest.raises(ldg.LedgerError, match="no review round"):
        apply(ldg.new_ledger(None), TEXTS, TEXTS)


def test_every_reviewed_file_deleted_still_reaches_pass():
    book = two_rows()
    nothing = {"a.py": None, "b.py": None}
    apply(book, TEXTS, nothing, "L1")
    apply(book, {}, {}, "L2")  # a second revision takes an empty old list
    res = merge(book, {})
    assert res["verdict"] == "PASS"
    assert [r["status"] for r in book["rows"]] == ["resolved", "resolved"]
    assert ldg.render_merged_report(book, res, None, {}, 2)


def test_empty_list_is_refused_while_files_are_known():
    with pytest.raises(ldg.LedgerError, match="the file list is empty"):
        merge(ldg.new_ledger(None), {})
    book = two_rows()
    with pytest.raises(ldg.LedgerError, match="missing from the list"):
        merge(book, {})
    with pytest.raises(ldg.LedgerError, match="already recorded"):
        apply(book, {}, TEXTS)
