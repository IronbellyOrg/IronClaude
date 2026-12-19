# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 6085 files, 0 added, 0 modified, 0 removed since the index)
- access: mcp
- checked_at: 2026-12-17T07:35Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2

## Resolved symbols

- `tables.read` (`scripts/lib/tables.py:63`), `tables.schema`, `tables.write`: the schema key `added` is read at `tables.py:74`.
- `selection.load_inputs` (`scripts/lib/selection.py:391`), `selection.pull_authors` (`:347`).
- `live.drift` (`scripts/lib/live.py:137`), `live.previous_projection` (`:411`), `live.write` (`:~371`), `live.snapshot_projection` (`:111`), `live.with_unanswered`, `live.unanswered_drift`.
- `closeout.live_text` (`scripts/lib/closeout.py:378`), `closeout.status_text` (`:408`).
- `iterplan._live` (`scripts/iterplan.py:1731`).
- `docs/designs/sc-iteration-plan.md:77` (DV15).

## Dependents

- `live.drift`: callers `iterplan._live` and `closeout.live_text` only.
- `live_text`: caller `closeout.status_text` only.
- `live.previous_projection`: callers `live.write`, `iterplan._live`, `closeout.live_text`.
- `selection.load_inputs`: callers `assignment.load_inputs`, `writeplan.load_inputs`, `workmap.load_inputs`, `selection.writer_candidates`, `iterplan._select` (read, unchanged signature).

## Pre-check

Every file the four tasks name exists (`tables.py`, `live.py`, `selection.py`, `closeout.py`, `iterplan.py:1731`, `closeout.py:408`, `docs/designs/sc-iteration-plan.md:77`, `test_tables.py`, `test_ongoing_live.py`, `test_select.py`, `test_protocol` file). Every named symbol resolves (`load_inputs`, `drift`, `write`, `previous_projection`, `snapshot_projection`, `with_unanswered`, `unanswered_drift`, `live_text`, `status_text`, `_live`). The listed dependents of `drift` (`_live`, `live_text`) are both named by Task 2. Dependents of `load_inputs` (`assignment`, `writeplan`, `workmap`, `writer_candidates`) are named in the acceptance criteria of Task 2. New names (`tables.lacked`, `live.lacked_columns`, parameter `skip`) are introduced by Tasks 1 and 2. No unnamed dependent found. 0 problems.
