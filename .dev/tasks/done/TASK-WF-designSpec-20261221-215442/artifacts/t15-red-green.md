# Task 15: red and green runs of the runbook assertions

All runs: `cd /home/coder/workspaces/worktrees/IronClaude/issue-1347-2`, `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`.
Full output of each run is in the file named beside it (same folder).

## New tests (all in `tests/engine/test_runbook.py`, after the Task 14 tests)

- `test_each_cutover_gate_and_the_x006_answer_has_exactly_one_row`
- `test_the_lc4_row_holds_a_date_and_the_word_reported_and_claims_no_observation`
- `test_the_lc8_row_is_reported_by_the_coordinator_and_replaces_the_not_run_row`
- `test_the_lc9_row_is_not_run_and_holds_its_pass_condition`
- `test_the_q_d1_row_says_a_new_row_in_a_terminal_ask_stays_frozen_for_the_relay`
- `test_the_stage_two_line_form_row_names_whether_asks_runs`
- `test_the_pull_request_limit_row_records_an_exact_limit_result_as_unscanned`
- `test_the_d1_and_chat_check_rows_are_not_run_and_d1_names_a_read_only_sequence`
- `test_every_cutover_row_says_its_date_its_source_and_its_status`
- `test_the_runbook_names_the_proof_commands_and_who_performs_the_host_steps`
- `test_a_dated_row_says_what_its_record_covers_not_a_whole_day`

## Red run (new tests added, runbook not yet edited)

Command: `uv run pytest tests/engine/test_runbook.py -q -p no:cacheprovider`
Exit code: 1. Key line: `11 failed, 14 passed` (the 14 are the Task 1-14 tests, all still passing).
The 11 failures are exactly the 11 new tests above. Output: `t15-run-red.txt`.

## Green run (runbook edited)

Same command. Exit code: 0. Key line: `25 passed in 0.51s`. Output: `t15-run-green.txt`.
(One earlier green attempt failed on one assertion of mine: the test looked for `100+ new_row` while the row writes
`100+ \`new_row\` lines`; the test string was corrected, the runbook was not changed for it.)

## Wider run

`uv run pytest tests/engine tests/docs tests/skills/test_worker_contract.py -q -p no:cacheprovider`
Exit code 0: `2415 passed, 3 skipped in 108.53s`. Output: `t15-run-wide.txt`.

## Lint

`uv run ruff check tests/engine/test_runbook.py`: All checks passed. `uv run ruff format --check tests/engine/test_runbook.py`: 1 file already formatted.

## Fix pass after the first review (raw log: `./artifacts/t15-run-fixpass.txt`; the D-1 output: `./artifacts/t15-d1-output.txt`)

- D-1: the host files exist (state file `watch.json` and the cron-origin `latest.json`), so the three read-only commands of the entry were run on 2026-12-22 at 01:36Z; the D-1 row now records the date, the source (that run), the files read and the output; its test no longer asserts "Not run" but the recorded run.
- The entry's prose now says the second command prints `observed_at` and `scope`, that the first seed reads no baseline (later ticks compare), and that the sequence needs bash and a resolved path.
- Red runs under mutation of the runbook (each restored, `cmp` printed `RESTORED_IDENTICAL`): the D-1 row put back to "Not run" gives `1 failed, 25 passed` (`test_the_d1_row_records_its_read_only_run_and_the_chat_check_is_not_run`); "The first command below shows" put back gives `1 failed, 25 passed` (`test_the_d1_entry_describes_the_commands_and_the_seed_as_the_code_does`).
- Green: `uv run pytest tests/engine/test_runbook.py -q`: `26 passed`.
- The final whole-change gate as the task writes it: `uv run pytest tests/coord_watch tests/engine tests/sweep tests/skills/test_worker_contract.py -q`: `4158 passed in 122.66s`; `make lint`: exit 0; `make verify-sync`: exit 0 ("All components in sync").
