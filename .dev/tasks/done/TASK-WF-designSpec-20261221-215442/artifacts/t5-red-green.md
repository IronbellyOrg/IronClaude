# Task 5: red-green record

All runs from `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2` with `PYTHONDONTWRITEBYTECODE=1` and `-p no:cacheprovider`. Logs sit beside this file: `t5-run-a-before.txt` (before), `t5-run-b2-after.txt` (after), `t5-run-mutations.txt` (mutations), `t5-run-final.txt` (the final wide run), and the two mutation scripts `t5-mutate.sh.txt` and `t5-mutate2.sh.txt` (they were run from `/tmp/t5-rg/mutate.sh` and `mutate2.sh`; M4 and M8 of the first script matched nothing or the wrong text and were redone in the second).

Command of the before and after runs (the `-k` text names every new test; the full text is in `/tmp/t5-rg/k.txt`):

`uv run pytest -p no:cacheprovider tests/coord_watch/test_changes.py tests/coord_watch/test_pending.py -k "<new tests>" -q`

New tests (23 test items):

- `tests/coord_watch/test_changes.py`: `test_startup_actionable_transitions` (3 cases, one per wake-now class), `test_the_wake_now_names_are_exact_class_names_of_the_sweep`, `test_unknown_599_600_and_restart`, `test_held_at_and_joined_at_are_not_watched_fields`, `test_working_then_idle_silent`, `test_a_person_session_row_joins_silently_too`, `test_held_row_entering_terminal_ask_stays_frozen`, `test_grace_vanish_and_quiet_seed`, `test_a_held_row_that_moves_to_another_class_is_promoted_silently`, `test_the_new_kinds_are_in_kind_order_as_urgent_kinds`, `test_pr_and_inbox_rows_skip_the_class_rule`, `test_held_record_survives_an_accepted_wake`, `test_hold_written_in_the_same_tick_as_an_accepted_wake`, `test_hold_written_while_a_send_slot_retries`, `test_accepted_resend_keeps_held_and_late_join_records`, `test_accepted_resend_does_not_resurrect_a_delivered_row_gone` (2 cases: `row_gone` and `pr_gone`), `test_the_carry_over_takes_only_hold_and_join_records`.
- `tests/coord_watch/test_pending.py`: `test_the_new_kinds_are_obligations_like_new_row_and_row_gone`, `test_a_pr_new_in_a_rebuilt_slot_is_not_dropped` (the retry-rebuild case for `pr_new`, H1), `test_a_pr_gone_kept_in_a_combined_event_removes_the_row_from_the_snapshot`.

## Run A: before the change (`changes.py` and `pending.py` as Task 4 left them)

Exit code 1. Key line: `20 failed, 3 passed, 105 deselected`. The 20 failures are: no `GRACE_S` or `WAKE_NOW_CLASSES`, a new "working" row announced at once, no `held_at`, a `pr:` row announced as `new_row`, no `pr_new` in `KIND_ORDER` or `OBLIGATION_KINDS`, `_accept()` without a `carry` argument.

The 3 that passed before the change describe behaviour that already holds or that only a later piece breaks, so they are shown to fail under a temporary mutation (Run C): `test_held_at_and_joined_at_are_not_watched_fields` (M1) and both cases of `test_accepted_resend_does_not_resurrect_a_delivered_row_gone` (M2 for both, M3 for the `pr_gone` case).

## Run B: after the change

First run after the change: exit code 1, `1 failed, 22 passed`; the failure was `test_working_then_idle_silent`, a mistake in the test (its later observations left out two of the three rows, so they became gone). The test was corrected to keep all three rows.

Run B2, all 23 new test items after the correction (`t5-run-b2-after.txt`): exit code 0, key line `23 passed, 105 deselected in 1.70s`.

## Run C: temporary mutations (every source file restored after each; `cmp` printed `RESTORED_IDENTICAL` for `changes.py`, `pending.py` and `observation.py` each time)

Command per mutation: the new tests of the row, `uv run pytest -p no:cacheprovider tests/coord_watch/test_changes.py tests/coord_watch/test_pending.py -k "<those tests>" -q`. Every one exits 1.

- M1, `held_at` added to `FINGERPRINT_FIELDS` in `observation.py`: `1 failed` = `test_held_at_and_joined_at_are_not_watched_fields`.
- M2, the carry-over no longer leaves out a row removed by a delivered gone kind: `2 failed` = both cases of `test_accepted_resend_does_not_resurrect_a_delivered_row_gone`.
- M3, `GONE_KINDS` without `pr_gone`: `2 failed` = the `pr_gone` case of the same test and `test_a_pr_gone_kept_in_a_combined_event_removes_the_row_from_the_snapshot`.
- M4, the resend is accepted with a plain `_accept(s, slot)` (no carry-over): `2 failed` = `test_hold_written_while_a_send_slot_retries`, `test_accepted_resend_keeps_held_and_late_join_records`.
- M5, the held record written to the baseline only, not to the snapshot: `2 failed` = `test_unknown_599_600_and_restart`, `test_hold_written_in_the_same_tick_as_an_accepted_wake`.
- M6, `GRACE_S = 599`: `3 failed` = `test_the_wake_now_names_are_exact_class_names_of_the_sweep`, `test_unknown_599_600_and_restart`, `test_held_row_entering_terminal_ask_stays_frozen`.
- M7, `GRACE_S = 601`: `3 failed` = `test_the_wake_now_names_are_exact_class_names_of_the_sweep`, `test_unknown_599_600_and_restart`, `test_held_record_survives_an_accepted_wake`.
- M8 (second script), the terminal-ask guard does not cover a held row, so the held branch decides first (F12): `1 failed` = `test_held_row_entering_terminal_ask_stays_frozen`. (The first M8 text removed the guard for every row and was too weak: the test only looked at the last tick of the ask. The test now checks every tick of the ask, and the new M8 fails it.)
- M9, a `pr:` row goes through the class rule: `1 failed` = `test_pr_and_inbox_rows_skip_the_class_rule`.
- M10, the late-join record carries no `joined_at`: `2 failed` = `test_pr_and_inbox_rows_skip_the_class_rule`, `test_accepted_resend_keeps_held_and_late_join_records`.
- M11, a held row that vanishes is not dropped silently: `1 failed` = `test_grace_vanish_and_quiet_seed`.
- M12, `pr_new` missing from `OBLIGATION_KINDS`: `2 failed` = `test_the_new_kinds_are_obligations_like_new_row_and_row_gone`, `test_a_pr_new_in_a_rebuilt_slot_is_not_dropped`.
- M13, a still-unknown held row never announces at the grace limit: `1 failed` = `test_unknown_599_600_and_restart`.
- M14, a held row that moves to another class announces instead of promoting silently: `1 failed` = `test_a_held_row_that_moves_to_another_class_is_promoted_silently`.

## Lint, format and the suites after the change

- `uv run ruff check` and `uv run ruff format --check` on the 7 Python files touched by this task (`changes.py`, `pending.py`, `test_changes.py`, `test_pending.py`, `test_quiet_tick.py`, `test_cli.py`, `test_module.py`): exit 0 each.
- `uv run pytest -p no:cacheprovider tests/coord_watch tests/engine -q`: exit 0, `945 passed in 86.22s` (`t5-run-final.txt`). Before this task's fixture moves the same folders failed in 26 + 11 + 5 + 2 + 1 + 1 + (the ASKING users of `test_module.py`) tests, all listed in `t5-fixture-moves.md`.
- `uv run pytest -p no:cacheprovider tests/sweep -q`: exit 0, `1436 passed`.
