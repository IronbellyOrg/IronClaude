# Codegraph grounding

## Run state
index_state: fresh
checked_at: 2026-12-27T16:03:54Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1778
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1778
access: none
tokens: graph:unlisted (only codegraph_status and the seven-tool names are partly usable; lookups used the Read and Grep floor)

## Resolved symbols
- `read_handoff`, `clean_title`, `previous_from_plan`: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py (read)
- `_derive`, `_texts`, `Record`, `_create_all`, `_settle_all`, `_finish_apply`, `build_parser`, `main`: scripts/iterclick.py (read)
- `make_stub`, `read_text_file`, `render`, `name_items`: scripts/lib/items.py (read)
- `build`: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py (read)

## Dependents
- `read_handoff`, `previous_from_plan`: called by `_previous` in iterclick.py.
- `make_stub`: called by `_texts`.
- `Record`: built in `_apply_locked`; used by `_create_all`, `_settle_all`, `_finish_apply`.
- `title` of a previous story: read by `review` in scripts/lib/rollover.py, empty string accepted.

## Pre-check
7 tasks; named files read; symbols above resolve; no unnamed dependent found by reading the callers in iterclick.py.
