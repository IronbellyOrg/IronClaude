"""The route floor: pure rules that judge the steps of ``next-steps.md``.

The step parser, the summary reader, the floor rule and the design carry are
pure functions of text: this module reads no file and makes no network, GitHub or
subprocess call. The floor covers a feature that is not simple unless the summary shows
a Project status of Plan, or enough evidence for the start rule of the routing guide
(a medium feature with evidence, a complex feature with an official spec); the floor is
only ever loosened by those words, never tightened. ``cli.py`` (``route-floor check``,
``handoff-create``) and the ``launch`` script of the sc-issue-protocol skill read the
files and pass the text in.
It imports nothing from ``superclaude.cli.issue_watch`` (the GitHub code), so the check
stays offline.

Step grammar. A line is step-shaped when it matches ``^[0-9]+[a-z]?\\. ``. A parsed
step is ``N. `` followed by a backtick code span at the start of the rest of the line;
only that first span is judged, so text after it (a parenthetical with ``;`` in it, for
example) is ignored. Lines that are not step-shaped (``- Input:``, ``Route floor:``,
``Plan boundary:``, ``Stage:``, ``Level:``, the first ``/model`` line) are never judged.
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass

# The result words and the closed violation reasons of the floor.
HELD = "held"
VIOLATED = "violated"
NOT_APPLICABLE = "not-applicable"
MISSING_BRAINSTORM = "missing-brainstorm"
MISSING_DESIGN = "missing-design"
ORDER = "order"
# The closed words of the design carry (``design_carry``).
DESIGN_OUTPUT_MISSING = "design-output-missing"
DESIGN_APPEND_MISSING = "design-append-missing"
DESIGN_FILE_MISMATCH = "design-file-mismatch"

BRAINSTORM = "/sc:brainstorm"
DESIGN = "/sc:design"
# The steps that start the build; brainstorm and design must come before the first of them.
BUILD_COMMANDS = ("/sc:workflow", "/sc:implement", "/task", "/sc:task")

# The closed parse problems.
NO_STEPS = "no-steps"
UNPARSED_STEP = "unparsed-step"
DUPLICATE_STEP_NUMBER = "duplicate-step-number"
SHELL_STEP = "shell-step"

# The command word of the criteria append step (it is not a slash command).
APPEND = "append"

# The two script paths that templates/launch-prompt.md (line 16) allows an agent to run.
_APPEND_SCRIPTS = (
    "~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py",
    ".claude/skills/sc-issue-protocol/scripts/issue_criteria.py",
)

_NUMBER = r"(?:[0-9]+|<N>)"
_APPEND_HEAD = (
    "uv run --no-project python (?:"
    + "|".join(re.escape(s) for s in _APPEND_SCRIPTS)
    + r") append --criteria \.dev/issues/"
)
# The three shapes of a design file (for the append ``--to`` and the design ``--output``).
# ``<dir>`` is made of letters, digits, ``.``, ``_`` and ``-`` and is neither ``.`` nor ``..``.
# The placeholder contains a space, so it is matched as a unit and never split on whitespace.
_DESIGN_FILE = (
    rf"\.dev/issues/{_NUMBER}/design-spec\.md"
    r"|\.dev/brainstorms/(?!\.{1,2}/)[A-Za-z0-9._-]+/design-spec\.md"
    r"|<brainstorm dir>/design-spec\.md"
)

# The form a launched agent is given: a real issue number and folder, no placeholder.
# The stage check accepts only this one; ``_APPEND_RE`` also reads the template rows.
APPEND_STRICT = re.compile(
    _APPEND_HEAD
    + r"[0-9]+/criteria\.md --to "
    + r"'?(?:\.dev/issues/[0-9]+/design-spec\.md"
    + r"|\.dev/brainstorms/(?!\.{1,2}/)[A-Za-z0-9._-]+/design-spec\.md)'?"
)

_APPEND_RE = re.compile(
    _APPEND_HEAD
    + _NUMBER
    + r"/criteria\.md --to (?:'(?P<quoted>"
    + _DESIGN_FILE
    + r")'|(?P<plain>"
    + _DESIGN_FILE
    + r"))"
)

# ``--output <design file>`` of a ``/sc:design`` step (the placeholder is matched as a unit).
_OUTPUT_FILE = re.compile(
    r"(?:^|\s)--output (?:'(?P<quoted>"
    + _DESIGN_FILE
    + r")'|(?P<plain>"
    + _DESIGN_FILE
    + r"))(?=\s|$)"
)

_STEP_SHAPED = re.compile(r"^([0-9]+)([a-z]?)\. ")
_SPAN = re.compile(r"`([^`]+)`")
_SUMMARY_TYPE = re.compile(r"^- Type: (feature|bug)(?=\s|$)", re.MULTILINE)
_SUMMARY_COMPLEXITY = re.compile(
    r"^- Complexity: (simple|medium|complex)(?=\s|$)", re.MULTILINE
)
# The two lines the claim summary carries for the start rule of the routing guide. The word
# ``none`` and any other word read as no word, the same as an absent line.
_SUMMARY_STATUS = re.compile(
    r"^- Project status: (research|spec|plan|none)(?=\s|$)",
    re.MULTILINE | re.IGNORECASE,
)
_SUMMARY_EVIDENCE = re.compile(
    r"^- Spec evidence: (official-spec|spec|design|root-cause|none)(?=\s|$)",
    re.MULTILINE | re.IGNORECASE,
)
# A stage block line of templates/launch-prompt.md. The render step writes it for a stage
# claim; a line typed by hand reads the same, and nothing here can tell the two apart.
_STAGE_BLOCK = re.compile(
    r"^Stage: (research|spec|plan|implement|debug)\. ", re.MULTILINE
)
_SLASH_COMMAND = re.compile(r"/sc:[a-z][a-z0-9-]*")


@dataclass(frozen=True)
class Step:
    """One parsed step: its number, its command word and the code span it was read from."""

    number: int
    command: str
    span: str


@dataclass(frozen=True)
class ParsedSteps:
    """The steps in file order and the closed parse problems found (no duplicates)."""

    steps: tuple[Step, ...]
    problems: tuple[str, ...]


@dataclass(frozen=True)
class SummaryFacts:
    """Type, complexity, Project status and spec evidence read from ``issue-summary.md``;
    ``None`` when unreadable, absent or the word ``none``."""

    type: str | None
    complexity: str | None
    status: str | None = None
    evidence: str | None = None


@dataclass(frozen=True)
class FloorResult:
    """The decision: ``floor`` is held, violated or not-applicable; ``reason`` is a closed word."""

    floor: str
    reason: str | None
    steps: tuple[str, ...]
    next_steps_sha256: str
    problems: tuple[str, ...] = ()


def _command_of(span: str) -> str | None:
    """The command word of a span, or ``None`` when the span is a shell step."""
    if _APPEND_RE.fullmatch(span):
        return APPEND
    first = span.split(None, 1)[0] if span.strip() else ""
    if first == "/task" or _SLASH_COMMAND.fullmatch(first):
        return first
    return None


def parse_steps(next_steps_text: str) -> ParsedSteps:
    """Parse the step lines of ``next-steps.md`` (a pure function of text)."""
    steps: list[Step] = []
    problems: list[str] = []
    seen: set[int] = set()
    shaped = 0

    def problem(word: str) -> None:
        if word not in problems:
            problems.append(word)

    for raw in next_steps_text.split("\n"):
        line = raw.rstrip("\r")
        shaped_match = _STEP_SHAPED.match(line)
        if not shaped_match:
            continue
        shaped += 1
        if shaped_match.group(2):  # a label such as ``3a.``
            problem(UNPARSED_STEP)
            continue
        number = int(shaped_match.group(1))
        if number in seen:
            problem(DUPLICATE_STEP_NUMBER)
        seen.add(number)
        span_match = _SPAN.match(line, shaped_match.end())
        if not span_match:
            problem(UNPARSED_STEP)
            continue
        span = span_match.group(1).strip()
        command = _command_of(span)
        if command is None:
            problem(SHELL_STEP)
            continue
        steps.append(Step(number, command, span))
    if shaped == 0:
        problem(NO_STEPS)
    return ParsedSteps(tuple(steps), tuple(problems))


def read_summary(summary_text: str) -> SummaryFacts:
    """Read the type, complexity, Project status and spec evidence lines of ``issue-summary.md``.

    The real summary writes the complexity word first, then a parenthetical. An absent
    line, or a word outside the allowed set, reads as ``None`` (unreadable); the status and
    evidence word ``none`` reads as ``None`` too.
    """
    type_match = _SUMMARY_TYPE.search(summary_text)
    complexity_match = _SUMMARY_COMPLEXITY.search(summary_text)
    status_match = _SUMMARY_STATUS.search(summary_text)
    evidence_match = _SUMMARY_EVIDENCE.search(summary_text)
    status = status_match.group(1).lower() if status_match else None
    evidence = evidence_match.group(1).lower() if evidence_match else None
    return SummaryFacts(
        type_match.group(1) if type_match else None,
        complexity_match.group(1) if complexity_match else None,
        None if status == "none" else status,
        None if evidence == "none" else evidence,
    )


def exempt_reason(facts: SummaryFacts) -> str | None:
    """The reason the floor does not apply, or ``None`` when it applies.

    First match wins: a Project status of Plan (any type, any complexity); a bug (on its
    type alone, whatever its complexity); a simple feature; a medium feature with evidence;
    a complex feature with an official spec. An unreadable type never reaches the bug and
    feature rows, and a feature with an unreadable complexity never reaches the last
    three, so both keep the floor. No status word and no evidence word tightens the floor.
    """
    if facts.status == "plan":
        return "status-plan"
    if facts.type == "bug":
        return "bug"
    if facts.type != "feature":
        return None
    if facts.complexity == "simple":
        return "simple"
    if facts.complexity == "medium" and facts.evidence is not None:
        return "evidence"
    if facts.complexity == "complex" and facts.evidence == "official-spec":
        return "evidence"
    return None


def stage_of_prompt(launch_prompt_text: str | None) -> str | None:
    """The stage of a rendered ``Stage: <stage>. `` block of the launch prompt, else ``None``.

    The ``--stage`` option of the CLI is never an input: Wave 8 always passes a stage (its
    default is ``plan``), so only a ``Stage: <stage>. `` line in the prompt counts. The
    function cannot tell a line that the render step wrote from one added by hand, so a
    launch prompt edited by hand to hold such a line exempts the claim the same way.
    """
    if not launch_prompt_text:
        return None
    match = _STAGE_BLOCK.search(launch_prompt_text)
    return match.group(1) if match else None


def _first_index(steps: tuple[Step, ...], commands: tuple[str, ...]) -> int | None:
    for index, step in enumerate(steps):
        if step.command in commands:
            return index
    return None


def _floor_violation(steps: tuple[Step, ...]) -> str | None:
    """The reason the floor is violated, or ``None`` when it holds.

    It holds when brainstorm and design both appear, the first brainstorm comes before the
    first design, and both come before the first build step (``BUILD_COMMANDS``). A chain
    with no build step holds when brainstorm and design appear in order.
    """
    brainstorm = _first_index(steps, (BRAINSTORM,))
    design = _first_index(steps, (DESIGN,))
    build = _first_index(steps, BUILD_COMMANDS)
    if brainstorm is None:
        return MISSING_BRAINSTORM
    if design is None:
        return MISSING_DESIGN
    if brainstorm > design:
        return ORDER
    if build is not None and build < design:
        return ORDER
    return None


def design_carry(parsed: ParsedSteps) -> tuple[str, ...]:
    """The closed carry problems of every ``/sc:design`` step (a pure function of the steps).

    A design step must carry ``--output <design file>`` (one of the three allowed shapes)
    and be followed directly by the criteria append whose ``--to`` names the same file.
    The planning step after the design step is not checked.
    """
    words: list[str] = []

    def add(word: str) -> None:
        if word not in words:
            words.append(word)

    steps = parsed.steps
    for index, step in enumerate(steps):
        if step.command != DESIGN:
            continue
        output = _OUTPUT_FILE.search(step.span)
        output_file = (
            (output.group("quoted") or output.group("plain")) if output else None
        )
        if output_file is None:
            add(DESIGN_OUTPUT_MISSING)
        following = steps[index + 1] if index + 1 < len(steps) else None
        if following is None or following.command != APPEND:
            add(DESIGN_APPEND_MISSING)
        elif output_file is not None:
            append = _APPEND_RE.fullmatch(following.span)
            if (
                append
                and (append.group("quoted") or append.group("plain")) != output_file
            ):
                add(DESIGN_FILE_MISMATCH)
    return tuple(words)


def decide(
    summary_text: str,
    next_steps_text: str,
    *,
    launch_prompt_text: str | None = None,
) -> FloorResult:
    """Judge ``next-steps.md`` against the floor (a pure function of three texts).

    Order of judgment: the stage exemption first (a claim whose launch prompt carries a
    rendered stage block is ``not-applicable`` with reason ``stage`` before anything else is
    looked at); then the parse problems, which apply to every non-stage claim; then the
    floor, when it applies; then the design carry, for any chain with a ``/sc:design`` step
    (any claim type). The first word found is the reason; all words are in ``problems``.
    """
    digest = hashlib.sha256(next_steps_text.encode("utf-8")).hexdigest()
    if stage_of_prompt(launch_prompt_text) is not None:
        return FloorResult(NOT_APPLICABLE, "stage", (), digest)
    parsed = parse_steps(next_steps_text)
    commands = tuple(step.command for step in parsed.steps)
    if parsed.problems:
        return FloorResult(
            VIOLATED, parsed.problems[0], commands, digest, parsed.problems
        )
    facts = read_summary(summary_text)
    exempt = exempt_reason(facts)
    floor_reason = _floor_violation(parsed.steps) if exempt is None else None
    found = ((floor_reason,) if floor_reason else ()) + design_carry(parsed)
    if found:
        return FloorResult(VIOLATED, found[0], commands, digest, found)
    if exempt is not None:
        return FloorResult(NOT_APPLICABLE, exempt, commands, digest)
    return FloorResult(HELD, None, commands, digest)
