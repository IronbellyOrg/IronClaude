"""The display of a change in which every line carries its line number in the new file.

One pure function over text, built on the line walk of `ftd/difflines.py`.
"""

from . import difflines


def render(text):
    """Return (the diff with a number column, {new-side path: Lines} as `difflines.read_diff` gives it).

    An added or context line starts with its new-file line number, right-aligned in six columns,
    and one space; a deleted line and a line that starts with a backslash start with seven spaces;
    every other line is unchanged. A diff the reader refuses raises the same `DiffError`.
    """
    shown = []
    for line, _, number, mark in difflines.walk(text):
        if number is not None:
            shown.append(f"{number:>6} {line}")
        elif mark in ("-", "\\"):
            shown.append(" " * 7 + line)
        else:
            shown.append(line)
    return "\n".join(shown), difflines.read_diff(text)[0]
