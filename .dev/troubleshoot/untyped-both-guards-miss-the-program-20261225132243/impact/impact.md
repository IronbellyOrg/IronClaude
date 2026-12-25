---
status: success
caller: sc-troubleshoot-protocol
index_state: fresh
checked_at: 2026-12-25T14:15:31Z
advisory: false
degraded: []
contract_path: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/impact/return-contract.yaml
---

## Summary

One symbol was looked up: the constant that holds the launch guard's version line. The index shows one direct production dependent and one further dependent at two or more hops, all in the same file. The two guard scripts themselves are shell scripts, which the index does not cover, so they are not in this report.

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| GUARD_VERSION_LINE | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022 | 2/2 | 0/0 | 1 | false |

## How to read this

Rows locate code and are not citations until marked `call-site-verified`. An empty list never proves there are no dependents. While `advisory: true`, nothing here may change a severity, gate or verdict.

## Readiness

| field | value |
|---|---|
| access | mcp |
| index_state | fresh |
| checked_at | 2026-12-25T14:15:31Z |
| cli_version | 1.6.2 |
| pin | 1.6.2 |
| pin_match | true |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/issue-1853 |
| project_path | /home/coder/workspaces/worktrees/IronClaude/issue-1853 |
| worktree_relation | own |

## Input

Symbols: GUARD_VERSION_LINE. Depth 2, limit 20, tests off.

## Definitions

| name | file:start-end | kind | mapped_by |
|---|---|---|---|
| GUARD_VERSION_LINE | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022-1022 | variable | name |

## Production dependents

| caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|
| check_enforcement | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py | 2093 | | def-line | 2 | impact |

The direct dependent `enforcement_preflight` (same file, definition line 1138) is counted but not shown as a cited row: the symbol is a constant that is read, not called, so the call-site check cannot confirm it. It reads the constant at lines 1169 and 1170 (seen by reading the file).

## Test dependents

None found in the index. Tests reach this constant through the installed-guard text they write, not through the name, so the index cannot see them; a text search finds the pinned version line in tests/skills/test_issue_orca_worktree.py and tests/hooks/test_launch_level_guard.py.

## Limits

- Direct dependents: 1 of 1 returned. Transitive: 1 more row at depth 2.
- Call-site budget use: verified 0, unresolved 0, dropped 1.
- Shell scripts are not indexed.

## Degraded and fallbacks

None.
