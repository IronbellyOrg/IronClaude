# Codegraph grounding (sc:workflow, package TASK-WF-remediationSourc-20261222-020642)

## Run state

- index_state: stale (the codegraph status call at 2026-12-22T01:48:32Z reported 25570 references pending from an interrupted index run; 0 files changed since indexing)
- checked_at: 2026-12-22T01:48:32Z (readiness reused from the troubleshoot run that wrote the source; the impact run at 2026-12-22T02:05:34Z read the same index)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1558
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1558
- access: mcp; token: graph:stale (graph rows are leads; Grep and Read were the evidence)

## Resolved symbols

- `_read_world`: src/superclaude/cli/asks/decision_commands.py:159 (Read; the override at 222-228)
- `_append_locked`: src/superclaude/cli/asks/decision_store.py:278 (Read)
- `_damage`: src/superclaude/cli/asks/decision_commands.py:551 (Read)
- `Cmd.coordinator`: tests/asks/test_decision_view.py:1042 (Read)
- `coordinator_checkout`: src/superclaude/cli/asks/decision_store.py:610 (Read); used at decision_commands.py:595 (Grep)
- Registration lines: src/superclaude/cli/asks/commands.py:299-303 (Read)
- Engine helpers `state_base`, `root_key`, `write_atomic`, `private_umask`, `locked`: src/superclaude/cli/engine/state.py (Read)

## Dependents

Source: .dev/troubleshoot/bug-asks-outstanding-missing-source-20261222014832/impact/impact.md (Grep-confirmed call sites).

- `_read_world`: callers `_build` (decision_commands.py:262), `_answer` (:614), `_decided` (:855). Task 2 keeps all three working.
- `_append_locked`: callers `append` (decision_store.py:343), `_append_batch` (decision_ingest.py:922), `_put` (decision_store.py:1048). Task 1 covers all three in tests.
- The 125-symbol transitive count for `_append_locked` is inflated by name collisions in `.dev/` scripts; not used.

## Pre-check

Every file a task names exists in the repository at the integration head 58fbb420107072613b3b9f877b6e354626cb651f: decision_store.py, decision_commands.py, commands.py, tests/asks/conftest.py, test_decision_store.py, test_decision_view.py, test_decision_authority.py, docs/user-guide/cli-groups.md, docs/reference/decision-ledger.md and the merged-requirements.md under .dev/brainstorms/20261217-190230-outstanding-decision-ledger/ (read in the troubleshoot run). Symbols resolve as listed above. Dependents of the touched symbols that no task names: none beyond the three callers each (named in Constraints and Task 1 and Task 2). Not checked: the exact line numbers of docs edits beyond those the troubleshoot validator verified (cli-groups.md:145, decision-ledger.md:124).
