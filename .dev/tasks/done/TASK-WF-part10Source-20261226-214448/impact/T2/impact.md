---
status: success
caller: sc-implement-protocol
index_state: fresh
checked_at: 2026-12-26T21:57:28Z
advisory: false
degraded: [graph:unresolved]
contract_path: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part10Source-20261226-214448/impact/T2/return-contract.yaml
---

## Summary

The index lists one definition of `load_bash_inspection_policy` and three dependents: the constant in the same module, and two rows in the module's own test file. The one production row sits in the file that Task 2 deletes. An empty list elsewhere is not proof that no other dependent exists (the saved reference searches of Task 2 are the evidence for that).

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| load_bash_inspection_policy | src/superclaude/cli/prompt_policy.py:8 | 1/1 | 2/2 | 0 | false |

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

Symbols: `load_bash_inspection_policy` (depth 1, limit 10).

## Definitions

| name | file:start-end | kind | mapped_by |
|---|---|---|---|
| load_bash_inspection_policy | src/superclaude/cli/prompt_policy.py:8-14 | function | name |

## Production dependents

| caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|
| BASH_INSPECTION_POLICY (variable) | src/superclaude/cli/prompt_policy.py | 17 | 17 | call-site-verified | 1 | callers |

## Test dependents

| caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|
| test_policy_resource_contains_required_contract | tests/cli/test_bash_inspection_policy.py | 17 | | def-line | 1 | callers |
| test_bash_inspection_policy.py (file, via import) | tests/cli/test_bash_inspection_policy.py | 1 | | def-line | 1 | callers |

## Limits

Callers 3 shown of 3. Not truncated. Call-site budget: 1 verified, 2 unresolved (test rows are not confirmed), 0 dropped.

## Degraded and fallbacks

- `graph:unresolved`: rows that were not confirmed at the call site; they are counted, not cited.
