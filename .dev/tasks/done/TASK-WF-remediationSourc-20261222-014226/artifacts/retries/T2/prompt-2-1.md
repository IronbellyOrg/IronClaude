033fc966771e271ce52285b262607f40bb521a65
Review one task for spec compliance.

Task brief: Task 2 (id T2): Assert that an unknown suite creates no output folders. Text: Edit `test_suite_not_found_exits_2` in `tests/cli/eval/test_eval_run.py` (it uses the `allowlisted_output_dir` fixture and passes `--output-dir allowlisted_output_dir / "sn"`). Keep the existing exit-code (`SUITE_NOT_FOUND_EXIT_CODE`) and `SuiteNotFound` stderr assertions and add an assertion on the test's own output root: the path `allowlisted_output_dir / "sn"` must not exist after the invocation, so neither the run folder (`.dev/eval-runs/<date>/<run-id>`) nor its `homes` child was created. Use the test's own subtree, not a snapshot of the shared scratch root, because the shared fixture deliberately ignores other test workers' folders.
Acceptance criteria:
- T2.AC1: `test_suite_not_found_exits_2` still asserts exit code 2 and `SuiteNotFound` in stderr, and now asserts the output root passed with `--output-dir` does not exist after the run.
- T2.AC2: Running the test against the pre-change `commands.py` (with Task 1 reverted) fails on the new assertion, so it pins the defect. Evidence logs in the package .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-014226/: ./artifacts/t2-prechange.log (the test run with the pre-change commands.py) and ./artifacts/t2-test.log (the run with the current one); cite them as ./artifacts/<file>:<line>.
Global constraints: - Change only `src/superclaude/cli/eval/commands.py` and `tests/cli/eval/test_eval_run.py`; do not touch `resolve_scratch_root`, `compose_run_dir`, `coverage_gate`, `SuiteLoader` or the exit-code constants.
- Postpone creation; never delete folders after a rejection (a deletion could remove output shared with another run).
- Tests stay model-free: they use the `--no-pty` path, the real suite file or a tiny manifest written into `tmp_path`, and no live model call.
- Do not edit the fixture copy under `.dev/eval-workspaces/sc-troubleshoot/evals/fixtures/real-bug-scratch-root/commands.py` or the unrelated `eval_run` in `src/superclaude/cli/recommend/commands.py`.
Start sha: 033fc966771e271ce52285b262607f40bb521a65
Diff against the start snapshot: diff --git a/tests/cli/eval/test_eval_run.py b/tests/cli/eval/test_eval_run.py
--- a/tests/cli/eval/test_eval_run.py
+++ b/tests/cli/eval/test_eval_run.py
@@ -401,6 +401,10 @@ def test_suite_not_found_exits_2(
     assert result.exit_code == SUITE_NOT_FOUND_EXIT_CODE
     assert "SuiteNotFound" in result.stderr
+    # The rejection happens before any per-run folder is allocated, so the
+    # output root passed with --output-dir (and the run and homes folders
+    # under it) was never created.
+    assert not (allowlisted_output_dir / "sn").exists()
 
 
Full diff: `git diff 033fc966771e271ce52285b262607f40bb521a65 -- tests/cli/eval/test_eval_run.py`. src/superclaude/cli/eval/commands.py is unchanged since the start snapshot (the Task 1 reorder is already in it).

Codegraph context: index_state: fresh; checked_at: 2026-12-22T01:45:51Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-561; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-561. call codegraph only when index_state: fresh, never to widen scope. Q2b: the only changed symbol is the test function `test_suite_not_found_exits_2`; it has no dependents.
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
