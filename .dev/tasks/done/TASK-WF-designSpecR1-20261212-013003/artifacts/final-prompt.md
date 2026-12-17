Final review of a managed package (archive gate). Do not trust the implementer's report. You are read-only: edit and write nothing.

Package root (resolve every `./artifacts/...` token against it): /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003
Plan (read it in full, including `## Constraints`): /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/TASK-WF-designSpecR1-20261212-013003.md
Full ledger: /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/progress.md
Per-task review files, notes and saved prompts: /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/retries/T<id>/ (read the briefs named by any `retry ... step=revert` record, and every file in those folders)
Test, lint and grep logs: /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t*-*.log

Current delivery files (read their current contents):
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/docs/user-guide/commands.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/docs/user-guide/flags.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/commands/pr-submit.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/pr_submit/__init__.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/pr_submit/fsm.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/pr_submit/merge_guard.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/pr_submit/models.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/pr_submit/run_log.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/tests/pr_submit/test_merge_guard.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/tests/pr_submit/test_merge_guard_protocol.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/tests/pr_submit/test_merge_guard_scenarios.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/tests/pr_submit/test_run_log.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/tests/pr_submit/test_set_draft_state.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1047/tests/skills/test_worker_contract.py

Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-12T01:42:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1047 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1047. Graph rows are leads; confirm with Grep or Read.

Task: for each of the 11 tasks, verify every acceptance criterion against the current files and the logs in `./artifacts/`, not against the ledger text. A per-task `evidence=` line number is only a pointer from when that task was reviewed; a moved line number alone is not an issue. Return `issues` when an AC is unmet at the end state, no evidence for it can be found, a later change contradicts it, a plan `## Constraints` item is violated, or a log cited on a task's latest `complete` line shows a failure at its outcome line. Also compare each saved prompt `prompt-<k>-<j>.md` with the closed reviewer template outside its slots (blank-line and trailing-whitespace differences are a note). A notes entry whose answers are all `no` is never `issues`; a notes entry with a confirmed `yes` is `issues`. Never mark an unmet AC as met.

Reply compactly: `FINAL: pass` or `FINAL: issues`, then one line per task AC set with `path:line` evidence, then any findings in this form: `F<n> task=<Ti> ac=<AC> at=<path:line> chk=<amiss,false,harm,constraint as y/n> note=<one sentence>`.