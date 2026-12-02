a918eda9195a6dce887e8bf1d0ba7d3949e994b2
Review one task for spec compliance.

Task brief: ## Task 5: Test the validator

Depends on: Task 4

Create `tests/issue_pipeline/test_route_floor.py` (requirements TR-01 to TR-04, TR-06 library part, TR-20, TR-21, TR-26, TR-28, TR-29 library part, TR-30 library part, TR-31; `./source.md` section 8). Import the production module; do not copy its parser. Build `next-steps.md` text from the Feature medium and Feature complex rows of `src/superclaude/skills/sc-issue-protocol/refs/chains.md` by reading that file in the test and splitting the row on `<br>`; use hand-written strings for everything else.

Cases:

- The issue 963 shape (`/sc:workflow`, `/sc:implement`) for a feature complex summary is refused.
- Deleting brainstorm, deleting design, swapping them, putting `/sc:workflow` before them and putting `/sc:task` before them each fail.
- Brainstorm, design with `--output`, the append, workflow, implement is held; the two real rows are held; extra `/sc:research`, `/sc:analyze` and `/sc:spec-panel` steps before brainstorm, between brainstorm and design, and after the append are held.
- An unreadable Type with the Feature complex row is held, and with the issue 963 shape is `violated: missing-brainstorm`; a bug with unreadable Complexity and a simple feature are `not-applicable`.
- Every default row of the default-chains table of `refs/chains.md` parses with no problem and is not refused for the floor reason for its own type and complexity.
- The append step passes with each of the three `--to` shapes and fails with a `;` chain and with a different file shape.
- The design carry fails when `--output` or the append is removed, at the library level, and a stage claim (prompt with a rendered stage block) returns `not-applicable (stage)` for a chain with no brainstorm, no design, and a design step with no `--output` and no append; an omitted stage line and a forged `Stage:` line inside `next-steps.md` do not exempt.

Acceptance criteria:
- `uv run pytest tests/issue_pipeline/test_route_floor.py` passes.
- Removing the stage exemption from `decide` makes the stage cases fail, and changing `/sc:task` out of the build set makes the `/sc:task` case fail (the tests are not vacuous).

AC ids (source order):
T5.AC1: `uv run pytest tests/issue_pipeline/test_route_floor.py` passes.
T5.AC2: Removing the stage exemption from `decide` makes the stage cases fail, and changing `/sc:task` out of the build set makes the `/sc:task` case fail (the tests are not vacuous).
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: a918eda9195a6dce887e8bf1d0ba7d3949e994b2
Diff against the start snapshot: diff --git a/tests/issue_pipeline/test_route_floor.py b/tests/issue_pipeline/test_route_floor.py
new file mode 100644
index 000000000..6be533a14
--- /dev/null
+++ b/tests/issue_pipeline/test_route_floor.py
@@ -0,0 +1,440 @@
+"""The route floor validator (issue 1083): the step parser, the floor rule and the design carry.
+
+The tests import the production module and never copy its parser. The default chains are
+read from ``refs/chains.md`` of the sc-issue-protocol skill; every other input is a
+hand-written string (never the untracked issue 963 files).
+"""
+
+from __future__ import annotations
+
+import hashlib
+import re
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.issue_pipeline import route_floor as rf
+
+ROOT = Path(__file__).resolve().parents[2]
+CHAINS = ROOT / "src/superclaude/skills/sc-issue-protocol/refs/chains.md"
+
+PLACEHOLDER = "<brainstorm dir>/design-spec.md"
+SCRIPT = "~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py"
+BRAINSTORM = '/sc:brainstorm "topic @summary" --blind'
+DESIGN = f"/sc:design merged-requirements.md --type component --format spec --output {PLACEHOLDER}"
+DESIGN_BARE = "/sc:design merged-requirements.md --type component --format spec"
+WORKFLOW = f"/sc:workflow {PLACEHOLDER} --depth standard --handoff none"
+IMPLEMENT = "/sc:implement <plan path>"
+
+
+def append(to: str = PLACEHOLDER, script: str = SCRIPT) -> str:
+    return (
+        f"uv run --no-project python {script} append "
+        f"--criteria .dev/issues/<N>/criteria.md --to {to}"
+    )
+
+
+def summary(kind: str | None, complexity: str | None) -> str:
+    lines = []
+    if kind:
+        lines.append(f"- Type: {kind}")
+    if complexity:
+        lines.append(f"- Complexity: {complexity} (rubric: `refs/claim.md`)")
+    return "\n".join(lines) + "\n"
+
+
+FEATURE_COMPLEX = summary("feature", "complex")
+FEATURE_MEDIUM = summary("feature", "medium")
+FEATURE_SIMPLE = summary("feature", "simple")
+BUG_COMPLEX = summary("bug", "complex")
+
+
+def steps(*spans: str) -> str:
+    """A next-steps.md text: the plan boundary line, then one numbered step per span."""
+    body = "\n".join(f"{i}. `{span}`" for i, span in enumerate(spans, 1))
+    return f"Plan boundary: after step 2\n{body}\n"
+
+
+def judge(summary_text, *spans, prompt=None):
+    return rf.decide(summary_text, steps(*spans), launch_prompt_text=prompt)
+
+
+def default_rows() -> dict[str, str]:
+    """The default chain rows of refs/chains.md as next-steps text, keyed 'Feature, medium'."""
+    rows = {}
+    for line in CHAINS.read_text(encoding="utf-8").split("\n"):
+        match = re.match(r"^\| ((?:Feature|Bug), (?:simple|medium|complex)) \|", line)
+        if match:
+            cell = re.split(r"(?<!\\)\|", line.strip().strip("|"))[2].strip()
+            rows[match.group(1)] = cell.replace("\\|", "|").replace("<br>", "\n")
+    return rows
+
+
+ROWS = default_rows()
+STAGE_PROMPT = "Launch prompt\nStage: spec. Write the design only.\nLevel: worktree\n"
+
+
+def test_default_rows_are_the_six_rows_of_the_table():
+    assert sorted(ROWS) == [
+        "Bug, complex",
+        "Bug, medium",
+        "Bug, simple",
+        "Feature, complex",
+        "Feature, medium",
+        "Feature, simple",
+    ]
+
+
+# --- the issue 963 regression: workflow and implement with no brainstorm and no design ---
+
+
+def test_issue_963_shape_for_a_feature_complex_is_refused():
+    result = judge(FEATURE_COMPLEX, WORKFLOW, IMPLEMENT)
+    assert (result.floor, result.reason) == ("violated", "missing-brainstorm")
+    assert result.steps == ("/sc:workflow", "/sc:implement")
+
+
+@pytest.mark.parametrize(
+    "spans,reason",
+    [
+        ([DESIGN, append(), WORKFLOW, IMPLEMENT], "missing-brainstorm"),
+        ([BRAINSTORM, WORKFLOW, IMPLEMENT], "missing-design"),
+        ([DESIGN, BRAINSTORM, append(), WORKFLOW, IMPLEMENT], "order"),
+        ([WORKFLOW, BRAINSTORM, DESIGN, append(), IMPLEMENT], "order"),
+        ([BRAINSTORM, WORKFLOW, DESIGN, append(), IMPLEMENT], "order"),
+        (["/sc:task do the work", BRAINSTORM, DESIGN, append()], "order"),
+        (["/task do the work", BRAINSTORM, DESIGN, append()], "order"),
+    ],
+    ids=[
+        "no-brainstorm",
+        "no-design",
+        "design-before-brainstorm",
+        "workflow-before-both",
+        "workflow-between",
+        "sc-task-before-both",
+        "task-before-both",
+    ],
+)
+def test_a_broken_order_or_a_missing_step_is_refused(spans, reason):
+    result = judge(FEATURE_COMPLEX, *spans)
+    assert (result.floor, result.reason) == ("violated", reason)
+
+
+def test_sc_task_is_a_build_step_of_the_floor():
+    assert "/sc:task" in rf.BUILD_COMMANDS and "/task" in rf.BUILD_COMMANDS
+    assert set(rf.BUILD_COMMANDS) == {
+        "/sc:workflow",
+        "/sc:implement",
+        "/task",
+        "/sc:task",
+    }
+
+
+# --- chains that hold ---
+
+
+def test_brainstorm_design_append_workflow_implement_is_held():
+    result = judge(FEATURE_COMPLEX, BRAINSTORM, DESIGN, append(), WORKFLOW, IMPLEMENT)
+    assert (result.floor, result.reason) == ("held", None)
+    assert result.steps == (
+        "/sc:brainstorm",
+        "/sc:design",
+        "append",
+        "/sc:workflow",
+        "/sc:implement",
+    )
+
+
+def test_a_chain_without_a_build_step_holds_when_brainstorm_and_design_are_in_order():
+    assert judge(FEATURE_COMPLEX, BRAINSTORM, DESIGN, append()).floor == "held"
+
+
+@pytest.mark.parametrize("name", ["Feature, medium", "Feature, complex"])
+def test_the_two_real_feature_rows_are_held(name):
+    result = rf.decide(summary("feature", name.split(", ")[1]), ROWS[name])
+    assert (result.floor, result.reason) == ("held", None)
+
+
+@pytest.mark.parametrize(
+    "extra", ["/sc:research x", "/sc:analyze y", "/sc:spec-panel z"]
+)
+def test_extra_steps_before_between_and_after_do_not_break_a_held_chain(extra):
+    before = judge(
+        FEATURE_COMPLEX, extra, BRAINSTORM, DESIGN, append(), WORKFLOW, IMPLEMENT
+    )
+    between = judge(
+        FEATURE_COMPLEX, BRAINSTORM, extra, DESIGN, append(), WORKFLOW, IMPLEMENT
+    )
+    after = judge(
+        FEATURE_COMPLEX, BRAINSTORM, DESIGN, append(), extra, WORKFLOW, IMPLEMENT
+    )
+    tail = judge(
+        FEATURE_COMPLEX, BRAINSTORM, DESIGN, append(), WORKFLOW, IMPLEMENT, extra
+    )
+    for result in (before, between, after, tail):
+        assert (result.floor, result.reason) == ("held", None)
+
+
+def test_all_three_extra_steps_together_are_held():
+    result = judge(
+        FEATURE_COMPLEX,
+        "/sc:research a",
+        BRAINSTORM,
+        "/sc:analyze b",
+        DESIGN,
+        append(),
+        "/sc:spec-panel c",
+        WORKFLOW,
+        IMPLEMENT,
+    )
+    assert result.floor == "held"
+
+
+# --- applicability and the unreadable summary ---
+
+
+def test_an_unreadable_type_is_judged_like_a_medium_feature():
+    held = rf.decide(summary(None, None), ROWS["Feature, complex"])
+    assert (held.floor, held.reason) == ("held", None)
+    refused = judge(summary(None, None), WORKFLOW, IMPLEMENT)
+    assert (refused.floor, refused.reason) == ("violated", "missing-brainstorm")
+
+
+def test_a_feature_with_an_unreadable_complexity_is_judged_like_a_medium_feature():
+    refused = judge(summary("feature", None), WORKFLOW, IMPLEMENT)
+    assert (refused.floor, refused.reason) == ("violated", "missing-brainstorm")
+    odd = judge("- Type: feature\n- Complexity: huge\n", WORKFLOW, IMPLEMENT)
+    assert odd.reason == "missing-brainstorm"
+
+
+def test_a_bug_with_an_unreadable_complexity_is_not_applicable():
+    result = judge(summary("bug", None), WORKFLOW, IMPLEMENT)
+    assert (result.floor, result.reason) == ("not-applicable", "bug")
+
+
+def test_a_bug_and_a_simple_feature_are_not_applicable():
+    assert judge(BUG_COMPLEX, WORKFLOW, IMPLEMENT).reason == "bug"
+    result = judge(FEATURE_SIMPLE, WORKFLOW, IMPLEMENT)
+    assert (result.floor, result.reason) == ("not-applicable", "simple")
+
+
+@pytest.mark.parametrize("name", sorted(ROWS))
+def test_every_default_row_parses_and_is_not_refused_for_its_own_summary(name):
+    kind, complexity = (word.lower() for word in name.split(", "))
+    parsed = rf.parse_steps(ROWS[name])
+    assert parsed.problems == ()
+    assert len(parsed.steps) >= 2
+    result = rf.decide(summary(kind, complexity), ROWS[name])
+    assert result.floor in ("held", "not-applicable"), result
+
+
+def test_read_summary_reads_the_complexity_word_before_the_parenthetical():
+    facts = rf.read_summary("- Type: feature\n- Complexity: complex (rubric: `x`)\n")
+    assert (facts.type, facts.complexity) == ("feature", "complex")
+    assert rf.read_summary("Type: feature\n") == rf.SummaryFacts(None, None)
+    assert rf.read_summary("- Type: epic\n- Complexity: tiny\n") == rf.SummaryFacts(
+        None, None
+    )
+
+
+# --- the parser ---
+
+
+def test_the_parse_problem_words_are_closed():
+    assert rf.parse_steps("1. `/sc:research x`\n3a. `/sc:analyze`\n").problems == (
+        "unparsed-step",
+    )
+    assert rf.parse_steps("2. `/sc:research`\n2. `/sc:analyze`\n").problems == (
+        "duplicate-step-number",
+    )
+    assert rf.parse_steps("1. `git add . ; rm -rf x`\n").problems == ("shell-step",)
+    assert rf.parse_steps("1. no code span\n").problems == ("unparsed-step",)
+    assert rf.parse_steps("Plan boundary: after step 2\n- Input: x\n").problems == (
+        "no-steps",
+    )
+
+
+def test_a_slash_command_is_judged_by_its_first_token_only():
+    ok = rf.parse_steps('1. `/sc:brainstorm "a ; b | c" --blind`\n')
+    assert ok.problems == () and ok.steps[0].command == "/sc:brainstorm"
+    assert rf.parse_steps("1. `/sc:analyze;rm -rf x`\n").problems == ("shell-step",)
+    assert rf.parse_steps("1. `/sc:analyze x` (then do y; then z)\n").problems == ()
+
+
+@pytest.mark.parametrize("problem_text", ["", "no step lines\n", "1. `git push`\n"])
+def test_parse_problems_refuse_every_non_stage_claim_bug_and_simple_included(
+    problem_text,
+):
+    for summary_text in (BUG_COMPLEX, FEATURE_SIMPLE, FEATURE_COMPLEX):
+        result = rf.decide(summary_text, problem_text)
+        assert result.floor == "violated"
+        assert result.reason in ("no-steps", "shell-step")
+
+
+# --- the criteria append and the design carry ---
+
+
+@pytest.mark.parametrize(
+    "to",
+    [
+        ".dev/issues/12/design-spec.md",
+        ".dev/issues/<N>/design-spec.md",
+        ".dev/brainstorms/20261202-x.y_z/design-spec.md",
+        PLACEHOLDER,
+        "'.dev/brainstorms/q/design-spec.md'",
+    ],
+)
+@pytest.mark.parametrize(
+    "script",
+    [SCRIPT, ".claude/skills/sc-issue-protocol/scripts/issue_criteria.py"],
+)
+def test_the_append_step_passes_with_each_to_shape_and_each_script(to, script):
+    assert rf.parse_steps(steps(append(to, script))).problems == ()
+
+
+@pytest.mark.parametrize(
+    "to",
+    [
+        ".dev/brainstorms/../design-spec.md",
+        ".dev/brainstorms/./design-spec.md",
+        ".dev/brainstorms/a/b/design-spec.md",
+        "other/design-spec.md",
+        ".dev/issues/12/design-spec.md; rm -rf x",
+        "<brainstorm dir>/other.md",
+    ],
+)
+def test_the_append_step_fails_with_a_chained_command_or_another_file_shape(to):
+    assert rf.parse_steps(steps(append(to))).problems == ("shell-step",)
+
+
+def test_the_append_step_fails_with_another_script_or_extra_words():
+    assert rf.parse_steps(steps(append(script="/tmp/evil.py"))).problems == (
+        "shell-step",
+    )
+    assert rf.parse_steps(steps(append() + " --force")).problems == ("shell-step",)
+
+
+@pytest.mark.parametrize(
+    "name,kind", [("Feature, medium", "medium"), ("Feature, complex", "complex")]
+)
+def test_the_design_carry_of_the_real_rows_is_clean_and_each_word_is_reached(
+    name, kind
+):
+    text = ROWS[name]
+    summary_text = summary("feature", kind)
+    assert rf.design_carry(rf.parse_steps(text)) == ()
+    no_output = text.replace(f" --output {PLACEHOLDER}", "")
+    no_append = "\n".join(
+        line for line in text.split("\n") if not line.startswith("3. ")
+    )
+    other_file = text.replace(
+        f"--to {PLACEHOLDER}", "--to .dev/issues/12/design-spec.md"
+    )
+    for changed, word in (
+        (no_output, "design-output-missing"),
+        (no_append, "design-append-missing"),
+        (other_file, "design-file-mismatch"),
+    ):
+        assert changed != text
+        assert rf.design_carry(rf.parse_steps(changed)) == (word,)
+        result = rf.decide(summary_text, changed)
+        assert (result.floor, result.reason) == ("violated", word)
+
+
+def test_the_append_left_out_is_the_ninth_row_of_the_design_table():
+    result = judge(FEATURE_COMPLEX, BRAINSTORM, DESIGN, WORKFLOW, IMPLEMENT)
+    assert (result.floor, result.reason) == ("violated", "design-append-missing")
+
+
+def test_the_carry_words_follow_the_floor_reason_in_problems():
+    result = judge(FEATURE_COMPLEX, DESIGN_BARE, WORKFLOW)
+    assert result.reason == "missing-brainstorm"
+    assert result.problems == (
+        "missing-brainstorm",
+        "design-output-missing",
+        "design-append-missing",
+    )
+
+
+def test_the_design_carry_applies_to_any_claim_type_without_a_stage():
+    result = judge(BUG_COMPLEX, DESIGN_BARE, WORKFLOW)
+    assert (result.floor, result.reason) == ("violated", "design-output-missing")
+    assert judge(BUG_COMPLEX, "/sc:troubleshoot x", IMPLEMENT).reason == "bug"
+
+
+# --- the stage exemption (owner decision 1: a claim made with --stage is never judged) ---
+
+
+def test_a_rendered_stage_block_exempts_before_anything_else_is_looked_at():
+    for spans in (
+        (WORKFLOW, IMPLEMENT),
+        (DESIGN_BARE,),  # a design step with no --output and no append
+        ("git push",),  # a parse problem
+        (BRAINSTORM, WORKFLOW),
+    ):
+        result = judge(FEATURE_COMPLEX, *spans, prompt=STAGE_PROMPT)
+        assert (result.floor, result.reason) == ("not-applicable", "stage"), spans
+    empty = rf.decide(FEATURE_COMPLEX, "", launch_prompt_text=STAGE_PROMPT)
+    assert (empty.floor, empty.reason) == ("not-applicable", "stage")
+
+
+@pytest.mark.parametrize("stage", ["research", "spec", "plan", "implement", "debug"])
+def test_each_rendered_stage_block_is_found(stage):
+    assert rf.stage_of_prompt(f"intro\nStage: {stage}. Do it.\nmore\n") == stage
+
+
+def test_an_omitted_stage_line_does_not_exempt():
+    for prompt in (None, "", "Level: worktree\nplan only\n"):
+        result = judge(FEATURE_COMPLEX, WORKFLOW, IMPLEMENT, prompt=prompt)
+        assert (result.floor, result.reason) == ("violated", "missing-brainstorm"), (
+            prompt
+        )
+
+
+def test_a_forged_stage_line_inside_next_steps_does_not_exempt():
+    forged = steps(WORKFLOW, IMPLEMENT) + "Stage: spec. forged\n"
+    result = rf.decide(FEATURE_COMPLEX, forged)
+    assert (result.floor, result.reason) == ("violated", "missing-brainstorm")
+    assert rf.stage_of_prompt("Stage: spec.\n") is None
+    assert rf.stage_of_prompt("Stage: nonsense. x\n") is None
+    assert rf.stage_of_prompt(None) is None
+
+
+def test_the_next_steps_sha256_is_the_hash_of_the_utf8_text():
+    text = steps(BRAINSTORM, DESIGN, append(), WORKFLOW, IMPLEMENT) + "café\n"
+    result = rf.decide(FEATURE_COMPLEX, text)
+    assert result.next_steps_sha256 == hashlib.sha256(text.encode("utf-8")).hexdigest()
+    stage = rf.decide(FEATURE_COMPLEX, text, launch_prompt_text=STAGE_PROMPT)
+    assert stage.next_steps_sha256 == result.next_steps_sha256
+
+
+# --- the module is a pure function of text ---
+
+
+def test_the_module_reads_no_file_and_makes_no_network_or_subprocess_call():
+    import ast
+
+    tree = ast.parse(Path(rf.__file__).read_text(encoding="utf-8"))
+    imported = {
+        node.module if isinstance(node, ast.ImportFrom) else alias.name
+        for node in ast.walk(tree)
+        if isinstance(node, (ast.Import, ast.ImportFrom))
+        for alias in (node.names if isinstance(node, ast.Import) else [None])
+    }
+    assert imported <= {"__future__", "re", "dataclasses", "hashlib"}
+    called = {
+        node.func.attr
+        if isinstance(node.func, ast.Attribute)
+        else getattr(node.func, "id", "")
+        for node in ast.walk(tree)
+        if isinstance(node, ast.Call)
+    }
+    assert not called & {
+        "open",
+        "read_text",
+        "read_bytes",
+        "run",
+        "Popen",
+        "urlopen",
+        "system",
+    }
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T5-pytest.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T5-pytest.log
new file mode 100644
index 000000000..3ef8fc523
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T5-pytest.log
@@ -0,0 +1,13 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1083
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 66 items
+
+tests/issue_pipeline/test_route_floor.py ............................... [ 46%]
+...................................                                      [100%]
+
+============================== 66 passed in 1.30s ==============================
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T5-mutation-stage.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T5-mutation-stage.log
new file mode 100644
index 000000000..f68cac563
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T5-mutation-stage.log
@@ -0,0 +1,3 @@
+FAILED tests/issue_pipeline/test_route_floor.py::test_a_rendered_stage_block_exempts_before_anything_else_is_looked_at
+========================= 1 failed, 65 passed in 1.67s =========================
+mutation=no-stage-exemption
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T5-mutation-sc-task.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T5-mutation-sc-task.log
new file mode 100644
index 000000000..756e298bb
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T5-mutation-sc-task.log
@@ -0,0 +1,4 @@
+FAILED tests/issue_pipeline/test_route_floor.py::test_a_broken_order_or_a_missing_step_is_refused[sc-task-before-both]
+FAILED tests/issue_pipeline/test_route_floor.py::test_sc_task_is_a_build_step_of_the_floor
+========================= 2 failed, 64 passed in 1.56s =========================
+mutation=sc-task-not-a-build-step
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
