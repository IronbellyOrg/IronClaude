## Run state
index_state: fresh
access: mcp
checked_at: 2026-12-09T20:11:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1162
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1162
Readiness switch unset; no build running at recorded guard. MCP changes 0/0/0. No index mutation requested.

## Context and dependents
Q1: reduce_wave3 definition/signature resolved at reduce.py:536; full source read. Caller query showed 49/49 initial rows; impact at depth 1 showed 50 symbols. Confirmed exactly three production calls by source: commands.py fresh and resume, reflect/ensemble.py:404. Existing direct reducer, emission, resume-regeneration and three-layer tests are dependents.
Q2b: changed reducer reached all three existing calls without a reflect patch. Source-read new CLI calls commands.py:2245,3002, and unchanged reflect call:404. Query showed 52/52 current rows, with test entries marked pending sync after formatting; these were leads only. Native source and tests remain the floor. Removing the old helper used mandatory impact report ../impact/T1/impact.md: production 2/2, tests 0/0 indexed, no inference of absence. Guard run includes all named existing direct dependents.

