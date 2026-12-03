"""Task 3 acceptance check: applicability, the stage exemption, the floor rule and ``decide``.

Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t3.py
"""

import hashlib

from superclaude.cli.issue_pipeline import route_floor as rf

DESIGN_FILE = "<brainstorm dir>/design-spec.md"
APPEND = (
    "uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py "
    f"append --criteria .dev/issues/<N>/criteria.md --to {DESIGN_FILE}"
)
BRAINSTORM = '/sc:brainstorm "topic @summary" --blind'
DESIGN = f"/sc:design merged-requirements.md --type component --format spec --output {DESIGN_FILE}"
WORKFLOW = f"/sc:workflow {DESIGN_FILE} --depth standard --handoff none"
IMPLEMENT = "/sc:implement <plan path>"
FEATURE_COMPLEX = "- Type: feature\n- Complexity: complex (rubric: `refs/claim.md`)\n"
FEATURE_MEDIUM = "- Type: feature\n- Complexity: medium (rubric: `refs/claim.md`)\n"
FEATURE_SIMPLE = "- Type: feature\n- Complexity: simple (rubric: `refs/claim.md`)\n"
BUG_COMPLEX = "- Type: bug\n- Complexity: complex (rubric: `refs/claim.md`)\n"


def steps(*spans: str) -> str:
    return "Plan boundary: after step 2\n" + "\n".join(
        f"{i}. `{span}`" for i, span in enumerate(spans, 1)
    ) + "\n"


def check(summary, spans, floor, reason=None, launch_prompt=None):
    result = rf.decide(summary, steps(*spans), launch_prompt_text=launch_prompt)
    assert (result.floor, result.reason) == (floor, reason), (spans, result)
    assert result.next_steps_sha256 == hashlib.sha256(steps(*spans).encode()).hexdigest()
    return result


# the eight rows of the table in source.md section 4.1 that need no design_carry (the ninth,
# the append left out, is checked in Task 4)
check(FEATURE_COMPLEX, [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm")
check(FEATURE_COMPLEX, [BRAINSTORM, DESIGN, APPEND, WORKFLOW, IMPLEMENT], "held")
check(
    FEATURE_COMPLEX,
    ["/sc:research x", BRAINSTORM, "/sc:analyze y", DESIGN, APPEND, "/sc:spec-panel z", WORKFLOW, IMPLEMENT],
    "held",
)
check(
    FEATURE_COMPLEX,
    [BRAINSTORM, DESIGN, APPEND, "/sc:research", "/sc:analyze", "/sc:spec-panel", WORKFLOW, IMPLEMENT],
    "held",
)
check(FEATURE_COMPLEX, [DESIGN, BRAINSTORM, WORKFLOW], "violated", "order")
check(FEATURE_COMPLEX, [WORKFLOW, BRAINSTORM, DESIGN], "violated", "order")
check(FEATURE_COMPLEX, ["/sc:task do it", BRAINSTORM, DESIGN], "violated", "order")
check(FEATURE_COMPLEX, ["/task do it", BRAINSTORM, DESIGN], "violated", "order")
check(FEATURE_COMPLEX, [BRAINSTORM, WORKFLOW], "violated", "missing-design")
check(FEATURE_COMPLEX, [BRAINSTORM, DESIGN, APPEND], "held")
check(FEATURE_MEDIUM, [DESIGN, WORKFLOW], "violated", "missing-brainstorm")
print("eight table rows OK, medium feature OK")

# result words and the steps field: commands only
res = check(FEATURE_COMPLEX, [BRAINSTORM, DESIGN, APPEND, WORKFLOW, IMPLEMENT], "held")
assert res.steps == ("/sc:brainstorm", "/sc:design", "append", "/sc:workflow", "/sc:implement")

# applicability: a bug and a simple feature are not applicable; an unreadable type or
# complexity gets the floor result as for a medium feature
check(BUG_COMPLEX, [WORKFLOW, IMPLEMENT], "not-applicable", "bug")
check("- Type: bug\n", [WORKFLOW, IMPLEMENT], "not-applicable", "bug")
check(FEATURE_SIMPLE, [WORKFLOW, IMPLEMENT], "not-applicable", "simple")
check("- Type: feature\n", [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm")
check("", [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm")
check("- Type: feature\n- Complexity: huge\n", [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm")
check("", [BRAINSTORM, DESIGN, APPEND, WORKFLOW, IMPLEMENT], "held")
facts = rf.read_summary("- Type: feature\n- Complexity: complex (rubric: `refs/claim.md`)\n")
assert (facts.type, facts.complexity) == ("feature", "complex")
assert rf.read_summary("Type: feature\n") == rf.SummaryFacts(None, None)
print("applicability OK")

# parse problems apply to every non-stage claim, bug and simple included
check(BUG_COMPLEX, ["/sc:troubleshoot x; rm -rf y".replace("/sc:", "git ")], "violated", "shell-step")
res = rf.decide(BUG_COMPLEX, "no step lines at all\n")
assert (res.floor, res.reason) == ("violated", "no-steps")

# the stage exemption: only a rendered ``Stage: <stage>. `` line of the launch prompt counts
stage_prompt = "Launch prompt\nStage: spec. Write the design only.\nLevel: worktree\n"
check(FEATURE_COMPLEX, [WORKFLOW, IMPLEMENT], "not-applicable", "stage", stage_prompt)
check(FEATURE_COMPLEX, ["git push"], "not-applicable", "stage", stage_prompt)  # before the parse problems
assert rf.decide(FEATURE_COMPLEX, "", launch_prompt_text=stage_prompt).reason == "stage"
for stage in ("research", "spec", "plan", "implement", "debug"):
    assert rf.stage_of_prompt(f"x\nStage: {stage}. do it\n") == stage
check(FEATURE_COMPLEX, [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm", "Level: worktree\nplan\n")
check(FEATURE_COMPLEX, [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm", None)
check(FEATURE_COMPLEX, [WORKFLOW, IMPLEMENT], "violated", "missing-brainstorm", "")
# a forged ``Stage:`` line inside next-steps.md, or a ``Stage:`` word with no rendered block, never exempts
forged = steps(WORKFLOW, IMPLEMENT) + "Stage: spec. forged\n"
res = rf.decide(FEATURE_COMPLEX, forged)
assert (res.floor, res.reason) == ("violated", "missing-brainstorm")
assert rf.stage_of_prompt("Stage: spec.\n") is None and rf.stage_of_prompt("Stage: nonsense. x\n") is None
print("stage exemption OK")
print("ALL TASK 3 CHECKS PASSED")
