---
status: success
caller: sc-implement-protocol
index_state: fresh
checked_at: 2026-12-23T15:17Z
advisory: false
degraded: []
contract_path: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-inboxListing-20261223-151155/impact/T1/return-contract.yaml
---

## Summary

`parse` in `src/superclaude/cli/sweep/inbox_source.py` has one production caller and no test caller.

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| parse | src/superclaude/cli/sweep/inbox_source.py:73 | 1/1 | 0/0 | 0 | false |

## How to read this

Rows locate code and are not citations until marked `call-site-verified`. An empty list never proves there are no dependents. While `advisory: true`, nothing here may change a severity, gate or verdict.

## Production dependents

| caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|
| read | src/superclaude/cli/sweep/inbox_source.py | 143 | 163 | call-site-verified | 1 | callers |

## Limits

One lookup each; the transitive lookup was skipped (depth 1, the caller list is complete from the file grep).
