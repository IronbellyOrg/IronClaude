# Task 3: red-green record

All runs from `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2` with `PYTHONDONTWRITEBYTECODE=1`. Runner script (temporary, outside the checkout): `/tmp/t3-rg/run.sh`, with the mutation script `/tmp/t3-rg/mutate.py`; full log `/tmp/t3-rg/log.txt`. Command of every run:

`uv run pytest -p no:cacheprovider tests/engine/test_quiet_tick.py tests/coord_watch/test_observation.py -k '<the new tests>' -q`

The new tests (names kept from the plan; the extra ones are listed at the end):

- `test_host_shape_seeds_through_run_tick` in `tests/engine/test_quiet_tick.py`
- `test_retired_exemption_preserves_blockers` in `tests/engine/test_quiet_tick.py` (7 cases)
- `test_a_waived_row_compares_normally` in `tests/coord_watch/test_observation.py`
- the dry-seed helper `tests/coord_watch/dry_seed.py`, run by `test_the_dry_seed_of_a_host_shaped_latest_json_ends_seeded`

## Run A: before the change (observation.py temporarily replaced by `git show HEAD:src/superclaude/cli/coord_watch/observation.py`)

Exit code 1. Key line: `9 failed, 10 passed, 141 deselected`. The failures:

- `tests/engine/test_quiet_tick.py::test_host_shape_seeds_through_run_tick` (the tick ends `degraded` `not_seeded`, 9 rows unread)
- `tests/coord_watch/test_observation.py::test_a_waived_row_compares_normally` (no `waived` field)
- `tests/coord_watch/test_observation.py::test_a_waived_row_is_read_waived_and_not_cleaned`
- `tests/coord_watch/test_observation.py::test_the_dry_seed_of_a_host_shaped_latest_json_ends_seeded` (dry seed ends not seeded)
- `tests/coord_watch/test_observation.py::test_the_local_blocker_texts_equal_the_sweeps_constants` (no `KEPT_REFUSED_PREFIX`)
- `tests/coord_watch/test_observation.py::test_a_blocking_reason_keeps_an_ended_row_unread` (4 cases, no `waived` field)

The 10 that pass before the change pin behaviour that already exists in HEAD (every blocker already blocks, because nothing is waived yet); they are shown red under a temporary mutation in run B.

## Run B: temporary mutations of the new observation.py (the file restored afterwards)

Mutations (applied by `/tmp/t3-rg/mutate.py` to a copy of the new file):

- M1: after `_unread_rows` returns, `unread = set()` (every row of the scan is read, so no blocker holds a row back).
- M2: `gap = False and any(...)` (a worker-list or ask-transcript gap no longer makes the observation incomplete).
- M3: `_ended` no longer requires a worker list read without a gap.

Exit code 1. Key line: `14 failed, 5 passed, 141 deselected`. The failures:

- `test_retired_exemption_preserves_blockers[outside-root]`, `[kept-copy-refused]`, `[show-cap]`, `[time-budget]`, `[ask-transcript-scan-cap]`, `[transcript-source]`, `[worker-list-gap]` (all 7 cases)
- `test_without_a_read_worker_list_nothing_is_proved_ended`
- `test_a_transcript_gap_keeps_an_ended_transcript_row_unread`
- `test_a_blocking_reason_keeps_an_ended_row_unread` (4 cases)
- `test_the_dry_seed_of_the_same_shape_with_a_worker_list_gap_is_not_seeded`

The 5 that pass under the mutation are the tests of the waiver itself (`test_host_shape_seeds_through_run_tick`, `test_a_waived_row_is_read_waived_and_not_cleaned`, `test_a_waived_row_compares_normally`, the dry-seed seeded test, the constants pin): the mutations only remove blockers, so these cannot go red.

## Run C: after reverting every mutation

`cmp` of `observation.py` with the saved new version: `RESTORED_IDENTICAL`. Exit code 0. Key line: `19 passed, 141 deselected`.

## After formatting and lint

`uv run ruff format` changed layout only (3 files); the suites were run again afterwards:

- `uv run pytest -p no:cacheprovider tests/coord_watch -q`: exit 0, `321 passed`
- `uv run pytest -p no:cacheprovider tests/engine/test_quiet_tick.py -q`: exit 0, `25 passed` (includes `test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy`)
- `uv run pytest -p no:cacheprovider tests/sweep/test_watch_contract.py -q`: exit 0, `54 passed`
- `uv run pytest -p no:cacheprovider tests/engine -q`: exit 0, `576 passed`

Extra tests beyond the three the plan names (all in the runs above): `test_a_waived_row_is_read_waived_and_not_cleaned`, `test_without_a_read_worker_list_nothing_is_proved_ended`, `test_a_blocking_reason_keeps_an_ended_row_unread`, `test_a_transcript_gap_keeps_an_ended_transcript_row_unread`, `test_the_local_blocker_texts_equal_the_sweeps_constants`, `test_the_dry_seed_of_a_host_shaped_latest_json_ends_seeded`, `test_the_dry_seed_of_the_same_shape_with_a_worker_list_gap_is_not_seeded`.
