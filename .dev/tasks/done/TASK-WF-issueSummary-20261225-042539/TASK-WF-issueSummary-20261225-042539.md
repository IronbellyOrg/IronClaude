---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-042539
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Fix the eight known gaps of the Jev trial script (issue 1742)

Source: ./source.md
Goal: Each of the eight faults the source lists in `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` is fixed and has a test in `tests/skills/test_issue_jev_trial.py` that fails on today's code and passes after the fix, and the whole trial test file passes.

## Constraints

- Trial state: the Jev trial of issue 1728 is NOT switched on (it waits for the owner; coordinator direction of 2026-12-25, and the accuracy check found no trial folder). This fix therefore lands before the trial starts and changes no behaviour partway through its 20 filings.
- Never run the `arm`, `start`, `send` or `report` command of the script against the real trial folder (`.dev/issues/1728/jev-trial/` of the main checkout), and make no call to the Jev service. Tests use pytest temporary folders and the local stand-in server that the test file already has (`Fake`, fixture `fake`).
- Only two files change: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` and `tests/skills/test_issue_jev_trial.py`. The script stays standard library only. `TARGET = 20` is not changed (`tests/skills/test_decide_pipeline_suite.py` pins it).
- Every fault gets a failing-first test: write the test, see it fail on the unchanged script, then fix. Two faults (the cut-off reply of Task 6 and the repeated position number of Task 3) were confirmed by reading only, so their failing run is the first proof that they exist; save each failing run and each passing run under `./artifacts/`.
- No fault is recorded as accepted: all eight are fixed. The one stated limit is in Task 6.
- Never write a real secret or key value into a test, a comment or a report; tests use the placeholder key the test file already uses.
- The machine is busy: while building, run only `uv run pytest tests/skills/test_issue_jev_trial.py`. Use `uv` for every Python command.
- Fix the root cause once in the shared function; keep the existing error handling and the existing status words that other tests pin.

## Phase 1: A paused trial stays paused and the switch-on command reads its option correctly

## Task 1: Refuse a second switch-on once the trial has been switched on (fault 1)

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `read_check` (line 1069): today, when the settings file `config.json` is missing (the trial was paused by renaming it) and `check.json` still reads `passed`, the function writes a new `config.json` with a new switch-on time and the readings of the code as it is then. Change it so a passed check can switch the trial on once only: after `config.json` is written, mark the check as used inside the same lock (set its `status` to `used` and write `check.json` with `write_json`), and when `read_check` finds no `config.json` and a check whose status is `used`, return `refused: trial_paused` and write nothing. `_arm` (line 1101) already exits 1 for any line outside its three success lines. `finish_check` (line 565) and `_set_up` (line 1018) keep working unchanged, because both treat any status other than `pending` as finished. Order of the two writes: `config.json` first, then `check.json`, so a crash between them leaves a trial that is on.

Add a test in `tests/skills/test_issue_jev_trial.py` next to `test_a_passed_check_switches_the_trial_on_and_takes_no_place` (line 1261): switch the trial on with the existing helpers (`_many`, `_arm`, `_answered`), rename `config.json` away, run `_arm(capsys)` again.

Acceptance criteria:
- A second `arm` without `--draft` while `config.json` is renamed away prints `refused: trial_paused`, exits 1, creates no `config.json`, and leaves the renamed settings file byte-identical (same `armed` time, same `readings`).
- After the paused settings file is renamed back, `arm` prints `trial on` and the file is still byte-identical.
- A first switch-on still works: the existing tests `test_a_passed_check_switches_the_trial_on_and_takes_no_place`, `test_a_failed_check_writes_no_settings_and_is_not_rerun` and `test_an_old_pending_check_fails_as_unfinished` pass unchanged.
- The new test fails on the script before the change (it sees `trial on` and a rewritten file) and passes after; both runs are saved as `./artifacts/t1-red.log` and `./artifacts/t1-green.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110

## Task 2: Treat an empty `--draft` value as a refused first call (fault 5)

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `_arm` (line 1101): today `if args.draft` sends an empty `--draft ""` value to `read_check`, the second call, which can switch the trial on. Decide by whether the option was given (`args.draft is not None`): an option given with an empty or whitespace-only value prints `refused: no_draft`, exits 1, and calls neither `begin_check` nor `read_check`.

Add a test in `tests/skills/test_issue_jev_trial.py` near `_arm` (line 1191) that puts a passed `check.json` in the trial folder (as `test_an_old_pending_check_fails_as_unfinished` at line 1350 writes one by hand), runs `jev.main(["arm", "--draft", ""])`, and checks the output and the folder.

Acceptance criteria:
- `arm --draft ""` prints `refused: no_draft`, exits 1 and leaves the trial folder unchanged: with a passed check on disk no `config.json` appears.
- `arm` with no `--draft` option and `arm --draft <folder>` behave as before: every existing `arm` test passes unchanged.
- The new test fails before the change and passes after; runs saved as `./artifacts/t2-red.log` and `./artifacts/t2-green.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110

## Phase 2: Every counted filing has its own place, its saved figures and a truthful line

## Task 3: Give each filing a position number no other record holds (fault 8)

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `create_record` (line 350): today a new record's position is the number of record files plus one. `_fill_and_send` (line 937) removes the record of another project's filing after it was counted, so when a later filing was counted in between, the next filing gets a position that an existing record already holds. Inside the same lock, read the `position` of each existing record file and give the new record the lowest number from 1 upward that no record holds. The `full` rule stays the count of record files against `TARGET`, so positions never exceed `TARGET`.

Add a test in `tests/skills/test_issue_jev_trial.py` near `test_the_same_filing_is_counted_once` (line 267) that reproduces the order of events with `create_record` alone in a temporary folder: count filing A, count filing B, delete A's record file (what the removal at line 942 does), count filing C.

Acceptance criteria:
- After the sequence A, B, remove A, C, the two remaining records hold different positions (B keeps 2, C gets 1), and `read_records` returns two records with distinct positions.
- `test_thirty_processes_leave_exactly_twenty_records` (line 257) still passes: 20 records with positions 1 to 20, each once.
- The new test fails before the change (B and C both hold 2) and passes after; runs saved as `./artifacts/t3-red.log` and `./artifacts/t3-green.log`. This is the first reproduction of a fault confirmed by reading only.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110

## Task 4: Send nothing when today's figures could not be saved (fault 3)

Depends on: Task 3

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `_fill_and_send` (line 937): today the result of `update_record(store, filing, fields, figures)` at line 968 is ignored, so when the trial lock is busy for longer than `LOCK_SECONDS` (line 64) the requests still go out while today's figures and the held-back list are never saved (the sender's later save at line 605 carries neither). When that call returns False, do not call `launch`: try once to record `not_sent("not_saved")` with the same fields and figures, and return the reason `not_saved`, so the status line of `start` ends with `; this one not run: not_saved`. If that second save also fails, the record stays `started` and reads as `did_not_finish` after `STALE_SECONDS`, as an abandoned record does today.

Add a test in `tests/skills/test_issue_jev_trial.py` near `test_a_filing_is_recorded_with_todays_figures` (line 911), using the fixtures `armed` and `fake` and `monkeypatch`: make `jev.update_record` return False for the call that carries `today` figures without a `status`, and let the other calls through.

Acceptance criteria:
- When the save of today's figures fails, the stand-in server receives no request (`fake.requests == []`), the line ends with `; this one not run: not_saved`, and the record reads `not_run` with reason `not_saved`, `requests_sent` 0 and today's figures filled.
- When the lock is free nothing changes: `test_a_filing_is_recorded_with_todays_figures` and `test_an_ok_filing_sends_every_issue_but_the_secret_one` pass unchanged.
- The new test fails before the change (a request reaches the stand-in server) and passes after; runs saved as `./artifacts/t4-red.log` and `./artifacts/t4-green.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110

## Task 5: Print the filing's place, never `skipped`, once it is counted (fault 2)

Depends on: Task 4

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `start` (line 974) and its caller `_start` (line 1006): today an error raised after the record was made is re-raised at line 994 and `_start` prints `skipped`, although the filing took one of the 20 places; the same happens for an error in the lines that build the status line after the requests went out (lines 997 to 1003). Change `start` so that from the moment `create_record` returned `counted` it always returns a line that starts with `filing <position> of 20`: an error in `_fill_and_send` is recorded as today (`not_sent("error_<class name>")`, with the save itself guarded) and becomes the reason shown as `; this one not run: error_<class name>`; an error while counting the not-run filings or writing the report adds `; count unavailable: error_<class name>` instead of raising. The error's message is never printed, only its class name, as everywhere else in the script. `skipped` remains only for a filing that takes no place: another repository, no joined rulings, a busy lock in `create_record`, another project's issue list, or an error before the record exists.

Change `test_an_error_after_the_record_leaves_it_not_run` in `tests/skills/test_issue_jev_trial.py` (line 1053), which expects `skipped` today, to expect `filing 1 of 20, 1 not run; this one not run: error_JSONDecodeError` and keep its other assertions. Add a second test with the fixtures `armed` and `fake`: let the filing send normally, make `jev.read_records` raise after `_fill_and_send` returned (monkeypatch), and check the line.

Acceptance criteria:
- An error after the record is made and before sending prints `filing 1 of 20, 1 not run; this one not run: error_JSONDecodeError`, exit code 0, and the record reads `not_run` with that reason and `requests_sent` 0.
- An error after the requests went out prints a line that starts with `filing 1 of 20` and contains `count unavailable: error_`, exit code 0, and the stand-in server received the requests.
- The filings that take no place still print `skipped`: `test_any_error_before_a_record_still_exits_zero` (line 1065), `test_another_repository_or_a_foreign_url_leaves_no_record` (line 1070) and `test_off_without_settings_and_skipped_without_rulings` (line 900) pass unchanged.
- `src/superclaude/skills/sc-issue-protocol/refs/create.md` line 49 only repeats the line and needs no change; it is not edited.
- The changed test and the new test fail before the change and pass after; runs saved as `./artifacts/t5-red.log` and `./artifacts/t5-green.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110

## Phase 3: A cut-off reply is a network failure

## Task 6: Label an unparseable reply of undeclared length as `network` (fault 4)

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `post` (line 440): a reply with no `Content-Length` header and not sent in chunks is read until the connection closes, and Python's `http.client` raises nothing when it is cut off on the way, so the partial text fails to parse in `check_reply` (line 474) and the filing reads `bad_reply`. Inside `exchange`, after the body is read: when the reply declares no length and is not chunked, and the body is not valid JSON (catch `ValueError`, so a cut inside a multi-byte character counts too, review finding F2), raise `http.client.IncompleteRead(b"")`, which `_reason` (line 495) already turns into `network`. The exception carries no reply text. State the limit in a one-line comment there: for such a reply a cut-off and a complete but malformed body cannot be told apart, so both read as `network`; a reply that declares its length or is chunked keeps `bad_reply` for a malformed body.

Add a test in `tests/skills/test_issue_jev_trial.py` next to `test_a_reply_cut_off_partway_is_a_network_error` (line 567), built the same way with the stand-in server's raw-reply hook: send a status line and headers without `Content-Length` and without chunking, half of a JSON body, then close the connection. Add a second new test through the same hook (review finding F2): the same kind of reply, but with the whole valid body that `_good(request)` builds.

Acceptance criteria:
- A reply of undeclared length that is cut off partway is recorded as `not_run` with reason `network`, and its text reaches no file.
- A complete, valid reply of undeclared length is still read as `ok` (checked by the second new test, review finding F2), and a malformed reply with a declared length still reads `bad_reply`: the parametrized `test_the_first_failure_ends_the_filing` (line 523) and `test_a_good_reply_stores_scores_list_and_figures` (line 412) pass unchanged.
- The cut-off test fails before the change (reason `bad_reply`) and passes after, and the complete-reply test passes both before and after (review finding F2); runs saved as `./artifacts/t6-red.log` and `./artifacts/t6-green.log`. This is the first reproduction of a fault confirmed by reading only.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110

## Phase 4: The report's figures follow the saved settings and say what is partial

## Task 7: Use the saved score limit for Jev's list and for coverage (fault 6)

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`: the switch-on saves `limit` in `config.json` (line 1092) and the report prints it (line 810), but Jev's list is cut at the code's `LIMIT` in `send_all` (line 560), and coverage, the per-filing coverage and the misses use the code's `LIMIT` in `report_text` (lines 768 and 778) and `_row` (line 734). Add one small helper that returns the saved limit of a settings dict, falling back to `LIMIT` when the value is missing or not a number between 0 and 1. Use it in `run_job` (line 589), which reads `config.json` of the job's trial folder and passes the limit to `send_all` as a new parameter with default `LIMIT`; and in `report_text`, which passes the limit to `_coverage`, to the misses filter and to `_row` (new parameter), and includes it in the set of limits of the look-back table in place of the code's `LIMIT`. The switch-on check job has no settings file and keeps the default.

Add two tests in `tests/skills/test_issue_jev_trial.py`: one beside `test_a_good_reply_stores_scores_list_and_figures` (line 412) that writes a `config.json` with limit 0.5 into the job's folder, answers with scores on both sides of 0.5 and above 0.23, and checks the stored list; one beside `test_the_report_names_its_rules_and_its_figures_match` (line 739) that calls `report_text` with the same records and two settings dicts (limit 0.23 and limit 0.5) and checks that coverage, the misses and the per-filing coverage differ accordingly.

Acceptance criteria:
- With a saved limit of 0.5, an issue scored 0.3 is not on the stored list and an issue scored 0.6 is; with no settings file the list is cut at 0.23 as today.
- `report_text` with a saved limit of 0.5 counts a ruling scored 0.3 as a miss in the coverage lines, the miss list and that filing's row, and the look-back table has a row for 0.5; with limit 0.23 the same ruling is covered.
- A settings file without a usable `limit` falls back to the code's limit and the report still prints.
- `test_the_report_names_its_rules_and_its_figures_match` and `test_the_retest_limits_are_the_ones_the_report_shows` (line 1419) pass unchanged.
- The new tests fail before the change and pass after; runs saved as `./artifacts/t7-red.log` and `./artifacts/t7-green.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110

## Task 8: Report partial token and cost figures apart from complete ones (fault 7)

Depends on: Task 7

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `_total` (line 752): a filing that failed partway keeps the token counts of its requests that succeeded and a cost worked out from them (`send_all`, lines 535 to 556), and `_total` counts any number as known. Change `_total` so a figure counts as complete only for a filing whose Jev status is `ok`; numbers of filings that were not run are still summed but named as partial. Output: with no partial figure the text stays as today, `<sum> (known for <n> of <all>)`; with at least one it reads `at least <sum> (complete for <n> of <all>, partial for <p>)`. The stored record fields are not changed.

Add a test in `tests/skills/test_issue_jev_trial.py` beside `test_the_report_names_its_rules_and_its_figures_match` (line 739), using `_fill` and `_scored`: twenty records of which one is `not_run` with reason `http_500` and holds token counts and a cost, and check the three totals lines of the report.

Acceptance criteria:
- With one partly failed filing that holds numbers, the input token, output token and cost lines each start with `at least`, give the sum over all filings holding a number, and say `complete for 19 of 20, partial for 1`.
- With no partly failed filing holding a number a line is unchanged. The shared records of `test_the_report_names_its_rules_and_its_figures_match` hold one filing that was not run with input tokens and a cost, so this task changes two of its expected strings (review finding F1): the input token line to `at least 4500 (complete for 2 of 20, partial for 1)` and the cost line to `at least 0.0002 (complete for 2 of 20, partial for 1)`. Its output token line keeps `400 (known for 2 of 20)`, and its other assertions pass unchanged.
- The new test fails before the change (the line says `known for 20 of 20`) and passes after; runs saved as `./artifacts/t8-red.log` and `./artifacts/t8-green.log`.
- The whole file passes: `uv run pytest tests/skills/test_issue_jev_trial.py` ends with no failure, and that run is saved as `./artifacts/t8-file.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110
