# Task 4: red-green record

All runs from `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2` with `PYTHONDONTWRITEBYTECODE=1` and `-p no:cacheprovider`. Raw logs: `/tmp/t4-rg/run-a.txt` (before), `/tmp/t4-rg/run-b.txt` (after), `/tmp/t4-rg/run-mut.txt` (mutations); mutation scripts `/tmp/t4-rg/mutate.py` and `/tmp/t4-rg/run.sh`.

Command of the before and after runs (the `-k` list names every new test):

`uv run pytest -p no:cacheprovider tests/coord_watch/test_changes.py tests/coord_watch/test_state.py tests/coord_watch/test_observation.py -k "<new tests>" -q`

New tests:

- `tests/coord_watch/test_changes.py`: `test_late_source_seeds_silently`, `test_source_failure_does_not_block_seed`, `test_a_source_scanned_complete_at_the_seed_gets_its_marker_at_the_seed`, `test_a_partial_read_of_a_source_never_makes_its_rows_gone` (partial-read case, with the complete-read control), `test_a_worker_row_needs_the_workers_scan_complete_to_be_gone_even_if_pr_is_complete`, `test_new_row_in_first_tick_after_upgrade_is_announced` (3 cases: a baseline of workers, an empty old baseline, a stored baseline that holds only workers), `test_the_pr_and_inbox_sources_of_an_old_file_still_join_silently`, `test_an_unusable_tick_keeps_every_source_marker` (`_health_only` keeps every marker), `test_an_incomplete_seed_attempt_keeps_the_markers_it_was_given`.
- `tests/coord_watch/test_state.py`: `test_a_state_with_sources_round_trips`, `test_a_state_without_sources_round_trips_as_the_empty_mapping`, `test_an_old_file_without_the_key_is_valid_and_gets_only_the_workers_marker`, `test_an_old_file_that_was_never_seeded_gets_no_marker`, `test_a_file_saved_with_empty_sources_is_current_and_is_not_given_a_marker`, `test_a_wrong_typed_sources_is_invalid_and_the_file_is_untouched` (6 cases), `test_the_detector_part_carries_the_sources`.
- `tests/coord_watch/test_observation.py`: `test_observe_names_the_sources_scanned_complete`, `test_an_incomplete_workers_scan_leaves_workers_out_of_the_scanned_sources`.

## Run A: before the change (no `sources` field, no `scanned` field)

Exit code 1. Key line: `25 failed, 205 deselected`. Every new test fails (a `TypeError` for the unknown `sources` / `scanned` keyword, an `AttributeError` for `scanned_sources`, or `load` returning `ok` for a wrong-typed `sources`). The failing test ids are in `/tmp/t4-rg/run-a.txt`. (One test, `test_a_worker_row_needs_the_workers_scan_complete_to_be_gone_even_if_pr_is_complete`, was then corrected to pass `scanned={"pr"}` instead of a contradictory `WITH_PR` set; it fails before the change for the same `TypeError`.)

## Run B: after the change

First run after the change (saved log `/tmp/t4-rg/run-b.txt`): exit code 1, key line `1 failed, 24 passed, 205 deselected`; the one failure was `test_a_worker_row_needs_the_workers_scan_complete_to_be_gone_even_if_pr_is_complete`, a test mistake that was then corrected.

Run B2, all new tests after the correction (saved log `./artifacts/t4-run-b2.txt`, from the checkout with `uv run pytest -p no:cacheprovider` over the 18 new test functions of the three files by node id): exit code 0, key line `25 passed in 1.79s` (the parametrized upgrade cases make 25 test items).

## Run C: temporary mutations of `changes.py` (file restored after each; `cmp` printed `RESTORED_IDENTICAL`)

Command per mutation: `uv run pytest -p no:cacheprovider tests/coord_watch/test_changes.py -k "<the new changes tests>" -q`; each exits 1.

- M1, `_health_only` no longer passes `sources`: `1 failed` = `test_an_unusable_tick_keeps_every_source_marker`.
- M2, `row_gone` needs only `obs.complete` instead of the row's own source: `1 failed` = `test_a_partial_read_of_a_source_never_makes_its_rows_gone`.
- M3, the late-join branch disabled (a new row of an unmarked source is announced): `3 failed` = `test_late_source_seeds_silently`, `test_source_failure_does_not_block_seed`, `test_the_pr_and_inbox_sources_of_an_old_file_still_join_silently`.
- M4, a seeded state without a `workers` marker is not read as having it: `3 failed` = the three cases of `test_new_row_in_first_tick_after_upgrade_is_announced`.
- M5, the seed sets only the `workers` marker: `1 failed` = `test_a_source_scanned_complete_at_the_seed_gets_its_marker_at_the_seed`.

## After formatting and lint

`uv run ruff format` (6 touched files) then `uv run ruff check` and `uv run ruff format --check` on them: exit 0 each. Suites run afterwards:

- `uv run pytest -p no:cacheprovider tests/coord_watch -q`: exit 0, `346 passed` (321 before this task plus 25 new; no existing test edited)
- `uv run pytest -p no:cacheprovider tests/engine/test_quiet_tick.py -q`: exit 0, `25 passed` (includes `test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy`)
- `uv run pytest -p no:cacheprovider tests/engine tests/sweep -q`: exit 0, `2012 passed`
