ee4bdb03b187c8430db09a8533560cd08dbccab0
Review one task for spec compliance.

Task brief: Task 1 (id T1): Move suite and eval-id validation ahead of the run and homes folder creation in eval_run. Text: Edit the function `eval_run` in `src/superclaude/cli/eval/commands.py`. Keep the output-root validation block (the `try` that calls `resolve_scratch_root` and `compose_run_dir`, which writes nothing) first, so a scratch-root violation is still reported first. Directly after it, run the existing suite block unchanged in behavior: `resolve_suite_manifest` (SuiteNotFound exit), `SuiteLoader().load` (SuiteLoaderError exit) and the `--eval` filtering (EvalNotFound exit). Only after that block, run `resolved_run_dir.mkdir(parents=True, exist_ok=True)`, define `home_root`, build `runtime_allowed` and `runtime_config`, and run `home_root.mkdir(parents=True, exist_ok=True)` in that order, so the allowlist still contains the run folder and homes path before the homes folder is created. The hook-coverage gate (`coverage_gate` with `output_dir=resolved_run_dir`) stays after these mkdir calls. Update the H5a ordering comments next to the moved code so they describe the new order. The only dependents of `eval_run` are tests: `tests/cli/eval/test_no_mcp_skip.py` (`_no_mcp_runtime_wired`, `test_eval_run_no_mcp_skips_mcp_evals_end_to_end`) run valid selections and must keep passing.
Acceptance criteria:
- T1.AC1: In `src/superclaude/cli/eval/commands.py` no `mkdir` call for the run folder or homes folder is reachable before suite resolution, suite load and eval-id filtering have passed; the `mkdir` calls come after the EvalNotFound check.
- T1.AC2: The scratch-root validation still comes first, and an output directory outside the allowlist still exits with `SCRATCH_ROOT_VIOLATION_EXIT_CODE`.
- T1.AC3: The allowlist extension (`runtime_allowed`) still happens before the homes `mkdir`, and `coverage_gate` still receives an existing run folder.
- T1.AC4: `uv run pytest tests/cli/eval/test_eval_run.py tests/cli/eval/test_no_mcp_skip.py tests/cli/eval/test_coverage_gate_integration.py tests/cli/eval/test_home_isolation_extend.py -q` passes after the change (R1:M-3; valid runs still create their folders and summaries). Evidence log: ./artifacts/t1-test.log in the package .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-014226/ (cite it as ./artifacts/t1-test.log:<line>).
- T1.AC5: The diff changes only the order of the existing statements in `eval_run` and the comments next to them; no exit code or message text changes.
Global constraints: - Change only `src/superclaude/cli/eval/commands.py` and `tests/cli/eval/test_eval_run.py`; do not touch `resolve_scratch_root`, `compose_run_dir`, `coverage_gate`, `SuiteLoader` or the exit-code constants.
- Postpone creation; never delete folders after a rejection (a deletion could remove output shared with another run).
- Tests stay model-free: they use the `--no-pty` path, the real suite file or a tiny manifest written into `tmp_path`, and no live model call.
- Do not edit the fixture copy under `.dev/eval-workspaces/sc-troubleshoot/evals/fixtures/real-bug-scratch-root/commands.py` or the unrelated `eval_run` in `src/superclaude/cli/recommend/commands.py`.
Start sha: ee4bdb03b187c8430db09a8533560cd08dbccab0
Diff against the start snapshot: diff --git a/src/superclaude/cli/eval/commands.py b/src/superclaude/cli/eval/commands.py
@@ -1750,38 +1750,15 @@ def eval_run(
         click.echo(format_scratch_root_violation(exc), err=True)
         sys.exit(SCRATCH_ROOT_VIOLATION_EXIT_CODE)
 
-    resolved_run_dir.mkdir(parents=True, exist_ok=True)
-    home_root = resolved_run_dir / "homes"
-    ... (the block "runtime_allowed = ...", "runtime_config = EvalConfig(...)" with its H5a comments and "home_root.mkdir(parents=True, exist_ok=True)" removed from here; its text is unchanged, see the added copy below)
-
     # ------------------------------------------------------------------
     # Suite resolution + parse + post-expansion filter
     # ------------------------------------------------------------------
+    # Runs BEFORE the run-dir and homes mkdir below: a missing suite, a suite
+    # that fails to load and an unknown ``--eval`` id each exit 2, and none of
+    # them may leave a per-run folder behind. Suite lookup and loading write
+    # nothing, so postponing the folder creation (rather than deleting folders
+    # after a rejection, which could remove output shared with another run) is
+    # enough.
     try:
         manifest_path = resolve_suite_manifest(suite, _DEFAULT_SUITES_DIR)
     ... (suite block unchanged through "specs = filtered")
@@ -1810,6 +1787,35 @@ def eval_run(
         specs = filtered
 
+    resolved_run_dir.mkdir(parents=True, exist_ok=True)
+    home_root = resolved_run_dir / "homes"
+    (the same runtime_allowed / runtime_config / H5a comment / home_root.mkdir block, byte-identical to the removed lines)
+
     # ------------------------------------------------------------------
     # FR-G5 hook-matcher coverage gate (T04.14 / D-0075)
Full current text: read src/superclaude/cli/eval/commands.py lines 1727-1830; the full unified diff is: `git diff ee4bdb03b187c8430db09a8533560cd08dbccab0 -- src/superclaude/cli/eval/commands.py` (the moved block is byte-identical; only the order and the new comment above the suite block changed).

Codegraph context: index_state: fresh; checked_at: 2026-12-22T01:45:51Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-561; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-561. call codegraph only when index_state: fresh, never to widen scope. Dependents of the changed function `eval_run` not in the diff: tests/cli/eval/test_no_mcp_skip.py:438 (`_no_mcp_runtime_wired`, reads the eval_run source) and :464 (`test_eval_run_no_mcp_skips_mcp_evals_end_to_end`, skipped today); no production caller.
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
