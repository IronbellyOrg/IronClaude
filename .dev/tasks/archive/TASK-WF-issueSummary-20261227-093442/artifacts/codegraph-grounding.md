# Codegraph grounding

## Run state
index_state: fresh
checked_at: 2026-12-27T09:34:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1173
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1173
access: mcp (status call only; symbols resolved by Read and search)
degraded: graph:truncated (status reports unresolved references from an interrupted index run)

## Resolved symbols
- src/superclaude/cli/sweep/report.py: _row_detail, pull_request_row, to_json
- src/superclaude/cli/sweep/pr_source.py: parse, read
- src/superclaude/contracts/progress.py: parse_ledger, plan_task_ids, measure_package, spec_steps, build_document, fit_budget
- src/superclaude/cli/sweep/probes.py: _measure_bound, _names
- src/superclaude/cli/observe/sweepfile.py: SweepRowFacts, _facts, _rows
- src/superclaude/cli/observe/view.py: _band_row, sweep group lines, key handling near line 1839
- src/superclaude/cli/observe/export.py: snapshot_dict, record_text

## Dependents
- _row_detail: called from to_json in sweep/report.py.
- measure_package and parse_ledger: used by sweep/probes.py.
- SweepRowFacts: read by observe/view.py.

## Pre-check
9 tasks. Named source files were read or listed. Line numbers are leads.
