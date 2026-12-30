"""Issue 772: the stage-claim check of a ``next-steps.md`` (``stage_steps``).

Fixtures are written in the shape of ``templates/next-steps.md`` and the chain
table of ``refs/chains.md``, with the expected ``Plan boundary`` value stated in
each case, not computed by the code under test.
"""

from __future__ import annotations

import re

import pytest

from superclaude.cli.issue_pipeline import handoff, stage_steps
from superclaude.cli.issue_pipeline.stage_steps import (
    BOUNDARY_MISMATCH,
    CHAIN_MISMATCH,
    FIX_MISMATCH,
    LEVEL_MISMATCH,
    REASONS,
    STAGE_MISMATCH,
    UNREADABLE,
    check_bytes,
    check_next_steps,
    declared,
)

APPEND = (
    "uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/"
    "issue_criteria.py append --criteria .dev/issues/9/criteria.md "
    "--to .dev/brainstorms/20261202-x/design-spec.md"
)
IMPL = "/sc:implement .dev/tasks/to-do/TASK-WF-x-20261202-000000/TASK-WF-x-20261202-000000.md"
HEADER_LEVEL = {
    "none": "none",
    "worktree": "worktree",
    "full": "full",
    "full-submit": "full --submit",
}


def make(
    stage: str,
    level: str,
    steps: list[str],
    boundary: str | None,
    *,
    level_line: str | None = None,
) -> str:
    """A next-steps.md in the template shape: model line, title, headers, steps."""
    lines = ["/model claude-gw-tier1b", "", "# Next steps for #9", ""]
    if boundary is not None:
        lines.append(f"Plan boundary: {boundary}")
    lines.append(f"Stage: {stage}")
    lines.append(f"Level: {level_line or HEADER_LEVEL[level]}")
    lines += ["", "Run these in order, after the `/model` line.", ""]
    for number, step in enumerate(steps, 1):
        lines.append(f"{number}. `{step}`")
        lines.append("   - Input: `@.dev/issues/9/issue-summary.md`")
    lines += ["", "- Effort estimate: 4 hours"]
    return "\n".join(lines) + "\n"


# (stage, level group, steps, the Plan boundary value that file must carry)
ACCEPTED = [
    ("research", "single", ["/sc:research x"], "after step 1"),
    ("research", "chain", ["/sc:research x"], "after step 1"),
    ("spec", "single", ["/sc:design x"], "after step 1"),
    ("spec", "single", ["/sc:brainstorm x", "/sc:design y"], "after step 2"),
    ("spec", "single", ["/sc:design x", APPEND], "after step 2"),
    ("spec", "chain", ["/sc:design x", "/sc:workflow y", IMPL], "after step 2"),
    (
        "spec",
        "chain",
        ["/sc:brainstorm x", "/sc:design y", APPEND, "/sc:workflow z", IMPL],
        "after step 4",
    ),
    ("plan", "single", ["/sc:workflow x"], "after step 1"),
    ("plan", "chain", ["/sc:workflow x", IMPL], "after step 1"),
    ("implement", "single", [IMPL], "before step 1"),
    ("implement", "chain", [IMPL], "before step 1"),
    ("debug", "single", ["/sc:troubleshoot x"], "after step 1"),
    ("debug", "chain", ["/sc:troubleshoot x --fix"], "after step 1"),
]
LEVELS_OF = {
    "single": ("none", "worktree"),
    "chain": ("full", "full-submit"),
}


@pytest.mark.parametrize("stage,group,steps,boundary", ACCEPTED)
def test_every_stage_is_accepted_at_every_level_of_its_group(
    stage: str, group: str, steps: list[str], boundary: str
) -> None:
    for level in LEVELS_OF[group]:
        text = make(stage, level, steps, boundary)
        assert check_next_steps(text, stage, level) is None, (stage, level)
        assert check_bytes(text.encode(), stage, level) is None


def test_all_five_stages_at_all_four_levels_have_an_accepted_fixture() -> None:
    covered = {(s, lv) for s, g, _, _ in ACCEPTED for lv in LEVELS_OF[g]}
    assert covered == {(s, lv) for s in stage_steps.STAGES for lv in stage_steps.LEVELS}


def test_the_level_line_full_submit_spelling_maps_to_full_submit() -> None:
    text = make("plan", "full-submit", ["/sc:workflow x", IMPL], "after step 1")
    assert "Level: full --submit" in text
    assert check_next_steps(text, "plan", "full-submit") is None
    assert check_next_steps(text, "plan", "full --submit") is None
    # plain full is a different level than the header says
    assert check_next_steps(text, "plan", "full") == LEVEL_MISMATCH


def test_the_trailing_task_command_counts_as_the_implement_step() -> None:
    # /task is not an allowed command of any chain, so it is a chain mismatch
    text = make("plan", "full", ["/sc:workflow x", "/task y"], "after step 1")
    assert check_next_steps(text, "plan", "full") == CHAIN_MISMATCH


def test_the_check_is_stage_and_level_specific() -> None:
    text = make("plan", "full", ["/sc:workflow x", IMPL], "after step 1")
    assert check_next_steps(text, "plan", "worktree") == LEVEL_MISMATCH
    assert check_next_steps(text, "spec", "full") == STAGE_MISMATCH
    # a chain at a single-command level, and a single command at a chain level
    only = make("plan", "worktree", ["/sc:workflow x", IMPL], "after step 1")
    assert check_next_steps(only, "plan", "worktree") == CHAIN_MISMATCH
    short = make("plan", "full", ["/sc:workflow x"], "after step 1")
    assert check_next_steps(short, "plan", "full") == CHAIN_MISMATCH


# --- one rejected fixture per reason -------------------------------------------------


def test_unreadable_is_a_non_utf8_or_oversize_file() -> None:
    assert check_bytes(b"\xff\xfe\x00bad", "plan", "worktree") == UNREADABLE
    big = b"x" * (stage_steps.MAX_BYTES + 1)
    assert check_bytes(big, "plan", "worktree") == UNREADABLE
    exact = make("plan", "worktree", ["/sc:workflow x"], "after step 1").encode()
    assert check_bytes(exact, "plan", "worktree") is None


@pytest.mark.parametrize(
    "mutate",
    [
        lambda t: t.replace("Stage: plan\n", ""),
        lambda t: t.replace("Stage: plan\n", "Stage: plan\nStage: plan\n"),
        lambda t: t.replace("Stage: plan", "Stage: debug"),
        lambda t: t.replace("Stage: plan", "Stage:"),
    ],
)
def test_stage_mismatch(mutate) -> None:
    text = mutate(make("plan", "worktree", ["/sc:workflow x"], "after step 1"))
    assert check_next_steps(text, "plan", "worktree") == STAGE_MISMATCH


@pytest.mark.parametrize(
    "mutate",
    [
        lambda t: t.replace("Level: worktree\n", ""),
        lambda t: t.replace("Level: worktree\n", "Level: worktree\nLevel: worktree\n"),
        lambda t: t.replace("Level: worktree", "Level: full"),
    ],
)
def test_level_mismatch(mutate) -> None:
    text = mutate(make("plan", "worktree", ["/sc:workflow x"], "after step 1"))
    assert check_next_steps(text, "plan", "worktree") == LEVEL_MISMATCH


@pytest.mark.parametrize(
    "stage,level,steps",
    [
        ("research", "worktree", ["/sc:workflow x"]),
        ("plan", "worktree", ["/sc:design x"]),
        ("spec", "full", ["/sc:design x", IMPL]),  # the plan step is missing
        ("spec", "full", ["/sc:workflow x", "/sc:design y", IMPL]),  # wrong order
        ("plan", "worktree", ["ls -la"]),  # a step that is no slash command
        ("plan", "worktree", ["/sc:workflow x", "/sc:workflow y"]),
        ("spec", "worktree", ["/sc:design x", APPEND.replace("append", "delete")]),
        ("spec", "worktree", ["/sc:design x", APPEND.replace("/9/", "/../")]),
        (
            "spec",
            "worktree",
            ["/sc:design x", APPEND.replace("brainstorms/2", "brainstorms/../2")],
        ),
    ],
)
def test_chain_mismatch(stage: str, level: str, steps: list[str]) -> None:
    text = make(stage, level, steps, "after step 1")
    assert check_next_steps(text, stage, level) == CHAIN_MISMATCH


def test_a_numbered_step_without_a_backticked_command_is_a_chain_mismatch() -> None:
    text = make("plan", "worktree", ["/sc:workflow x"], "after step 1")
    text += "2. do the other thing by hand\n"
    assert check_next_steps(text, "plan", "worktree") == CHAIN_MISMATCH


def test_fix_mismatch_only_for_the_debug_stage() -> None:
    chain_no_fix = make("debug", "full", ["/sc:troubleshoot x"], "after step 1")
    assert check_next_steps(chain_no_fix, "debug", "full") == FIX_MISMATCH
    single_fix = make("debug", "worktree", ["/sc:troubleshoot x --fix"], "after step 1")
    assert check_next_steps(single_fix, "debug", "worktree") == FIX_MISMATCH
    # flags other than --fix are not compared (the documented shortcut)
    other = make(
        "debug", "worktree", ["/sc:troubleshoot x --depth deep"], "after step 1"
    )
    assert check_next_steps(other, "debug", "worktree") is None


@pytest.mark.parametrize(
    "stage,level,steps,wrong",
    [
        ("plan", "worktree", ["/sc:workflow x"], "after step 2"),
        ("plan", "worktree", ["/sc:workflow x"], "before step 1"),
        ("plan", "full", ["/sc:workflow x", IMPL], "after step 2"),
        ("implement", "worktree", [IMPL], "after step 1"),
        ("plan", "worktree", ["/sc:workflow x"], "after step one"),
        ("plan", "worktree", ["/sc:workflow x"], None),  # no Plan boundary line
    ],
)
def test_boundary_mismatch(stage, level, steps, wrong) -> None:
    text = make(stage, level, steps, wrong)
    assert check_next_steps(text, stage, level) == BOUNDARY_MISMATCH


QUOTED_FIX = (
    '/sc:troubleshoot "Crash when --fix is used with nested input paths" --scope src'
)


def test_a_quoted_fix_word_in_the_symptom_is_not_the_fix_flag() -> None:
    # at worktree the step has no real --fix flag, so it is valid
    worktree = make("debug", "worktree", [QUOTED_FIX], "after step 1")
    assert check_next_steps(worktree, "debug", "worktree") is None
    # at full the real flag is required; a quoted --fix must not stand in for it
    full = make("debug", "full", [QUOTED_FIX], "after step 1")
    assert check_next_steps(full, "debug", "full") == FIX_MISMATCH
    real = make("debug", "full", [QUOTED_FIX + " --fix"], "after step 1")
    assert check_next_steps(real, "debug", "full") is None


def test_an_unbalanced_quote_is_a_chain_mismatch_not_an_error() -> None:
    text = make("debug", "worktree", ['/sc:troubleshoot "never closed'], "after step 1")
    assert check_next_steps(text, "debug", "worktree") == CHAIN_MISMATCH


def test_the_append_step_must_follow_a_design_step() -> None:
    # after /sc:workflow the planning step has already read the design without the block
    late = make(
        "spec",
        "full",
        ["/sc:design x", "/sc:workflow y", APPEND, IMPL],
        "after step 2",
    )
    assert check_next_steps(late, "spec", "full") == CHAIN_MISMATCH
    first = make("spec", "worktree", [APPEND, "/sc:design x"], "after step 2")
    assert check_next_steps(first, "spec", "worktree") == CHAIN_MISMATCH
    after_brainstorm = make(
        "spec", "worktree", ["/sc:brainstorm x", APPEND, "/sc:design y"], "after step 3"
    )
    assert check_next_steps(after_brainstorm, "spec", "worktree") == CHAIN_MISMATCH


def test_two_plan_boundary_lines_are_a_boundary_mismatch() -> None:
    text = make("plan", "worktree", ["/sc:workflow x"], "after step 1")
    text = text.replace("Stage: plan", "Plan boundary: after step 1\nStage: plan")
    assert check_next_steps(text, "plan", "worktree") == BOUNDARY_MISMATCH


def test_terminal_chain_boundary_counts_an_allowed_append_step() -> None:
    # no implement step: K is the number of the final numbered step, append included
    text = make("spec", "worktree", ["/sc:design x", APPEND], "after step 2")
    assert check_next_steps(text, "spec", "worktree") is None
    wrong = make("spec", "worktree", ["/sc:design x", APPEND], "after step 1")
    assert check_next_steps(wrong, "spec", "worktree") == BOUNDARY_MISMATCH


# --- ordering and closed reasons -----------------------------------------------------


def test_headers_are_checked_before_steps_and_steps_before_the_boundary() -> None:
    both = make("plan", "worktree", ["ls"], "after step 9").replace(
        "Stage: plan", "Stage: debug"
    )
    assert check_next_steps(both, "plan", "worktree") == STAGE_MISMATCH
    chain_and_boundary = make("plan", "worktree", ["/sc:design x"], "after step 9")
    assert check_next_steps(chain_and_boundary, "plan", "worktree") == CHAIN_MISMATCH
    fix_and_boundary = make("debug", "full", ["/sc:troubleshoot x"], "after step 9")
    assert check_next_steps(fix_and_boundary, "debug", "full") == FIX_MISMATCH


def test_unknown_stage_or_level_arguments_are_a_mismatch_never_an_error() -> None:
    text = make("plan", "worktree", ["/sc:workflow x"], "after step 1")
    assert check_next_steps(text, "build", "worktree") == STAGE_MISMATCH
    assert check_next_steps(text, "plan", "turbo") == LEVEL_MISMATCH


def test_the_seven_reasons_are_closed_and_fit_the_handoff_reason_pattern() -> None:
    assert len(set(REASONS)) == 7
    for reason in REASONS:
        assert handoff._CODE.fullmatch(reason), reason
        assert reason.startswith("next-steps-")


@pytest.mark.parametrize(
    "text",
    [
        "",
        "\x00\x01 binary-ish",
        "Stage: plan\nLevel: worktree\n1. `SECRET-TOKEN-123`\nPlan boundary: x\n",
        "Stage: SECRET-TOKEN-123\nLevel: worktree\n",
        "Stage: plan\nLevel: SECRET-TOKEN-123\n",
        "Stage: plan\nLevel: worktree\n1. `/sc:workflow SECRET-TOKEN-123`\n"
        "Plan boundary: after step SECRET-TOKEN-123\n",
    ],
)
def test_no_reason_echoes_file_text_and_nothing_raises(text: str) -> None:
    result = check_next_steps(text, "plan", "worktree")
    assert result is None or result in REASONS
    assert "SECRET" not in (result or "")


def test_the_fixture_shape_matches_the_real_template() -> None:
    from pathlib import Path

    template = (
        Path(__file__).resolve().parents[2]
        / "src/superclaude/skills/sc-issue-protocol/templates/next-steps.md"
    ).read_text()
    assert re.search(r"^Plan boundary: after step <K>$", template, re.M)
    assert re.search(r"^1\. `<command", template, re.M)
    assert re.search(r"^   - Input: ", template, re.M)
    assert "Stage: <research|spec|plan|implement|debug>" in template
    assert "Level: <none|worktree|full|full --submit>" in template


# --- issue 770: the Stage and Level lines a next-steps.md declares ---------------


def test_declared_reads_both_lines() -> None:
    assert declared("Stage: plan\nLevel: worktree\n") == ("plan", "worktree")


def test_declared_turns_full_submit_into_the_level_word() -> None:
    assert declared("Stage: implement\nLevel: full --submit\n") == (
        "implement",
        "full-submit",
    )


def test_declared_trims_blanks_around_each_value() -> None:
    assert declared("Stage:   spec \t\nLevel:\tnone   \n") == ("spec", "none")


def test_declared_gives_none_for_the_absent_line() -> None:
    assert declared("Stage: debug\n") == ("debug", None)
    assert declared("Level: full\n") == (None, "full")


def test_declared_gives_none_none_when_neither_line_exists() -> None:
    assert declared("") == (None, None)
    assert declared("no declared lines here\n") == (None, None)


def test_declared_keeps_a_blank_or_unknown_value_as_text() -> None:
    # it only reads; the closed-set check belongs to the caller
    assert declared("Stage:\nLevel: Full\n") == ("", "Full")
    assert declared("Stage: bogus\nLevel: bogus\n") == ("bogus", "bogus")


def test_declared_gives_none_for_a_line_that_appears_twice() -> None:
    # check_next_steps rejects a doubled line, so there is no one declared value
    text = "Stage: plan\nStage: spec\nLevel: none\nLevel: full\n"
    assert declared(text) == (None, None)


def test_declared_agrees_with_check_next_steps_on_a_valid_file() -> None:
    text = "Stage: plan\nLevel: worktree\n1. `/sc:workflow x`\nPlan boundary: after step 1\n"
    assert check_next_steps(text, "plan", "worktree") is None
    assert declared(text) == ("plan", "worktree")


_ONE = (
    "Stage: plan\nLevel: worktree\n1. `/sc:workflow x`\nPlan boundary: after step 1\n"
)


@pytest.mark.parametrize(
    "text, accepted",
    [
        (_ONE, True),
        (_ONE.replace("\n", "\r\n"), True),
        (_ONE.replace("1. `", "1. Run `"), False),
        (_ONE.replace("1. `", "1a. `"), False),
        (_ONE.replace("`/sc:workflow x`", "`/sc:workflow 'x`"), False),
    ],
)
def test_both_readers_take_the_same_step_lines(text, accepted):
    """C-0540: the stage check adds only its own stricter rules."""
    from superclaude.cli.issue_pipeline import route_floor

    assert (stage_steps.check_next_steps(text, "plan", "worktree") is None) is accepted
    if accepted:
        assert route_floor.parse_steps(text).problems == ()
    elif "'x" not in text:
        assert route_floor.parse_steps(text).problems != ()


@pytest.mark.parametrize("number, accepted", [("949", True), ("<N>", False)])
def test_an_unfilled_issue_number_is_read_by_the_floor_but_refused_by_the_stage(
    number, accepted
):
    from superclaude.cli.issue_pipeline import route_floor

    step = (
        "uv run --no-project python .claude/skills/sc-issue-protocol/scripts/"
        f"issue_criteria.py append --criteria .dev/issues/{number}/criteria.md "
        f"--to '.dev/issues/{number}/design-spec.md'"
    )
    assert route_floor.parse_steps(f"2. `{step}`\n").problems == ()
    assert bool(stage_steps._APPEND_FORM.fullmatch(step)) is accepted


def test_the_stage_check_refuses_an_unfilled_append_placeholder():
    """C-0540: the append step of a whole file, filled and unfilled."""
    script = ".claude/skills/sc-issue-protocol/scripts/issue_criteria.py"
    head = f"uv run --no-project python {script} append --criteria .dev/issues/"
    for target, accepted in (
        ("949/criteria.md --to .dev/issues/949/design-spec.md", True),
        ("<N>/criteria.md --to .dev/issues/<N>/design-spec.md", False),
        ("949/criteria.md --to <brainstorm dir>/design-spec.md", False),
    ):
        text = (
            "Stage: spec\nLevel: worktree\n1. `/sc:design x`\n"
            f"2. `{head}{target}`\nPlan boundary: after step 2\n"
        )
        reason = stage_steps.check_next_steps(text, "spec", "worktree")
        assert (reason is None) is accepted, (target, reason)
