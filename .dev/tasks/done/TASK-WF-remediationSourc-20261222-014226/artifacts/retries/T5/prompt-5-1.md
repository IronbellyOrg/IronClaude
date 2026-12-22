fc7ac8f30f2fc8831a3c58f05b5015270ce6d1ff
Review one task for spec compliance.

Task brief: Task 5 (id T5): Assert that the scratch-root violation still writes nothing and still wins over a bad suite. Text: Edit `test_output_dir_outside_allowlist_exits_scratch_root_violation` in `tests/cli/eval/test_eval_run.py` to also assert that its rejected `--output-dir` (`tmp_path / "rogue"`) does not exist after the invocation. Add one new test, `test_scratch_root_violation_wins_over_unknown_suite`, that passes both an output directory outside the allowlist (`tmp_path / "rogue2"`) and an unknown suite name, and asserts that the exit code is `SCRATCH_ROOT_VIOLATION_EXIT_CODE`, that stderr mentions the scratch-root banner (lower-case `scratch-root`), that `SuiteNotFound` does not appear in stderr, and that `tmp_path / "rogue2"` does not exist. Leave `test_run_real_suite_no_pty_skips_e1_and_exits_clean` and `test_run_anchors_output_via_compose_run_dir` unchanged: they are the guards that a valid run still creates its folders and summary files.
Acceptance criteria:
- T5.AC1: `test_output_dir_outside_allowlist_exits_scratch_root_violation` asserts the rogue output directory was not created, and `test_scratch_root_violation_wins_over_unknown_suite` asserts the scratch-root exit code and message take precedence over the suite error with nothing written.
- T5.AC2: `uv run pytest tests/cli/eval/test_eval_run.py -q` passes, including the unchanged valid-run tests, and `uv run ruff check src/superclaude/cli/eval/commands.py tests/cli/eval/test_eval_run.py` reports no new errors, `uv run ruff format --check src/superclaude/cli/eval/commands.py tests/cli/eval/test_eval_run.py` passes (R1:M-2), and `uv run mypy src/superclaude/cli/eval/commands.py` reports no error that the file did not already have before Task 1 (R1:M-1). Evidence logs in the package .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-014226/: ./artifacts/t5-test.log (pytest), ./artifacts/t5-lint.log (ruff check and ruff format --check) and ./artifacts/t5-mypy.log (the mypy error lines of the pre-Task-1 commands.py and of the current one, with line numbers removed so they compare); cite them as ./artifacts/<file>:<line>.
Global constraints: - Change only `src/superclaude/cli/eval/commands.py` and `tests/cli/eval/test_eval_run.py`; do not touch `resolve_scratch_root`, `compose_run_dir`, `coverage_gate`, `SuiteLoader` or the exit-code constants.
- Postpone creation; never delete folders after a rejection (a deletion could remove output shared with another run).
- Tests stay model-free: they use the `--no-pty` path, the real suite file or a tiny manifest written into `tmp_path`, and no live model call.
- Do not edit the fixture copy under `.dev/eval-workspaces/sc-troubleshoot/evals/fixtures/real-bug-scratch-root/commands.py` or the unrelated `eval_run` in `src/superclaude/cli/recommend/commands.py`.
Start sha: fc7ac8f30f2fc8831a3c58f05b5015270ce6d1ff
Diff against the start snapshot: diff --git a/tests/cli/eval/test_eval_run.py b/tests/cli/eval/test_eval_run.py
--- a/tests/cli/eval/test_eval_run.py
+++ b/tests/cli/eval/test_eval_run.py
@@ -380,6 +380,36 @@ def test_output_dir_outside_allowlist_exits_scratch_root_violation(
     # rather than the full message so a wording polish elsewhere does
     # not crater the test.
     assert "scratch-root" in result.stderr.lower()
+    # Nothing was written to the rejected output location.
+    assert not (tmp_path / "rogue").exists()
+
+
+def test_scratch_root_violation_wins_over_unknown_suite(
+    clean_claude_home: Path, tmp_path: Path
+) -> None:
+    """An output dir outside the allowlist is reported before a bad suite.
+
+    Both the output directory and the suite are invalid. The scratch-root
+    check runs first (it writes nothing), so its exit code and banner win over
+    the ``SuiteNotFound`` rejection and nothing is created.
+    """
+
+    runner = CliRunner()
+    result = runner.invoke(
+        eval_group,
+        [
+            "run",
+            "--suite",
+            "this-suite-does-not-exist",
+            "--no-pty",
+            "--output-dir",
+            str(tmp_path / "rogue2"),
+        ],
+    )
+    assert result.exit_code == SCRATCH_ROOT_VIOLATION_EXIT_CODE
+    assert "scratch-root" in result.stderr.lower()
+    assert "SuiteNotFound" not in result.stderr
+    assert not (tmp_path / "rogue2").exists()
 
 
 def test_suite_not_found_exits_2(
Full diff: `git diff fc7ac8f30f2fc8831a3c58f05b5015270ce6d1ff -- tests/cli/eval/test_eval_run.py`. src/superclaude/cli/eval/commands.py is unchanged since the start snapshot. The test_run_real_suite_no_pty_skips_e1_and_exits_clean and test_run_anchors_output_via_compose_run_dir tests are untouched.

Codegraph context: index_state: fresh; checked_at: 2026-12-22T01:45:51Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-561; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-561. call codegraph only when index_state: fresh, never to widen scope. Q2b: the only changed symbols are one test function edited and one new test function; they have no dependents.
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
