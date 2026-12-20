---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261218-205846
version: "1"
priority: Medium
created_date: "2026-12-18"
---

# Make the ask relay count a repeated question once and stop re-asking questions of long idle sessions (issue 1452)

Source: ./source.md
Goal: A marker question that one session repeats is one open ask with one relay message; three ticks of the decision-ledger forward reader over one repeated question leave one open row; and a question from a session idle more than 72 hours is listed once as unanswered in the sweep report, is not relayed and is never closed as answered.

## Constraints

- Owner rulings of 2026-12-18 bind this plan: repeats of one unanswered question count as one outstanding question; a question from a session idle more than 72 hours expires (listed as unanswered, not re-asked, never settled or closed); no rule for questions settled elsewhere is built.
- Only marker asks are merged. Dispatch, selection and file asks are left alone: a dispatch or selection ask settles only by its own tool result and the decision-ledger reader strips results, so merging them would drop an answered event.
- The sweep and the decision-ledger reader differ on a person's reply between two equal copies. The sweep keeps open asks only, so marker, reply, marker gives one ask, the later copy. The ledger reader cuts the transcript at each reply and gives two. The source text that says the reply "still leaves two asks" is true at ledger level only; every test in this plan asserts each result at its own level.
- The change touches only the files named in the tasks. Seven of them lie outside the allowed file list of the issue: src/superclaude/cli/sweep/report.py, src/superclaude/cli/sweep/contract.py, src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py, tests/sweep/test_report.py, tests/sweep/test_relay_contract.py and tests/sweep/test_cli_contract.py. The coordinator acknowledges them before work starts.
- Size rule: the diff stays under 400 changed lines, deleted lines included, not counting files under .dev/tasks. The expected size is 460 to 530 lines, so Phase 4 (Task 5 and its tests) is expected to go to a second pull request. The closing acceptance of Task 5 counts the whole diff of all five tasks once and writes the count to ./artifacts/diff-count.md; the delivery rule below acts on that count after the executor has finished. Source line 41 overrides the earlier review's M4 (source line 71), which put the count before Task 5. (M1) The optional skip in the `check` precheck is not built, because it changes no exit code.
- Delivery rule (run by the worker after the executor has finished and archived the package; it is not a task and sits in no acceptance check): read the count in `./artifacts/diff-count.md`. Under 400: open one pull request. At 400 or more: split by file. The first pull request holds every changed file except src/superclaude/cli/asks/decision_ingest.py and tests/asks/test_decision_cursor.py. The second holds those two files and is based on the first branch, not on integration, because Task 5 imports `_marker_key` of Task 1. Each pull request is counted against its own base with the count rule above; if the first pull request alone reaches 400, the worker stops and reports the count to the coordinator instead of opening it. The executor commits nothing unless asked, so all five tasks end in one uncommitted tree: the worker builds the first branch from it without the two Task 5 files, reruns make test, make lint and make verify-sync there, and only then opens the first pull request. Both descriptions carry the split notice and the phase numbering above. (M2)
- Phase numbering: the source calls the decision-ledger guard its phase 3; this plan calls it Phase 4 because the standard depth needs four phases. The pull request description says "decision-ledger guard (source phase 3, plan Phase 4)".
- New tests are named by test id in the tasks and run by those ids. A run with `-k stale` proves nothing, because three older tests in tests/asks already contain that word.
- The pull request description carries these duties. First, the proposed rule for questions settled elsewhere, which is not built: a question is settled elsewhere when the issue or pull request it names is closed or merged, read by the coordinator and never by the relay. Second, the seven outside files above. Third, the split notice when Phase 4 goes to a second pull request, with the numbering above. Fourth, the known limits: the merge keeps the earliest copy's id only while that copy is inside the 4 MiB transcript tail window; `last_activity` counts machine records, so a session woken every day never expires; after deploy, rows already stored for repeated copies close as `reply_observed` on a complete scan; `record_scan` and the forward reader write rows from different earliest copies, so two rows remain possible; the forward reader guard sees a person's reply only inside the current batch.

## Phase 1: Merge repeated marker questions in the sweep detector

## Task 1: Merge equal marker asks of one session into the earliest copy

Add two helpers in src/superclaude/cli/sweep/asks.py: `_marker_key(ask)` and `_first_copies(asks)`. Call `_first_copies` inside `detect_asks` (line 679) on the `markers` list right after the `is_copy` filter (lines 723 to 725) and before `_dedupe_announcements` (called at line 728). `_marker_key` returns a pair: the block `_norm_block(_strip_marker(ask.question))` (helpers at lines 270 and 254) and whether that block fails `ask_format.check(_block_text(ask), source="chat")`, the check `_annotate` makes at line 627. The second part keeps a failing copy and an indentation-only repaired copy apart, because `ask_format.parse` reads a key line only at column 0 (src/superclaude/cli/sweep/ask_format.py line 210) and `_annotate` then still links the repair. `_first_copies` merges asks of kind `marker` only, never merges an ask whose normalised block is empty, keeps the earliest copy of every key in record order and drops the later copies; survivors keep their order and every other kind is untouched. Above `_first_copies` add a comment `shortcut: the earliest copy keeps its id only while it lies inside the transcript tail window (4 MiB read from the end, src/superclaude/cli/sweep/probes.py line 121); when it slides out the next copy's id is used; replace this by an id kept in the ledger if a real transcript shows it`. An open marker lies after the last person's reply (line 108), so the helper needs no reply check. `_all_asks` in src/superclaude/cli/asks/decision_ingest.py (line 749) calls `detect_asks` once per piece cut at each person's reply, so copies on two sides of a reply are never merged there. Dependents of `detect_asks` that must keep working: `_tail_from_bytes` in src/superclaude/cli/sweep/probes.py (call at line 951) and `_all_asks` (call at line 766).

In tests/sweep/test_asks.py add these tests, using the existing helpers `_text`, `_tail`, `_refusal` and the `_all_asks` test helper (line 1397); the ledger-level test imports `_all_asks` from src/superclaude/cli/asks/decision_ingest.py under another name:
- test_five_equal_marker_copies_with_machine_records_between_give_one_ask_with_the_earliest_id (the machine records are user records with `isMeta` true; the ask has `moved_on` true)
- test_a_persons_reply_between_two_equal_marker_copies_leaves_the_later_copy_at_sweep_level (one ask, the later copy's id; the existing test at line 612 shows the same behavior for marker against Bash)
- test_a_persons_reply_between_two_equal_marker_copies_leaves_two_asks_in_the_ledger_reader (two asks)
- test_a_b_a_marker_sequence_keeps_the_first_a_and_b
- test_equal_first_line_with_different_option_lines_stays_two_asks
- test_valid_marker_copies_that_differ_only_in_whitespace_merge (both copies pass the format check)
- test_the_same_marker_text_in_two_sessions_keeps_two_ids
- test_an_empty_marker_block_never_merges
- test_equal_selection_dispatch_and_file_asks_stay_separate
- test_a_failing_copy_and_an_indentation_only_repaired_copy_stay_two_asks_and_keep_the_repairs_link
- test_two_equal_bad_markers_a_refusal_and_a_fixed_marker_link_the_repair_to_the_earliest_bad_copy
- Rewrite `test_a_repair_links_to_the_latest_of_many_identical_failing_asks` (line 1609): 30 identical bad markers now merge to one, so the test builds 30 hand-made `AskEvidence` values and calls `asks._annotate` directly, so the repair lookback (`_REPAIR_LOOKBACK`, line 606) stays tested.

Acceptance criteria:
- A transcript with one marker question repeated five times with only automated machine records between the copies returns exactly one ask from `detect_asks`, and its id is the earliest copy's id (src/superclaude/cli/sweep/asks.py, tests/sweep/test_asks.py).
- Marker, person's reply, marker gives one ask at sweep level (the later copy) and two asks through the ledger reader; two questions that differ in their option lines stay two asks; equal questions in two sessions keep two ids; an empty block never merges; equal selection, dispatch and file asks stay separate.
- A failing copy followed by an indentation-only repaired copy stays two asks and the repaired one keeps its `repairs` link; the rewritten repair test still exercises the lookback of `_annotate`, and a new test shows `repairs` equal to the earliest bad copy's id.
- Run uv run pytest tests/sweep/test_asks.py tests/asks -q: every test that passed before still passes, apart from the rewritten one. The whole tests/asks folder is run because `detect_asks` feeds the ledger reader through `_all_asks`.

## Phase 2: Carry the 72 hour expiry in the sweep output

## Task 2: Add the expired flag and the Expired line to the sweep report

Depends on: Task 1

In src/superclaude/cli/sweep/report.py add `ASK_EXPIRY_S = 72 * 3600` beside the ask limits (lines 92 and 93) and a helper `_ask_expired(row, ctx)` that is true only when the row's `last_activity` (read with `getattr(row.row, "last_activity", None)`, because several report tests build `SimpleNamespace` rows) is not None and `ctx.now - last_activity` in seconds is greater than the limit; an equal, a future or a missing value is false. In `to_json` (line 972) add `"expired": bool` to every ask entry of the asks list comprehension (lines 1051 to 1085), computed from the row `r` that `_open_asks` (line 338) kept for that ask, so the flag and the ask's own `row_id` come from the same row. In `_asks` (line 383) keep the ask in the table and add one line after it, `Expired (session idle over 72 hours; unanswered, not relayed): <ask ids>`, printed only when at least one ask is expired; the line must not contain the words `Ask coverage unknown` (the relay reads the report text for that mark, src/superclaude/cli/asks/relay.py line 50).

In tests/sweep/test_report.py add `"expired": False` to the whole-dict ask expectation (lines 616 to 638) and add these tests:
- test_an_ask_idle_exactly_72_hours_is_not_expired
- test_an_ask_idle_72_hours_and_one_second_is_expired
- test_an_ask_without_last_activity_is_not_expired
- test_an_ask_with_a_future_last_activity_is_not_expired
- test_the_expired_line_appears_once_with_the_ask_ids_and_the_ask_stays_in_the_table
- test_the_expired_line_is_absent_when_nothing_is_expired

Acceptance criteria:
- `to_json` carries `"expired": true` for an ask whose session was last active more than 72 hours before `ctx.now` and `false` for exactly 72 hours, no last activity and a future last activity (src/superclaude/cli/sweep/report.py, tests/sweep/test_report.py).
- The text report lists an expired ask once in its table and prints the Expired line naming the ask id, and prints no such line when no ask is expired; existing report text tests stay unchanged.
- Dependents that must keep working: the callers of `to_json` in src/superclaude/cli/sweep/module.py (`output_step`, `output`) and src/superclaude/cli/sweep/commands.py, and the test callers of `to_json`; run uv run pytest tests/sweep -q.

## Task 3: Register the expired key in the sweep contract and its pinning tests

Depends on: Task 2

In src/superclaude/cli/sweep/contract.py add `"asks[].expired"` to `CONSUMED_FIELDS` (line 24) after the existing asks entries. In tests/sweep/test_relay_contract.py add the path to `TYPES` (line 149) as a boolean check and to `MUTATION_CLASS` (line 254) as `tolerated` (an older sweep omits the key and nothing expires). In tests/sweep/test_cli_contract.py add `"expired": bool` to the ask schema (lines 1033 to 1054).

Acceptance criteria:
- `"asks[].expired"` is in `CONSUMED_FIELDS` and both pin tables of tests/sweep/test_relay_contract.py name it, so `test_every_consumed_field_has_a_reader_type` and the mutation-class completeness check pass.
- The CLI contract test accepts the new boolean key in each ask of the sweep JSON.
- Run uv run pytest tests/sweep/test_relay_contract.py tests/sweep/test_cli_contract.py -q.

## Phase 3: Make the relay honour the expiry

## Task 4: Skip expired asks in the relay and close their recorded rows as coverage excluded

Depends on: Task 3

In src/superclaude/cli/asks/store.py give `pending_relays` (line 246) an optional argument `excluded=frozenset()` and drop every row for which the existing private rule `_excluded(ask_id, row, excluded)` (line 120) is true, so a row first stored as `orca:<dispatch>` matches through its session too. In src/superclaude/cli/asks/relay.py add one helper `_is_expired(ask)` that is true only when the ask is a dict and its `expired` value is the boolean true (a missing key, a non-boolean value or a non-dict is false) and use it in two places. `own_project_asks` (line 171) drops an ask for which `_is_expired` is true, so `record_scan` (src/superclaude/cli/asks/decision_ingest.py line 316) writes no `asked` event for it. A new `expired_rows(payload)` next to `excluded_rows` (line 126) returns the row id of every expired ask whose `row_id` is a string and, for every expired ask whose id has the form `ask1:<session>:...`, also `transcript:<session>`; a missing `asks`, a non-list and a non-dict entry give nothing and it never raises. `_scan` (line 402) passes `excluded_rows(payload) | expired_rows(payload)` to `store.observe`, so an already recorded expired row closes as `coverage_excluded` and never as `reply_observed`. `send` (line 447) passes the expired set to `pending_relays`, skips those rows and lists their ask ids in a new `summary["expired"]`. The `check` precheck (line 426) is not changed: on an incomplete scan it returns 0 whatever is pending and on a complete scan `_scan` has already closed the expired rows.

In tests/asks/test_asks.py add these tests (the ask payloads of the relay tests come from the transcript helpers named below, never from five hand-made asks with different ids):
- test_stale_ask_is_dropped_by_own_project_asks_and_one_without_the_key_is_kept
- test_stale_record_scan_writes_no_asked_event_for_an_expired_ask
- test_stale_scan_closes_the_already_pending_row_as_coverage_excluded
- test_stale_undelivered_row_is_not_sent_on_an_incomplete_scan_and_is_listed_in_summary_expired
- test_stale_orca_row_is_skipped_through_its_session (call `relay.send`, not the `run_check` helper of tests/sweep/test_relay_contract.py)
- test_stale_transcript_row_is_skipped_when_the_sweep_names_it_as_orca
- test_stale_session_that_wakes_again_returns_to_pending_and_a_delivered_ask_is_not_sent_twice
- test_stale_expired_rows_returns_an_empty_set_for_malformed_input (one parametrized test)
- test_five_equal_marker_copies_from_a_transcript_relay_exactly_one_message (the transcript has five equal copies with machine records between; the payload comes from `detect_asks` over its records, then `relay.send` with a fake sender)
- test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed (the payload is built with the helpers that tests/sweep/test_relay_contract.py already uses for its sweep payload, lines 46 to 97, with the transcript's last activity 73 hours before `now`; the relay sends nothing and `summary["expired"]` names the ask)

Dependents that must keep working: the callers of `pending_relays` pass two or three positional arguments (`check`, `send`, tests/asks/test_asks.py, tests/sweep/test_relay_contract.py `run_check`) and the engine module src/superclaude/cli/asks/module.py reads fixed keys of the summary.

Acceptance criteria:
- A question in a session idle more than 72 hours is not relayed by `relay.send`, writes no decision-ledger `asked` event through `record_scan`, and an already recorded pending row for it ends as `coverage_excluded`, never `reply_observed` (src/superclaude/cli/asks/relay.py, src/superclaude/cli/asks/store.py, tests/asks/test_asks.py).
- The skipped ask ids are listed in `summary["expired"]`, a reactivated session returns to pending without a second message for a delivered ask, and five equal copies in one transcript relay exactly one message.
- Run uv run pytest tests/asks/test_asks.py -v and confirm that each of the ten tests named above is listed as passed; then run uv run pytest tests/asks tests/sweep -q with every earlier test still passing.
- Run make test, make lint and make verify-sync, and confirm that the changed files outside .dev/tasks are all named in this plan.

## Phase 4: Keep the decision ledger at one open row per repeated question

## Task 5: Guard the decision-ledger forward reader against repeats arriving in later reads

Depends on: Task 4

In src/superclaude/cli/asks/decision_ingest.py, in `ForwardReader._one` (line 1016), inside the loop over `_all_asks(usable, session)` (line 1055) and before a `held is None` ask is treated as new (line 1061), skip a marker ask when a cursor `pending` view of kind marker holds the same question and no person's reply (`_is_human_reply`, already imported) lies before the ask's record in this batch. The question comparison uses the key helper `_marker_key` of Task 1 on both sides (read `_block_text` in src/superclaude/cli/sweep/asks.py to see what the helper needs for a view's stored question) and has no `payload_hash` fallback, because a built view always carries its raw question. The skipped ask writes no `asked` event, enters neither `built` nor the views, and the old pending view stays waiting so a later reply still settles it. Add two `shortcut:` comments there. First, the guard sees a person's reply only inside the current batch, so a question mark reply or a machine record reply in an earlier read keeps the old view pending, and `_settle` and the guard also differ on a question mark reply inside the batch (decision_ingest.py lines 633 to 661). Second, `record_scan` and the forward reader write rows from different earliest copies, so one question can still get two rows.

In tests/asks/test_decision_cursor.py add these tests, using the helpers `world`, `tape_path`, `put`, `tick`, `asked_events` and the builders of tests/asks/test_decision_matching.py (`says`, `person`):
- test_three_ticks_of_one_repeated_marker_question_write_one_asked_event (each tick reads one equal marker copy with an `isMeta` wake record between)
- test_a_persons_reply_between_two_copies_gives_two_asked_events
- test_a_different_question_after_a_pending_one_is_still_recorded
- test_a_later_reply_in_a_later_tick_settles_the_old_pending_view_after_a_skipped_copy

Acceptance criteria:
- Three ticks of the forward reader over one repeated marker question leave one open row in the folded decision ledger, where the unmodified reader wrote three (src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py).
- A person's reply between two copies still gives two rows, and the old pending view is still settled by a later reply, also when the reply arrives in a later tick.
- Run uv run pytest tests/asks -q, then make test, make lint and make verify-sync; all pass, and the changed files outside .dev/tasks are all named in this plan.
- Count the whole diff of Tasks 1 to 5 by the count rule of the Size rule constraint and write the number to ./artifacts/diff-count.md. This step only records the count; it moves, restores and opens nothing. (M1)
