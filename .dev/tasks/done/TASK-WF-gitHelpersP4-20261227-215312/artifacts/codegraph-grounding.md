## Run state

- index_state: not used for lookups (status reported pending sync; graph:stale)
- checked_at: 2026-12-27T21:53Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1782
- access: mcp; lookups done with Grep and Read

## Resolved symbols

- `vcs.main`, `VERBS`: src/superclaude/skills/sc-git-protocol/scripts/vcs.py:753
- `GitRunner.run`, `private_index`, `_snapshot`, `_outside`, `_check_boundary`, q0-head read: src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:902, 924, 2108, 2129, 1695, 2658
- `_status_fields`: src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py:176
- `_parse_ledger`, `validate`, `archive`: src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:181
- `read_ledger`: src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:524

## Dependents

- `GitRunner`: vcs.py, vcs_submodules.py, tests/vcs (test_helper_readonly.py:120 pins the 10 second default)
- `archive_workspace.py`: loaded by unattended_report.py and tests/vcs/test_eligibility.py
- ledger patterns: vcs_plan.py copies, src/superclaude/contracts/progress.py, tests/test_progress.py
