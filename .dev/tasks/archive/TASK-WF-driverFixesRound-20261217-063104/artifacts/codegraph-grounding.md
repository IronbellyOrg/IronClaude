# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status at 2026-12-17T06:06Z: 0 added, 0 modified, 0 removed since the index; the files named below were read directly with Read and Grep in this session, so no row of the graph is cited without a Read)
- access: mcp
- worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- graph tokens: none

## Resolved symbols

- `tables.read`, `tables.write`, `check_row`, `schema`: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py (read at lines 30 to 105)
- `live.FACT_COLUMNS`, `projection`, `snapshot_projection`, `read`, `previous_projection`, `write`: scripts/lib/live.py
- `selection.load_inputs` (live overlay of board, state, milestone, ongoing, authors), `open_blocker_pairs`, `writer_candidates`, `evidence_logins`: scripts/lib/selection.py
- `assignment.load_inputs` (the shared-scope computation), `excluded_by`, `is_candidate`: scripts/lib/assignment.py (lines 29 to 35, 81 to 82, 373 to 406)
- `plan-facts.tsv` schema: data/tsv-schemas.json (columns key, state, assignees, board_value, milestone, open_blockers, blocker_read, pull_requests, pr_authors, carry, picked_up, evidence)

## Dependents

- `tables.read` is the one TSV reader; every reader of `live/plan-facts.tsv` goes through `selection._read`, `live.previous_projection` or `tables.read`.
- `live.projection`: callers `live.snapshot_projection` and `live.read`.
- `assignment.load_inputs`: one function that builds the assignment inputs; `selection.writer_candidates` is called only by `ruling_context` (scripts/iterplan.py:426).
- `mapcheck.map_13` and `map_14` build the same helper with an empty shared scope and are not changed.

## Pre-check

(filled after the review)
