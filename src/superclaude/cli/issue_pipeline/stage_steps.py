"""The stage-claim check: does a ``next-steps.md`` match its stage and level?

``check_next_steps`` is pure and never raises on bad content; it returns ``None``
for a valid file or one closed reason. It never echoes file text. The chain table
is the data of ``refs/chains.md`` of the issue skill ("Stage chains by level"),
pinned by a test, so a reword of that table fails a test instead of drifting.
"""

from __future__ import annotations

import re
import shlex

STAGES = ("research", "spec", "plan", "implement", "debug")
LEVELS = ("none", "worktree", "full", "full-submit")

# Closed reasons; every one fits the handoff reason pattern ``[a-z][a-z0-9-]{0,63}``.
UNREADABLE = "next-steps-unreadable"
MISSING = "next-steps-missing"
STAGE_MISMATCH = "next-steps-stage-mismatch"
LEVEL_MISMATCH = "next-steps-level-mismatch"
CHAIN_MISMATCH = "next-steps-chain-mismatch"
FIX_MISMATCH = "next-steps-fix-mismatch"
BOUNDARY_MISMATCH = "next-steps-boundary-mismatch"
REASONS = (
    UNREADABLE,
    MISSING,
    STAGE_MISMATCH,
    LEVEL_MISMATCH,
    CHAIN_MISMATCH,
    FIX_MISMATCH,
    BOUNDARY_MISMATCH,
)

# shortcut: a design choice, not read from code; raise it if a real file is larger.
MAX_BYTES = 64 * 1024

_DESIGN = (("/sc:design",), ("/sc:brainstorm", "/sc:design"))
# (stage, level group) -> allowed command sequences. ``single`` is levels none and
# worktree (every stage runs only its own command); ``chain`` is levels full and
# full-submit (research alone; spec, plan, implement; plan, implement; implement
# alone; debug alone).
STAGE_CHAINS: dict[tuple[str, str], tuple[tuple[str, ...], ...]] = {
    ("research", "single"): (("/sc:research",),),
    ("research", "chain"): (("/sc:research",),),
    ("spec", "single"): _DESIGN,
    ("spec", "chain"): tuple(d + ("/sc:workflow", "/sc:implement") for d in _DESIGN),
    ("plan", "single"): (("/sc:workflow",),),
    ("plan", "chain"): (("/sc:workflow", "/sc:implement"),),
    ("implement", "single"): (("/sc:implement",),),
    ("implement", "chain"): (("/sc:implement",),),
    ("debug", "single"): (("/sc:troubleshoot",),),
    ("debug", "chain"): (("/sc:troubleshoot",),),
}

_IMPLEMENT_COMMANDS = ("/sc:implement", "/task")
_APPEND = "append"  # internal marker for the one allowed non-slash step
# The criteria ``append`` step in the exact closed form of the launch prompt.
_APPEND_FORM = re.compile(
    r"uv run --no-project python "
    r"(?:~/\.claude/skills|\.claude/skills)/sc-issue-protocol/scripts/issue_criteria\.py "
    r"append --criteria \.dev/issues/[0-9]+/criteria\.md --to "
    r"'?(?:\.dev/issues/[0-9]+/design-spec\.md"
    r"|\.dev/brainstorms/(?!\.{1,2}/)[A-Za-z0-9._-]+/design-spec\.md)'?"
)
_STEP = re.compile(r"^([0-9]+)\. (.*)$", re.MULTILINE)
_BACKTICKED = re.compile(r"`([^`]+)`")
_STAGE_LINE = re.compile(r"^Stage:[ \t]*(.*?)[ \t]*$", re.MULTILINE)
_LEVEL_LINE = re.compile(r"^Level:[ \t]*(.*?)[ \t]*$", re.MULTILINE)
_BOUNDARY_LINE = re.compile(r"^Plan boundary:[ \t]*(.*?)[ \t]*$", re.MULTILINE)


def normalize_level(value: str) -> str:
    """Map the ``Level:`` line spelling ``full --submit`` to ``full-submit``."""
    value = " ".join(value.split())
    return "full-submit" if value == "full --submit" else value


def level_group(level: str) -> str:
    return "single" if level in ("none", "worktree") else "chain"


def declared(text: str) -> tuple[str | None, str | None]:
    """The ``(stage, level)`` a ``next-steps.md`` text declares; ``None`` for a line that is absent.

    A value counts only when exactly one such line exists, as in ``check_next_steps``;
    the value is the trimmed text after the colon, so it may be blank or outside
    ``STAGES`` and ``LEVELS``. The level goes through ``normalize_level``. It never raises.
    """
    stages = _STAGE_LINE.findall(text)
    levels = _LEVEL_LINE.findall(text)
    return (
        stages[0] if len(stages) == 1 else None,
        normalize_level(levels[0]) if len(levels) == 1 else None,
    )


def _steps(text: str) -> list[tuple[int, str, list[str]]] | None:
    """(number, command, tokens) of every numbered step; ``None`` for a step that is no command."""
    steps: list[tuple[int, str, list[str]]] = []
    for match in _STEP.finditer(text):
        ticked = _BACKTICKED.search(match.group(2))
        if ticked is None:
            return None
        body = ticked.group(1).strip()
        if _APPEND_FORM.fullmatch(body):
            steps.append((int(match.group(1)), _APPEND, []))
            continue
        try:
            tokens = shlex.split(
                body
            )  # a quoted symptom stays one token, so a quoted --fix is no flag
        except ValueError:  # an unbalanced quote: the step is no command
            return None
        if not tokens or not tokens[0].startswith("/"):
            return None
        steps.append((int(match.group(1)), tokens[0], tokens[1:]))
    return steps


def check_next_steps(text: str, stage: str, level: str) -> str | None:
    """Return ``None`` when ``text`` is a valid ``next-steps.md`` for STAGE and LEVEL, else one reason."""
    level = normalize_level(level)
    stages = _STAGE_LINE.findall(text)
    if len(stages) != 1 or stages[0] != stage or stage not in STAGES:
        return STAGE_MISMATCH
    levels = _LEVEL_LINE.findall(text)
    if len(levels) != 1 or normalize_level(levels[0]) != level or level not in LEVELS:
        return LEVEL_MISMATCH
    group = level_group(level)
    steps = _steps(text)
    if steps is None:
        return CHAIN_MISMATCH
    commands = tuple(cmd for _, cmd, _ in steps if cmd != _APPEND)
    if commands not in STAGE_CHAINS[(stage, group)]:
        return CHAIN_MISMATCH
    # the criteria append step follows a /sc:design step, before the planning step reads the design
    for i, (_, cmd, _) in enumerate(steps):
        if cmd == _APPEND and (i == 0 or steps[i - 1][1] != "/sc:design"):
            return CHAIN_MISMATCH
    # shortcut: flags other than --fix are not checked, upgrade if a wrong flag ever reaches an agent
    for _, cmd, args in steps:
        if cmd == "/sc:troubleshoot" and ("--fix" in args) != (group == "chain"):
            return FIX_MISMATCH
    return None if _boundary(text, steps) else BOUNDARY_MISMATCH


def _boundary(text: str, steps: list[tuple[int, str, list[str]]]) -> bool:
    """Whether the single ``Plan boundary:`` line names the step before the first implement step."""
    lines = _BOUNDARY_LINE.findall(text)
    if len(lines) != 1 or not steps:
        return False
    first = next(
        (i for i, (_, cmd, _) in enumerate(steps) if cmd in _IMPLEMENT_COMMANDS), None
    )
    if first == 0:
        want = "before step 1"
    else:
        last = steps[(first if first is not None else len(steps)) - 1][0]
        want = f"after step {last}"
    return lines[0] == want


def check_bytes(data: bytes, stage: str, level: str) -> str | None:
    """``check_next_steps`` on raw bytes: not UTF-8 or too large is ``next-steps-unreadable``."""
    if len(data) > MAX_BYTES:
        return UNREADABLE
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return UNREADABLE
    return check_next_steps(text, stage, level)
