# Codegraph grounding: TASK-WF-buildIncrementI2-20261214-141042

## Run state

- index_state: unresolved (the codegraph status of this checkout, read at 2026-12-14T14:08Z through `codegraph_status`, lists 5682 files, 0 changes since the index, and "187370 references from an interrupted index run": caller and impact edges are incomplete)
- checked_at: 2026-12-14T14:08:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- access: mcp (lookup tools listed), not used for citations
- token: graph:unresolved
- Consequence: every symbol, caller and dependent below was found with Grep, Glob and Read (the permanent floor) and each cited range was read in the file itself.

## Resolved symbols

All paths are under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` unless a test path is given.

- `lib/gh.py`: class `Gh` (validate, _validate_api, read, api_json, graphql, login), `GhError`, `Result`, `SubprocessTransport`; the module refuses every write today (`gh api -X`, `--input`, field flags and GraphQL `mutation` raise E-ITER-REPO-REFUSED).
- `lib/selection.py`: `load_inputs` (builds `board` from keys.tsv and board.tsv), `Inputs`, `latest`, `read_effective` use.
- `lib/mapcheck.py`: `map_2` (the iteration check).
- `lib/qa.py`: `plan_stale`, `run_reads`, `_blocked_by`, `_Reads`.
- `lib/snapshot.py`: `read_blocked_by`, `blocker_repo`.
- `lib/live.py`: `read`, `write`, `stale_reason`, `_digest`, `reads_in_order`, `previous_projection`, `planned_keys`, `approved_value`, `trigger_time`.
- `lib/writeplan.py`: `build`, `story_rows`, `make_row`, `classify`, `piece`, `ORDER`, `SEQUENCE`, `Inputs`, `Plan`.
- `lib/state.py`: `ENDS`, `ends_11`, `_unbuilt`, `has_unbuilt_line`, `UNBUILT_WAVES`, `WAVE_INPUTS`, `plan_hash`, `plan_code`, `lock_holder`, `release_lock`, `receipts`.
- `lib/closeout.py`: `board_counts`, `JOURNAL_COUNT`, `escalations`, `values_for`, `close`.
- `lib/brief.py`: `OPENING`, the brief checker around line 406.
- `iterplan.py`: `register`, `ALL_VERBS`, `NOT_BUILT_WAVE` (`apply` and `ready-check` map to wave 11), `_approve`, `_status`, `_live`, `_plan_writes`, `_brief`.
- `data/tsv-schemas.json`: `apply-plan.tsv` (14 columns), `not_built: ["apply-journal.tsv"]`; `data/release-pieces.json`; `data/error-codes.json` (all of `E-ITER-NOT-APPROVED`, `E-ITER-KIND-NOT-APPROVED`, `E-ITER-WRITE-FAILED`, `E-ITER-WRITE-DRIFT`, `E-ITER-WATCH-NOT-READY` already exist).
- Tests: `tests/skills/iteration_plan/conftest.py` (`FakeGh`, `ok`, `fail`), `snapworld.py` (`World`, `make_run`), `replay_data.py`, `test_release_order.py`, `test_never_overwrite.py`, `test_replay_fixture.py`, `test_live_smoke.py`, `test_untrusted_sites.py`, `test_gh.py`.

## Dependents

- `selection.load_inputs` is called by `iterplan.py` line 1502 (`_select`), `lib/assignment.py` line 374, `lib/workmap.py` line 594 and `lib/writeplan.py` line 530 (`load_inputs`), and by `tests/skills/iteration_plan/test_select.py` line 634.
- `qa.plan_stale` is called by `iterplan.py` lines 1899 (`_qa_round`) and 2130 (`_brief`) and is registered as `state.STOP_REASON[9]`.
- `qa.run_reads` is called by `iterplan.py` line 1913.
- `closeout.board_counts` feeds `closeout.values_for` (line 198) and is tested by `tests/skills/test_iteration_plan_return_contract.py` line 430.
- `state.UNBUILT_WAVES` is read by `lib/closeout.py` (lines 86, 131, 250) and `lib/intake.py` (lines 604, 644); `NOT_BUILT_WAVE` by `iterplan.py` line 322.
- `Gh(` is constructed in `iterplan.py` (lines 591, 681, 726, 746, 953, 1746, 1913) and `lib/closeout.py` line 286.

## Pre-check

Floor (Grep, Glob, Read; index state graph:unresolved). Checked 2026-12-14 against the checkout at HEAD a461ce0bd:

- Every file a task names as existing exists (about 70 paths: the skill's scripts, data, refs, templates, command file, the 25 test files, `CHANGELOG.md`, `docs/user-guide/commands.md`, `docs/designs/sc-iteration-plan.md`). None of the files the plan creates exists yet (`lib/apply.py`, `lib/journal.py`, `lib/readycheck.py`, `test_apply.py`, `test_approved_guard.py`, `test_ready_check.py`).
- Every symbol a task changes or calls resolves: `snapshot.blocker_repo` (line 131), `snapshot.read_blocked_by` (119), `review.refuse_while_blocking` (399), `render.untrusted_title` (58), `render.fenced` (73), `render.drop_controls` (49), `live.planned_keys` (39), `rulings.read_effective` (100), `state.plan_hash` (370), `state.receipts` (531), `state.sha256_file` (214); the config already has the `writes` object (`lib/config.py` line 478) with the two link kinds off.
- Dependents no task names but that a change reaches (named in the task acceptance lines or covered by the whole-folder run in Task 20): `lib/closeout.py` line 250 (status text for an unbuilt wave) and `lib/intake.py` lines 604 and 644 (write and check the unbuilt line, driven by `unbuilt_waves` in `data/vocabulary.json`), `<tests>/test_state.py` line 404 and `<tests>/test_driver.py` line 95 (expect the wave 11 line), the fixtures `normal.md`, `partial.md` and `early_stop.md` of `tests/skills/test_iteration_plan_return_contract.py`.
- Count: 20 tasks, 7 phases, 0 unresolved names.
