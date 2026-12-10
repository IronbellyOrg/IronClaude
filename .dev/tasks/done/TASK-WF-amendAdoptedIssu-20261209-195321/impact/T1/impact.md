---
status: success
caller: sc-implement-protocol
index_state: fresh
checked_at: 2026-12-09T20:16:01Z
advisory: false
degraded: []
contract_path: ./return-contract.yaml
---

## Summary
Removing the old helper requires removing both CLI assemblies. Shared reduce_wave3 will provide the behavior instead.

| symbol | definition | prod shown/total | test shown/total | transitive | truncated |
|---|---|---|---|---|---|
| _saved_artifacts | src/superclaude/cli/swarm/commands.py:829-848 | 2/2 | 0/0 | 0 | false |

## How to read this
Rows locate code and are not citations until marked call-site-verified. An empty list never proves there are no dependents. While advisory is true, nothing here may change a severity, gate or verdict.

## Readiness
| field | value |
|---|---|
| access | mcp |
| index_state | fresh |
| checked_at | 2026-12-09T20:16:01Z |
| cli_version / pin | 1.6.2 / 1.6.2 |
| worktree_root / project_path | /home/coder/workspaces/worktrees/IronClaude/issue-1162 |
| worktree_relation | own |

Switch unset; build guard empty. No index mutation requested.

## Input
_saved_artifacts, depth 1, limit 10, tests false.

## Definitions
| name | file:start-end | kind | mapped_by |
|---|---|---|---|
| _saved_artifacts | src/superclaude/cli/swarm/commands.py:829-848 | function | name |

## Production dependents
| caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|
| run_cmd | src/superclaude/cli/swarm/commands.py | 1633 | 2268 | call-site-verified | 1 | callers |
| _run_resume_branch | src/superclaude/cli/swarm/commands.py | 2594 | 3027 | call-site-verified | 1 | callers |

Both source calls were Read within query-confirmed spans run_cmd:1633-2318 and _run_resume_branch:2594-3065.

## Test dependents
No indexed test rows. This is not proof of absence.

## Limits
Production 2/2, test 0/0, additional transitive 0. Call-site budget used 2/20, no unresolved or dropped rows. No tests, source edits, builds or index mutations in this impact run.

## Degraded and fallbacks
None.
