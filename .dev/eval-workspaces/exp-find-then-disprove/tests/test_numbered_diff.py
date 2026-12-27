"""The display of a change with new-file line numbers (`ftd/numbered_diff.py`) and the shared line walk."""

import re

import pytest
from ftd import difflines, numbered_diff
from ftd.difflines import DiffError, read_diff

# Two changed files, a new file, a deleted file, a hunk header without a count, a no-newline line.
DIFF = [
    "diff --git a/src/a.py b/src/a.py",
    "index 111..222 100644",
    "--- a/src/a.py",
    "+++ b/src/a.py",
    "@@ -1,4 +1,4 @@",
    " one",
    "-two",
    "+TWO",
    " three",
    " four",
    "@@ -98,2 +98,3 @@ def f():",
    " keep",
    "+new",
    " tail",
    "diff --git a/b.py b/b.py",
    "--- a/b.py",
    "+++ b/b.py",
    "@@ -3 +3 @@",
    "-x",
    "+y",
    "\\ No newline at end of file",
    "diff --git a/n.py b/n.py",
    "new file mode 100644",
    "--- /dev/null",
    "+++ b/n.py",
    "@@ -0,0 +1,2 @@",
    "+a",
    "+b",
    "diff --git a/old.py b/old.py",
    "deleted file mode 100644",
    "--- a/old.py",
    "+++ /dev/null",
    "@@ -1,2 +0,0 @@",
    "-a",
    "-b",
    "",
]
# line of DIFF (counted from 0): the prefix the display puts before it; every other line is unchanged
PREFIX = {5: "     1 ", 6: " " * 7, 7: "     2 ", 8: "     3 ", 9: "     4 ", 11: "    98 ", 12: "    99 ", 13: "   100 "}
PREFIX |= {18: " " * 7, 19: "     3 ", 20: " " * 7, 26: "     1 ", 27: "     2 ", 33: " " * 7, 34: " " * 7}
BIG = ["--- a/big.py", "+++ b/big.py", "@@ -5 +999999,3 @@", " c", "+d", "+e", ""]


def test_numbered_text_is_exact():
    shown = numbered_diff.render("\n".join(DIFF))[0]
    assert shown == "\n".join(PREFIX.get(n, "") + line for n, line in enumerate(DIFF))
    assert shown.split("\n")[7] == "     2 +TWO" and shown.split("\n")[20] == "       \\ No newline at end of file"


@pytest.mark.parametrize("lines", [DIFF, BIG], ids=["several files", "a line number above 999,999"])
def test_only_a_prefix_is_added_and_every_number_is_in_the_line_sets(lines):
    shown, files = numbered_diff.render("\n".join(lines))
    out = shown.split("\n")
    assert len(out) == len(lines)
    path, numbers = None, 0
    for before, after in zip(lines, out):
        if before.startswith("+++ "):
            path = before[6:]
        if after == before:
            continue
        prefix = after[: len(after) - len(before)]
        assert after.endswith(before) and re.fullmatch(r"[ 0-9]* ", prefix)
        if prefix.strip():
            numbers += 1
            assert int(prefix) in files[path].shown
            assert before[0] != "+" or int(prefix) in files[path].added
    assert numbers == (10 if lines is DIFF else 3)
    if lines is BIG:
        assert out[3:6] == ["999999  c", "1000000 +d", "1000001 +e"]


@pytest.mark.parametrize("lines", [DIFF, BIG, []], ids=["several files", "big numbers", "empty text"])
def test_second_value_is_what_the_diff_reader_returns(lines):
    text = "\n".join(lines)
    assert numbered_diff.render(text)[1] == read_diff(text)[0]


REFUSED = {
    "a hunk header before any file path": ["@@ -1 +1 @@", "-x", "+y"],
    "a hunk that ends early": ["--- a/b.py", "+++ b/b.py", "@@ -1,2 +1,2 @@", " a"],
    "a new-side path without b/": ["--- a/b.py", "+++ c.py", "@@ -1 +1 @@", "-x", "+y"],
}


@pytest.mark.parametrize("name", sorted(REFUSED))
def test_a_diff_the_reader_refuses_is_refused_with_the_same_code(name):
    text = "\n".join(REFUSED[name])
    with pytest.raises(DiffError) as read:
        read_diff(text)
    with pytest.raises(DiffError) as shown:
        numbered_diff.render(text)
    assert shown.value.code == read.value.code
    with pytest.raises(DiffError) as walked:
        list(difflines.walk(text))
    assert walked.value.code == read.value.code


def test_walk_yields_line_path_number_and_mark_for_every_line():
    lines = ["note", "--- a/b.py", "+++ b/b.py", "@@ -3,2 +3,2 @@", "-x", "+y", " z", "\\ No newline at end of file", "--- a/o.py", "+++ /dev/null", "@@ -1 +0,0 @@", "-q", ""]
    marks = [None, None, None, "@", "-", "+", " ", "\\", None, None, "@", "-", None]
    numbers = [None, None, None, None, None, 3, 4, None, None, None, None, None, None]
    paths = [None, None, "b.py", "b.py", "b.py", "b.py", "b.py", "b.py", None, None, None, None, None]
    assert list(difflines.walk("\n".join(lines))) == list(zip(lines, paths, numbers, marks))
