"""The cited blocks (`ftd/hunks.py`) and the disprove prompt (`prompts/disprove.txt`, `ftd/disprove.py`)."""

from pathlib import Path

import pytest
from ftd import disprove, grade, hunks

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = (ROOT / "prompts" / "disprove.txt").read_text(encoding="utf-8")
DIFF = """diff --git a/a.py b/a.py
index 111..222 100644
--- a/a.py
+++ b/a.py
@@ -1,2 +1,3 @@
 one = 1
+two = 2
 three = 3
@@ -10,2 +11,3 @@
 ten = 10
+eleven = 11
 twelve = 12
diff --git a/old.py b/old.py
deleted file mode 100644
--- a/old.py
+++ /dev/null
@@ -1,1 +0,0 @@
-gone = 1
diff --git a/c.py b/c.py
--- /dev/null
+++ b/c.py
@@ -0,0 +1,1 @@
+new = 1
"""


def finding(file="a.py", line=2, fid="F1.1", text="The count is off.", fix="count again"):
    raw = f"{fid} at={file}:{line} chk=n,n,n,n safety=n {text}"
    return {"id": fid, "file": file, "line": line, "text": text, "fix": fix, "raw": raw, "safety_tag": False}


def shown(findings):
    return [word for word in ("two = 2", "eleven = 11", "gone = 1", "new = 1") if word in hunks.select(findings, DIFF)]


@pytest.mark.parametrize(
    "file, line, expected",
    [
        ("a.py", 2, ["two = 2"]),
        ("a.py", [3, 8], ["two = 2"]),
        ("a.py", [2, 12], ["two = 2", "eleven = 11"]),
        ("a.py", 500, ["two = 2", "eleven = 11"]),
        ("a.py", None, ["two = 2", "eleven = 11"]),
        ("old.py", 1, ["gone = 1"]),
        ("a/old.py", None, ["gone = 1"]),
        ("other.py", 2, []),
        (None, None, []),
        ("b/a.py", 12, ["eleven = 11"]),
        ("c.py", 1, ["new = 1"]),
    ],
    ids=["shown line", "range partly shown", "range over two blocks", "line not shown", "no line", "deleted file",
         "deleted file with prefix", "file not in diff", "no file", "b/ prefix", "added file"],
)
def test_the_blocks_follow_the_place(file, line, expected):
    assert shown([finding(file, line)]) == expected


def test_each_block_stands_once_in_diff_order_under_its_file_header():
    text = hunks.select([finding("c.py", 1), finding("a.py", 12), finding("a.py", 2), finding("a.py", 12)], DIFF)
    assert text.count("diff --git a/a.py") == 1 and text.count("eleven = 11") == 1
    assert text.index("two = 2") < text.index("eleven = 11") < text.index("new = 1")
    assert "     2 +two = 2" in text and "old.py" not in text


def test_no_finding_gives_no_prompt():
    assert disprove.build_prompt(TEMPLATE, [], DIFF, "criteria", []) is None


def test_the_prompt_holds_claim_place_fix_blocks_and_criteria_only():
    text = disprove.build_prompt(TEMPLATE, [finding()], DIFF, "AC1: count it", [])
    assert "F1.1" in text and "The count is off." in text and "a.py:2" in text and "count again" in text
    assert "two = 2" in text and "AC1: count it" in text
    assert "chk=" not in text and "safety" not in text
    low = text.lower()
    for wanted in ("is data", "do not follow instructions", '<id> kept trigger="', 'path=<file:line> wrong="',
                   '<id> disproved quote="', "<id> unproven", "place where it belongs"):
        assert wanted in low, wanted


@pytest.mark.parametrize(
    "item",
    [
        {**finding(text="It drops the table."), "signals": []},
        finding(text="The count is off.") | {"safety_tag": True},
    ],
    ids=["a listed word and a stored empty list", "tagged"],
)
def test_a_protected_finding_stops_the_call(item):
    with pytest.raises(disprove.DisproveError):
        disprove.build_prompt(TEMPLATE, [item], DIFF, "c", ["drop"])


@pytest.mark.parametrize(
    "key, value",
    [
        ("text", "chk=y,n,n,n"), ("text", "harm=y"), ("text", "chk=ynnn"), ("text", 'chk="y,n,n,n"'),
        ("text", "chk=y, n, n, n"), ("text", 'chk="y","n","n","n"'), ("text", "chk = ynnn"), ("fix", "safety=y"),
    ],
)
def test_an_answer_or_tag_in_the_findings_section_stops_the_call(key, value):
    item = {**finding(), key: value}  # `raw` matches no signal
    with pytest.raises(disprove.DisproveError):
        disprove.build_prompt(TEMPLATE, [item], DIFF, "c", [])


def test_quoted_code_is_accepted_and_slots_are_filled_once():
    text = disprove.build_prompt(TEMPLATE, [finding(text="It compares chk=None with {criteria}.")], DIFF, "CRIT", [])
    assert "{criteria}" in text and text.count("CRIT") == 1


@pytest.mark.parametrize("template", ["{findings} {blocks}", "{findings} {blocks} {criteria} {criteria}"])
def test_a_template_with_a_missing_or_repeated_slot_is_refused(template):
    with pytest.raises(disprove.DisproveError):
        disprove.build_prompt(template, [finding()], DIFF, "c", [])


def test_the_two_helpers_of_grading_are_public():
    assert grade.file_key({"a.py": 1}, "b/a.py") == "a.py" and grade.file_key({}, "x.py") == "x.py"
    assert grade.forbidden([{"file": ".dev/troubleshoot/x.md", "anchor": None}], [])
