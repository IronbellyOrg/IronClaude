db6c60e1f9cb68aac20452fd7b4786d07483b1cb
Review one task for spec compliance.

Task brief: ## Task 11: Move the residual-findings upper-bound edge case to the new hard cap

Depends on: Task 1

In `tests/pr_submit/test_edge_cases.py` update EC-13 (`test_ec13_monitor3_maxrounds5_upper_bound`, lines 226 to 238) to use `max_rounds=6` and assert `round_counter == 6` and `push_count == 6`, and rename it and fix its docstring to `--max-rounds 6`. Leave `test_ec8_max_rounds_zero_never_remediates`, the explicit `max_rounds=2` cases (lines 83 and 88) and the fixture-driven case at line 147 unchanged.

Acceptance criteria (ids in source order):
- T11.AC1: `uv run pytest tests/pr_submit/test_edge_cases.py -v` passes and the upper-bound case runs six rounds.
- T11.AC2: The case fails if the gate stops at 5 pushes; Task 9's parser test is the check that 6 is accepted and 7 rejected.
Global constraints: - Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.
Start sha: db6c60e1f9cb68aac20452fd7b4786d07483b1cb
Diff against the start snapshot: diff --git a/tests/pr_submit/test_edge_cases.py b/tests/pr_submit/test_edge_cases.py
index 1ec976abb..047074f0d 100644
--- a/tests/pr_submit/test_edge_cases.py
+++ b/tests/pr_submit/test_edge_cases.py
@@ -223,19 +223,19 @@ def test_ec12_review_disappears_transient_no_round():
     )  # keep polling, no terminal, no round
 
 
-def test_ec13_monitor3_maxrounds5_upper_bound():
-    """EC-13: --monitor 3 --max-rounds 5 → at most 5 rounds; summary if residual."""
+def test_ec13_monitor3_maxrounds6_upper_bound():
+    """EC-13: --monitor 3 --max-rounds 6 → at most 6 rounds; summary if residual."""
     residual = [[_vf(line=100 + i, comment_id=100 + i)] for i in range(9)]
     result = run_skill(
         RunConfig(
             monitor_ordinal=3,
-            max_rounds=5,
+            max_rounds=6,
             findings=[_vf()],
             rereview_findings=residual,
         )
     )
-    assert result.round_counter == 5
-    assert result.push_count == 5
+    assert result.round_counter == 6
+    assert result.push_count == 6
     assert result.summary_posted is True
 
 


Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:48:17Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
call codegraph only when index_state: fresh, never to widen scope
Q2b: the renamed test is referenced nowhere else (orchestrator Grep for test_ec13_monitor3_maxrounds5_upper_bound over the repository). It exercises run_skill and RunConfig (src/superclaude/pr_submit/fsm.py). Extras run by the orchestrator are in the diff-adjacent notes below the diff.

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
