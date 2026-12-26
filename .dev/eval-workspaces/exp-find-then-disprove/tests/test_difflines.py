"""The reader of a saved diff's added and shown lines (`ftd/difflines.py`)."""

from pathlib import Path

import pytest
from ftd import difflines
from ftd.difflines import DiffError, read_diff

HEAD_A = ["diff --git a/src/a.py b/src/a.py", "index 111..222 100644", "--- a/src/a.py", "+++ b/src/a.py"]
HUNK_A = ["@@ -1,4 +1,4 @@", " one", "-two", "+TWO", " three", " four"]
HEAD_B = ["diff --git a/b.py b/b.py", "--- a/b.py", "+++ b/b.py"]


def text(*lines):
    return "\n".join(lines) + "\n"


# name: (lines of the diff, expected {path: (added, shown)}, expected deleted count)
READ = {
    "one hunk with added, context and deleted lines": (
        [*HEAD_A, *HUNK_A],
        {"src/a.py": ({2}, {1, 2, 3, 4})},
        1,
    ),
    "two hunks, numbering restarts from each header": (
        [*HEAD_A, *HUNK_A, "@@ -10,2 +10,3 @@", " ten", "+new", " eleven"],
        {"src/a.py": ({2, 11}, {1, 2, 3, 4, 10, 11, 12})},
        1,
    ),
    "two files": (
        [*HEAD_A, *HUNK_A, *HEAD_B, "@@ -5,2 +5,2 @@", " keep", "-old", "+new"],
        {"src/a.py": ({2}, {1, 2, 3, 4}), "b.py": ({6}, {5, 6})},
        2,
    ),
    "a new file": (
        ["diff --git a/n.py b/n.py", "new file mode 100644", "--- /dev/null", "+++ b/n.py", "@@ -0,0 +1,2 @@", "+a", "+b"],
        {"n.py": ({1, 2}, {1, 2})},
        0,
    ),
    "hunk header without a count": ([*HEAD_B, "@@ -3 +3 @@", "-x", "+y"], {"b.py": ({3}, {3})}, 1),
    "text after the closing @@": (
        [*HEAD_B, "@@ -1,2 +1,2 @@ def f():", " a", "-b", "+c"],
        {"b.py": ({2}, {1, 2})},
        1,
    ),
    "empty text": ([], {}, 0),
    "file headers and no hunk": ([*HEAD_B], {}, 0),
    "only deleted lines": ([*HEAD_B, "@@ -2,2 +1,0 @@", "-a", "-b"], {"b.py": (set(), set())}, 2),
    "a whole file deleted": (
        ["diff --git a/old.py b/old.py", "deleted file mode 100644", "--- a/old.py", "+++ /dev/null", "@@ -1,2 +0,0 @@", "-a", "-b"],
        {},
        2,
    ),
    "deleted line that starts with two hyphens and a space, then a next file": (
        ["--- a/q.sql", "+++ b/q.sql", "@@ -2 +1,0 @@", "--- drop it", *HEAD_B, "@@ -1 +1,2 @@", " x", "+y"],
        {"q.sql": (set(), set()), "b.py": ({2}, {1, 2})},
        1,
    ),
    "added line that starts with two plus signs and a space": (
        [*HEAD_B, "@@ -1 +1,2 @@", " x", "+++ y"],
        {"b.py": ({2}, {1, 2})},
        0,
    ),
    "no-newline marker after an added last line": (
        [*HEAD_B, "@@ -1 +1,2 @@", " x", "+last", "\\ No newline at end of file"],
        {"b.py": ({2}, {1, 2})},
        0,
    ),
    "new-side path followed by one tab": (
        ["--- a/my file.py\t", "+++ b/my file.py\t", "@@ -1 +1 @@", "-x", "+y"],
        {"my file.py": ({1}, {1})},
        1,
    ),
}


@pytest.mark.parametrize("name", sorted(READ))
def test_diff_is_read(name):
    lines, files, deleted = READ[name]
    assert read_diff(text(*lines) if lines else "") == (files, deleted)


def test_a_hunk_cut_short_by_the_end_of_the_text_is_refused():
    with pytest.raises(DiffError) as caught:
        read_diff("\n".join([*HEAD_B, "@@ -1,2 +1,3 @@", " a", "+b"]))
    assert caught.value.code == "hunk"


# name: (lines of the diff, expected DiffError code)
REFUSED = {
    "hunk cut short right after its last newline": ([*HEAD_B, "@@ -1,2 +1,3 @@", " a", "+b"], "hunk"),
    "hunk cut short by an empty line": ([*HEAD_B, "@@ -1,2 +1,3 @@", " a", "", "+b", " c"], "hunk"),
    "unreadable @@ line": ([*HEAD_B, "@@ -x +y @@", " a"], "hunk"),
    "one added line more than announced": ([*HEAD_B, "@@ -1 +1 @@", "-a", "+b", "+c"], "hunk"),
    "one deleted line more than announced": ([*HEAD_B, "@@ -1 +1 @@", "+b", "-a", "-c"], "hunk"),
    "one unchanged line more than announced": ([*HEAD_B, "@@ -1 +1 @@", "-a", "+b", " c"], "hunk"),
    # the next three need the per-side counts: the extra line arrives while the other side is open
    "extra added line before the deleted lines": ([*HEAD_B, "@@ -1 +1 @@", "+a", "+b", "-c"], "hunk"),
    "extra deleted line before the added lines": ([*HEAD_B, "@@ -1 +1 @@", "-a", "-b", "+c"], "hunk"),
    "extra unchanged line while one count is open": ([*HEAD_B, "@@ -1,2 +1 @@", " a", " b"], "hunk"),
    "new-side path without b/": (["--- a/b.py", "+++ b.py", "@@ -1 +1 @@", "-x", "+y"], "path"),
    "quoted new-side path": (["--- a/b.py", '+++ "b/b\\303\\244.py"', "@@ -1 +1 @@", "-x", "+y"], "path"),
    "hunk header before any +++ line": (["@@ -1 +1 @@", "-x", "+y"], "path"),
    # a later file must not inherit the path of the file before it
    "later file with diff and --- lines but no +++ line": (
        [*HEAD_A, *HUNK_A, "diff --git a/b.py b/b.py", "--- a/b.py", "@@ -10 +10 @@", "-p", "+q"],
        "path",
    ),
    "later file with only a diff line": ([*HEAD_A, *HUNK_A, "diff --git a/b.py b/b.py", "@@ -10 +10 @@", "-p", "+q"], "path"),
    "later file with only a --- line": ([*HEAD_A, *HUNK_A, "--- a/b.py", "@@ -10 +10 @@", "-p", "+q"], "path"),
}


@pytest.mark.parametrize("name", sorted(REFUSED))
def test_diff_is_refused(name):
    lines, code = REFUSED[name]
    with pytest.raises(DiffError) as caught:
        read_diff(text(*lines))
    assert caught.value.code == code


def test_the_reader_opens_no_file_and_splits_at_the_newline_only():
    source = Path(difflines.__file__).read_text(encoding="utf-8")
    assert "open(" not in source
    assert "splitlines" not in source
