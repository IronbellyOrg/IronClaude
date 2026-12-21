# Codegraph grounding

## Run state

- index_state: fresh (`codegraph_status` at 2026-12-20T22:25Z: 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-20T22:25:18Z)
- checked_at: 2026-12-20T22:25:18Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1465
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1465
- access: mcp
- tokens: none

## Resolved symbols

- `_repaired_ids`: src/superclaude/cli/asks/decision_store.py:738-750 (function; found with `codegraph_search`)
- `_repaired_from`: src/superclaude/cli/asks/decision_store.py:775 (call to `_repaired_ids` at :788, read)
- `_install`: src/superclaude/cli/asks/decision_store.py:840 (call at :857, read)
- `_mirror_path`: src/superclaude/cli/asks/decision_store.py:793 (calls `_repaired_from` at :815, read)
- `copy_mirror`: src/superclaude/cli/asks/decision_store.py:889 (reaches `_install`)
- `Source` (:505) and `Checkout` (:518): src/superclaude/cli/asks/decision_store.py, read
- tests/asks/test_decision_store.py: import line 21 reads `from superclaude.cli.asks.decision_store import ReadResult, Source, append, read_source`
- tests/asks/test_decision_rollup.py: `World` (:571) and `damaged_then_repaired` (:703) hold the existing mirror helpers

## Dependents

Impact report: .dev/troubleshoot/bug-repaired-ids-recursionerror-20261220220921/impact/impact.md (depth 2, index fresh).

- `_repaired_from` and `_install` call `_repaired_ids` at :788 and :857 (call sites verified by Read), both as a set difference.
- `_mirror_path` (:793) and `copy_mirror` (:889) depend on it at hop 2 (definition lines only, not call-site verified).
- the repro `test_deep_line_is_skipped` (test partition, outside the plan's scope).

## Pre-check

Every file the tasks name exists, every symbol resolves, and every dependent in the list above is named by Task 1 or Task 3. No dependent of `_repaired_ids` is left without a task. Advisory only: the pre-check changed nothing in the plan.
