# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 4476 files, 0 added, 0 modified, 0 removed, latest file indexed 2026-12-01T05:18:37Z)
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-755
- Lookups used: Grep and Read (the source names a markdown file, a test table and a new markdown file; no code symbol changes, so no graph lookup adds evidence). Token: none.

## Resolved symbols

- src/superclaude/core/WORKER-CONTRACT.md: section 4 "Coordinator rules"; "What the coordinator owes each worker" heading follows WC-6.
- tests/skills/test_worker_contract.py: `RULE_PHRASES` (line 25), `_check_rule` (line 877), `test_contract_states_rule` (line 1034), `test_rule_check_fails_when_rule_removed` (line 1263).

## Dependents

- `test_contract_states_rule` and `test_rule_check_fails_when_rule_removed` are parametrized over `sorted(RULE_PHRASES)`, so a new key is covered by both with no new test function.
- No plugin mirror of WORKER-CONTRACT.md is tracked (find shows only src/ and .dev/ experiment snapshots).

## Pre-check

- Files named by the tasks exist (contract, test file); `.dev/issues/755/` exists. The comparison file is new.
