"""Reader of the added and shown lines of a saved Git unified diff.

Pure functions over text: `walk` is the one line walk, `read_diff` is built on it, and the
design's numbered-diff display is `ftd/numbered_diff.py`, built on `walk` too.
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


def walk(text):
    """Yield (line, new-side path, new-file line number, mark) for every line of the text.

    `mark` is "+", "-" or " " inside a hunk, "@" for a hunk header, a backslash for a line that
    starts with one, else None. `number` is set for a "+" or " " line only. `path` is None for a
    deleted file and outside any file.
    """
    path, seen_file = None, False  # new-side path of the current file; None when it is deleted
    old_left = new_left = number = 0  # lines the open hunk still owes per side; next new line
    for line in text.split("\n"):  # the newline character only: no other character ends a line
        if line.startswith("\\"):  # "\ No newline at end of file" is no line of either side
            yield line, path, None, "\\"
        elif old_left or new_left:
            # Told apart by the counts, so "--- x" and "+++ x" in here are content.
            mark = line[:1]
            if mark == "-" and old_left:
                old_left -= 1
                yield line, path, None, mark
            elif (mark == "+" and new_left) or (mark == " " and new_left and old_left):
                yield line, path, number, mark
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
            yield line, path, None, "@"
        elif line.startswith("+++ "):
            path, seen_file = _new_path(line), True
            yield line, path, None, None
        elif line.startswith(("diff --git ", "--- ")):  # a next file: its own +++ line must follow
            path, seen_file = None, False
            yield line, path, None, None
        elif line[:1] in ("+", "-", " "):  # real diff output has no such line outside a hunk
            raise DiffError("hunk", "a hunk holds more lines than its header announces")
        else:
            yield line, path, None, None
    if old_left or new_left:
        raise DiffError("hunk", "the text ends inside a hunk")


def read_diff(text):
    """Return ({new-side path: Lines}, number of deleted lines of the whole diff)."""
    files, deleted = {}, 0
    for _, path, number, mark in walk(text):
        if mark == "-":
            deleted += 1
        elif path is None:  # a deleted file, or a line outside any file
            continue
        elif mark == "@":  # the key is made here, so a file header with no hunk leaves no key
            files.setdefault(path, Lines(set(), set()))
        elif number is not None:
            files[path].shown.add(number)
            if mark == "+":
                files[path].added.add(number)
    return files, deleted
