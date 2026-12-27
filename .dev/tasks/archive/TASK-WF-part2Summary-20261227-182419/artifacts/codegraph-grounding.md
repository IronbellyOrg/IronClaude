# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-27T18:24Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1777
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1777
- access mode: codegraph_status over MCP; ranges read with sed and grep

## Resolved symbols

`group_text` (build_shortlist.py:85), `build_input` (estimate_filter.py:352), `_place_block` (estimate_lookup.py:1316), `_retry_after` and `request` (clickup_claim.py:97, 104), `extract_checkout` (eval_allowed_files.py:981), `copy_issue_dir` and `cmd_pending` (orca_worktree.py:463, 1877).

## Dependents

- `_place_block`: inside estimate_lookup.py only.
- `extract_checkout`: one call at eval_allowed_files.py:1269; test at tests/skills/test_allowed_files_eval.py:1562.
- `cmd_pending`: the `pending` subcommand, called by coordinator step H7.

## Pre-check

Named files and lines exist. Tasks checked: 6, problems: 0.
