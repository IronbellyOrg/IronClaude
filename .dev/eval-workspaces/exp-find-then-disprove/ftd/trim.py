"""Cut the text of one finished task down to what a reader of the change can check (SPEC.md FR-04).

Pure: the text of a plan in, the text of `task.md` and the removals out. Whole bullets are removed,
never reworded. TRIMMING.md is the rule a person applies for the labels given as `drop`.
"""

from typing import NamedTuple

SCHEMA = "schema: workflow-plan/1.2"


class TrimError(Exception):
    """The plan cannot be trimmed; `code` is plan-form, no-task, bad-drop or no-criterion."""

    def __init__(self, code, message):
        super().__init__(f"{code}: {message}")
        self.code = code


class Trimmed(NamedTuple):
    text: str
    criteria_removed: int
    constraints_removed: int
    removals: list  # (label, reason) pairs, criteria first; the reason is artifacts or person


def _section(lines, wanted, code):
    """The one section whose heading passes `wanted`, heading included, up to the next `## ` line."""
    starts = [index for index, line in enumerate(lines) if wanted(line)]
    if len(starts) != 1:
        raise TrimError(code, "the plan does not hold that section exactly once")
    end = next((index for index in range(starts[0] + 1, len(lines)) if lines[index].startswith("## ")), len(lines))
    return lines[starts[0] : end]


def _bullets(lines):
    """Each bullet with the indented lines that belong to it; blank lines are skipped, nothing else may stand there."""
    found = []
    for line in lines:
        if line.startswith("- "):
            found.append([line])
        elif found and line[:1].isspace() and line.strip():
            found[-1].append(line)
        elif line.strip():
            raise TrimError("plan-form", "a line among the bullets is neither a bullet nor part of one")
    return found


def trim(plan_text, task_id, drop=()):
    """The text of task.md for task `T<N>` of a plan of schema workflow-plan/1.2; nothing is guessed."""
    lines = plan_text.split("\n")
    marks = [index for index, line in enumerate(lines) if line.rstrip() == "---"][:2]
    if len(marks) < 2 or SCHEMA not in [line.rstrip() for line in lines[marks[0] + 1 : marks[1]]]:
        raise TrimError("plan-form", "the plan is not of schema workflow-plan/1.2")
    heading = f"## Task {task_id.removeprefix('T')}:"
    section = _section(lines, lambda line: line.startswith(heading), "no-task")
    section = [line for line in section if not line.startswith("Depends on:")]  # wherever it stands in the task
    labels = [index for index, line in enumerate(section) if line.strip() == "Acceptance criteria:"]
    body = section[1 : labels[0]] if labels else []
    if len(labels) != 1 or any(line.strip() == "Constraints:" for line in body):
        raise TrimError("plan-form", "the task does not hold exactly one label line of its criteria and no other label")
    criteria = _bullets(section[labels[0] + 1 :])
    if not criteria:
        raise TrimError("plan-form", "the task holds no acceptance criterion")
    constraints = []
    if any(line.strip() == "## Constraints" for line in lines):  # a plan without that section has none
        constraints = _bullets(_section(lines, lambda line: line.strip() == "## Constraints", "plan-form")[1:])
    # labels by the position in the plan, before any removal
    groups = [(f"a{n}", bullet) for n, bullet in enumerate(criteria, 1)], [(f"k{n}", bullet) for n, bullet in enumerate(constraints, 1)]
    if set(drop) - {label for group in groups for label, _ in group}:
        raise TrimError("bad-drop", "a label to drop names no bullet of the task or of the constraints")
    removals, kept = [], []
    for group in groups:
        kept.append([])
        for label, bullet in group:
            if any("artifacts/" in line for line in bullet):  # a saved record the reader of the change cannot see
                removals.append((label, "artifacts"))
            elif label in drop:
                removals.append((label, "person"))
            else:
                kept[-1] += bullet
    if not kept[0]:
        raise TrimError("no-criterion", "no acceptance criterion is left")
    while body and not body[0].strip():
        del body[0]
    while body and not body[-1].strip():
        del body[-1]
    parts = ["# Task", "", section[0][len(heading) :].strip(), ""]
    parts += [*body, ""] if body else []
    parts += ["Constraints:", *kept[1], ""] if kept[1] else []
    parts += ["Acceptance criteria:", *kept[0]]
    removed = sum(label.startswith("a") for label, _ in removals)
    return Trimmed("\n".join(parts) + "\n", removed, len(removals) - removed, removals)
