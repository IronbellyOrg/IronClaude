# Codegraph grounding

## Run state

index_state: fresh
checked_at: 2026-12-27T11:34:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775
access: mcp
note: the index holds no shell files, so the guard script was read with Read, Grep and git grep.

## Resolved symbols

- `ll_quoted_sep`: src/superclaude/hooks/scripts/launch-level-guard.sh:282
- `${w##*/}`: same file, lines 593, 778, 798
- `GUARD_VERSION_LINE`: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022
- version line: launch-level-guard.sh:10 and the plugin copy

## Dependents

- `ll_quoted_sep` has one call site, `ll_forceadd_scan` (line 328), plus the same two lines in the plugin copy.
- Version pins: tests/hooks/test_launch_level_guard.py (291, 5064, 5067), tests/skills/test_issue_orca_worktree.py (1491, 2312 to 2356, 2514).
- Line numbers of the script are listed in docs/testing/release/a6-baseline.md.

## Pre-check

Files and symbols named by the three tasks exist at c01e799b6a. No dependent of the touched symbols was found that no task names.
