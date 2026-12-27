# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-27T16:19Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1777
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1777
- access mode: codegraph_status over MCP; symbol ranges then read with sed and grep

## Resolved symbols

Under `src/superclaude/skills/sc-issue-protocol/scripts/`.

- `fetch_candidates.py`: `read_issues`, `write_parts`, `main` (line 180)
- `issue_prepare.py`: `write_out` (1479), `main` (call at 1527)
- `estimate_lookup.py`: `_TOKEN` (304), `parse_piece` (360), `parse_breakdown` (392), `_piece_line`, `_COMPLEXITY_LINE` (712)
- `orca_worktree.py`: `_l2_write_exclude_baseline` (1638), `_l2_with_baseline` (1679), `install_l2` (1687), `l2_status` (1231), `check_enforcement` (2093, call at 2122)

## Dependents

- `install_l2` and `l2_status`: no caller in `src/` outside `orca_worktree.py` (grep); tests `tests/skills/test_issue_l2_install.py`, `tests/hooks/test_launch_level_pre_push.py`
- `write_out`: one caller, `issue_prepare.main`
- `parse_piece`: called through `parse_breakdown` and `validate_breakdown_file`
- `fetch_candidates.main`: run by the create lookup worker (`refs/create.md` line 22); tests load it by path

## Pre-check

Run after the plan was written: every named file exists and every named line was read with grep or sed in this run. No unlisted dependent found for the touched symbols. Tasks checked: 5, problems: 0.
