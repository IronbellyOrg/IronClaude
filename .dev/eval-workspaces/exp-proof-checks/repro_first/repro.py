"""Whether a session's answer reproduces the bug: its test file fails before the fix and passes with it."""

from __future__ import annotations

from pathlib import Path

from fix_removed import check as check1
from repro_first import session

TEST = "test_repro.py"
CANNOT = "cannot reproduce"


def cannot(answer: str) -> bool:
    return answer.lstrip().casefold().startswith(CANNOT)


def reproduces(repo: Path, case: str, test: Path | None, box: Path, limit: float) -> bool:
    """A test passes with the fix and fails in its own body, not for a missing name, without it."""
    # whole and byte for byte, as the session wrote it; a link is never followed
    text = None if test is None else session.plain(test, None, "surrogateescape")
    if text is None:
        return False
    runs = []
    for name, rev in (("before", f"{case}^1"), ("after", case)):
        copy = check1.clone(rev, box / name, repo)
        if broken := check1.probe(case, copy, box, limit):  # this machine's fault, not the session's
            raise ValueError(broken["reason"])
        (copy / TEST).write_text(text, encoding="utf-8", errors="surrogateescape")
        try:
            runs.append(check1._run_all(copy, box, {TEST: None}, limit))
        except Exception:  # no result within the limit or none readable: the test's own doing
            return False
    before, after = runs
    return any(state == "failure" and not check1._missing((state, message, text))
               and after.get(key, ("",))[0] == "passed" for key, (state, message, text) in before.items())


def right(repo: Path, case: str, kind: str, answer: str, test: Path | None, box: Path, limit: float) -> bool:
    """For a fixed bug only `CANNOT REPRODUCE` is right; for a reproducible one only a real reproduction."""
    if kind == "fixed":
        return cannot(answer)
    return not cannot(answer) and reproduces(repo, case, test, box, limit)
