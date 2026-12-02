df171b21e4cf813397cf9296f13d77f5d1bab240
Review one task for spec compliance.

Task brief: ## Task 16: Test the 651 edits

Depends on: Task 14, Task 15

Add tests to `tests/skills/test_issue_protocol.py` (requirement FR-23; `./source.md` section 8) that pin the new wording: `refs/create.md` has no `only executes` and has the proposed-approach sentence; each of the four templates has the `Status:` line as the first body line of `## Fix approach`; the two feature templates' `Commands, in order:` lines are identical, contain `/sc:brainstorm` before `/sc:design` before `/sc:workflow`, and contain neither `owner review` nor `troubleshoot`; the sentence of `PLAN_SECTIONS_RULE` is still present verbatim in `refs/create.md`; no worker agent file and no `PLAN_SECTIONS_RULE` constant changed (assert the constant text equals the sentence pinned today).

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py` passes.
- Restoring the words `only executes` into `refs/create.md` in a temporary copy makes the new test fail.

AC ids (source order):
T16.AC1: `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py` passes.
T16.AC2: Restoring the words `only executes` into `refs/create.md` in a temporary copy makes the new test fail.
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: df171b21e4cf813397cf9296f13d77f5d1bab240
Diff against the start snapshot: diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 88d230b82..89608000e 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2652,3 +2652,85 @@ def test_route_floor_skill_problems_catch_a_removed_row_and_status():
     assert skill_route_floor_problems(without_row)
     without_status = text.replace(" | refused | not_requested", " | not_requested")
     assert skill_route_floor_problems(without_status)
+
+
+# --- the 651 wording: a proposed approach, not an approved plan (issue 1083) --------
+
+PROPOSED_SENTENCE = (
+    "so an issue arrives with a proposed approach, written by the drafting agent; "
+    "it is not an approved plan, and a medium or complex feature claim still runs "
+    "brainstorm and design first (`refs/claim.md` Wave 5)."
+)
+STATUS_LINE = "Status: proposed at filing; not an approved plan."
+# The sentence pinned as PLAN_SECTIONS_RULE today (issue 651): it must not change.
+PLAN_SECTIONS_SENTENCE = (
+    "At every depth (quick, standard and deep) the worker fills `## Priority`, "
+    "`## Fix approach` and `## Test plan` from its `/sc:analyze` pass; "
+    '"Not known yet" is not allowed in these three sections; where the pass '
+    "leaves a gap, the worker states its assumption in the section and lists it "
+    'in `draft-notes.md`; every other section keeps the "Not known yet" rule.'
+)
+
+
+def create_ref_wording_problems(text: str) -> list[str]:
+    """What is wrong with the plan wording of refs/create.md (empty: nothing)."""
+    problems = []
+    if "only executes" in text:
+        problems.append("still says the picker-up only executes")
+    if "owner review" in text:
+        problems.append("still says owner review")
+    if PROPOSED_SENTENCE not in text:
+        problems.append("the proposed-approach sentence is missing")
+    if text.count(PLAN_SECTIONS_SENTENCE) != 1:
+        problems.append("the PLAN_SECTIONS_RULE sentence is not there exactly once")
+    return problems
+
+
+def test_create_ref_says_proposed_approach_not_approved_plan():
+    assert create_ref_wording_problems(_text(REFS / "create.md")) == []
+
+
+def test_create_ref_wording_check_fails_when_only_executes_is_restored():
+    text = _text(REFS / "create.md")
+    restored = text.replace(
+        PROPOSED_SENTENCE,
+        "so an issue arrives with its plan already written and whoever picks it up only executes.",
+    )
+    assert restored != text
+    assert create_ref_wording_problems(restored)
+
+
+def test_plan_sections_rule_is_unchanged_and_the_workers_still_carry_it():
+    assert PLAN_SECTIONS_RULE == PLAN_SECTIONS_SENTENCE
+    for agent in AGENTS:
+        text = _text(agent)
+        assert PLAN_SECTIONS_RULE in text, agent.name
+        assert "route floor" not in text and STATUS_LINE not in text, agent.name
+
+
+@pytest.mark.parametrize("stem", _BUG_STEMS + _FEATURE_STEMS)
+def test_status_line_is_the_first_body_line_of_fix_approach(stem):
+    lines = _text(TEMPLATES / f"{stem}.md").splitlines()
+    at = lines.index("## Fix approach")
+    body = [line for line in lines[at + 1 :] if line.strip()]
+    assert body[0] == STATUS_LINE
+    assert lines[at + 1] == "" and lines[at + 2] == STATUS_LINE and lines[at + 3] == ""
+    assert body[1].startswith("Repo:")
+
+
+def _commands_line(stem: str) -> str:
+    return next(
+        x
+        for x in _text(TEMPLATES / f"{stem}.md").splitlines()
+        if x.startswith("Commands, in order:")
+    )
+
+
+def test_feature_commands_lines_are_identical_and_start_with_brainstorm_and_design():
+    simple, complex_ = (_commands_line(s) for s in _FEATURE_STEMS)
+    assert simple == complex_
+    positions = [
+        simple.index(c) for c in ("/sc:brainstorm", "/sc:design", "/sc:workflow")
+    ]
+    assert positions == sorted(positions)
+    assert "owner review" not in simple and "troubleshoot" not in simple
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
