b66e507fd1851c973d7b427af84365e2c6cc0e66
Review one task for spec compliance.

Task brief: ## Task 9: Update the parser tests for the new default and cap

Depends on: Task 1

In `tests/pr_submit/test_skill_parse.py` update `test_t102_max_rounds_default_and_cap` (lines 38 to 43): the default assertion becomes `parse_args([]).max_rounds == DEFAULT_MAX_ROUNDS == 4`, an explicit `--max-rounds 6` is accepted and returns 6, and `--max-rounds 7` raises `ValueError` whose message equals `--max-rounds hard cap is 6` (use `pytest.raises(ValueError, match=...)` as the file does). Also assert that `--max-rounds 5` is still accepted. Update the module docstring (lines 3 and 4) that says `default=2` and `hard cap=5, reject >5`. Leave `test_t_max_rounds_zero_allowed` (zero and negative budgets), `test_t101_monitor_choices_valid`, `test_t101_monitor_choice_invalid_rejected` and `test_t103_default_monitor_three_armed` unchanged so the monitor levels stay pinned.

Acceptance criteria (ids in source order):
- T9.AC1: `uv run pytest tests/pr_submit/test_skill_parse.py -v` passes, including the changed test and the unchanged zero-budget and monitor tests.
- T9.AC2: The tests fail if `DEFAULT_MAX_ROUNDS` is set back to 2 or the cap back to 5 (the 4, 6 and 7 assertions would break).
Global constraints: - Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.
Start sha: b66e507fd1851c973d7b427af84365e2c6cc0e66
Diff against the start snapshot: diff --git a/tests/pr_submit/test_skill_parse.py b/tests/pr_submit/test_skill_parse.py
index 0de87e01b..4c6c4171d 100644
--- a/tests/pr_submit/test_skill_parse.py
+++ b/tests/pr_submit/test_skill_parse.py
@@ -1,7 +1,7 @@
 """Skill flag/parse tests (spec FR-1.1/FR-1.2/FR-1.6/FR-1.7).
 
-T-101 `--monitor` choices {0,1,2,3} (argparse); T-102 `--max-rounds` default=2,
-hard cap=5, reject >5; T-103 no `--monitor` → armed at default L3; T-111 `--poll-interval 10`
+T-101 `--monitor` choices {0,1,2,3} (argparse); T-102 `--max-rounds` default=4,
+hard cap=6, reject >6; T-103 no `--monitor` → armed at default L3; T-111 `--poll-interval 10`
 → reject "minimum is 30 seconds"; T-112 `--timeout 60` honored; T-113 `--resume`
 captured (full JSONL state rebuild is exercised by test_crash_recovery).
 """
@@ -36,11 +36,12 @@ def test_t101_monitor_choice_invalid_rejected():
 
 
 def test_t102_max_rounds_default_and_cap():
-    """T-102: `--max-rounds` default=2, cap=5 accepted, >5 rejected."""
-    assert parse_args([]).max_rounds == DEFAULT_MAX_ROUNDS == 2
+    """T-102: `--max-rounds` default=4, cap=6 accepted, >6 rejected (issue 1102)."""
+    assert parse_args([]).max_rounds == DEFAULT_MAX_ROUNDS == 4
     assert parse_args(["--max-rounds", "5"]).max_rounds == 5
-    with pytest.raises(ValueError):
-        parse_args(["--max-rounds", "6"])
+    assert parse_args(["--max-rounds", "6"]).max_rounds == 6
+    with pytest.raises(ValueError, match=r"^--max-rounds hard cap is 6$"):
+        parse_args(["--max-rounds", "7"])
 
 
 def test_t_max_rounds_zero_allowed():


Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:48:17Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
call codegraph only when index_state: fresh, never to widen scope
Q2b: the edited test file only calls superclaude.pr_submit.fsm.parse_args and reads DEFAULT_MAX_ROUNDS (src/superclaude/pr_submit/fsm.py:32,45,128-140). No other module imports names from this test file.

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
