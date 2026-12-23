# Codegraph grounding (sc:workflow, package TASK-WF-remediationSourc-20261222-025711)

## Run state

- index_state: stale (the codegraph status call at 2026-12-22T01:48:32Z reported 25570 references pending from an interrupted index run; 0 files changed since indexing). Not re-run for this regeneration: one readiness check per run, reused from the first package of this run.
- checked_at: 2026-12-22T01:48:32Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1558
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1558
- access: mcp; token: graph:stale (graph rows are leads; Grep and Read were the evidence)

## Resolved symbols

- `_read_world`: src/superclaude/cli/asks/decision_commands.py:159 (Read; the override at 222-228)
- `_append_locked`: src/superclaude/cli/asks/decision_store.py:278 (Read)
- `_damage`: src/superclaude/cli/asks/decision_commands.py:551 (Read)
- `Cmd` fixture class and `Cmd.coordinator`: tests/asks/test_decision_view.py:1004 and :1042 (Read in this run)
- `coordinator_checkout`: src/superclaude/cli/asks/decision_store.py:610 (Read); used at decision_commands.py:595 (Grep)
- Registration lines: src/superclaude/cli/asks/commands.py:299-303 (Read)
- Command pins: tests/asks/test_asks.py:1563 and :1577 (Read in this run)
- Engine helpers `state_base`, `root_key`, `write_atomic`, `private_umask`, `locked`: src/superclaude/cli/engine/state.py:129, :124, :65, :109, :33 (Read)
- Docs: docs/user-guide/cli-groups.md lines 138-145 and docs/reference/decision-ledger.md lines 108-135 (Read in this run)

## Dependents

Source: .dev/troubleshoot/bug-asks-outstanding-missing-source-20261222014832/impact/impact.md (Grep-confirmed call sites).

- `_read_world`: callers `_build` (decision_commands.py:262), `_answer` (:614), `_decided` (:855). Task 2 keeps all three working.
- `_append_locked`: callers `append` (decision_store.py:343), `_append_batch` (decision_ingest.py:922), `_put` (decision_store.py:1048). Task 1 covers all three in tests.
- Test files that write `Coordinator.jsonl` through the real writer and need the state-home fixture: tests/worktree_cleanup/test_retire_copy.py (lines 75, 608) and tests/observe/test_decision_adapter.py (lines 73-91), from the plan review. Task 1 names both conftest files.
- The asks command list is pinned in two tests of tests/asks/test_asks.py. Task 3 updates both.
- The 125-symbol transitive count for `_append_locked` is inflated by name collisions in `.dev/` scripts; not used.

## Pre-check

Every file a task names exists at the integration head 58fbb420107072613b3b9f877b6e354626cb651f: decision_store.py, decision_commands.py, commands.py, tests/asks/conftest.py, tests/worktree_cleanup/conftest.py, tests/observe/conftest.py, test_asks.py, test_decision_store.py, test_decision_view.py, test_decision_authority.py, docs/user-guide/cli-groups.md, docs/reference/decision-ledger.md and the merged-requirements.md under .dev/brainstorms/20261217-190230-outstanding-decision-ledger/. Symbols resolve as listed above. Dependents of the touched symbols that no task names: none. Not checked: the exact line numbers in test_retire_copy.py, test_decision_adapter.py and .github/workflows/test.yml (taken from the reflect review of the first package, which verified them).
