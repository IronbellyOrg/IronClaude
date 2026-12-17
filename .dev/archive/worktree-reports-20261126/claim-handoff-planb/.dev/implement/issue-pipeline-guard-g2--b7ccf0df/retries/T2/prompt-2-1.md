0984ea371b280ccf4c42db2b86504ceea4d5e491
Review one task for spec compliance.

Task brief: ## Task 2: tests

Edit `tests/hooks/test_launch_level_guard_worker.py`.

AC:
- T2.AC1: The allowed list (`test_a_bound_worker_may_send_and_ask_its_coordinator`) no longer holds a command with `--to`; the four former `--to run:...` entries (lines 63, 64, 70, 71) move to the blocked list, expecting LL-ESCAPE.
- T2.AC2: A new blocked case exists for each of: `--to run:run_93bf`, `--to=run:run_93bf`, `--To run:r1`, `--TO=run:r1`, on both HEARTBEAT and ASK.
- T2.AC3: Existing blocked cases keep passing unchanged.
- T2.AC4: `uv run pytest tests/hooks/test_launch_level_guard_worker.py` passes, and `uv run pytest tests/hooks -k launch_level -q` passes.
Global constraints: ## Out of scope

No change to the launch record, `orca_worktree.py`, the brief, `release-worker`, or any non-worker session. No live test, commit or push.
Start sha: 0984ea371b280ccf4c42db2b86504ceea4d5e491
Diff against the start snapshot (git diff 0984ea371b280ccf4c42db2b86504ceea4d5e491 bee0b7a5cf2207d0dbb7410907f6bac3c5ee425c, .dev/implement excluded; new files are shown whole). Codegraph context: index_state: fresh, checked_at: 2026-11-17T14:36:30Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb; call codegraph only when index_state: fresh, never to widen scope. Shell and markdown files are not in the graph, so the dependents were checked with Grep.
diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
index 13692d56e..4a700b19f 100644
--- a/tests/hooks/test_launch_level_guard_worker.py
+++ b/tests/hooks/test_launch_level_guard_worker.py
@@ -60,15 +60,11 @@ def test_a_prompt_with_the_marker_binds_the_worker_and_one_without_does_not(tmp_
     [
         HEARTBEAT,
         ASK,
-        HEARTBEAT + " --to run:run_93bf",
-        ASK + " --to run:run_93bf",
         HEARTBEAT + ' --body "the plan is ready for approval"',
         HEARTBEAT + ' --phase "<short: investigating|implementing|reviewing|waiting>"',
         "orca orchestration ask --from term_1d62 --question 'may I proceed? (yes or no)'",
         "orca orchestration send --type worker_done --subject done --outcome succeeded",
         HEARTBEAT + ' --body "ready; please approve (issue 9) & reply"',
-        HEARTBEAT + ' --to "run:run_93bf"',
-        ASK + " --to=run:run_93bf",
         HEARTBEAT + " --body 'do not use --to dispatch:x'",
         HEARTBEAT + " --json",
         "/usr/local/bin/" + HEARTBEAT,
@@ -110,6 +106,17 @@ def test_a_command_with_very_many_orca_words_is_blocked_inside_the_time_limit(
 @pytest.mark.parametrize(
     "command",
     [
+        # a bound worker passes no --to at all: the Orca default is its own coordinator
+        HEARTBEAT + " --to run:run_93bf",
+        ASK + " --to run:run_93bf",
+        HEARTBEAT + ' --to "run:run_93bf"',
+        ASK + " --to=run:run_93bf",
+        HEARTBEAT + " --to=run:run_93bf",
+        ASK + ' --to "run:run_93bf"',
+        HEARTBEAT + " --To run:r1",
+        ASK + " --To run:r1",
+        HEARTBEAT + " --TO=run:r1",
+        ASK + " --TO=run:r1",
         HEARTBEAT + " --to dispatch:ctx_other",
         HEARTBEAT + ' --to "@all"',
         HEARTBEAT + " --to @idle",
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
