---
status: success
caller: sc-implement-protocol
index_state: fresh
checked_at: 2026-12-26T21:57:28Z
advisory: false
degraded: [graph:unresolved]
contract_path: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part10Source-20261226-214448/impact/T1/return-contract.yaml
---

## Summary

The index lists one definition of `validate_session_id` and two dependents, both in its own test file. It lists no production dependent; that is not proof that none exists (the saved reference search of Task 1 is the evidence for that).

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| validate_session_id | src/superclaude/cli/install_hooks.py:653 | 0/0 | 2/2 | 0 | false |

## How to read this

Rows locate code and are not citations until marked `call-site-verified`. An empty list never proves there are no dependents. While `advisory: true`, nothing here may change a severity, gate or verdict.

## Readiness

| field | value |
|---|---|
| access | mcp |
| index_state | fresh |
| checked_at | 2026-12-26T21:57:28Z |
| cli_version | 1.6.2 |
| pin | 1.6.2 |
| pin_match | true |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/issue-1766 |
| project_path | /home/coder/workspaces/worktrees/IronClaude/issue-1766 |
| worktree_relation | own |

## Input

Symbols: `validate_session_id` (depth 1, limit 10).

## Definitions

| name | file:start-end | kind | mapped_by |
|---|---|---|---|
| validate_session_id | src/superclaude/cli/install_hooks.py:653-662 | function | name |

## Production dependents

None found in the index.

## Test dependents

| caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|
| test_session_id_validator | tests/cli/test_install_hooks.py | 547 | | def-line | 1 | callers |
| test_install_hooks.py (file, via import) | tests/cli/test_install_hooks.py | 1 | | def-line | 1 | callers |

## Limits

Callers 2 shown of 2. Not truncated. Call-site budget: 0 verified, 2 unresolved (test rows are not confirmed), 0 dropped.

## Degraded and fallbacks

- `graph:unresolved`: rows that were not confirmed at the call site; they are counted, not cited.
