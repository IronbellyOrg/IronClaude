b88649f8c3c664a1c5c73c1c5e08190b30580189
Review one task for spec compliance.

Task brief: 
Depends on: Task 9

Run `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check tests/skills/test_model_alias_policy.py`, and the wide run `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills tests/agents tests/commands tests/audit tests/troubleshoot tests/cli tests/pr_submit tests/unit/test_cli_install.py -q`, saving each output under `./artifacts/t10-gates.log` and `./artifacts/t10-pytest.log`. Then stage `.dev/tasks`, `.dev/issues/916`, `src/superclaude/agents`, `plugins/superclaude/agents`, `tests/skills/test_model_alias_policy.py` and `docs/reference/model-aliases.md`, and save `git diff --cached --name-only` and `git diff --cached --numstat -- src/superclaude/agents plugins/superclaude/agents` under `./artifacts/t10-stage.log`.

Acceptance criteria:
- T10.AC1: `make verify-sync`, `make lint` and the format check exit 0, and the wide pytest run reports zero failures.
- T10.AC2: `git diff --cached --name-only` lists no path starting with `.claude/` other than `.claude/settings.json`.
- T10.AC3: The staged agent files are exactly the 12 sources of Tasks 2 to 5 plus the 21 plugin files of Tasks 5 and 6 (33 in all), with `1 1` for each of the 13 files that changed an existing line and `1 0` for each of the 20 plugin copies that gained a line.
Global constraints: 
- Only these agent files change: the 12 sources named in Tasks 2 to 5 (to `model: claude-gw-tier1b`), their one plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (same line), and the 20 plugin copies named in Task 6 (to `model: inherit`). The 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, the 32 source agents that already say `model: inherit`, and every `effort:`, `tools:` and `permissionMode:` line stay as they are.
- An edited `model:` line keeps its position in the frontmatter, and no undated native model id (for example `claude-sonnet-5-5`) is added to any file.
- Edit `src/superclaude/agents/`, `plugins/superclaude/agents/`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason unrelated to this change.
Start sha: b88649f8c3c664a1c5c73c1c5e08190b30580189
Diff against the start snapshot: diff --git a/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/tasks/to-do/TASK-WF-tiersScope-20261201-082622/artifacts/t10-gates.log b/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/tasks/to-do/TASK-WF-tiersScope-20261201-082622/artifacts/t10-gates.log
new file mode 100644
index 000000000..90543b77a
--- /dev/null
+++ b/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/tasks/to-do/TASK-WF-tiersScope-20261201-082622/artifacts/t10-gates.log
@@ -0,0 +1,17 @@
+## make verify-sync
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+rc=0
+## make lint
+  Warnings: 4
+  ✅ PASS — architecture policy compliant (4 warning(s))
+Running linter...
+uv run ruff check .
+All checks passed!
+rc=0
+## ruff format --check
+1 file already formatted
+rc=0
diff --git a/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/tasks/to-do/TASK-WF-tiersScope-20261201-082622/artifacts/t10-stage.log b/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/tasks/to-do/TASK-WF-tiersScope-20261201-082622/artifacts/t10-stage.log
new file mode 100644
index 000000000..8dbd9fedd
--- /dev/null
+++ b/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/tasks/to-do/TASK-WF-tiersScope-20261201-082622/artifacts/t10-stage.log
@@ -0,0 +1,48 @@
+## git diff --cached --name-only | grep '^.claude/' (expect none)
+rc=1 (1 = none)
+## staged agent files numstat
+1	0	plugins/superclaude/agents/backend-architect.md
+1	0	plugins/superclaude/agents/business-panel-experts.md
+1	0	plugins/superclaude/agents/deep-research-agent.md
+1	0	plugins/superclaude/agents/deep-research.md
+1	0	plugins/superclaude/agents/devops-architect.md
+1	0	plugins/superclaude/agents/frontend-architect.md
+1	0	plugins/superclaude/agents/learning-guide.md
+1	0	plugins/superclaude/agents/performance-engineer.md
+1	0	plugins/superclaude/agents/pm-agent.md
+1	0	plugins/superclaude/agents/python-expert.md
+1	0	plugins/superclaude/agents/quality-engineer.md
+1	0	plugins/superclaude/agents/refactoring-expert.md
+1	0	plugins/superclaude/agents/repo-index.md
+1	0	plugins/superclaude/agents/requirements-analyst.md
+1	0	plugins/superclaude/agents/root-cause-analyst.md
+1	0	plugins/superclaude/agents/security-engineer.md
+1	0	plugins/superclaude/agents/self-review.md
+1	0	plugins/superclaude/agents/socratic-mentor.md
+1	0	plugins/superclaude/agents/system-architect.md
+1	0	plugins/superclaude/agents/technical-writer.md
+1	1	plugins/superclaude/agents/workflow-reviser.md
+1	1	src/superclaude/agents/audit-analyzer.md
+1	1	src/superclaude/agents/audit-comparator.md
+1	1	src/superclaude/agents/audit-consolidator.md
+1	1	src/superclaude/agents/audit-scanner.md
+1	1	src/superclaude/agents/audit-validator.md
+1	1	src/superclaude/agents/confidence-calibrator.md
+1	1	src/superclaude/agents/eval-docs-loader.md
+1	1	src/superclaude/agents/eval-run-reporter.md
+1	1	src/superclaude/agents/evidence-validator.md
+1	1	src/superclaude/agents/reflect-reviewer.md
+1	1	src/superclaude/agents/reuse-auditor.md
+1	1	src/superclaude/agents/workflow-reviser.md
+## counts
+  1 0: 20
+  1 1: 13
+  total: 33
+## other staged paths outside .dev/tasks and .dev/reflect
+.dev/issues/916/blocker.md
+.dev/issues/916/caller-override-inventory-tiers.md
+.dev/issues/916/result.md
+.dev/issues/916/sweep-callers-tiers.sh
+.dev/issues/916/tiers-scope.md
+docs/reference/model-aliases.md
+tests/skills/test_model_alias_policy.py
diff --git a/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/tasks/to-do/TASK-WF-tiersScope-20261201-082622/artifacts/t10-unrelated-red.log b/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/tasks/to-do/TASK-WF-tiersScope-20261201-082622/artifacts/t10-unrelated-red.log
new file mode 100644
index 000000000..1090fe552
--- /dev/null
+++ b/home/coder/workspaces/worktrees/IronClaude/issue-916/.dev/tasks/to-do/TASK-WF-tiersScope-20261201-082622/artifacts/t10-unrelated-red.log
@@ -0,0 +1,14 @@
+## python -m ruff in the project environment (what the failing tests call)
+/home/coder/workspaces/worktrees/IronClaude/issue-916/.venv/bin/python3: No module named ruff
+## ruff via uv run (what make lint uses)
+ruff 0.17.3
+## did this change touch anything under src/superclaude/cli/eval or that test file?
+rc=1 (1 = no)
+## failing summary of the wide run
+554:FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+555:FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+556:= 2 failed, 9854 passed, 33 skipped, 2 xfailed, 7 warnings in 415.50s (0:06:55) =
+## the same two tests with ruff present as a module (uv run --with ruff)
+tests/cli/eval/test_claude_process_adapter.py .............              [100%]
+
+============================== 13 passed in 4.33s ==============================

# tails of the two pytest logs
## t10-pytest-first-run.log
FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
= 2 failed, 9854 passed, 33 skipped, 2 xfailed, 7 warnings in 415.50s (0:06:55) =
rc=1
## t10-pytest.log
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
===== 9856 passed, 33 skipped, 2 xfailed, 7 warnings in 418.21s (0:06:58) ======
rc=0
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
