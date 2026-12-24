# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-24T19:13Z (0 added, 0 modified, 0 removed)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1741
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1741
- access mode: MCP tools
- tokens: none

## Resolved symbols

- `PATTERNS`, `_COMPILED`, `kinds_found`, `main` in `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` (lines 21, 33, 36, 40).
- `_scan_kinds` in `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py` (line 52).
- `find_scan_script`, `check_secrets` in `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` (lines 292, 311; shell, read with Read).
- Test section `comment_scan.py` in `tests/skills/test_issue_post_guards.py` (line 323).

## Dependents

- `kinds_found`: graph lists one caller, `main`. Found by Grep and Read besides it: `_scan_kinds` (loads the sibling file by path and calls it), and `jev_trial.py` on branch ironbelly/issue-1728 (imports it; lines 45, 183, 245, 956), not on this branch.
- Command line output: `record.sh` `check_secrets`, and the create mode step in `src/superclaude/skills/sc-issue-protocol/refs/create.md` (line 131).
- `PATTERNS` / `_COMPILED`: used inside the file, and `_COMPILED` is replaced by one test.

## Pre-check

- 4 tasks: every named repository file exists; symbols and dependents resolve. One dependent no task names: the create mode step in refs/create.md (line 131), which only reads the command output line that does not change.
- Re-checked for this package: one more named symbol, `index_line` in `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py` (line 142), resolves. 4 tasks, 0 missing files.
