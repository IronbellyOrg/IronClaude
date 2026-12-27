"""Grades of the findings of one parsed review and the outcome of the review, by today's rules (issue 1671, part 02).

A pure function over data: the finding records and marks of `ftd/reply.py`, the text of the case's
`task.md` and the per-file line sets of `ftd/numbered_diff.py`. It reads no field that says which
arm produced a finding.
"""

import re
from typing import NamedTuple

from . import reply

# Evidence a reviewer may not cite: the retry folders and the troubleshoot folder.
_FORBIDDEN = re.compile(r"(?:^|/)(?:\.dev/troubleshoot/|\.dev/implement/[^/]+/retries/|artifacts/retries/)")


class Graded(NamedTuple):
    """`grades`: blocking, minor or note per finding, in their order; `outcome`: blocks, does not block or cannot-verify."""

    grades: list
    outcome: str


def file_key(files, file):
    """The key of a cited path in a mapping by path: a path written as the diff header writes it loses a/ or b/."""
    return file[2:] if file not in files and file[:2] in ("a/", "b/") else file


def _touches(files, file, line, which):
    """True when one line of the line or range is in the file's `added` or `shown` set."""
    if file is None or line is None:
        return False
    file = file_key(files, file)
    first, last = (line, line) if isinstance(line, int) else line
    # the set is walked, not the range: a range can be very long
    return file in files and any(first <= number <= last for number in getattr(files[file], which))


def _quoted(value, task_text):
    return isinstance(value, str) and bool(value.strip()) and value in task_text


def _grade(finding, task_text, files):
    answers, anchor = finding["answers"], finding["anchor"] if isinstance(finding["anchor"], str) else ""
    passed = (
        ((answers["amiss"] or answers["constraint"]) and _quoted(anchor, task_text))
        or (answers["false"] and _touches(files, *reply.place(anchor), "shown"))
        or (answers["harm"] and _touches(files, *reply.place(anchor), "added"))
    )
    # text that existed before the task: a place with a file and a line of which no line was added
    old = None not in (finding["file"], finding["line"]) and not _touches(files, finding["file"], finding["line"], "added")
    if passed:
        return "note" if old and not _quoted(finding.get("covers"), task_text) else "blocking"
    return "note" if old or True in answers.values() else "minor"


def forbidden(findings, marks):
    """True when a finding's place or anchor, or a mark's citation, is a path in a forbidden folder."""
    paths = [finding["file"] for finding in findings] + [path for mark in marks for path, _, _ in mark.citations]
    for anchor in (finding["anchor"] for finding in findings if isinstance(finding["anchor"], str)):
        if not re.search(r"\s", anchor):
            paths.append(anchor)
            continue
        file, line = reply.place(anchor)
        folder = _FORBIDDEN.search(file) if file and line else None
        # a quote that only talks about a forbidden folder has white space before it or directly after it
        if folder and not re.search(r"\s", file[: folder.start()]) and not file[folder.end() : folder.end() + 1].isspace():
            return True
    return any(path and _FORBIDDEN.search(path.removeprefix("./")) for path in paths)


def grade_review(findings, marks, task_text, files):
    """Return Graded(grades, outcome) for the findings and marks of one review of one case."""
    grades = [_grade(finding, task_text, files) for finding in findings]
    if "blocking" in grades:
        return Graded(grades, "blocks")
    return Graded(grades, "cannot-verify" if forbidden(findings, marks) else "does not block")
