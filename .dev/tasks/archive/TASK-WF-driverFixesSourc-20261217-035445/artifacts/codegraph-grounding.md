# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 6071 files indexed, 0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-17T03:55:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- access: mcp
- tokens: none

## Resolved symbols

- `DRIVER_OWN_DIRS`, `_compared_files`, `start_wave`, `end_check`, `register_worker`, `reset_wave`, `failed_jobs_stall`: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py` (read from the file).
- `new_status_path`: `scripts/lib/closeout.py`.
- `ruling_context`, `_ruling_add`, `_live`: `scripts/iterplan.py`; `_check_value`, `add`: `scripts/lib/rulings.py`; `writers`, `load_inputs`: `scripts/lib/selection.py`.
- `write`, `previous_projection`, `reads_in_order`, `stale_reason`, `_digest`: `scripts/lib/live.py`.

## Dependents

- `reset_wave` callers (codegraph, call sites confirmed by reading `iterplan.py`): `_prepare` (:923), `_prepare_merge` (:1115), `_pairs` (:1235), `_qa_round` (:1896), all in `scripts/iterplan.py`. The D-2 change therefore also applies to the cards, merge, pairs and review rounds when they are rebuilt.
- `_compared_files` callers: `start_wave` and `end_check` in `workers.py` (D-1).
- `ruling_context` callers: `_ruling_add` (`iterplan.py`) and `test_the_proposals_of_the_map_feed_the_task_merge_ruling_check` (`tests/skills/iteration_plan/test_map.py`), which calls it with the run only: the new parameters must default to nothing.
- `stale_reason` callers: `_live`, `_plan_writes`, `_approve`, `_brief` (`iterplan.py`) and `check_approved` (`scripts/lib/apply.py`): a change to `stale_reason` (D-4) reaches `plan-writes`, `brief`, `approve` and `apply --approved`.

## Pre-check

Checked read-only after the plan was written (Read, Grep, codegraph callers; no new readiness check):

- Every file the seven tasks name exists (`workers.py`, `closeout.py`, `selection.py`, `rulings.py`, `live.py`, `config.py`, `apply.py`, `iterplan.py`, the four test files, the command test).
- Every symbol resolves: `DRIVER_OWN_DIRS`, `reset_wave` and `failed_jobs_stall` in `workers.py`; `ruling_context` in `iterplan.py`; `stale_reason`, `reads_in_order` and `_digest` in `live.py`; `DEFAULT_PUBLISH_SKILL` and `DEFAULT_CLICKUP_SKILL` in `config.py`.
- Every cited line holds the text the task quotes (design page line 833, `SKILL.md` line 163, command lines 34 and 74, user guide line 589).
- Dependents that no task names: `check_approved` in `scripts/lib/apply.py` and the verbs `_approve` and `_brief` call `stale_reason`, so Task 4 changes their refusals too (Task 4 names the whole-folder test run that would show it); `_pairs` and `_qa_round` also call `reset_wave` (Task 2 covers them through the shared function).
- Count: 7 tasks, 0 unresolved names.
