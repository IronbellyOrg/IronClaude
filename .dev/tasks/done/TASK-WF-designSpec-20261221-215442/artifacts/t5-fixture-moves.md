# Task 5: existing tests whose fixture or expectation moves

Written BEFORE any existing fixture was edited. How the list was made: `grep` for the class names "working", "waiting" and "idle" over all of `tests/coord_watch` and `tests/engine` (F4), then a run of every file of both folders after the `changes.py` and `pending.py` edit and before any fixture edit (`/tmp/t5-rg/per-file-after-src.txt`), so each entry below is a test that failed for exactly this reason (a new worker row first seen as "working", "waiting" or "idle" no longer wakes). The rule: a worker row that must wake moves to an exact wake-now name of `CLASSES` (`finished` or `waiting on a person`, both members of `WAKE_NOW_CLASSES`); a row that only sits in a baseline and never wakes is left alone. Every decision-silence assertion, every "one send" assertion and every "no model process" assertion is kept as it is.

Files searched and found to need nothing: `tests/engine/fake_modules.py` (the stand-in passes class strings through verbatim, `_stub_row`, so only the callers' strings move), `tests/coord_watch/test_state.py` (lines 36, 37, 51: stored records, nothing detected), `tests/coord_watch/test_observation.py` (observation and `fold` only), `tests/engine/test_worker.py` (`PYTHONHOME` hits only), `tests/engine/test_workspace.py` (it imports `NEW_ROW` from `test_quiet_tick`, so it moves with that constant).

## tests/engine/test_quiet_tick.py

| Fixture | Old class | New class | Tests that fail before the move |
|---|---|---|---|
| `NEW_ROW` row `orca:d2` (line 46) | working | finished | `test_one_new_row_sends_exactly_one_message_with_the_event_id_in_its_first_line` (217), `test_a_refused_send_is_resent_first_with_the_same_event_id_and_then_accepted_once` (234), `test_an_uncertain_send_is_resent_with_duplicate_possible_true` (250), the process-allowlist test `test_every_process_the_ticks_start_is_the_allowed_send_and_none_is_a_model`; `NEW_ROW` is also used at line 434 and by `tests/engine/test_workspace.py` (lines 558 and 566, and the one-wake test `test_a_workspace_tick_wakes_only_the_project_with_a_coordinator_run`) |
| `ASKING` row `orca:d2` (line 47) | waiting | waiting on a person | no test of this file expects a wake from it (lines 267, 281, 312, 313, 339 assert silence); moved because the plan names it and the other files import the same shape |
| row `orca:d3` in `test_a_seeded_decision_stays_silent_and_a_later_non_decision_row_is_still_announced` (line 321) | working | finished | that test (the decision-silence assertions at lines 324 and 332 stay) |

## tests/engine/test_cli.py

| Fixture | Old class | New class | Tests that fail before the move |
|---|---|---|---|
| `ASKING` row `orca:d2` (line 565), used by the `refused` fixture (line 607) | waiting | waiting on a person | `test_a_refused_send_leaves_send_refused_in_the_watcher_record`, `test_the_text_status_shows_degraded_and_send_refused_on_the_watcher_line` (and `test_the_json_form_of_status_keeps_its_shape`, which uses the same fixture) |

## tests/coord_watch/test_module.py

| Fixture | Old class | New class | Tests |
|---|---|---|---|
| `ASKING` row `orca:d2` (line 42) | waiting | waiting on a person | every test that expects a send from it: lines 164, 178, 189, 217, 236, 248, 258, 294, 322, 338 (silent, not seeded), 520, 555 (the process-spy test; as long as it failed, its spies broke pytest's own tmp-folder clean-up and ended the run with an internal error) |

## tests/coord_watch/test_pending.py and test_send.py

| Fixture | Old class | New class | Tests that fail before the move |
|---|---|---|---|
| `row()` default class (line 40) | working | finished | 26 tests: `test_an_accepted_send_moves_the_baseline_and_counts_up_the_sequence`, `test_a_long_event_is_capped_at_twenty_lines_and_then_says_how_many_more`, `test_state_a_is_on_disk_when_the_send_is_made`, `test_a_refused_send_keeps_the_slot_and_two_in_a_row_give_send_refused`, `test_an_uncertain_send_keeps_the_slot_and_the_resend_says_a_duplicate_is_possible`, `test_an_answer_that_is_neither_accepted_nor_refused_counts_as_uncertain`, `test_an_accepted_resend_delivers_the_old_event_and_the_new_fact_waits_for_the_next_tick`, `test_new_changes_before_a_successful_send_replace_the_slot_and_name_the_old_id`, `test_a_positive_fact_the_new_list_no_longer_holds_stays_until_a_send_carries_it`, `test_when_the_new_list_is_the_old_list_the_slot_stays_exactly_as_written`, `test_a_removal_kept_in_a_combined_event_also_leaves_the_delivered_baseline`, `test_a_removed_row_that_comes_back_is_announced_as_new_after_the_removal_is_delivered`, `test_a_result_change_kept_in_a_combined_event_keeps_its_new_result_in_the_baseline`, `test_a_kept_new_row_keeps_the_announcement_record_of_a_row_that_went_back_into_a_terminal_ask`, `test_at_the_obligation_bound_the_watcher_degrades_and_drops_nothing`, `test_at_the_bound_more_failed_sends_add_no_second_watch_degraded_and_no_recovered`, `test_a_crash_at_any_write_or_send_loses_nothing_and_resends_the_same_event` (6 cases), `test_the_state_file_is_plain_json_with_the_pending_slot_inside`, `test_a_replacement_that_is_itself_sent_uncertain_is_resent_with_the_flag_true`, `test_a_health_change_on_a_tick_that_resends_an_accepted_event_is_not_lost`, `test_a_damaged_pending_slot_ends_as_state_invalid_and_is_not_touched`; `tests/coord_watch/test_send.py::test_a_skipped_send_keeps_the_slot_and_is_not_marked_as_possibly_stored` imports this `row()` and moves with it |

The explicit "waiting" and "idle" rows in `test_pending.py` (lines 152, 596 to 739, 1048, 1145 to 1176) are baseline rows or class changes of rows already in the baseline: they wake through `class_changed`, not through a new row, so they stay.

## tests/coord_watch/test_changes.py

| Fixture or expectation | Old | New | Tests |
|---|---|---|---|
| new row `orca:d2` (line 91) | class working | finished | `test_a_new_row_is_announced_at_once_and_only_the_snapshot_holds_it` |
| new decision row `orca:d2` (lines 109 and 120, the expected `to` dict) | class waiting | waiting on a person | `test_a_new_row_that_is_a_decision_is_only_a_new_row_check_p` |
| `new2` (line 347 and 358) and `new1` (348 and 359) | working and waiting | finished and waiting on a person | `test_changes_are_sorted_by_kind_order_then_row_id` (F4) |
| `decision(i)` helper (line 467) | class waiting | waiting on a person | `test_a_seeded_state_never_bootstraps_again`, `test_non_decision_changes_are_emitted_as_before_beside_a_decision_row` (the other users of the helper only seed or only compare counts) |
| new row `orca:n` in the `first` detection of `test_non_decision_changes_are_emitted_as_before_beside_a_decision_row` (line 587) | class working | finished | same test |
| new row `orca:new` (line 787) | class working | finished | `test_new_row_in_first_tick_after_upgrade_is_announced` (3 cases) |
| expected kind of a pull request opened after its source joined (lines 702, 737, 826): a `pr:` row skips the class rule and is announced as its own kind | `new_row` | `pr_new` | `test_late_source_seeds_silently`, `test_a_source_scanned_complete_at_the_seed_gets_its_marker_at_the_seed`, `test_an_unusable_tick_keeps_every_source_marker` |
| `row()` default class (line 40), used by the immediate-`new_row` tests at lines 84 to 124 | working | kept as "working" | not moved on purpose: the new `pr_new` cases need a default class that is NOT a wake-now class, so the tests above name `cls="finished"` themselves; the first-seed tests (lines 466 to 523), the `unread_ticks` and `stuck_partial` tests (line 259 onwards) and the constants test (line 652, four names) pass unchanged |
