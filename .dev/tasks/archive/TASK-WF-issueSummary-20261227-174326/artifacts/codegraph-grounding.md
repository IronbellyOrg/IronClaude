# Codegraph grounding

## Run state
index_state: fresh
checked_at: 2026-12-27T17:43:26Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1778
access: none
tokens: graph:unlisted (lookups on the Read and Grep floor)

## Resolved symbols
- `_main`, `_approve`, `KNOWN_ERRORS`: scripts/iterplan.py
- `_time`, `notes`, `check_approved`: scripts/lib/apply.py
- `validate`: scripts/lib/config.py
- `fill`: scripts/lib/planrecord.py
- `api_json`, `api_json_optional`, `issue`, `GhError`: scripts/lib/gh.py
- the prerequisite read: scripts/lib/qareads.py
- `add`, `_check_value`: scripts/lib/rulings.py; `check_card`: scripts/lib/cards.py

## Dependents
- `fill`: planrecord.py, handoffs.py, brief.py.
- `validate`: config.load, used at intake and on the locked team file.

## Pre-check
7 tasks; named symbols read; no unnamed dependent found.
