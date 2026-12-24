---
status: success
caller: sc-implement-protocol
index_state: fresh
checked_at: 2026-12-24T05:55:02Z
advisory: false
degraded: []
contract_path: /home/coder/workspaces/worktrees/IronClaude/issue-1728/.dev/tasks/to-do/TASK-WF-applyTheCoordina-20261224-055216/impact/T1/return-contract.yaml
---

## Summary

`_question` has one production caller and no test caller.

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| `_question` | `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:212` | 1/1 | 0/0 | not queried | no |

## How to read this

Rows locate code and are not citations until marked `call-site-verified`. An empty list never proves there are no dependents. While `advisory: true`, nothing here may change a severity, gate or verdict.

## Production dependents

| caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|
| `build_requests` | `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` | 224 | 241 | call-site-verified | 1 | callers |
