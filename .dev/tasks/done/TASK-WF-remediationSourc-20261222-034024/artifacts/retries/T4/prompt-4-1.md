3e38d8b42dde35835a93d6e48c92620e82ca8256
Review one task for spec compliance.

Task brief: Task 4: Make the three `test_promote_plumbing.py` preview tests pin the legacy route. In `tests/cli/reflect/test_promote_plumbing.py` wrap the `cli_runner.invoke(...)` call of each of `test_default_promote_is_on_regression_guard`, `test_cli_default_print_command_omits_no_reachability` and `test_cli_no_reachability_print_command_emits_it` in `with patch("superclaude.cli.reflect.runner.ClaudeProcess") as mock_cls:` and add `mock_cls.assert_not_called()` after it; add a top-level `from unittest.mock import patch` and remove the local `from unittest.mock import patch`-style import that already sits inside a test further down the module; update the three docstrings to say they pin the legacy route (the route taken when the process class is replaced). The assertions themselves stay unchanged: the first still expects `/sc:reflect --mode post` and no `--no-promote`, the second no `--no-reachability`, the third `--no-reachability` present. `tests/cli/reflect/test_cli_smoke.py` already patches `runner.ClaudeProcess` at its preview tests and stays unchanged.
Acceptance criteria (ids T4.AC1 to T4.AC4):
T4.AC1: `tests/cli/reflect/test_promote_plumbing.py` imports `patch` once at the top of the module and the three named tests use `patch("superclaude.cli.reflect.runner.ClaudeProcess")` and assert it is not called; their original assertions are unchanged.
T4.AC2: `uv run pytest tests/cli/reflect -q -p no:cacheprovider` passes with no failure, and the output is saved to `./artifacts/t4-reflect-suite.log` (first line: the command).
T4.AC3: `make lint` (the repository lint command named in the Makefile) reports no new error in the changed files.
T4.AC4: The same mypy command as the Task 1 baseline plus `tests/cli/reflect/test_preview_matches_process.py` is saved to `./artifacts/t4-mypy.log` (first line: the command; it ends with mypy's own result line); after removing line numbers and the summary line, no normalised error line occurs more often in it than in `./artifacts/t1-mypy-baseline.log` (counts compared per line) and no error names the new test module.
Global constraints: (the plan's `## Constraints` section)
- Production edits are confined to `src/superclaude/cli/reflect/runner.py`; `src/superclaude/cli/reflect/ensemble.py`, `fallback.py`, `models.py`, `contract.py`, `commands.py` and `src/superclaude/cli/pipeline/process.py` are not edited.
- Outside the plan's own `./artifacts/` folder, the whole change touches only these five files: `src/superclaude/cli/reflect/runner.py`, `tests/cli/reflect/test_preview_matches_process.py`, `tests/cli/reflect/test_promote_plumbing.py`, `docs/guides/reflect-cli-tools-guide.md` and `docs/testing/release/G03-review-reflect.md`; every other file is read as evidence and not changed.
- The preview never constructs `ClaudeProcess`, never creates the output directory, never calls `_child_env()`, `create_review_snapshot`, a transport factory or `run_tier2_ensemble`, and reads no environment variable (FR-12).
- The routing rule stays exactly as before: the ensemble route is taken only when the depth is `standard` or `deep` and `ClaudeProcess` is the genuine production primitive `_ProductionClaudeProcess`; the global `ClaudeProcess` is read at call time.
- `ReflectRunner._build_prompt()` and `ReflectRunner._claude_argv_preview()` stay byte-identical; code in `runner.py` must not contain the substrings `subagent`, `Task(`, `import anthropic`, `from anthropic` or `Popen(`, must not import `subprocess`, and must keep containing `ClaudeProcess`, `_apply_remediation` and `/sc:implement ` (`tests/cli/reflect/test_no_nesting_guard.py`).
- The tests fake the process boundary only by replacing the name `subprocess` inside `superclaude.cli.pipeline.process` with a `types.SimpleNamespace`; they never patch `process_mod.subprocess.Popen` (that is the shared standard-library module that `src/superclaude/cli/reflect/config.py` also uses for git) and never replace the production `ClaudeProcess` in the regression.
- Out of scope, never fixed here: `--tmux --print-command` is forwarded to the tmux launcher before the runner and its inner command drops both no-launch flags (`src/superclaude/cli/reflect/commands.py:431-432` and `:514-558`); the missing-credential exit code (issue 564); the stub-transport scorer launch (issue 565). The historical release records `docs/testing/v5.0.0/user/D12-reflect.md`, `docs/testing/v6.4.0/user/D09-reflect.md` and `docs/testing/master-51f0c9a1/user/D09-reflect.md` are not edited.
- The independent review of the implemented diff is owned by the session that runs this plan: after `/sc:implement` finishes it runs `/sc:reflect --mode post` on the diff with `./artifacts/t1-unfixed-fail.log` and `./artifacts/t3-regression-pass.log` as runtime proof and saves the verdict in `./artifacts/hc5-review.md`; `pipeline_hardening_verdict` stays `blocked` until that file shows a verdict.
Start sha: 3e38d8b42dde35835a93d6e48c92620e82ca8256
Diff against the start snapshot: `git diff 3e38d8b42dde35835a93d6e48c92620e82ca8256 -- tests/cli/reflect/test_promote_plumbing.py` (the only tracked file changed by this task; repository root `/home/coder/workspaces/worktrees/IronClaude/issue-563`):
diff --git a/tests/cli/reflect/test_promote_plumbing.py b/tests/cli/reflect/test_promote_plumbing.py
index d14addaf3..932054b92 100644
--- a/tests/cli/reflect/test_promote_plumbing.py
+++ b/tests/cli/reflect/test_promote_plumbing.py
@@ -8,6 +8,8 @@ so these assert the prompt STRING + sidecar promote plumbing, not a dir move.
 
 from __future__ import annotations
 
+from unittest.mock import patch
+
 from superclaude.cli.reflect.commands import reflect_group
 from superclaude.cli.reflect.config import resolve_config
 from superclaude.cli.reflect.runner import ReflectRunner
@@ -42,11 +44,15 @@ def test_default_promote_is_on_regression_guard(
 
     Exercised via --print-command so no launch occurs; the printed prompt must
     NOT carry --no-promote when no promote flag is passed (default flip to True).
+    Pins the legacy route: replacing the process class keeps the Tier-1 prompt
+    in the preview (the Tier-2 route prints the reviewer brief and the scorer).
     """
-    result = cli_runner.invoke(
-        reflect_group,
-        ["run", str(temp_tasklist), "--print-command"],
-    )
+    with patch("superclaude.cli.reflect.runner.ClaudeProcess") as mock_cls:
+        result = cli_runner.invoke(
+            reflect_group,
+            ["run", str(temp_tasklist), "--print-command"],
+        )
+    mock_cls.assert_not_called()
     assert result.exit_code == 0
     assert "/sc:reflect --mode post" in result.output
     assert "--no-promote" not in result.output
@@ -73,10 +79,15 @@ def test_no_reachability_prompt_contains_it_exactly_once(
 def test_cli_default_print_command_omits_no_reachability(
     temp_tasklist, patch_git, cli_runner
 ) -> None:
-    """FR-RH1: bare CLI run --print-command (default-on) omits --no-reachability."""
-    result = cli_runner.invoke(
-        reflect_group, ["run", str(temp_tasklist), "--print-command"]
-    )
+    """FR-RH1: bare CLI run --print-command (default-on) omits --no-reachability.
+
+    Pins the legacy route (the route taken when the process class is replaced).
+    """
+    with patch("superclaude.cli.reflect.runner.ClaudeProcess") as mock_cls:
+        result = cli_runner.invoke(
+            reflect_group, ["run", str(temp_tasklist), "--print-command"]
+        )
+    mock_cls.assert_not_called()
     assert result.exit_code == 0
     assert "--no-reachability" not in result.output
 
@@ -84,11 +95,16 @@ def test_cli_default_print_command_omits_no_reachability(
 def test_cli_no_reachability_print_command_emits_it(
     temp_tasklist, patch_git, cli_runner
 ) -> None:
-    """FR-RH1: CLI run --no-reachability --print-command forwards --no-reachability."""
-    result = cli_runner.invoke(
-        reflect_group,
-        ["run", str(temp_tasklist), "--no-reachability", "--print-command"],
-    )
+    """FR-RH1: CLI run --no-reachability --print-command forwards --no-reachability.
+
+    Pins the legacy route (the route taken when the process class is replaced).
+    """
+    with patch("superclaude.cli.reflect.runner.ClaudeProcess") as mock_cls:
+        result = cli_runner.invoke(
+            reflect_group,
+            ["run", str(temp_tasklist), "--no-reachability", "--print-command"],
+        )
+    mock_cls.assert_not_called()
     assert result.exit_code == 0
     assert "--no-reachability" in result.output
 
@@ -118,8 +134,6 @@ def test_runner_forwards_promoting_into_derive_verdict(
     RED pre-fix: the call site does not pass ``promoting`` -> the spy captures ``None``
     (assertion fails), OR ``derive_verdict`` has no ``promoting`` param yet (TypeError).
     """
-    from unittest.mock import patch
-
     import superclaude.cli.reflect.runner as runner_mod
     from superclaude.cli.reflect.contract import derive_verdict as real_derive_verdict
Untracked files created by this task, to be read from disk (package folder `/home/coder/workspaces/worktrees/IronClaude/issue-563/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-034024`, the base for `./artifacts/` tokens): `./artifacts/t4-reflect-suite.log` (421 passed), `./artifacts/t4-mypy.log` and `./artifacts/t4-make-lint.log` (the make lint output; lint passed, 0 errors). The baseline `./artifacts/t1-mypy-baseline.log` is from Task 1. The new test module `tests/cli/reflect/test_preview_matches_process.py` is from Task 1 (already complete) and `runner.py` is from Tasks 2 and 3; neither is part of this task's diff.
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
