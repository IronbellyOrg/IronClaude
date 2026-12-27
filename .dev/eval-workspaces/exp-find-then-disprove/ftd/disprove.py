"""The disprove step of arm B: its prompt, the check of its rulings and arm B's outcomes. Pure functions.

The prompt holds each finding's claim, place and proposed fix only, never its answers or its safety tag,
and never a protected finding.
"""

import re
from typing import NamedTuple

from . import grade, hunks, numbered_diff, protect, reply

_SLOT = re.compile("{(findings|blocks|criteria)}")
_CODE = re.compile(r"^ *\d+ [+ ](.*)$", re.M)  # an added or context line of the numbered display


class DisproveError(ValueError):
    """A disprove call that must not be made."""


def _place(finding):
    line = finding["line"]
    line = "-".join(str(number) for number in line) if isinstance(line, list) else line
    return "none" if finding["file"] is None else finding["file"] if line is None else f"{finding['file']}:{line}"


def _written(finding):
    return f"{finding['id']}\nclaim: {finding['text']}\nplace: {_place(finding)}\nproposed fix: {finding['fix'] or 'none'}"


def build_prompt(template, findings, diff_text, criteria, words):
    """The disprove prompt for the findings the caller means to send, or None when there is none."""
    if not findings:
        return None
    if any(template.count("{" + name + "}") != 1 for name in ("findings", "blocks", "criteria")):
        raise DisproveError("the template does not hold each of the three slots exactly once")
    # worked out here, so a caller's stored list is never trusted
    if any(protect.signals(finding, words) for finding in findings):
        raise DisproveError("a protected finding would be sent to the disprove step")
    section = "\n\n".join(map(_written, findings))
    if protect.readable_answer(section) or protect.tag_named(section):
        raise DisproveError("the findings section would hold an answer or a safety tag")
    values = {"findings": section, "blocks": hunks.select(findings, diff_text), "criteria": criteria}
    return _SLOT.sub(lambda match: "\n" + values[match[1]].rstrip("\n"), template)


class Outcome(NamedTuple):
    """`outcome` as in `grade.Graded`; `findings` are all findings, with their signals and disprove results."""

    outcome: str
    findings: list


def _holds(ruling, code, criteria, files):
    """True when a `kept` or `disproved` ruling passes its own check."""
    if ruling["ruling"] == "kept":
        said = all((ruling[key] or "").strip() for key in ("trigger", "path", "wrong"))
        return said and grade._touches(files, *reply.place(ruling["path"]), "added")
    quote = ruling["quote"] or ""
    return len("".join(quote.split())) >= 2 and (quote in criteria or any(quote in line for line in code))


def check_rulings(rulings, findings, diff_text, criteria):
    """{finding id: kept, disproved or unproven}; `findings` are the findings that were sent."""
    files = numbered_diff.render(diff_text)[1]
    code = _CODE.findall(hunks.select(findings, diff_text))
    return {
        ruling["id"]: ruling["ruling"] if ruling["ruling"] != "unproven" and _holds(ruling, code, criteria, files) else "unproven"
        for ruling in rulings
    }


def outcome(findings, rulings_by_id, task_text, files, words):
    """Arm B's outcome: it blocks on a kept finding or on a protected finding that today's grading calls blocking."""
    grades = grade.grade_review(findings, [], task_text, files).grades
    listed, blocks = [], False
    for finding, graded in zip(findings, grades):
        signals = protect.signals(finding, words)  # worked out here, never taken from the record
        ruling = None if signals else rulings_by_id[finding["id"]]
        blocks = blocks or ruling == "kept" or bool(signals) and graded == "blocking"
        listed.append({**finding, "signals": signals, "disprove_outcome": ruling})
    if blocks:
        return Outcome("blocks", listed)
    # a disproved finding counts here too: what a reviewer cited from a forbidden folder stays cited
    return Outcome("cannot-verify" if grade.forbidden(findings, []) else "does not block", listed)


def b_today(findings, rulings_by_id, task_text, files):
    """The second score: today's grading of every finding that was not disproved, protected ones included."""
    left = [finding for finding in findings if rulings_by_id.get(finding["id"]) != "disproved"]
    return grade.grade_review(left, [], task_text, files)
