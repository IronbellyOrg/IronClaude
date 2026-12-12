# Managed FINAL review input

## Governing review contract
Read /home/coder/.claude/skills/sc-implement-protocol/refs/qa.md, especially Severity model, FINAL derived test, Isolation, and Managed FINAL review (archive gate), and /home/coder/.claude/skills/sc-implement-protocol/refs/managed-workspace.md, Completion steps 1-6. Those are the governing review format and rules. Do not trust the implementer's report. This is one fresh independent whole-plan review, not a rerun of the suite or a code-quality ensemble. Return pass or issues with current path:line evidence per task AC and derive issues only from the protocol's confirmed blocking test. Do not edit product/tests, execute tests, create helpers or use Orca.

## Actual current inputs
Package root: /home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943
Read the full plan TASK-WF-planOnlyTheRepai-20261208-165943.md, source.md and progress.md there. Read the current delivery files below, every file under artifacts/retries/, and the task-owned evidence required by the plan. FINAL may read retry files and historical diagnosis files: the per-task forbidden-read restriction does not apply to FINAL. Compare saved prompts against the exact template outside slots. Read prior logs/reports in pieces of at most 80 lines; search/narrow long logs rather than dumping them. Read the actual current files and observations, not just ledger assertions. Review all original AC and constraints and their current outcomes, retaining any failed/skipped gate honestly.

Delivery files named by the helper's --print-state:
- /home/coder/workspaces/worktrees/IronClaude/issue-1162/src/superclaude/cli/swarm/commands.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1162/tests/swarm/test_commands_run.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1162/tests/swarm/test_e2e_user_guide.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1162/tests/swarm/test_reduce.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1162/tests/swarm/test_resume_context.py
- /home/coder/workspaces/worktrees/IronClaude/issue-1162/tests/swarm/test_resume_crash_recovery.py

State from the real helper: 8b9c6a186d2c5ed013a888831c9a3ef765546ef9d5f09a5afdde0eda38bf9114.

Evidence remains under artifacts/: reference-before.log and reference-before/, reference-after.log and reference-after/, reference-availability.log and reference-availability/ with matrix/inventories, reference-guards.log, make-lint.log, make-verify-sync.log, full-execution.log, full-collection.log, resource-before.sha256, product.diff and the native qa-T*.md review outputs. Initial historical report/contract/assessment hashes appear in reference-before.log; current hashes appear in reference-guards.log. Verify any claim you rely on against actual authoritative files. Whole-plan FINAL is a new review of current work, not a reset of the historical report or a retroactive full-plan pre-review PASS.

## Codegraph run state
index_state: fresh
checked_at: 2026-12-08T17:23:36Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1162
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1162
call codegraph only when index_state: fresh, never to widen scope. Changed-file graph rows are leads only and require live source confirmation. A prior run_cmd caller query was truncated after one widened call (graph:truncated); direct live call-site reading remains the floor.

## Required output
Stub /home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/FINAL-review.md before gathering findings, using the governing qa.md FINAL review structure: verdict, per-task AC marks with current citations, findings/notes and review limits. Populate it incrementally. Return its path only. Do not move/archive the package or change the ledger: the executor runs the state check and sole archive helper after your result.
