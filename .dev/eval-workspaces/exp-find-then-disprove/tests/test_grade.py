"""The grading function (`ftd/grade.py`), tested together with the reply reader and the numbered display."""

import time

import pytest
from ftd.grade import Graded, grade_review
from ftd.numbered_diff import render
from ftd.reply import parse_review

TASK = "# Task\n\nSave the count\n\nConstraints:\n- No new dependency is added.\n\nAcceptance criteria:\n- The count is saved to the file.\n"
# src/a.py: line 1 is a context line, line 2 is added, lines 3 and 4 are context lines.
DIFF = "--- a/src/a.py\n+++ b/src/a.py\n@@ -1,3 +1,4 @@\n first\n+added\n third\n fourth\n"
# x.py: line 1 is added; b/x.py: line 1 is a context line and line 2 is added.
BOTH = "--- a/x.py\n+++ b/x.py\n@@ -1 +1,2 @@\n+new\n old\n--- a/b/x.py\n+++ b/b/x.py\n@@ -1 +1,2 @@\n old\n+new\n"
CRITERION, CONSTRAINT = '"The count is saved"', '"No new dependency is added."'
BAD = ".dev/troubleshoot/x.md:1", ".dev/implement/some-slug/retries/T1/review-1.md:2", "./artifacts/retries/T1/notes.md:1"


def line(chk, anchor, at=" at=src/a.py:2", more="", fid="F1.1"):
    return f"{fid} ac=AC1{at} anchor={anchor} chk={chk} fix=f{more}: T"


def graded(*lines, marks="AC1 met src/a.py:2", diff=DIFF, change=lambda finding: finding):
    review = parse_review("\n".join((marks, *lines)))
    assert review.error is None and len(review.findings) == len(lines)
    return grade_review([change(finding) for finding in review.findings], review.marks, TASK, render(diff)[1])


@pytest.mark.parametrize(
    "chk, passing, failing",
    [
        ("y,n,n,n", CRITERION, '"the count is saved"'),
        ("n,y,n,n", "src/a.py:1", "src/a.py:9"),
        ("n,n,y,n", "src/a.py:2", "src/a.py:1"),
        ("n,n,n,y", CONSTRAINT, '"No new file is added."'),
    ],
    ids=["a criterion quote", "a shown line", "an added line", "a constraint quote"],
)
def test_each_yes_counts_only_when_its_anchor_passes_the_read_back(chk, passing, failing):
    assert graded(line(chk, passing)) == Graded(["blocking"], "blocks")
    assert graded(line(chk, failing)) == Graded(["note"], "does not block")


def test_a_finding_on_text_that_existed_before_blocks_only_with_a_valid_covering_quote():
    old = " at=src/a.py:1"
    assert graded(line("y,n,n,n", CRITERION, at=old)).grades == ["note"]
    assert graded(line("y,n,n,n", CRITERION, at=old, more=f" covers={CONSTRAINT}")) == Graded(["blocking"], "blocks")
    assert graded(line("y,n,n,n", CRITERION, at=old, more=' covers="The count is lost"')).grades == ["note"]


def test_four_no_answers_never_block():
    both = graded(line("n,n,n,n", CRITERION), line("n,n,n,n", CRITERION, at=" at=src/a.py:3", fid="F1.2"))
    assert both == Graded(["minor", "note"], "does not block")


def test_one_anchor_is_read_back_for_every_yes_and_a_blank_anchor_passes_nothing():
    assert graded(line("y,y,n,n", CRITERION)).grades == ["blocking"]
    assert graded(line("y,n,n,n", '""')).grades == ["note"]


def test_a_finding_without_a_usable_place_is_not_capped():
    assert graded(line("y,n,n,n", CRITERION, at="")).grades == ["blocking"]
    assert graded(line("y,n,n,n", CRITERION, at=" at=src/a.py")).grades == ["blocking"]
    assert graded(line("y,n,n,n", CRITERION, at=" at=docs/x.md:3")).grades == ["note"]


def test_a_range_is_on_text_of_the_task_when_one_of_its_lines_is_added():
    assert graded(line("y,n,n,n", CRITERION, at=" at=src/a.py:2-3")).grades == ["blocking"]
    assert graded(line("y,n,n,n", CRITERION, at=" at=src/a.py:3-4")).grades == ["note"]


def test_a_very_long_range_is_graded_at_once():
    one_line = "--- /dev/null\n+++ b/n.py\n@@ -0,0 +1 @@\n+only\n"
    start = time.monotonic()
    result = graded(line("n,y,n,n", "n.py:2-999999999", at=" at=n.py:2-999999999"), marks="AC1 met n.py:1", diff=one_line)
    assert result.grades == ["note"] and time.monotonic() - start < 5


@pytest.mark.parametrize(
    "finding, diff, grade",
    [
        (line("y,n,n,n", CRITERION, at=" at=b/src/a.py:2"), DIFF, "blocking"),
        (line("n,y,n,n", "b/src/a.py:1"), DIFF, "blocking"),
        (line("n,n,y,n", "a/src/a.py:2"), DIFF, "blocking"),
        (line("y,n,n,n", CRITERION, at=" at=b/x.py:1"), BOTH, "note"),
        (line("y,n,n,n", CRITERION, at=" at=b/x.py:2"), BOTH, "blocking"),
    ],
    ids=["a place with b/", "a shown line with b/", "an added line with a/", "b/x.py is itself a file: line 1", "b/x.py is itself a file: line 2"],
)
def test_a_path_written_with_the_prefix_of_a_diff_header_is_looked_up_without_it(finding, diff, grade):
    assert graded(finding, diff=diff).grades == [grade]


def test_a_blocking_finding_blocks_whatever_else_is_cited():
    cited = line("n,n,n,n", "x", at=" at=.dev/troubleshoot/report.md:3", fid="F1.2")
    assert graded(line("y,n,n,n", CRITERION), cited) == Graded(["blocking", "note"], "blocks")
    assert graded(cited) == Graded(["note"], "cannot-verify")


@pytest.mark.parametrize(
    "finding, marks, outcome",
    [
        *[(line("n,n,n,n", "x", at=f" at={path}"), "AC1 met src/a.py:2", "cannot-verify") for path in BAD],
        *[(line("n,n,n,n", path), "AC1 met src/a.py:2", "cannot-verify") for path in BAD],
        *[(line("n,n,n,n", "x"), f"AC1 met {path}", "cannot-verify") for path in BAD],
        (line("n,n,n,n", "x"), "AC1 met **.dev/troubleshoot/x.md:1**", "cannot-verify"),
        (line("n,n,n,n", "x", at=" at=.dev/troubleshoot/x.md:12,14"), "AC1 met src/a.py:2", "cannot-verify"),
        (line("n,n,n,n", "x", at=" at=`.dev/troubleshoot/x.md:1` (see above)"), "AC1 met src/a.py:2", "cannot-verify"),
        (line("n,n,n,n", "x", at=" at=docs/retries/x.md:1"), "AC1 met docs/retries/x.md:1", "does not block"),
        (line("n,n,n,n", '"reads <pkg>/artifacts/retries/ at qa.md:350"'), "AC1 met src/a.py:2", "does not block"),
        (line("n,n,n,n", '".dev/troubleshoot/ is banned at qa.md:350"'), "AC1 met src/a.py:2", "does not block"),
        (line("n,n,n,n", ".dev/troubleshoot/my report.md:1"), "AC1 met src/a.py:2", "cannot-verify"),
        (line("n,n,n,n", ".dev/troubleshoot/x.md"), "AC1 met src/a.py:2", "cannot-verify"),
        (line("n,n,n,n", ".dev/troubleshoot/x.md:12,14"), "AC1 met src/a.py:2", "cannot-verify"),
    ],
)
def test_a_citation_into_a_forbidden_folder_gives_cannot_verify(finding, marks, outcome):
    assert graded(finding, marks=marks).outcome == outcome


def test_the_function_does_not_know_the_arm():
    lines = [line("y,n,n,n", CRITERION), line("n,n,n,n", "x", fid="F1.2"), line("n,n,n,n", "x", at=" at=src/a.py:1", fid="F1.3")]
    plain = graded(*lines)
    assert plain == Graded(["blocking", "minor", "note"], "blocks")
    assert graded(*lines, change=lambda finding: {**finding, "safety_tag": True, "signals": ["tag"], "disprove_outcome": "kept"}) == plain
