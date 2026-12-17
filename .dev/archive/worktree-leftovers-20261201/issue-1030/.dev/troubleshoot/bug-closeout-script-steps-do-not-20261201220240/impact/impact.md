---
status: partial
caller: sc-troubleshoot-protocol
index_state: stale
checked_at: 2026-12-01T22:34:06Z
advisory: true
degraded: [graph:empty, graph:provenance_unproven, graph:stale, graph:unlisted]
contract_path: /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/impact/return-contract.yaml
---

# Impact: load_pr, cmd_evidence, cmd_entry, cmd_task

## Summary

The four symbols are bash functions in the closeout script. The code graph does not index them (CLI `codegraph query` returned unrelated Python rows or nothing, and the index is stale), so every row below comes from a text search and is a lead, not a verified call site.

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| load_pr | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:759 | 2/2 | 2/2 | 0 | no |
| cmd_evidence | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:921 | 1/1 (+1 plugin twin) | 0/0 | 0 | no |
| cmd_entry | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1084 | 1/1 (+1 plugin twin) | 0/0 | 0 | no |
| cmd_task | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1158 | 1/1 (+1 plugin twin) | 0/0 | 0 | no |

## How to read this

Rows locate code and are not citations until marked `call-site-verified`. An empty list never proves there are no dependents. While `advisory: true`, nothing here may change a severity, gate or verdict.

## Readiness

| field | value |
|---|---|
| access | cli (the codegraph MCP server was disconnected in this session) |
| index_state | stale (the last index run never finished; 297,551 unresolved references; checked 22:03:02Z by `codegraph status`; no init running at 22:34:06Z) |
| cli_version | 1.6.2 |
| pin | not read this run (the guide ~/.claude/CODEGRAPH.md was not opened), so `pin_match` is unknown |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/issue-1030 |

## Input

Symbol mode: load_pr, cmd_evidence, cmd_entry, cmd_task (depth 2, limit 20).

## Definitions

| name | file:start-end | kind | mapped_by |
|---|---|---|---|
| load_pr | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:759 | bash function | grep |
| cmd_evidence | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:921 | bash function | grep |
| cmd_entry | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1084 | bash function | grep |
| cmd_task | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1158 | bash function | grep |

## Production dependents

| symbol | caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|---|
| load_pr | cmd_issue | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh | 771 | 801 | unresolved | 1 | grep |
| load_pr | cmd_audit | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh | 848 | 875 | unresolved | 1 | grep |
| cmd_evidence | main dispatch | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh | 1259 | 1265 | unresolved | 1 | grep |
| cmd_entry | main dispatch | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh | 1259 | 1266 | unresolved | 1 | grep |
| cmd_task | main dispatch | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh | 1259 | 1267 | unresolved | 1 | grep |
| cmd_evidence | main dispatch (plugin twin, separate copy) | plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh | n/a | 1193 | unresolved | 1 | grep |
| cmd_entry | main dispatch (plugin twin) | plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh | n/a | 1194 | unresolved | 1 | grep |
| cmd_task | main dispatch (plugin twin) | plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh | n/a | 1195 | unresolved | 1 | grep |

The plugin twin has no `load_pr` at all (its text search found `cmd_evidence`, `cmd_entry` and `cmd_task` only), which agrees with the earlier finding that the twin is older than src.

## Test dependents

| symbol | caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|---|
| load_pr | source scan (reads the function bodies by name) | tests/skills/test_closeout_protocol.py | n/a | 4100 | unresolved | 1 | grep |
| load_pr | source scan (reads the function bodies by name) | tests/skills/test_closeout_protocol.py | n/a | 4104 | unresolved | 1 | grep |

## Limits

shown/total as in the Summary table; no list was truncated (the text search cap is 100 per symbol). Call-site budget use: verified 0, unresolved 10, dropped 0 (the confirmation step needs graph-reported definition spans, which the graph did not give for these bash functions, so no row was confirmed; the lines above were read directly earlier in this run, so they are reliable as leads).

## Degraded and fallbacks

- `graph:empty`: the index returned no exact match for any of the four names; this does not mean there are no dependents.
- `graph:stale`: the index run was interrupted.
- `graph:unlisted`: the codegraph lookup tools were not listed (MCP server disconnected); the CLI was used for the queries.
- `graph:provenance_unproven`: the version pin was not read this run.
- Fallback used: text search with a bare-name boundary pattern (bash calls a function without parentheses, so the skill's `name(` pattern would match only definitions).
