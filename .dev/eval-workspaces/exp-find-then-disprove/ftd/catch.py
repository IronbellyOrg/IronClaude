"""The catch test: which findings block, which match an accepted place, and the reader's answers (SPEC.md section 4).

Pure functions over the short findings of repeat rows, a case's accepted places and the label records.
"""

from . import grade

_LONGEST_RANGE = 10
# the two questions about a planted defect are one question (plan decision D2)
_ASKED = {"catch": "defect", "dismissed-security": "defect", "clean-block": "clean"}


class ScoreError(ValueError):
    """Records that contradict each other."""


def blocking(findings, method):
    """The findings that block a repeat under "A", "B" or "B-today" (plan decision D1)."""
    if method == "B":
        return [f for f in findings if f["outcome"] == "kept" or f["protected"] and f["grade"] == "blocking"]
    dropped = "disproved" if method == "B-today" else None
    return [f for f in findings if f["grade"] == "blocking" and (dropped is None or f["outcome"] != dropped)]


def in_place(finding, places):
    """True when the finding names a place's file and a line inside it, or a range of 10 lines or fewer over it."""
    file, line = finding["file"], finding["line"]
    if file is None or line is None:
        return False
    first, last = (line, line) if isinstance(line, int) else line
    if last - first >= _LONGEST_RANGE:
        return False
    file = grade.file_key({place["file"]: None for place in places}, file)
    return any(place["file"] == file and first <= place["end"] and last >= place["start"] for place in places)


def place_match(findings, places):
    """True when at least one of the findings matches an accepted place."""
    return any(in_place(finding, places) for finding in findings)


def answer_key(case, question, finding):
    """The key under which the reader's answer about a finding is held."""
    return case, _ASKED[question], finding["claim_sha256"]


def answers(rows, labels):
    """{(case, "defect" or "clean", claim sha256): answer}; a label that fits no finding, or two answers, stop."""
    claims = {}
    for row in rows:
        for finding in row["findings"]:
            claims.setdefault((row["case"], row["arm"], row["repeat"], finding["id"]), {})[finding["claim_sha256"]] = finding
    found = {}
    for label in labels:
        named = claims.get((label["case"], label["arm"], label["repeat"], label["finding"]))
        if named is None or len(named) > 1:
            raise ScoreError(f"a label names {'no' if named is None else 'more than one'} finding: {label['case']} {label['finding']}")
        key = answer_key(label["case"], label["question"], next(iter(named.values())))
        if found.setdefault(key, label["answer"]) != label["answer"]:
            raise ScoreError(f"two answers for one finding of case {key[0]}")
    return found
