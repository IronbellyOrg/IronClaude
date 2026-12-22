# Task 12 red-green record: the coordinator inbox source (built branch)

All runs from `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2` with `PYTHONDONTWRITEBYTECODE=1` and
`-p no:cacheprovider`. Raw output beside this file: `t12-run-red.txt` (before), `t12-run-green.txt` (wide run after),
`t12-run-mutations.txt` (all mutation runs; scripts `t12-mutate.sh.txt`, `t12-mutate12.sh.txt`, `t12-mutate2.sh.txt`,
`t12-mutate3.sh.txt`, originals in `/tmp/t12-rg/`), `t12-run-final.txt` (lint and wide runs). Branch chosen: BUILT
(`t12-peek-scope.md`). No real Orca or gh process was started: the unit tests replace `subprocess.run` with a recording fake
that models a mailbox (a consuming `check` empties it, a `--peek` does not); two `integration` tests run a fake `fake-orca`
shell script named by `ORCA_CLI_COMMAND` and a real `git` in a temporary folder.

## What changed

- `src/superclaude/cli/sweep/inbox_source.py` (new): `read(ctx, budget)` finds the coordinator Run with
  `coord_watch.target.find_coordinator_run` (the `COORD-<RepoName>` Run, imported inside the function because `target` imports the
  ask relay), peeks its mailbox once and returns the messages and one `SourceCoverage` named `orca inbox`; `inbox_peek_argv(run)`
  (the one list literal, `["orchestration", "check", "--peek", "--run", run, "--json"]`); `parse`; `EXCLUDED_SENDERS =
  {"coord-watch", "ask-relay"}`; a one-line body per message (the subject, else the first non-empty body line, cut to 120).
- `src/superclaude/cli/engine/allowlist.py`: `ORCA_INBOX_PEEK` (one template; `--ack` refused in any position), `RUN_ID`,
  `check_inbox_peek`.
- `src/superclaude/cli/sweep/probes.py`: `inbox_peek(argv, timeout)` (`check_inbox_peek(argv)`, then the one `subprocess.run`),
  `InboxCallFailed`. The argv is built in `inbox_source.py`, because `probes.py` may hold no Orca verb string
  (`test_probes_source_holds_no_write_verb_even_as_a_string` is unchanged and passes).
- `src/superclaude/cli/sweep/module.py`: `gather` adds the source row and the messages; `SPEC.allowlist.orca` is now
  `(*probes.ALLOWED_ORCA, *ORCA_INBOX_PEEK.templates)` (the sweep's own twelve templates are not widened, `ALLOWED_ORCA` still has 12).
- `src/superclaude/cli/sweep/models.py`, `classify.py`, `report.py`: `InboxMessage`, `INBOX_ROW_CLASS`, `INBOX_ROW_RULE`,
  `SweepInput.inbox`, `SweepResult.inbox`, `report.inbox_row`, rows `inbox:<message id>` appended to `to_json` `rows`.
- `src/superclaude/cli/coord_watch/changes.py`: an `inbox:` row is add-only. When it is absent and the inbox source was scanned
  complete in that observation, its record is dropped from the baseline and the snapshot with no candidate and no change; a
  failed or partial read of the source keeps it. `observation.py` needed no edit (Tasks 4 and 5 gave `INBOX_SOURCE`, `source_of`
  and the scanned-source rule); `inbox_new` was already in `KIND_ORDER` and `OBLIGATION_KINDS` (not added again).
- Tests: new `tests/sweep/test_inbox_source.py` (47 items), new `tests/engine/test_allowlist_inbox.py` (23 items), 6 new tests in
  `tests/coord_watch/test_changes.py`, 6 new items in `tests/engine/test_callsite_static.py` (4 tests, one with 3 parameters).
  Three existing pins were edited because they assert what this task changes (the sweep spec's Orca family was
  `is probes.ALLOWED_ORCA`; it is now those twelve templates plus the one peek): `tests/engine/test_allowlist_sweep.py`
  (`test_the_sweep_spec_names_the_probes_objects_themselves`), `tests/engine/test_registry_modules.py`
  (`test_the_sweep_spec_values`), `tests/sweep/test_module_stages.py`
  (`test_the_spec_names_the_sweep_with_the_same_policy_objects`). Each now asserts equality with
  `(*probes.ALLOWED_ORCA, *ORCA_INBOX_PEEK.templates)`; `ALLOWED_ORCA` still has 12 entries and `ALLOWED_GIT` 4.

## Run A: before the change

Existing code before the `changes.py` edit; the source, policy and probes already existed when the first full run was made
(see the note under the table), so the rows of the source are shown red by mutation (Run C).

| Command | Exit | Key line |
|---|---|---|
| `uv run pytest -p no:cacheprovider tests/coord_watch/test_changes.py -q -k inbox` (before the `changes.py` edit; `t12-run-red.txt`) | 1 | `2 failed, 6 passed`: `test_an_acknowledged_inbox_message_is_never_a_change` (a `gone:inbox:m1` candidate appears, so the message would be reported `row_gone` after the hysteresis) and `test_an_acknowledged_inbox_message_leaves_no_trace_in_the_snapshot` |
| `uv run pytest -p no:cacheprovider tests/sweep tests/coord_watch tests/engine -q` after the source, policy and module were in place and before the three pins were edited | 1 | `4 failed, 2494 passed`: the three pins named above (`orca is probes.ALLOWED_ORCA`) and `test_probes_source_holds_no_write_verb_even_as_a_string` (the argv literal with the word `check` was in `probes.py`; fixed by building the argv in `inbox_source.py` and leaving that test unchanged) |

Note on order: the source module, the policy and the probes function were written before the tests (the tests need them to
import), so for those the failing run is the mutation of Run C, not an import error. The tests of `changes.py`, the one behaviour
that was missing before this task, were run red first.

## Run B: after the change

| Command | Exit | Result |
|---|---|---|
| `uv run pytest -p no:cacheprovider tests/sweep/test_inbox_source.py tests/engine/test_allowlist_inbox.py tests/coord_watch/test_changes.py -q` | 0 | `153 passed` |
| `uv run pytest -p no:cacheprovider tests/engine/test_callsite_static.py tests/engine/test_callsite_inventory.py -q` | 0 | passed inside the wide run |
| `uv run pytest -p no:cacheprovider tests/sweep tests/coord_watch tests/engine -q` (`t12-run-final.txt`) | 0 | `2580 passed` |
| `uv run pytest -p no:cacheprovider tests/asks tests/run_ledger tests/lifecycle -q` (`t12-run-final.txt`) | 0 | `1173 passed` |
| `uv run ruff check` and `uv run ruff format --check` on the 15 touched Python files | 0, 0 | `All checks passed!`, `15 files already formatted` |

## Run C: temporary mutations (every touched source file was restored after each; the md5 of the touched files was identical before and after each script: `RESTORED_IDENTICAL`)

Every mutation exits 1 (M12's first try broke the tuple syntax and was redone) with the listed failures from the four target test files
(`tests/engine/test_allowlist_inbox.py`, `tests/sweep/test_inbox_source.py`, `tests/engine/test_callsite_static.py`,
`tests/coord_watch/test_changes.py`); the full lists are in `t12-run-mutations.txt`.

| Id | Mutation | Failing tests (new tests of this task) |
|---|---|---|
| M1 | the policy template loses `--peek` (a consuming read) | `test_the_one_template_passes`, `test_every_other_check_argv_is_rejected[consuming: no --peek]`, `test_the_template_is_a_peek_and_never_a_consuming_read`, `test_a_consuming_or_other_command_starts_no_process[argv0]`, `test_the_one_allowed_command_is_a_peek_of_the_coordinator_run_with_a_deadline`, `test_the_read_never_marks_a_message_read`, and most reading tests (42 failed, 129 passed) |
| M2 | `--ack` removed from the policy's refused tokens | `test_the_template_is_a_peek_and_never_a_consuming_read` |
| M3 | `check_inbox_peek(argv)` removed from `probes.inbox_peek` | `test_a_consuming_or_other_command_starts_no_process[argv0..argv5]` (6), `test_a_command_outside_the_template_starts_no_process_through_the_source`, `test_the_inbox_process_start_checks_the_peek_template_before_it_starts` |
| M4 | `inbox_peek_argv` loses `--peek` | `test_the_one_allowed_command_is_a_peek_of_the_coordinator_run_with_a_deadline`, `test_the_read_never_marks_a_message_read`, `test_a_fake_orca_executable_is_peeked_and_the_mailbox_is_left_alone`, `test_a_hung_peek_is_stopped_inside_the_budget`, the module tests, and `test_the_inbox_argv_function_is_found_in_the_real_source_and_fits_the_peek_template` (37 failed, 134 passed) |
| M5 | `EXCLUDED_SENDERS` emptied | `test_the_senders_left_out_are_the_wake_and_the_ask_relay`, `test_a_message_from_the_watcher_or_the_ask_relay_is_left_out`, `test_the_own_wake_never_comes_back_as_a_new_inbox_message`, `test_the_sweep_module_adds_the_source_and_the_rows_to_its_payload`, `test_a_fake_orca_executable_is_peeked_and_the_mailbox_is_left_alone` |
| M6 | the add-only branch of `changes.py` switched off | `test_an_acknowledged_inbox_message_is_never_a_change`, `test_an_acknowledged_inbox_message_leaves_no_trace_in_the_snapshot`, `test_acknowledging_a_message_between_two_reads_is_not_a_change` |
| M7 | the "its source was scanned complete" guard of the vanished-row loop removed | `test_a_failed_inbox_read_keeps_the_rows_and_never_announces_them_again`, `test_a_failed_inbox_source_never_blocks_the_first_seed_or_makes_a_message_gone` (and four existing guards of Task 11 and 4) |
| M8 | `report.inbox_row` stops sanitizing the evidence text | `test_an_inbox_row_keeps_the_fixed_class_and_never_carries_a_decision` |
| M9 | the repeated-id check of `parse` removed | `test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason[stdout7]` |
| M10 | the `runId` check of `parse` removed | the same test, the `runId: run_ffffffffffff` case |
| M11 | the module no longer stores the messages in the collected input | `test_the_sweep_module_adds_the_source_and_the_rows_to_its_payload` |
| M12 | `SPEC.allowlist.orca` no longer names the peek | `test_the_sweep_spec_names_the_peek_after_its_own_reads`, and the three edited pins (`test_the_sweep_spec_names_the_probes_objects_themselves`, `test_the_sweep_spec_values`, `test_the_spec_names_the_sweep_with_the_same_policy_objects`) |
| M13 | a failed read is recorded as a complete empty read | 24 tests: every unscanned-reason test, the budget tests, `test_a_failed_inbox_source_never_blocks_the_first_seed_or_makes_a_message_gone` |
| M14 | `probes.inbox_peek` drops the `timeout=` of its process start | 30 tests, among them `test_a_slow_peek_ends_at_its_own_deadline_and_the_sweep_budget_survives` and `test_a_hung_peek_is_stopped_inside_the_budget` |
| M15 | `SOURCE_NAME` changed | `test_the_source_name_is_the_one_the_watcher_looks_for` and three watcher tests |
| M16 | the early "budget spent" return of `read` removed | `test_a_spent_budget_starts_no_process` |
| M17 | `target._no_time` always false (a behaviour of the existing lookup that the source relies on) | `test_a_tick_with_too_little_time_left_looks_up_nothing` |
| M18 | the fake mailbox of the test file never consumes | `test_the_fake_mailbox_would_notice_a_consuming_read` |
| M19 | `RUN_ID` pattern changed to `{13}` digits | `test_the_run_id_pattern_is_the_sweeps`, `test_the_one_template_passes` and the reading tests (34 failed, 137 passed) |
| M20 | `NEW_KINDS` announces an inbox message as `new_row` | `test_a_new_inbox_message_is_inbox_new_and_a_known_one_is_not_announced_again`, `test_a_first_seed_is_not_blocked_by_a_failing_inbox_source`, `test_the_own_wake_never_comes_back_as_a_new_inbox_message` (and the existing `test_pr_and_inbox_rows_skip_the_class_rule`) |
| M21 | `observation.INBOX_SOURCE` changed | `test_the_source_name_is_the_one_the_watcher_looks_for` and three watcher tests |
| M22 | `LINE_MAX` raised to 5000 | `test_each_message_is_one_line[subject3--expected3]` |
| M23 | the started argv gets `--ack` after the template check | `test_the_inbox_process_start_checks_the_peek_template_before_it_starts`, `test_the_one_allowed_command_is_a_peek_of_the_coordinator_run_with_a_deadline`, `test_the_read_never_marks_a_message_read`, `test_a_fake_orca_executable_is_peeked_and_the_mailbox_is_left_alone` |
| M24 | `_scanned_sources` no longer counts the inbox source | `test_a_complete_inbox_source_is_scanned_and_a_failed_one_is_not`, `test_a_first_seed_is_not_blocked_by_a_failing_inbox_source`, and three module and watcher tests |
| M25 | the Run id placeholder accepts any text | `test_every_other_check_argv_is_rejected[a bad Run id]`, `[a Run id with a newline]`, `test_the_run_id_pattern_is_the_sweeps`, `test_a_consuming_or_other_command_starts_no_process[argv4]` |

Tests that need no mutation: `test_a_renamed_inbox_argv_function_fails_the_check_instead_of_auditing_nothing` renames text inside a
copy of `inbox_source.py` and passes by design before and after (as the equivalent gh test of Task 11 does); the three
`test_the_same_source_with_a_consuming_or_other_command_does_not_fit_the_template[...]` cases carry their own mutation (the real
`inbox_peek_argv` text with `--peek` replaced by `--ack`, with `--peek` removed, and with `check` replaced by `send`), and each
asserts the real file still fits.

## Acceptance criteria

| Criterion | Evidence |
|---|---|
| `./artifacts/t12-peek-scope.md` exists with the quoted command output and the chosen branch | written; quotes the `check --help` output (captured by the orchestrating session) and says the `run-list --json` run was blocked |
| Own-wake exclusion | `test_the_senders_left_out_are_the_wake_and_the_ask_relay`, `test_a_message_from_the_watcher_or_the_ask_relay_is_left_out`, `test_the_own_wake_never_comes_back_as_a_new_inbox_message` (M5) |
| Acknowledgement is not a change | `test_an_acknowledged_inbox_message_is_never_a_change`, `test_an_acknowledged_inbox_message_leaves_no_trace_in_the_snapshot` (`test_changes.py`, red in Run A), `test_acknowledging_a_message_between_two_reads_is_not_a_change` (M6) |
| The read never marks a message read | `test_the_read_never_marks_a_message_read` (with its control `test_the_fake_mailbox_would_notice_a_consuming_read`), `test_a_fake_orca_executable_is_peeked_and_the_mailbox_is_left_alone` (real script; no `consumed` file), `tests/engine/test_allowlist_inbox.py` (a template without `--peek` or with `--ack` is rejected), the static tests (M1, M3, M4, M23) |
| A failed read never blocks the first seed | `test_a_first_seed_is_not_blocked_by_a_failing_inbox_source` (`test_changes.py`), `test_a_failed_inbox_source_never_blocks_the_first_seed_or_makes_a_message_gone` (M13, M24) |
| `uv run pytest tests/sweep tests/coord_watch tests/engine -q` passes | `2580 passed`, exit 0 (`t12-run-final.txt`) |
