"""Reader of the added and shown lines of a saved Git unified diff.

One pure function over text. It is not the design's numbered-diff display, which
issue 1671, part 02 builds.
"""

import re
from typing import NamedTuple

_HUNK = re.compile(r"@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


class DiffError(ValueError):
    """The text is not a diff this reader can number; `code` is `hunk` or `path`."""

    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


class Lines(NamedTuple):
    """Line numbers in the new file: the lines the change added, and all lines the diff shows."""

    added: set
    shown: set


def _new_path(line):
    """The key of a `+++ ` line, or None when the new side is /dev/null (a deleted file)."""
    path = line[4:]
    if path.endswith("\t"):  # git writes one tab after a path that holds a space
        path = path[:-1]
    if path == "/dev/null":
        return None
    if not path.startswith("b/") or path == "b/":
        raise DiffError("path", "a new-side path must have the form b/<path>")
    return path[2:]


def read_diff(text):
    """Return ({new-side path: Lines}, number of deleted lines of the whole diff)."""
    files, deleted = {}, 0
    path, seen_file = None, False  # new-side path of the current file; None when it is deleted
    current = None  # the Lines of the current file; None for a deleted file
    old_left = new_left = number = 0  # lines the open hunk still owes per side; next new line
    for line in text.split("\n"):  # the newline character only: no other character ends a line
        if line.startswith("\\"):  # "\ No newline at end of file" is no line of either side
            continue
        if old_left or new_left:
            # Told apart by the counts, so "--- x" and "+++ x" in here are content.
            mark = line[:1]
            if mark == "-" and old_left:
                old_left, deleted = old_left - 1, deleted + 1
            elif (mark == "+" and new_left) or (mark == " " and new_left and old_left):
                if current is not None:
                    current.shown.add(number)
                    if mark == "+":
                        current.added.add(number)
                number, new_left = number + 1, new_left - 1
                if mark == " ":
                    old_left -= 1
            else:  # no hunk line, or a line that needs a side whose count is used up
                raise DiffError("hunk", "a hunk does not hold the lines its header announces")
        elif line.startswith("@@"):
            header = _HUNK.match(line)
            if not header:
                raise DiffError("hunk", "a hunk header cannot be read")
            if not seen_file:
                raise DiffError("path", "a hunk header comes before its file's new-side path")
            old_count, start, new_count = header.groups()
            old_left = 1 if old_count is None else int(old_count)
            new_left = 1 if new_count is None else int(new_count)
            number = int(start)
            # The key is made here, so a file header with no hunk leaves no key.
            current = None if path is None else files.setdefault(path, Lines(set(), set()))
        elif line.startswith("+++ "):
            path, seen_file = _new_path(line), True
        elif line.startswith(("diff --git ", "--- ")):  # a next file: its own +++ line must follow
            path, seen_file = None, False
        elif line[:1] in ("+", "-", " "):  # real diff output has no such line outside a hunk
            raise DiffError("hunk", "a hunk holds more lines than its header announces")
    if old_left or new_left:
        raise DiffError("hunk", "the text ends inside a hunk")
    return files, deleted
