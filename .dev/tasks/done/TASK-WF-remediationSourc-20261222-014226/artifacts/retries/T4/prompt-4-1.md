ef984ee38311ffbe1a14bbc3bc3ade8193d1b59d
Review one task for spec compliance.

Task brief: Task 4 (id T4): Add a test that a suite that fails to load creates no output folders. Text: Add a new test next to the two rejection tests in `tests/cli/eval/test_eval_run.py`, named `test_suite_load_error_exits_2_and_creates_no_folders`. Write a minimal invalid manifest file (a YAML file with no `name` key, for example one line of `not_a_suite: true`) into `tmp_path`, invoke `eval_group` with `run --suite <that file> --no-pty --output-dir allowlisted_output_dir / "le"`, and assert the exit code is `SUITE_LOADER_ERROR_EXIT_CODE` (import it from `superclaude.cli.eval.loader`, as `tests/cli/eval/test_schema_id_rejection.py` does), that the stderr names the loader error, and that `allowlisted_output_dir / "le"` does not exist. The test uses no model and no PTY.
Acceptance criteria:
- T4.AC1: The new test passes after Task 1 and fails if the run folder is created before the suite is loaded. Evidence logs in the package .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-014226/: ./artifacts/t4-prechange.log (the test run with the pre-change commands.py) and ./artifacts/t4-test.log (the run with the current one); cite them as ./artifacts/<file>:<line>.
- T4.AC2: The test writes its manifest only under `tmp_path` and its output root only under the `allowlisted_output_dir` fixture subtree, and runs no model call.
Global constraints: - Change only `src/superclaude/cli/eval/commands.py` and `tests/cli/eval/test_eval_run.py`; do not touch `resolve_scratch_root`, `compose_run_dir`, `coverage_gate`, `SuiteLoader` or the exit-code constants.
- Postpone creation; never delete folders after a rejection (a deletion could remove output shared with another run).
- Tests stay model-free: they use the `--no-pty` path, the real suite file or a tiny manifest written into `tmp_path`, and no live model call.
- Do not edit the fixture copy under `.dev/eval-workspaces/sc-troubleshoot/evals/fixtures/real-bug-scratch-root/commands.py` or the unrelated `eval_run` in `src/superclaude/cli/recommend/commands.py`.
Start sha: ef984ee38311ffbe1a14bbc3bc3ade8193d1b59d
Diff against the start snapshot: diff --git a/tests/cli/eval/test_eval_run.py b/tests/cli/eval/test_eval_run.py
--- a/tests/cli/eval/test_eval_run.py
+++ b/tests/cli/eval/test_eval_run.py
@@ -50,6 +50,7 @@ from superclaude.cli.eval.commands import (
     SUITE_NOT_FOUND_EXIT_CODE,
     eval_group,
 )
+from superclaude.cli.eval.loader import SUITE_LOADER_ERROR_EXIT_CODE
 from superclaude.cli.eval.orchestrator import RunOrchestrator
 from superclaude.cli.eval.suites import SCHEMA_PATH
 
@@ -432,6 +433,36 @@ def test_unknown_eval_id_exits_2(
     assert not (allowlisted_output_dir / "en").exists()
 
 
+def test_suite_load_error_exits_2_and_creates_no_folders(
+    clean_claude_home: Path, allowlisted_output_dir: Path, tmp_path: Path
+) -> None:
+    """A suite file that fails to load exits 2 and leaves no output folders.
+
+    The manifest has no ``name`` key, so the loader rejects it with a
+    ``SchemaError`` (one of the ``SuiteLoaderError`` types). The rejection
+    happens before any per-run folder is allocated, so the output root passed
+    with ``--output-dir`` is never created.
+    """
+
+    broken = tmp_path / "broken-suite.yaml"
+    broken.write_text("not_a_suite: true\n", encoding="utf-8")
+    runner = CliRunner()
+    result = runner.invoke(
+        eval_group,
+        [
+            "run",
+            "--suite",
+            str(broken),
+            "--no-pty",
+            "--output-dir",
+            str(allowlisted_output_dir / "le"),
+        ],
+    )
+    assert result.exit_code == SUITE_LOADER_ERROR_EXIT_CODE
+    assert "SchemaError" in result.stderr
+    assert not (allowlisted_output_dir / "le").exists()
+
+
 # ---------------------------------------------------------------------------
 # AC bullet 3 — one-eval end-to-end run
 # ---------------------------------------------------------------------------
Full diff: `git diff ef984ee38311ffbe1a14bbc3bc3ade8193d1b59d -- tests/cli/eval/test_eval_run.py`. src/superclaude/cli/eval/commands.py is unchanged since the start snapshot.

Codegraph context: index_state: fresh; checked_at: 2026-12-22T01:45:51Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-561; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-561. call codegraph only when index_state: fresh, never to widen scope. Q2b: the only changed symbols are a new test function and one import line; they have no dependents.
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
