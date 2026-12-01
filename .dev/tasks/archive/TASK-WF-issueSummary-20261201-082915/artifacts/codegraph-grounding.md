# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index); note: 187345 pending references from an interrupted index run, so caller edges may be incomplete
- checked_at: 2026-12-01T08:29Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-446
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-446
- access mode: MCP codegraph_status
- token: graph:pending-refs (lookups were not needed: the change is wording in Markdown plus a data-table test, so Grep and Read did the work)

## Resolved symbols

- `src/superclaude/core/WORKER-CONTRACT.md` WC-9 (line 42; the index-lock sentence is on line 46)
- `tests/skills/test_worker_contract.py`: `RULE_PHRASES["WC-9"]` (line 124), `_check_rule` (line 891), `test_contract_states_rule` (line 1047), `test_rule_check_fails_when_rule_removed` (line 1276), `_patched_copy`
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`: only `index.lock` mention is on line 713

## Dependents

- Every entry of `RULE_PHRASES` is run by the two parametrized tests above, so the new WC-9 phrases need no new test machinery.
- `src/superclaude/core/WORKER-CONTRACT.md` has no copy under `plugins/` or `.claude/`.
- `plugins/superclaude/skills/sc-git-protocol/refs/safety.md`, `status.md` and `sc-implement-protocol/refs/commit-step.md` mention `index.lock` as their own lock refusal; they are out of scope.

## Pre-check

- Task files exist: 5 of 5. Symbols resolve: 5 of 5. Unnamed dependents of the touched symbols: 0.
