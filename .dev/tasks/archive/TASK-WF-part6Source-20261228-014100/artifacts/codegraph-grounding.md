# Grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-28T01:41:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1774
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1774
- access: mcp

## Resolved symbols

The source names Markdown documents and test files, no code symbol. Places found by a text scan and confirmed by reading:

- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` lines 346, 348, 349, 359, 363, 364, 390
- `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md` lines 29, 191, 214
- `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md` line 126

## Dependents

Tests that pin the old command text (text search): `tests/pr_submit/test_conflict_sync_protocol.py` (`PUSH_LINE`, lines 364, 784), `test_merge_guard_protocol.py` line 804, `test_pr_open_check.py` `READ_BRANCH`, `test_pre_pr_checks.py` lines 383-449, `test_static_grep.py` lines 698, 814, 1188, `tests/skills/test_worker_contract.py` lines 3495-3710.

## Pre-check

Files named by the three tasks exist. `test_allowed_tools_cover_every_program` judges fenced lines of the two references by their first word, or by the program inside `NAME="$(`.
