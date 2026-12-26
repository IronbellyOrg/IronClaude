---
status: partial
caller: sc-implement-protocol
index_state: fresh
checked_at: 2026-12-26T13:12:54Z
advisory: false
degraded: [graph:empty]
contract_path: /home/coder/workspaces/worktrees/IronClaude/issue-1678/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-125605/impact/T2/return-contract.yaml
---

## Summary

`adopt_create_command` is a Click command callback: the index holds no caller row for it. It is reached through the `adopt-create` verb of `issue_pipeline_group`, which tests call by name through `CliRunner`.

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| adopt_create_command | src/superclaude/cli/issue_pipeline/cli.py:137-150 | 0/0 | 0/0 | 0 | false |

## How to read this

Rows locate code and are not citations until marked `call-site-verified`. An empty list never proves there are no dependents. While `advisory: true`, nothing here may change a severity, gate or verdict.

## Readiness

| field | value |
|---|---|
| access | mcp |
| index_state | fresh (as checked before this run's first write; rows about files this run changed are leads) |
| checked_at | 2026-12-26T13:12:54Z |
| cli_version | 1.6.2 |
| pin | 1.6.2 |
| pin_match | true |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/issue-1678 |
| project_path | /home/coder/workspaces/worktrees/IronClaude/issue-1678 |
| worktree_relation | own |

## Input

Symbols: `adopt_create_command` (depth 1, limit 10).

## Definitions

| name | file:start-end | kind | mapped_by |
|---|---|---|---|
| adopt_create_command | src/superclaude/cli/issue_pipeline/cli.py:137-150 | function | name |

## Production dependents

No dependents found in the index (never "none exist"): the function is registered by the `@issue_pipeline_group.command("adopt-create")` decorator.

## Test dependents

No dependents found in the index. Tests reach the verb by its name through `CliRunner` (for example `_cli("adopt-create", ...)` in the approval record tests and the worker guard tests).

## Limits

Production 0/0, test 0/0. Call-site budget: verified 0, unresolved 0, dropped 0.

## Degraded and fallbacks

- `graph:empty`: a lookup returned nothing; the decorator registration and the by-name test calls were confirmed by Read instead.
