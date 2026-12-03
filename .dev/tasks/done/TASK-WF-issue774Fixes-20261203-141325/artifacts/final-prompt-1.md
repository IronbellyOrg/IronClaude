Managed FINAL review (archive gate) for one /sc:implement package. You are a fresh reviewer who did not produce this work. Do not trust the implementer's report.

Package root: /home/coder/workspaces/worktrees/IronClaude/issue-774/.dev/tasks/to-do/TASK-WF-issue774Fixes-20261203-141325/
Plan: <package root>/TASK-WF-issue774Fixes-20261203-141325.md (16 tasks; its `## Constraints` section holds the constraints you must check)
Ledger: <package root>/progress.md
Logs and notes: <package root>/artifacts/ (t3-checks.log, t5-checks.log, t8-checks.log, t10-test.log, t15-test.log, t16-checks.log, t16-mutation.log, t16-make-test.log, t16-failures-note.md, retries/T<id>/ with notes.md, prompt, review files)
Codegraph run state: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only because index_state is fresh; rows about files this run changed are leads, confirm by Read.

Delivery files (every path named in a ledger `files=` field, read the real current contents):
- /home/coder/workspaces/worktrees/IronClaude/issue-774/.dev/iterations/iteration-3/epics/E1-ryan.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/docs/designs/issue-pipeline-fu1.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/docs/designs/issue-watcher-setup.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/docs/designs/issue-watcher-zero-setup-coder-handoff.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/docs/designs/issue-watcher.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/docs/designs/sc-issue-claim-pipeline-flag.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/docs/designs/sc-issue-command.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/docs/user-guide/commands.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/docs/user-guide/orchestrator-mode.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/src/superclaude/cli/issue_pipeline/cli.py
- /home/coder/workspaces/worktrees/IronClaude/issue-774/src/superclaude/cli/issue_pipeline/stage_predicates.py
- /home/coder/workspaces/worktrees/IronClaude/issue-774/src/superclaude/core/HOW-WE-WORK.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/src/superclaude/core/WORKER-CONTRACT.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/src/superclaude/skills/sc-issue-protocol/refs/claim.md
- /home/coder/workspaces/worktrees/IronClaude/issue-774/tests/docs/test_watcher_docs_wording.py
- /home/coder/workspaces/worktrees/IronClaude/issue-774/tests/skills/test_issue_protocol.py
- /home/coder/workspaces/worktrees/IronClaude/issue-774/tests/skills/test_worker_contract.py

Rules (from the protocol, refs/qa.md "Managed FINAL review"):
- Verify every task's AC (T1 to T16) against the real current files and the package's ./artifacts/ logs, with a `path:line` citation per task AC taken from the current files, not copied from the ledger. A per-task `evidence=` line number is a pointer from review time; a later task can move it, so a moved line number alone is never `issues`.
- Return `issues` when an AC is unmet at the end state, no evidence can be found in the current files or logs, a later change contradicts it, a plan `## Constraints` item is violated, or a log cited on a task's latest `complete` line shows a failure at its outcome line.
- Known and recorded: T1 and T2 `complete` lines carry `test:fail` for the one stale pin in tests/skills/test_worker_contract.py that Task 16 replaced, and the T16 line carries `test:fail` for 12 failures of the full `make test` run that are named in artifacts/t16-failures-note.md (8 session-tag tests and 2 pty tests that pass alone, and 2 ruff-module tests of an unrelated environment gap). Judge whether that note is honest against artifacts/t16-make-test.log; the targeted suites in artifacts/t16-checks.log must show the passing result Task 16 requires.
- Also read every file in <package root>/artifacts/retries/T<id>/ and judge WHAT against the plan. A notes entry whose four answers are all `no` is never `issues`; a notes entry with a confirmed `yes` is `issues`.
- This pass never rewrites per-task verdicts and is not a code-quality ensemble. Never mark an unmet AC as met.
- You have read-only tools: say plainly what you could not run.

Output exactly:
FINAL: <pass|issues>
then one line per task `T<i> ok|unmet <path:line evidence>`, then a line per finding `path:line: text` (only for `issues`), then one line stating what you checked and why you concluded pass or issues.
