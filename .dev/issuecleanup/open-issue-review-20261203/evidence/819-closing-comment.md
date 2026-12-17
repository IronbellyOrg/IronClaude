Evidence for the close of #819 (gathered 2026-12-03)

This issue was closed on the owner's override of its live-evidence requirement. Below is everything that backs the work as done, and, plainly, what was never observed live. Every item was read on origin/integration at commit 36b2f9e068009793966e433c735665c9ebf93c34 (fetched 2026-12-03) unless marked UNVERIFIED.

## Merged work

| PR | What it delivered | Merge commit | Merged (UTC) | Checks on the head commit |
|---|---|---|---|---|
| 1069 | The gated one-time replay of an unknown launch through Orca's operation id (W11), plus the Implement re-arm repair; retry form built and tested with fakes | 94e9ca1a98d20e246655e4d9730222e899ec665b | 2026-12-02 17:56 | Head cc6849b8fc62bef79b67cc7832860f7a43e7d948: all 6 SUCCESS (Test on Python 3.10, Swarm imm acceptance lane, Swarm inv acceptance lane, Lint Plugin Sync and Dependency Checks, SuperClaude Doctor Check, Test Summary) |
| 1092 | Fix: the operation id is read at result.operationId; live test Part A recorded; real replies captured as fixtures | 4de3cd604e25c0ed48c026d4cc0cbffcfbc8cc05 | 2026-12-02 19:04 | Head 031198561a57a08f3b898a278e546e386d51a321: all 6 SUCCESS (same list) |
| 1097 | Docs: live test Part B recorded (lost-reply shim run on a disposable issue) | c68491f1675e985874cfc9b7528d2f94b2339f08 | 2026-12-02 19:30 | Head 7396e53d2ab35228650d71aa703c60bba8a950a1: all 6 SUCCESS (same list) |

A search of merged pull requests for 819 found only these three.

## Code

All on origin/integration, under src/superclaude/cli/issue_watch/.

- launch.py:107 `AUTO_RETRY_ALLOWED = False`, the retry gate. Its docstring says it flips only by a reviewed commit that also records U1, U2 and U9 in the live-test file.
- launch.py:99-102 `OPERATION_ID_PATHS`: first path `("result", "operationId")` (verified live, U2), second `("error", "operation_id")` (still assumed, U3).
- launch.py:118-122 `RETRY_REPLY_PATHS`: `("result", "operationId")`, `("ok",)`, `("error", "code")`.
- launch.py:238-251 `retry_argv`: returns the original launch argument list with `--retry-launch <id>` placed before `--json`; raises ValueError when the id fails the id pattern. This is the recorded form for Q2 ("full original arguments plus --retry-launch").
- launch.py:574-585 the launcher method that runs the retry argv (built only from `retry_argv`) and maps the reply with `retry_outcome_of`.
- cycle.py:1454-1462 an unknown outcome keeps the id and is recorded with `mark_unknown` (record.py:694-709).
- cycle.py:1475-1481 the replay pass returns at once while `launch.AUTO_RETRY_ALLOWED` is False; cycle.py:1526 calls `_replay`; cycle.py:1542-1614 `_replay` revalidates the entry and replays it once with the stored operation id and stored prompt (call at cycle.py:1614).
- cycle.py:1915-1943 the status retry command is built from `launch.retry_argv` for an unknown entry that has an id and a working directory, and is withheld while the gate is closed.
- record.py:674-690 `mark_launched`; record.py:694-709 `mark_unknown`.

## Tests

Test files that prove the behavior, by name (all under tests/issue_watch/ on origin/integration):

- test_cycle.py: `test_retry_gate_closed_is_today`, `test_retry_first_lost_then_retry_launched`, `test_retry_also_lost`, `test_retry_refused_unknown_id`, `test_retry_outcome_reasons_and_exit_codes`, `test_retry_never_reaches_failed_state`, `test_one_replay_halts_all_dispatch`, `test_a_stale_prompt_slot_gives_no_replay`, `test_a_replay_ends_launched_then_claimed_and_no_rearm_follows`, `test_retry_reservation_save_failure_starts_no_process`, `test_retry_is_not_charged_to_the_day_cap`, `test_a_dry_run_of_a_replay_changes_no_store_and_no_shadow_file`, `test_an_unknown_launch_outcome_is_exit_7_and_consumes_the_slot__fr014`, and the revalidation cases (`test_edit_after_approval_closes_the_allowance_without_a_replay`, `test_label_removed_after_revalidation_closes_the_allowance_without_a_replay`, `test_a_definite_no_closes_the_allowance_without_a_replay`, `test_a_clock_step_does_not_open_a_second_replay`).
- test_crash_injection.py: `test_retry_write_ahead_crash`.
- test_cli.py: the `test_status_retry_*` group (retry command shape, gate closed keeps the argv, closed entries, too-old entries).
- test_audit.py: `test_retry_reasons_have_their_kind_and_exit_code`, `test_status_only_retry_reasons_have_no_row`.
- test_auto_retry_gate.py: `test_gate_stays_closed_and_the_rule_holds`, `test_gate_true_without_the_live_test_file_fails_as_designed`, `test_gate_true_passes_only_with_a_pass_for_each_step`, `test_only_a_line_that_records_a_pass_for_the_step_counts`. These enforce that the gate cannot be opened without a recorded PASS for U1, U2 and U9.
- Captured real replies pinned as fixtures: tests/issue_watch/fixtures/captured/orca_launch_success.json (operation id at result.operationId, read by tests/issue_watch/conftest.py lines 419-420), orca_retry_success.json, orca_retry_conflict.json.

Fresh run:

- Command: `git archive origin/integration | tar -x` into a scratch folder, then `uv run pytest tests/issue_watch -q` there (no git worktree, no change to the repository).
- Integration commit: 36b2f9e068009793966e433c735665c9ebf93c34.
- Result: 3769 passed, 0 failed, 0 errors, in 45.97 seconds. Exit code 0.
- Deviation from the requested command: `--frozen` could not be used, because uv.lock is not tracked in the repository (it is listed in .gitignore) and the archive has none; uv stopped with "Unable to find lockfile". The run therefore used `uv run pytest` without `--frozen`, which resolves dependencies fresh, so dependency versions may differ from CI. The CI results for the three pull requests (above) are the second source: all checks SUCCESS.

## Live record

Source: docs/designs/issue-watcher-live-test.md on origin/integration, sections "Retry live test, Part A (issue 819, 2026-12-02)" and "Retry live test, Part B (issue 819, 2026-12-02, 19:15 to 19:18 UTC)". Rows as recorded:

- U1: "PASS sessions 2 -> 2, prompts 1 -> 1. A replay with the full original arguments plus `--retry-launch` returned the same operation id and the same terminal; the reply shape (`result.operationId`, `ok`) matches `RETRY_REPLY_PATHS`."
- U2: "FAIL (path differs): the first launch reply keeps the operation id at `result.operationId`, not at `receipt.operation_id`. ... Fixed by the change that adds this section (`OPERATION_ID_PATHS[0]` is now `result.operationId`); the fixed path is checked against the captured real reply by a unit test; Part B did not read an id from a real success reply through the watcher (see Part B), so no PASS is recorded for U2 yet." So U2 is not a PASS in the record; the real reply was captured and the code was corrected to match it.
- U4: "ADMITTED-AS-NEW sessions 2 -> 3. A well-formed id Orca had never seen started a new session; a malformed id is refused locally ... So the replay is safe only for an id the host issued: the watcher stores the id from the first launch's own reply and replays it once."
- U7: "PASS (full form accepted, short form refused) ... Q2 is settled as 'full original arguments plus `--retry-launch`'."
- U8: "PASS. Same host; the state folder is on an overlay file system (not nfs, cifs, sshfs or 9p); the code is on ext4."
- U12: "PASS sessions 2 -> 2. A replay with a different prompt is refused: `error.code` `agent_session_operation_conflict`, no session started."
- Part B (disposable issue 1096, real first launch, the shim dropped the reply and printed an error object carrying the real operation id; the gate was opened inside the test process only, the committed value stays False):
  - B1: PASS (dry run printed `would_launch 1096`, but only after GitHub's issue search listed the new issue about 9 minutes after creation).
  - B3: PASS. "Cycle 1 ended exit 7 with reason `launch_unknown`; the entry was `unknown` with the operation id of the real launch ... `retry_at` null; sessions 5 -> 6."
  - U1 (watcher): PASS. "Cycle 2 wrote one decision `retry_launched`, the entry became `launched` with `retry_at` set, sessions 6 -> 6: one claim session for issue 1096, no second one."
  - B5: PASS. "Cycle 3 wrote `already_dispatched`, no retry line, no new session, exit 0; `status` was healthy with launched 1."

So the observed live fact is: one retry with the stored operation id, through the watcher against real Orca, produced exactly one session (6 -> 6), and the next cycle did not retry again. The recorded retry form is the full original arguments plus `--retry-launch`.

## Not observed

- U5, U9 and U11: NOT RUN. All three need the Orca restart, which the owner said waits for the end of all work. They were not run.
- A real lost reply: never produced. U3 is "NOT OBSERVED" ("A lost reply could not be produced"), and U10 is "NOT OBSERVED" (the launch client finished before the kill, so a cut launch could not be produced). Part B used a shim that dropped the reply; it is a simulation, not a real lost reply. The error-path id location `error.operation_id` (OPERATION_ID_PATHS[1]) remains assumed.
- U2 has no PASS: no operation id was read from a real success reply through the watcher; the success path is checked against the captured reply by a unit test only.
- U6: NOT RUN (needs an id older than 24 hours).
- The entry reaching claimed or failed after the retry: not observed. Part B saw the entry only as `launched` (and then `already_dispatched`). Claimed after a replay is covered by a unit test with fakes (`test_a_replay_ends_launched_then_claimed_and_no_rearm_follows`), not by a live run.
- The retry gate `AUTO_RETRY_ALLOWED` is still False in launch.py:107, so the automatic retry is off in the shipped code. It needs a recorded PASS for U1, U2 and U9, and only U1 has one; the coupling test enforces this. The record states: "Nothing in this record opens it." Flipping the gate is a separate reviewed commit and an owner decision, not part of this issue's done-when.
- The owner's chat answer that settled Q2 was not readable by the gatherer (UNVERIFIED); the repository record of the settled form is the U7 row above.
