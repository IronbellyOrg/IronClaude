"""Today's reviewer prompt: where it stands in the live file, the check of its byte copy, and the filling of its slots.

Pure functions over text. The copy `prompts/arm_a.txt` and the live file are read by the tests
and later by the runner, never here.
"""

import re

SLOTS = ("task_brief", "global_constraints", "start_sha", "diff", "delta_diff", "prior_findings", "recheck_list")
FIRST, LAST = 322, 351  # the prompt's lines in the live file; a code fence stands on the line before and after
_SLOT = re.compile("{(" + "|".join(SLOTS) + ")}")


class PromptError(ValueError):
    """`code` is live-moved, copy-differs, task-form or slots."""

    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def live_block(live_text):
    """Lines 322 to 351 of the live text, each followed by one newline."""
    lines = live_text.split("\n")
    if len(lines) <= LAST or lines[FIRST - 2] != "```" or lines[LAST] != "```":
        raise PromptError("live-moved", f"lines {FIRST - 1} and {LAST + 1} of the live file are not both a code fence")
    return "".join(line + "\n" for line in lines[FIRST - 1 : LAST])


def check_copy(copy_text, live_text):
    """Raise unless the copy equals the live prompt lines byte for byte."""
    block = live_block(live_text)
    if copy_text != block:
        ours, theirs = copy_text.split("\n"), block.split("\n")
        same = min(len(ours), len(theirs))
        line = next((n + 1 for n in range(same) if ours[n] != theirs[n]), same + 1)
        raise PromptError("copy-differs", f"the copy differs from the live prompt at line {line} of the copy")


def _without_trailing_blank_lines(lines):
    while lines and not lines[-1].strip():
        lines = lines[:-1]
    return lines


def split_task(task_text):
    """Return (brief, constraints) of a case's task.md; the criteria of the brief get the ids AC1, AC2, ..."""
    lines = task_text.split("\n")
    criteria = [n for n, line in enumerate(lines) if line == "Acceptance criteria:"]
    constraints = [n for n, line in enumerate(lines) if line == "Constraints:"]
    if len(criteria) != 1 or len(constraints) > 1 or (constraints and constraints[0] > criteria[0]):
        raise PromptError("task-form", "the task text needs one criteria label and at most one constraints label before it")
    head = _without_trailing_blank_lines(lines[: constraints[0] if constraints else criteria[0]])
    kept = _without_trailing_blank_lines(lines[constraints[0] + 1 : criteria[0]]) if constraints else []
    brief, number = [*head, "", "Acceptance criteria:"], 0
    for line in _without_trailing_blank_lines(lines[criteria[0] + 1 :]):
        if line.startswith("- "):  # an indented line under a bullet stays as it is
            number += 1
            line = f"- AC{number}: {line[2:]}"
        brief.append(line)
    return "\n".join(brief), "\n".join(kept)


def fill(template, brief, constraints, start_sha, diff):
    """Fill the seven slots in one pass; the three slots of later reviews get the empty text."""
    if any(template.count("{" + name + "}") != 1 for name in SLOTS):
        raise PromptError("slots", "the template does not hold each of the seven slots exactly once")
    values = dict(zip(SLOTS, (brief, constraints, start_sha, diff, "", "", "")))

    def put(match):
        value = values[match.group(1)]
        # a value of several lines starts on its own line; that newline is part of the slot's content
        return "\n" + value.rstrip("\n") if "\n" in value else value

    return _SLOT.sub(put, template)
