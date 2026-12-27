## Run state

index_state: stale
checked_at: 2026-12-27T06:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775
access: mcp
graph:stale (the status call reported pending files and could not measure changes); Grep, Glob and Read are used for every lookup. The guard is a shell script, which the index does not cover.

## Resolved symbols

- `src/superclaude/hooks/scripts/launch-level-guard.sh`: version line 10; rule H3 case block lines 798 to 809; class precedence line 958; UNKNOWN deny line 976.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: `GUARD_VERSION_LINE` line 1022, used at lines 1169 to 1170.
- `plugins/superclaude/hooks/scripts/launch-level-guard.sh`: byte copy today.

## Dependents

- Version pins: `tests/hooks/test_launch_level_guard.py` lines 291 and 4960 to 4968; `tests/skills/test_issue_orca_worktree.py` lines 1491, 2314 to 2350, 2508.
- Callers of `gh auth status` through a shell: `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh` lines 11 and 41, and skill text in sc-release, sc-release-prep, sc-release-pipeline, sc-closeout, sc-issue and sc-auggie-review.
- `gh auth refresh` is printed as advice by `issue_prepare.py` line 284 and `refs/prepare.md`; a governed session cannot run it after this change.

## Pre-check

Three tasks; every named file exists (checked by search and read at commit 08d760979c). Plugin copy of `orca_worktree.py`: none exists.
