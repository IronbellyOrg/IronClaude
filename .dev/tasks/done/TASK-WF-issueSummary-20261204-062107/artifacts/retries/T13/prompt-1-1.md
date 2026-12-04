5c8d310805f64b55b475af45bf8e28a1371b6316
Review one task for spec compliance.

Task brief: ## Task 13: Synchronize the development copies and run the full regression, lint and sync gates

Depends on: Task 3, Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10, Task 11, Task 12

Run `make sync-dev` so the gitignored development copies under `.claude/` of the edited command file, protocol skill and loop-guard reference match `src/superclaude/`. Then run `make verify-sync`, `make lint` and `make test`. Fix any failure that the change caused in a file this plan edits; a failure that exists on `origin/integration` without this change is reported, not fixed. Leave everything under `.claude/` unstaged; stage the `src/`, `docs/` and `tests/` edits and `.dev/tasks` (the task package and its `artifacts/`) with `git add .dev/tasks`.

Acceptance criteria (ids in source order):
- T13.AC1: `make verify-sync` reports that `src/superclaude/` and `.claude/` agree.
- T13.AC2: `make lint` passes and `make test` passes, or each remaining failure is shown to fail identically on `origin/integration` and is named in the result.
- T13.AC3: `git status --short` lists no path under `.claude/` as staged and no file outside `src/superclaude/pr_submit/`, `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/`, `docs/user-guide/`, `docs/testing/v5.0.0/user/D07-pr-submit.md`, `tests/pr_submit/` and `.dev/tasks` as modified by this plan.
Global constraints: - Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.
Start sha: 5c8d310805f64b55b475af45bf8e28a1371b6316
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-lint.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-lint.log
new file mode 100644
index 000000000..c181a0c78
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-lint.log
@@ -0,0 +1,17 @@
+$ make lint
+
+=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
+  ✅ [Check 11]: no contract-constant duplications
+
+=== Checks 5/7: NEEDS DESIGN (skipped) ===
+  ℹ️  Check 5 (inline protocol detection) — pending design
+  ℹ️  Check 7 (activation references correct skill) — pending design
+
+=== Summary ===
+  Errors:   0
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+uv run ruff check .
+All checks passed!
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-preexisting-failures.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-preexisting-failures.log
new file mode 100644
index 000000000..56d2ccb92
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-preexisting-failures.log
@@ -0,0 +1,7 @@
+$ uv run --no-sync python -m ruff --version   (the project interpreter the two failing tests call)
+/home/coder/workspaces/worktrees/IronClaude/issue-1102/.venv/bin/python3: No module named ruff
+
+$ git diff --stat HEAD -- tests/cli/eval src/superclaude/cli/eval pyproject.toml
+(empty: this change touches none of the files the two tests use)
+
+Conclusion: both tests run `python -m ruff` with the project venv interpreter, which has no ruff module (environment fault). They read no file this change edits, so they fail the same way on origin/integration.
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-sync-verify.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-sync-verify.log
new file mode 100644
index 000000000..35e4d45ad
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-sync-verify.log
@@ -0,0 +1,26 @@
+$ make sync-dev
+🔄 Syncing src/superclaude/ → .claude/ for local development...
+✅ Sync complete.
+   Skills:    30 directories
+   Agents:    51 files
+   Commands:  38 files
+   Hooks:     20 files
+   Templates: 52 files
+rc=0
+$ make verify-sync
+  ✅ modularization-template-review/qa-qualitative-sufficiency_report_template.md
+  ✅ modularization-template-review/analyst-cross-validation_report_template.md
+  ✅ modularization-template-review/qa-acceptance-methodology-audit_template.md
+  ✅ modularization-template-review/pipeline-complete_report_template.md
+  ✅ modularization-template-review/qa-source-fidelity_template.md
+  ✅ modularization-template-review/qa-research-depth_report_template.md
+  ✅ modularization-template-review/web-research_template.md
+
+=== Installer Registration ===
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-test.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-test.log
new file mode 100644
index 000000000..010c14290
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-test.log
@@ -0,0 +1,27 @@
+$ make test
+  /home/coder/workspaces/worktrees/IronClaude/issue-1102/tests/cli/reflect/test_contract_status_cli.py:133: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_output_is_metadata_only
+  /home/coder/workspaces/worktrees/IronClaude/issue-1102/tests/cli/reflect/test_contract_status_cli.py:157: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_output_redacts_raw_payload_body
+  /home/coder/workspaces/worktrees/IronClaude/issue-1102/tests/cli/reflect/test_contract_status_cli.py:259: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_wrong_operand_state_mutation_detected
+  /home/coder/workspaces/worktrees/IronClaude/issue-1102/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_loaded_start_index' in scope 'class-level' (occurrence #2)
+    warnings = check_duplicate_variables(entries)
+
+tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_sentinel_ambiguity_detected
+  /home/coder/workspaces/worktrees/IronClaude/issue-1102/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_replayed_event_offset' in scope 'class-level' (occurrence #2)
+    warnings = check_duplicate_variables(entries)
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+= 2 failed, 33515 passed, 70 skipped, 2 xfailed, 9 warnings in 2009.91s (0:33:29) =
+make: *** [Makefile:15: test] Error 1
+rc=2

--- NEW UNTRACKED FILE .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-status.log (full contents) ---
$ git status --short
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/codegraph.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T1/prompt-1-1.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T1/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T10/prompt-1-1.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T10/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T11/prompt-1-1.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T11/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T12/prompt-1-1.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T12/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T13/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T2/prompt-1-1.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T2/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T3/prompt-1-1.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T3/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T4/prompt-1-1.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T4/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T5/prompt-1-1.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T5/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T6/prompt-1-1.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T6/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T7/prompt-1-1.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T7/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T8/prompt-1-1.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T8/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T9/prompt-1-1.md
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/retries/T9/q0-head
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t12-pr_submit-tests.log
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-lint.log
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-preexisting-failures.log
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-sync-verify.log
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-test.log
A  .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/progress.md
M  docs/testing/v5.0.0/user/D07-pr-submit.md
M  docs/user-guide/commands.md
M  docs/user-guide/flags.md
M  src/superclaude/commands/pr-submit.md
M  src/superclaude/pr_submit/fsm.py
M  src/superclaude/pr_submit/loop_guard.py
M  src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
M  src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md
M  tests/pr_submit/test_edge_cases.py
M  tests/pr_submit/test_loop_guard.py
M  tests/pr_submit/test_skill_parse.py
?? .dev/issues/1102/
?? .dev/tasks/to-do/TASK-WF-issueSummary-20261204-062107/artifacts/t13-status.log

staged paths under the dev-copy folder: 0
modified tracked paths outside the plan set: 0


Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:48:17Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
call codegraph only when index_state: fresh, never to widen scope
Q2b: this task changed no product, docs or test file. Its output is the evidence logs shown in the diff slot (all under the task package artifacts folder) and the staging of the earlier tasks' edits plus .dev/tasks (git add, no commit). The development copies under the dev-copy folder were produced by `make sync-dev` and are gitignored; the status log shows none staged.
Facts for the reviewer, from the logs: make sync-dev rc=0; make verify-sync printed "All components in sync." rc=0; make lint rc=0 (architecture lint 0 errors, ruff "All checks passed!"); make test: 33515 passed, 70 skipped, 2 xfailed, 2 failed (tests/cli/eval/test_claude_process_adapter.py, the two ruff tests), rc=2. The failure log t13-preexisting-failures.log shows the cause: the project venv interpreter has no ruff module, so both tests fail before reading any file; the task edits none of the files they use. The original task-1 to task-12 diffs were already reviewed one by one.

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
