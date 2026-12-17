---
status: partial
caller: sc-troubleshoot-protocol
index_state: unknown
checked_at: 2026-12-03T08:25:28Z
advisory: true
degraded: [graph:unlisted]
contract_path: /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/impact/return-contract.yaml
---

## Summary

Impact of the four symbols named in the Proposed Fix of issue 1120's troubleshoot report. No codegraph lookup tool was listed in this session, so every row comes from the Grep fallback and nothing is call-site verified. Per the call-site rule, the pattern `name(` finds only definitions of these bash functions; their call sites (`name "$1"`, no parentheses) were found by one supplementary Grep and are leads only.

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| files_held | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:150 | 1/1 (lead) | 0/0 | 0 | no |
| files_merged | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:156 | 1/1 (lead) | 0/0 | 0 | no |
| same_sets | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:165 | 2/2 (lead) | 0/0 | 0 | no |
| reopen_guard | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:376 | 1/1 (lead) | 0/0 | 0 | no |

## How to read this

Rows locate code and are not citations until marked `call-site-verified`. An empty list never proves there are no dependents. While `advisory: true`, nothing here may change a severity, gate or verdict.

## Readiness

| field | value |
|---|---|
| access | none (MCP lookup tools and the MCP status tool were not listed; the CLI transport applies only in the status-only branch) |
| index_state | unknown (not checked: no status call possible) |
| checked_at | 2026-12-03T08:25:28Z |
| cli_version | 1.6.2 (`/opt/codegraph/v1.6.2/bin/codegraph --version`) |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/issue-1120 |

## Input

Symbols: files_held, files_merged, same_sets, reopen_guard (depth 2, limit 20).

## Definitions

| name | file:start-end | kind | mapped_by |
|---|---|---|---|
| files_held | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:150 | bash function | grep |
| files_merged | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:156 | bash function | grep |
| same_sets | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:165 | bash function | grep |
| reopen_guard | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:376 | bash function | grep |

The same four functions are defined in the byte-identical mirror under plugins/superclaude/skills/sc-closeout-protocol/scripts/ (same line numbers); the mirror must change with the source.

## Production dependents

Supplementary Grep leads (not the protocol pattern; `resolution: unresolved`, `hop: 1`, `source: grep`):

| symbol | caller | file | line | resolution |
|---|---|---|---|---|
| files_held | same_sets | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh | 167 | unresolved |
| files_merged | same_sets | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh | 168 | unresolved |
| same_sets | script body | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh | 183 | unresolved |
| same_sets | script body | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh | 191 | unresolved |
| reopen_guard | issue step | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh | 829 | unresolved |

## Test dependents

None found by Grep for the call pattern. The closeout tests run the scripts as processes (tests/skills/test_closeout_protocol.py), so they exercise these functions without naming them. An empty list does not prove there are no dependents.

## Limits

Shown/total as in the table; no truncation; call-site budget 0 verified, 5 unresolved, 0 dropped.

## Degraded and fallbacks

`graph:unlisted`: the codegraph lookup tools were not listed in this session (the codegraph server disconnected during the run), so the Grep fallback was used and the CLI transport was not available. Impact reached by callers of the changed behaviour is therefore only as deep as the supplementary Grep: `match=` consumers outside these scripts are documented in the troubleshoot report (scripts/worktree_cleanup.py reads only the first word of the line).
