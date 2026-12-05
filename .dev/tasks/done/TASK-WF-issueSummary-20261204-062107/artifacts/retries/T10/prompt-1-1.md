892a7e0665999beedfb648b888a2edfc33572505
Review one task for spec compliance.

Task brief: ## Task 10: Add the four-round and six-round loop-guard cases

Depends on: Task 2

In `tests/pr_submit/test_loop_guard.py` add: a default-budget case that builds `RunConfig` without `max_rounds` and enough residual re-review cycles (using the existing `_run` helper at line 30 or the same pattern and the fixture `tests/pr_submit/fixtures/round-sequence-residual-x3.json` where it fits) and asserts `round_counter == 4`, `push_count == 4` and `state == MonitorState.HALT_MAX_ROUNDS`; a case where the findings clear on the third cycle under the default budget and the run ends `TERMINAL_CLEAN` before the budget is spent; and a new row for `max_rounds=6` with excess residuals asserting counter 6 and exactly 6 pushes, added to the fence-post matrix parametrization (lines 70 to 107) next to the existing `max_rounds=5` row, which stays. Add one assertion that `loop_guard.DEFAULT_MAX_ROUNDS == fsm.DEFAULT_MAX_ROUNDS` and `loop_guard.HARD_CAP_MAX_ROUNDS == fsm.HARD_CAP_MAX_ROUNDS` so the two copies cannot drift. Update the comment on line 107 ("hard cap max_rounds=5") so it no longer calls 5 the hard cap. Keep the explicit-budget cases (`max_rounds=1`, 2, 3 and 5), `test_t_vanished_mono_irrevocable`, the decline fallback clamp test (line 198, `max_rounds=5` clamped to 1) and `test_should_retrigger_zero_edit_pair` (line 231) as they are.

Acceptance criteria (ids in source order):
- T10.AC1: `uv run pytest tests/pr_submit/test_loop_guard.py -v` passes with the new default, clean-exit, six-round and constant-agreement cases and with all previous cases.
- T10.AC2: The default-budget case fails if the default is 2 (counter would stop at 2); the six-round row checks six-round execution, and Task 9's parser test is the check that 6 is accepted and 7 rejected.
- T10.AC3: The decline fallback test still asserts `effective_max_rounds == 1`.
Global constraints: - Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.
Start sha: 892a7e0665999beedfb648b888a2edfc33572505
Diff against the start snapshot: diff --git a/tests/pr_submit/test_loop_guard.py b/tests/pr_submit/test_loop_guard.py
index bd6bdde02..f84bf10e5 100644
--- a/tests/pr_submit/test_loop_guard.py
+++ b/tests/pr_submit/test_loop_guard.py
@@ -11,6 +11,7 @@ from __future__ import annotations
 
 import pytest
 
+from superclaude.pr_submit import fsm, loop_guard
 from superclaude.pr_submit.fsm import RunConfig, run_skill, should_retrigger
 from superclaude.pr_submit.loop_guard import RoundCounter, should_halt, user_label
 from superclaude.pr_submit.models import Finding, MonitorState
@@ -104,7 +105,13 @@ def test_t626_off_by_one_canonical(load_fixture):
             9,
             5,
             5,
-        ),  # fence-post: hard cap max_rounds=5 → exactly 5 pushes, counter==5
+        ),  # fence-post: explicit max_rounds=5 → exactly 5 pushes, counter==5
+        (
+            6,
+            9,
+            6,
+            6,
+        ),  # fence-post: hard cap max_rounds=6 → exactly 6 pushes, counter==6
     ],
 )
 def test_t620_629_fence_post_matrix(max_rounds, residual, exp_counter, exp_pushes):
@@ -114,6 +121,37 @@ def test_t620_629_fence_post_matrix(max_rounds, residual, exp_counter, exp_pushe
     assert result.push_count == exp_pushes
 
 
+@pytest.mark.loop_guard
+@pytest.mark.p0
+def test_default_budget_is_four_rounds():
+    """Issue 1102: with no explicit budget, excess residuals stop at 4 rounds and 4 pushes."""
+    rereview = [[_f(100 + i)] for i in range(9)]
+    result = run_skill(
+        RunConfig(monitor_ordinal=3, findings=[_f(1)], rereview_findings=rereview)
+    )
+    assert result.round_counter == 4
+    assert result.push_count == 4
+    assert result.state == MonitorState.HALT_MAX_ROUNDS
+
+
+@pytest.mark.loop_guard
+def test_default_budget_clean_before_budget_is_spent():
+    """Issue 1102: findings that clear on the third cycle end clean under the default budget."""
+    rereview = [[_f(100)], [_f(101)]]  # two residual re-reviews, then a clean one
+    result = run_skill(
+        RunConfig(monitor_ordinal=3, findings=[_f(1)], rereview_findings=rereview)
+    )
+    assert result.push_count == 3
+    assert result.round_counter == 3 < loop_guard.DEFAULT_MAX_ROUNDS
+    assert result.state == MonitorState.TERMINAL_CLEAN
+
+
+def test_round_budget_constants_agree_between_fsm_and_loop_guard():
+    """The two independently declared copies of the budget constants cannot drift."""
+    assert loop_guard.DEFAULT_MAX_ROUNDS == fsm.DEFAULT_MAX_ROUNDS
+    assert loop_guard.HARD_CAP_MAX_ROUNDS == fsm.HARD_CAP_MAX_ROUNDS
+
+
 @pytest.mark.loop_guard
 def test_gate_uses_ge_not_gt():
     """INV-5: the HALT gate uses `>=` (fires AT max_rounds), never `>`."""


Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:48:17Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
call codegraph only when index_state: fresh, never to widen scope
Q2b: the edited test file only calls run_skill, RunConfig, should_halt, RoundCounter and reads the constants in src/superclaude/pr_submit/fsm.py:32-33 and src/superclaude/pr_submit/loop_guard.py:19-20. Extras run by the orchestrator: `uv run pytest tests/pr_submit/test_loop_guard.py -q` printed `20 passed in 0.06s`; ruff check and ruff format --check pass.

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
