"""How often the same place was already fixed (issue 1670, specification section 5.8).

A fix is one blocking finding sent to be fixed; a place is a file plus a fault family. Pure: these functions
only read the review files they are given, start nothing and change nothing.
"""

from __future__ import annotations

import re
from pathlib import Path

UNKNOWN = "unknown"
LINE = re.compile(r"(F\d+(?:\.\d+)?)(?::\s*|\s+)(.*)")  # "F1.1 open" and "F1.1: open" are the same line
STATUS = re.compile(r"(open|regressed|resolved)\b")


def read(path: Path) -> tuple[dict[str, str], set[str]]:
    """The blocking finding lines of a review or repair file, by finding id, and the ids it marks open or
    regressed. A note line, a minor finding and a status line are never a fix."""
    blocking, marked = {}, set()
    for line in path.read_text(errors="replace").splitlines():
        found = LINE.match(line)
        if not found:
            continue
        fid, rest = found.groups()
        if "sev=blocking" in fields(rest).split():
            blocking[fid] = rest
        elif (status := STATUS.match(rest)) and status.group(1) != "resolved":
            marked.add(fid)
    return blocking, marked


def fields(rest: str) -> str:
    """The `key=value` part of a finding line: quoted text is emptied and the free text from `fix=` on is cut,
    so a word such as `at=` inside an anchor or a fix sentence is never taken for a field."""
    return re.sub(r'"(?:\\.|[^"\\])*"', '""', rest).split(" fix=")[0]


def place(rest: str, family: bool) -> tuple[str, str] | None:
    """(file, family) of a blocking finding line; None when it cannot be told. The line number is dropped."""
    rest = fields(rest)
    # a leading "./" is dropped, so one file written two ways is one place; "C:/..." is a drive, not a file "C"
    at = re.search(r"(?:^|\s)at=(?:\./)*([^\s:]+)(:[/\\])?", rest)
    fam = re.search(r"(?:^|\s)family=(\S+)", rest)
    if not at or at.group(1).startswith("/") or at.group(2) or (family and not fam):
        return None
    return at.group(1), fam.group(1) if family else ""


def same_place(reviews: list[Path], trees: list[str | None], family: bool = True) -> dict:
    """{(file, family): earlier fixes}: one per given file in which a blocking finding names the place.
    The value is the word "unknown" where a review, a snapshot or a field is missing."""
    counts: dict = {}
    unknown = not reviews or None in trees
    blurred = set()  # files with a blocking finding that names no family: it may belong to any place there
    for path in reviews:
        if not path.is_file():
            unknown = True
            continue
        seen = set()
        for rest in read(path)[0].values():
            where = place(rest, family) or place(rest, False)
            if not where:
                unknown = True  # no at= field, or an absolute path: like a missing file
                continue
            if family and not where[1]:
                blurred.add(where[0])
            seen.add(where)
        for where in seen:
            counts[where] = counts.get(where, 0) + 1
    if unknown:
        counts[("", "")] = UNKNOWN
    return {where: UNKNOWN if unknown or where[0] in blurred else n for where, n in counts.items()}


def due(counts: dict) -> list[tuple]:
    """The places with exactly two earlier fixes: the next fix there would be the third."""
    return sorted(where for where, n in counts.items() if n == 2)


def next_fix(review: Path, earlier: list[Path], family: bool = True):
    """The places the next round of fixes names, or the word "unknown". Every blocking finding line of
    `review` belongs to it, and so does an id that `review` only marks open or regressed: its finding line
    is looked up by id in `earlier`."""
    if not review.is_file():
        return UNKNOWN
    blocking, marked = read(review)
    lines = list(blocking.values())
    before = [read(path)[0] for path in reversed(earlier) if path.is_file()]
    for fid in sorted(marked - set(blocking)):
        found = next((old[fid] for old in before if fid in old), None)
        if found is None:
            return UNKNOWN
        lines.append(found)
    places = {place(rest, family) for rest in lines}
    return UNKNOWN if None in places else places
