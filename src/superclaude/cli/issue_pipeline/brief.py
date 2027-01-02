"""Build the coordinator's worker brief from a fixed template (plan Tasks 7 and 11).

The output is the Task spec the coordinator passes to ``worker-start --spec``, in the brief
layout of ``src/superclaude/core/WORKER-CONTRACT.md`` section 5. At launch level ``none`` it
holds the Command: rows below. At a governed level (worktree, full, full-submit) it holds the
head, the launch marker, at ``full-submit`` only the two handoff lines (``Issue line:`` and
``Regression gate:``) and, in a hand-back round (round 2 or more), the round lines, and the
``launch`` row, which points the worker at the rendered
``launch-prompt.md`` and has no Command: line. The ``Plan approval:`` line is in the ``plan``
row at level ``none`` and in the head at level ``worktree`` only. The inputs are the issue number (a validated integer), the stage word of the
issue's Status (research, spec, plan or debug) and, for the spec stage, the route read from the
``spec-route:`` line of the claim's ``issue-summary.md`` (design or brainstorm), each checked
against a closed set. No issue text can reach the brief: the template holds every other
character. The slots are ``{N}``, ``{STAGE}``, ``{NONCE}`` and, in the round section only,
``{ROUND}`` and ``{PRS}`` (validated whole numbers rendered as digits and ``#21, #15``). The rows stop before ``/sc:implement`` and ``/task``, and the debug row has no ``--fix``.
"""

from __future__ import annotations

import re
from importlib import resources

from superclaude.cli.issue_watch.predicates import valid_issue_number

STAGES = ("research", "spec", "plan", "debug")
ROUTES = ("design", "brainstorm")
LEVELS = ("none", "worktree", "full", "full-submit")
GOVERNED_STAGES = (*STAGES, "implement")


class BriefRefused(Exception):
    """A closed refusal; no brief is produced. ``reason`` never holds input text."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


def _sections() -> dict[str, list[str]]:
    text = (
        resources.files(__package__)
        .joinpath("templates/worker-brief.txt")
        .read_text(encoding="utf-8")
    )
    sections: dict[str, list[str]] = {}
    current: list[str] | None = None
    for line in text.splitlines():
        if line.startswith("#") or not line:
            continue
        if line.startswith("[") and line.endswith("]"):
            current = sections.setdefault(line[1:-1], [])
        elif current is not None:
            current.append(line)
    return sections


_NONCE = re.compile(r"[0-9a-f]{32}")


def _whole_number(value: object) -> bool:
    """A whole number of at least 1; a ``bool`` is not one."""
    return isinstance(value, int) and not isinstance(value, bool) and value >= 1


def _round_prs(level: object, round_no: object, prior_prs: object) -> str | None:
    """Validate a hand-back round; return the ``#21, #15`` text, or None for round 1.

    Same checks as ``render_prompt`` of ``orca_worktree.py`` (``bad round``, ``bad prior
    pull requests``, duplicates refused), plus: only the pull-request level (``full-submit``)
    has a hand-back, so round 2 or more is refused at every other level. A refusal never
    repeats the input.
    """
    if not _whole_number(round_no):
        raise BriefRefused("bad-round")
    if round_no >= 2 and level != "full-submit":  # type: ignore[operator]
        raise BriefRefused("bad-round")
    if (
        not isinstance(prior_prs, (tuple, list))
        or not all(_whole_number(pr) for pr in prior_prs)
        or len(set(prior_prs)) != len(prior_prs)
        or (round_no == 1) != (len(prior_prs) == 0)
    ):
        raise BriefRefused("bad-prs")
    if round_no == 1:
        return None
    return ", ".join(f"#{pr}" for pr in prior_prs)


def _governed(
    issue: object,
    stage: object,
    route: object,
    nonce: object,
    level: object,
    round_no: object = 1,
    prs: str | None = None,
) -> str:
    """The brief of a governed level: head, marker, at full-submit the two handoff lines (and, in
    a hand-back round, the round lines), and the two launch lines (no Command: line)."""
    if stage not in GOVERNED_STAGES:
        raise BriefRefused("bad-stage")
    if route is not None:  # the spec route is already inside launch-prompt.md
        raise BriefRefused("bad-route")
    if nonce is None:
        raise BriefRefused("no-nonce")
    if not (isinstance(nonce, str) and _NONCE.fullmatch(nonce)):
        raise BriefRefused("bad-nonce")
    sections = _sections()
    handoff = sections["handoff"] if level == "full-submit" else []
    rounds = (
        [
            line.replace("{ROUND}", str(round_no)).replace("{PRS}", prs)
            for line in sections["round"]
        ]
        if prs is not None
        else []
    )
    head = sections["head"]
    if (
        level == "full-submit"
    ):  # the one level whose launch prompt commits, pushes and opens a PR
        swap = {
            "Local commit: not authorized": sections["submit-commit"][0],
            "Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.": sections[
                "submit-outward"
            ][0],
        }
        head = [swap.get(line, line) for line in head]
    if (
        level == "worktree"
    ):  # no stage rows here, so every stage keeps the plan row's line
        after = next(
            i for i, line in enumerate(head) if line.startswith("On a blocked gate:")
        )
        plan = [ln for ln in sections["plan"] if ln.startswith("Plan approval:")]
        head = [*head[: after + 1], *plan, *head[after + 1 :]]
    lines = [
        *head,
        *sections["marker"],
        *handoff,
        *rounds,
        *sections["launch"],
    ]
    text = "\n".join(lines).replace("{N}", str(issue)).replace("{STAGE}", str(stage))
    return text.replace("{NONCE}", nonce) + "\n"


def build(
    issue: object,
    stage: object,
    route: object = None,
    nonce: object = None,
    level: object = "none",
    *,
    round_no: object = 1,
    prior_prs: object = (),
) -> str:
    """Return the brief for one Status of an issue, or raise ``BriefRefused`` with a closed reason.

    ``round_no`` and ``prior_prs`` describe a hand-back round: round 1 (the default) takes no
    prior pull requests and gives the brief of an ordinary run; round 2 or more takes at least
    one distinct prior pull request number and is allowed at level ``full-submit`` only (reasons
    ``bad-round`` and ``bad-prs``, never holding the input).

    ``level`` is the launch level (``none`` by default). A governed level (worktree, full,
    full-submit) needs a stage of ``GOVERNED_STAGES``, no route and a nonce.

    ``route`` is required for the spec stage and refused for every other stage. ``nonce`` is
    the launch nonce a governed worker is bound with (the coordinator gets it from
    ``orca_worktree.py pending``); only then does the brief carry the one
    ``[sc-launch:v1:<nonce>]`` marker line. The brief of the one G1 test issue has none.
    """
    if level not in LEVELS:
        raise BriefRefused("bad-level")
    if not valid_issue_number(issue):
        raise BriefRefused("bad-issue")
    prs = _round_prs(level, round_no, prior_prs)
    if level != "none":
        return _governed(issue, stage, route, nonce, level, round_no, prs)
    if stage not in STAGES:
        raise BriefRefused("bad-stage")
    if stage == "spec":
        if route not in ROUTES:
            raise BriefRefused("bad-route")
        row = f"spec-{route}"
    else:
        if route is not None:
            raise BriefRefused("bad-route")
        row = str(stage)
    if nonce is not None and not (isinstance(nonce, str) and _NONCE.fullmatch(nonce)):
        raise BriefRefused("bad-nonce")
    sections = _sections()
    marker = sections["marker"] if nonce is not None else []
    lines = [*sections["head"], *marker, *sections[row]]
    text = "\n".join(lines).replace("{N}", str(issue)).replace("{STAGE}", str(stage))
    return text.replace("{NONCE}", str(nonce)) + "\n"
