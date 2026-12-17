# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 6076 files, 0 added, 0 modified, 0 removed since the index)
- access: mcp
- checked_at: 2026-12-17T05:28Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- graph tokens: none

## Resolved symbols

- `writer_candidates`, `writers`, `load_inputs`: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py (read in full by the session)
- `is_candidate`, `fits_light`, `Inputs`: scripts/lib/assignment.py; helper construction shown at scripts/lib/mapcheck.py `map_13`
- `unanswered_drift`, `with_unanswered`, `stale_reason`, `write`, `_digest`: scripts/lib/live.py
- `STUB_FIRST_LINE`, `FILL`: scripts/lib/workers.py lines 40 and 45
- `read_all`, `read_effective`: scripts/lib/rulings.py
- error code rows: SKILL.md lines 133 and 134; data/error-codes.json lines 192 to 205

## Dependents

- `writer_candidates`: one caller, `ruling_context` (scripts/iterplan.py:426).
- `unanswered_drift`: one caller, `_live` (scripts/iterplan.py:1731).
- `stale_reason`: five callers: `_plan_writes`, `_brief`, `_live`, `_approve` (all scripts/iterplan.py) and `check_approved` (scripts/lib/apply.py:60). The message text is only printed, never matched by code; tests that match it are in tests/skills/iteration_plan/test_ongoing_live.py.
- The phrases "no ruling has answered" and "rebuild the map or add a ruling" occur only in SKILL.md (lines 133 and 134), scripts/iterplan.py:1781 (a comment) and scripts/lib/live.py (lines 444 and 456); commands/iteration-plan.md and docs/user-guide/commands.md do not state the old remedy.

## Pre-check

Checked with Read, Grep and codegraph before the reflect call: every file the plan names exists (scripts/lib/selection.py, assignment.py, mapcheck.py, workers.py, live.py, rulings.py, scripts/iterplan.py, SKILL.md, data/error-codes.json, and the tests test_rulings.py, test_assign.py, test_ongoing_live.py, test_brief.py, tests/skills/test_iteration_plan_protocol.py); `FILL` is workers.py:40 and `STUB_FIRST_LINE` workers.py:45; `ruling_context` is iterplan.py:426 and `_live` iterplan.py:1731; `rulings.read_all` is rulings.py:77. One slip found and fixed in the draft: Task 1 named `test_assignment.py`, the file is `test_assign.py`. Dependents of the touched symbols that no task names: none (the five `stale_reason` callers only print its message and are listed in Task 3).
