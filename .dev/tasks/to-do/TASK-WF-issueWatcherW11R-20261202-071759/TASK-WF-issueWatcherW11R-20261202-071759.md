---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueWatcherW11R-20261202-071759
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# Implement the issue watcher W11 retry and the Implement re-arm repair

Source: ./source.md
Goal: The watcher code, its tests and its two design documents carry the gated one-retry recovery of an unknown launch (W11) and the repair of the Implement re-arm defect, as the source design specifies, with `AUTO_RETRY_ALLOWED` left False and no live test run.

## Constraints

- All code is under `src/superclaude/cli/issue_watch/` and all tests under `tests/issue_watch/`; paths in the tasks are repo-relative. Line numbers in the source were read on 2026-12-02 and must be re-read before each edit.
- This plan covers steps 2 and 3 of the source's section 9 (the re-arm repair, then the W11 code and tests with the gate False) and the document edits of the source's section 8. It does not cover step 1 (the operation-id path fix needs real replies recorded by the live test), step 4 (the live test, U1 to U12), step 5 (Q2 is answered A) or step 6 (flipping the gate). Nothing in this plan changes `OPERATION_ID_PATHS`.
- `AUTO_RETRY_ALLOWED` stays `False` in every task. No task runs Orca or any command that starts an agent or session; all tests use `FakeRunner`, `FakeLauncher`, an injected clock and a temporary store.
- Nothing under `.claude/` is created or changed. Python commands run through `uv run` (for example `uv run pytest tests/issue_watch -q`).
- The source's section 12 records the owner's answers: Q2 is A, OQ-ID is yes (filed as issue 1062), OQ-IMPL is no (the repair is part of this work), DQ-1 is yes (design decisions D-2, D-3 and D-6 stand). The source's section 8 also says edits to the two design documents need the owner's approval in chat first; no such approval is recorded in section 12, so Tasks 12 and 13 do not start until it is recorded in chat, and a run without it leaves them not started and lists them as open.
- The source's Revision 1 section lists the findings of the review of the first plan; this plan fixes its six blocking findings and does not repeat its Medium findings. W11 is harmless to merge while `AUTO_RETRY_ALLOWED` is False; the gate stays closed until the operation-id path fix (source section 9, step 1) and the live test are done, and the pull request says so.

## Phase 1: Prove and repair the Implement re-arm defect

## Task 1: Add the failing root-cause test for the Implement re-arm defect

In `tests/issue_watch/test_cycle.py`, add `test_implement_launch_unknown_then_claimed_is_not_rearmed_by_the_same_move`. It follows section 4.9.3, step 1, of ./source.md: an Implement launch ends `unknown` (the fake launcher returns an unknown outcome, and `_launch` puts the earlier source Status back into `seen_status`, `cycle.py:1359-1361`); the entry's claim marker then appears and a cycle records `claimed` (T-10); the next cycle sees the live Project Status still Implement, moved by an approver at a time before the entry's `pending_at`. Build the scenario from the helpers the existing re-arm cases in that file already use (find them with a search for `rearm` and `Implement` in `tests/issue_watch/test_cycle.py`). The test asserts the post-fix behaviour: a skip with reason `implement_move_not_newer`, the entry still `claimed`, no second launch call on the fake launcher. Run the test on the unchanged code and keep its output.

Acceptance criteria:
- `tests/issue_watch/test_cycle.py` contains the test named above, and it uses only the existing fakes (no real Orca, no network).
- On the code as it stands before Task 3, the test fails because a second launch is made; the run output is saved at `./artifacts/t1-red.log` and names the failing assertion. This failure is the proof of the root cause in ./source.md section 4.9.1.
- Every other test in `tests/issue_watch/test_cycle.py` has the same result as before the task was started.

## Task 2: Add `implement_move_newer` to the predicates

In `src/superclaude/cli/issue_watch/predicates.py`, add `implement_move_newer(events: Iterable[StatusEvent], project_id: str, since: datetime) -> bool` next to `implement_mover_check` (`predicates.py:371`). It uses the same event rule: only Status events of the configured Project count, and the newest by `created_at` decides, a later position in `events` winning a tie. It returns True only when that newest event's `created_at` is later than `since`; with no event for the Project it returns False. If it helps, factor the newest-event selection into a private helper that both functions call, without changing the result of `implement_mover_check` (its one production caller is `_rearm`, `cycle.py:1027`, and two tests call it at `tests/issue_watch/test_predicates.py:766` and `:770`). Add a matrix test in `tests/issue_watch/test_predicates.py` beside `test_implement_mover_check_matrix__i891`.

Acceptance criteria:
- `implement_move_newer` exists with the signature above and a docstring that states the rule.
- The new matrix test covers: no events, events for another Project only, newest event older than `since`, newest event equal to `since` (False), newest event later (True), and two events with the same `created_at` where the later position wins.
- `uv run pytest tests/issue_watch/test_predicates.py -q` passes, including the unchanged `implement_mover_check` tests.

## Task 3: Refuse a re-arm whose Implement move is not newer than the launch

Depends on: Task 1, Task 2

In `_rearm` (`src/superclaude/cli/issue_watch/cycle.py:1027-1062`), after the call to `implement_mover_check` and before `record.rearm`, require `predicates.implement_move_newer(status_events, cfg.project_id, since)` where `since` is the entry's `pending_at`, or its `updated_at` when `pending_at` is None, plus the clock-skew allowance `SKEW_WARN_S` (read its value in `cycle.py` first; it is used near line 809). When it returns False, raise `_Skip("implement_move_not_newer")`; because this happens before `record.rearm`, the store is unchanged by a refusal. Add `"implement_move_not_newer": ("skip", 0)` to `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py` beside the other `implement_*` skips (`audit.py:88-92`), and update the two pinned lists in `tests/issue_watch/test_audit.py` (near lines 85 and 154). Then update every existing re-arm test in `tests/issue_watch/test_cycle.py` whose Status event is dated at or before its entry's `pending_at`, so each one models a real later move. Add the passing-direction test: a later move to Implement still re-arms.

Acceptance criteria:
- The Task 1 test now passes; the run output is saved at `./artifacts/t3-green.log`.
- A new test shows a person's move to Implement made after the launch (later than `pending_at` plus the allowance) still re-arms the entry.
- In the refusal test, the refusal does not perform the re-arm: the entry is still `claimed`, its `rearmed` record and `launches` are unchanged, and the fake launcher received no second call. This is the rule in the comment at `cycle.py:1046-1049`; the test does not require the whole `dispatch.json` to be byte-identical, because a normal cycle still updates the considered time and the last-completed time (`cycle.py:1391-1400`).
- `uv run pytest tests/issue_watch/test_cycle.py tests/issue_watch/test_predicates.py tests/issue_watch/test_audit.py -q` passes.

## Phase 2: Entry and store (record.py)

## Task 4: Add the two entry fields, the pending-save binding and the schema 3 migration

In `src/superclaude/cli/issue_watch/record.py`: add `retry_at: datetime | None = None` and `launch_prompt: str | None = None` at the end of `Entry` (`record.py:72`); set both to None in `_new_entry` (`record.py:501`); validate them in `_entry` (`record.py:187`) with `_opt_time` for `retry_at` and a check for `launch_prompt` of "a `str` of at most 200 characters" (this module does not import `PROMPT_PATTERN`; `cycle.py` applies it at use); add `launch_prompt: str | None = None` to `PendingContext` (`record.py:110`) so `mark_pending` writes it through `**asdict(ctx)` with no other change. Raise `SCHEMA_VERSION` to 3 (`record.py:31`) and register `_migrate_2_to_3` in `MIGRATIONS` (`record.py:277`): every entry gains `launch_prompt: null`; every entry gains `retry_at`, set to that entry's own `updated_at` string when its state is `unknown` and null otherwise (the migration is a pure function with no clock); `schema_version` becomes 3. The migration runs before validation and the loaders catch only `ValueError` and `RecursionError` (`record.py:399-400`), so `_migrate_2_to_3` must leave unchanged any `entries` that is not a dict, and any entry that is not a dict or lacks `state` or `updated_at`, so that validation still rejects the file as `store_invalid` (exit 6) and a damaged store never becomes an uncaught `KeyError` or `TypeError` (exit 1); the existing step at `record.py:272-274` is safe only because it copies the dict. In `src/superclaude/cli/issue_watch/cycle.py`, make `_launch` pass the `prompt` it built (`cycle.py:1295`) into `PendingContext` (`cycle.py:1321-1328`). Update the tests that hard-code store schema 2: `tests/issue_watch/test_cycle.py:5161`; `tests/issue_watch/test_record.py` at lines 132, 181, 461, 559, 1820, 1825, 2406 and 2411; and the case at `tests/issue_watch/test_record.py:484`, which patches `SCHEMA_VERSION` to 3 and should use a number higher than the new real one so the patch stays meaningful. Also update, by reading each: `tests/issue_watch/test_record.py:86-106` (`entry_raw` needs the two new keys, because `_entry` checks the exact key set at `record.py:189`), `:420`, `:509` and `:2416-2417` (these treat version 3 as too new; use 4), `:453` (`V0_STEPS` needs a step for version 2) and `:477` (`set(record.MIGRATIONS) == {1}`); and in `tests/issue_watch/test_cycle.py`, `:3473-3493` (the exact pending-entry dict gains the two keys) and `:5146` (the migrations map needs the step for version 2). Other loaders of the store pass through `migrate` and gain the step with no edit of their own: `cycle.py:1504`, `cli.py:278`, `dispatch.py:233` and `:273`, `first_run.py:294`. The `schema_version=2` arguments at `tests/issue_watch/test_cycle.py:204` and `tests/issue_watch/test_cli.py:1145` describe a config file, not the store, and stay. Add tests for the round trip, a hostile `launch_prompt` (a non-string and a string over 200 characters are refused), `mark_pending` writing the prompt, and the migration (legacy `unknown` entry stamped from its `updated_at`, other states null, `launch_prompt` null).

Acceptance criteria:
- A schema 2 store loads, is migrated to 3 with the stamp rule above, and is saved by a real cycle; a dry run does not save it (`cycle.py:781-782`).
- After a first launch in a test, the entry's `launch_prompt` equals the prompt sent to the fake launcher.
- A damaged store (`{"schema_version": 2}` with no `entries`, and an entry with no `state`) still ends as `store_invalid` (exit 6), and the existing cases at `tests/issue_watch/test_cycle.py:1690` and `tests/issue_watch/test_no_text.py:692` keep their result; a new test covers the two inputs.
- Existing `PendingContext(...)` callers (`tests/issue_watch/test_cycle.py:2477` and `:2034`, `tests/issue_watch/test_dispatch.py:230`, `tests/issue_watch/test_record.py:961`) still construct without change.
- `uv run pytest tests/issue_watch -q` passes.

## Task 5: Add `retry_due`, `RETRY_MAX_AGE` and the transitions T-14 and T-15

Depends on: Task 4

In `src/superclaude/cli/issue_watch/record.py`, beside `BACKOFF` and `LEASE` (`record.py:472-475`) add `RETRY_MAX_AGE = timedelta(hours=24)` and a compiled pattern for Orca's id format `^\d{13}-[0-9a-f]{32}$`. Add the pure function `retry_due(entry: Entry, now: datetime, *, max_age: timedelta = RETRY_MAX_AGE) -> str | None` that returns None when the entry may be replayed as far as local data can tell, else one of: `not_unknown`, `retry_closed`, `retry_no_id`, `retry_id_unusable`, `retry_no_prompt`, `retry_context_changed` (launch_cwd is None), `retry_too_old` (pending_at is None or `now - pending_at >= max_age`), checked in that order. Add T-14 `mark_retry_closed(doc, n, reason, now)`: from an `unknown` entry whose `retry_at` is None only, sets `retry_at = now` and `last_reason` to `retry_started` or `retry_not_attempted` (any other reason raises `ValueError`), leaves `updated_at` unchanged, and raises `TransitionError` through `_refuse` (`record.py:486`) from any other start. Add T-15 `mark_retry_outcome(doc, n, outcome_reason, now)`: from an `unknown` entry with `retry_at` set and `last_reason == "retry_started"` only; `retry_launched` moves the entry to `launched` with `lease_expires_at = now + LEASE` and `updated_at = now`; `retry_unknown`, `retry_refused`, `retry_protocol_fault` and `retry_spawn_error` change only `last_reason`; `operation_id`, `retry_at` and `launches` are always kept; it never calls `mark_unknown`. Add the tests in `tests/issue_watch/test_record.py`.

Acceptance criteria:
- `retry_due` has one test case per reason string and one for None.
- T-14 and T-15 each have table-style cases, and a negative test shows every other state pair for these two functions raises `TransitionError` (`test_t14_table_rejects_unintended_edges`-style).
- A test shows a refused or lost reply leaves `operation_id` and `launches` unchanged and `updated_at` unchanged, and a success sets the lease to 60 minutes after `now`.
- `uv run pytest tests/issue_watch/test_record.py -q` passes.

## Phase 3: Launch layer (launch.py)

## Task 6: Add the gate constant, the replay reply mapping and `Launcher.retry`

In `src/superclaude/cli/issue_watch/launch.py` add: `AUTO_RETRY_ALLOWED = False` with a docstring that follows `GOVERNED_LEVELS_ALLOWED` (`launch.py:49-62`: no config key or environment variable is the switch; flipped only by a reviewed commit); a frozen dataclass `RetryOutcome` with `kind` in `launched`, `unknown`, `refused`, `protocol_fault`, `spawn_error` and a `detail` from a closed set `RETRY_DETAILS`; a tuple `RETRY_REPLY_PATHS` holding the key paths of the success id, the `ok` flag and the error code, marked PROPOSAL and UNVERIFIED like `OPERATION_ID_PATHS` (`launch.py:76-82`), whose values follow the source's section 4.5 (success id at `result.operationId`, error at `error.code`, both stdout JSON); and the pure function `retry_outcome_of(result: CommandResult, expected_id: str) -> RetryOutcome` that applies the seven ordered rows of the source's section 4.5 table (spawn error, timeout, same-id success, exit-0 error envelope, different id, non-zero exit with an error object, everything else), never reading or running any `recoveryCommand`, `nextSteps` or `launchRequest` text. Add `retry(self, orca, worktree, prompt, operation_id, timeout) -> RetryOutcome` to the `Launcher` protocol (`launch.py:332`) and to `OrcaLauncher` (`launch.py:407`): validate the timeout with `_check_timeout`, build the argv only with `retry_argv`, run it with `cwd=str(worktree)`, and map the result with `retry_outcome_of`. Leave `outcome_of`, `launch_argv`, `retry_argv` and `OPERATION_ID_PATHS` unchanged. In `tests/issue_watch/conftest.py` add a scripted `retry` method to `FakeLauncher` (`conftest.py:251`). Add assumed-shape reply fixtures under `tests/issue_watch/fixtures/_assumed_shape/` for a replay success, a refusal and an exit-0 error envelope, and the tests in `tests/issue_watch/test_launch.py`.

Acceptance criteria:
- `tests/issue_watch/test_launch.py` has one case per row of the source's section 4.5 table, including the zero-exit error envelope, the different id and a reply that carries recovery text (which must not change the result or be executed).
- A test shows `OrcaLauncher.retry` runs exactly the argv `retry_argv(orca, worktree, prompt, operation_id)` returns, with `cwd` set to the stored directory, and that the gate constant is False.
- `FakeLauncher.retry` exists, and the dependency wiring case at `tests/issue_watch/test_cli.py:677` still passes.
- `uv run pytest tests/issue_watch/test_launch.py tests/issue_watch/test_cli.py -q` passes.

## Phase 4: The cycle (cycle.py and audit.py)

## Task 7: Add the retry audit reasons

Depends on: Task 6

In `src/superclaude/cli/issue_watch/audit.py` add to `REASON_TABLE` the rows of the source's section 5: entry reasons `retry_started` (exit 0), `retry_launched` (0), `retry_unknown` (7), `retry_refused` (7), `retry_protocol_fault` (7), `retry_spawn_error` (7) and `retry_not_attempted` (0); skip reasons `retry_due` (0) and `retry_stage_changed` (0): nine rows in all, as the source's section 5 counts them. `retry_no_prompt` and `retry_id_unusable` are status-only reasons (source section 5): they are not written to the audit log and get no row. `exit_for` (`cycle.py:507-509`) raises `KeyError` for an unlisted reason, so every reason the pass can write must be present. Update the pinned reason lists and any exit-code table in `tests/issue_watch/test_audit.py` (near lines 85 and 154).

Acceptance criteria:
- Every reason named in the source's section 5 table as written to the audit log is a key of `REASON_TABLE` with the stated kind and exit code.
- A test shows `exit_for` returns 7 for each of `retry_unknown`, `retry_refused`, `retry_protocol_fault` and `retry_spawn_error`, and 0 for `retry_started`, `retry_launched` and `retry_not_attempted`.
- `uv run pytest tests/issue_watch/test_audit.py -q` passes.

## Task 8: Extract the shared launch guards and make the candidate issue optional

Depends on: Task 4

In `src/superclaude/cli/issue_watch/cycle.py` make two behaviour-preserving moves out of `_launch` (`cycle.py:1261-1369`): `_find_orca_or_skip(self) -> str` takes the deadline timeout, `probe_allowance`, `launch.find_orca`, and the `_Skip("budget_exhausted")` or `_Stop("orca_not_found", stamp=True)` outcomes (`cycle.py:1271-1287`); `_origin_gate(self) -> None` takes the tail of the guards: `store.disabled()`, `launch_allowed()`, the origin timeout and `_origin_ok`, and the second `launch_allowed()` (`cycle.py:1302-1318`). `_launch` calls both in the same order as today, keeps its day-cap checks and its `_revalidate` call where they are, and does not change its results. Change `_Cand.issue` (`cycle.py:548`) to `DiscoveredIssue | None`; the two readers that need a value are `_approve` (`c.issue.labels`, `cycle.py:962`, inside `cycle.py:954-974`) and `_examine` (`c.issue.assignees`, `cycle.py:1135`), and the new pass calls neither (it reads `snap.assignees` from a fresh `_revalidate` read, `cycle.py:1211`); guard both without changing behaviour, for example with `assert c.issue is not None`.

Acceptance criteria:
- Every existing test in `tests/issue_watch/test_cycle.py`, `test_cli_e2e.py`, `test_crash_injection.py`, `test_shadow_acceptance.py` and `test_first_run.py` passes without edits.
- `_launch` contains no copy of the moved lines; both helpers are called from `_launch`.
- `uv run pytest tests/issue_watch -q` passes.

## Task 9: Add the recovery pass and the replay

Depends on: Task 3, Task 5, Task 6, Task 7, Task 8

In `src/superclaude/cli/issue_watch/cycle.py` add `_recover_unknown(self)` and `_replay(self, c)` exactly as the source's sections 4.2 to 4.4 and 4.7 specify, and call `_recover_unknown` in `_steps` after `_discover` and before `_candidates` (`cycle.py:758-772`). `_recover_unknown` returns at once when `launch.AUTO_RETRY_ALLOWED` is False; builds the work list from `self.doc.entries` with `record.retry_due(e, now) is None` and `e.launch_cwd == str(cfg.worktree)` (that directory existing), in ascending issue number; reads the claim marker for each entry through `github.marker_comments` and `self._val` (an unreadable marker defers that entry; a hit calls `self._claim(c, None)` and writes a `claimed` decision line); and stops as the source's 4.2 steps 3.1 and 3.3 say: before each entry it stops when `halt` is set or `timeout_for` is None, and it stops the pass after `_replay` returns, whatever the result (a step-2 deferral and a dry-run report included). `_replay` builds `_Cand(n, issue=None, entry=e, approval=<ApprovalResult from the stored approver_id, approval_event_id and approved_at>)` with `c.seen_prior = self.doc.seen_status.get(n)`, then runs the ten steps of the source's 4.4 table: dry-run report (the `retry_due` decision is reported like the other dry-run decisions, `self.would_launch = n` is set as the source says, and nothing is written; because `_commit_shadow` treats a non-null `would_launch` as a launch and then saves the shadow file (`cycle.py:1407-1419`), also set a second attribute `self.would_retry = True` and set `self.halt = True` as a dry-run candidate launch does (`cycle.py:874-875`), so `_candidates` breaks (N-01), and make `_commit_shadow` return before any shadow or dry-run save when it is set); `_find_orca_or_skip`; `_revalidate` (a transient read defers with no write; a definite no, meaning only `revalidation_failed` or an owner or Project skip, closes the allowance with T-14 reason `retry_not_attempted`; a `budget_exhausted` skip (`cycle.py:1189-1190`) and the `implement_source_unknown` and `implement_source_invalid` skips (`cycle.py:1247-1250`) defer without spending the retry); prompt equality, where `launch.build_claim_prompt(n, item.status_name, item.pipeline_name)` must equal the entry's `launch_prompt` (else T-14 `retry_not_attempted` with the skip reason `retry_stage_changed`) and `PROMPT_PATTERN` must match it; the ship gate (`level_gated`, deferred); `_origin_gate`; T-14 `retry_started` and `self._save()`; the second `launch_allowed()` check that restores the previous document without spending the retry; `launcher.retry(orca, cfg.worktree, e.launch_prompt, e.operation_id, LAUNCH_TIMEOUT_S)`; T-15 from the outcome, then `self.halt = True`, `launched_issue` or `attempted_issue`, and `self._cond(reason)`. Add the tests listed under Acceptance criteria to `tests/issue_watch/test_cycle.py`, `tests/issue_watch/test_crash_injection.py` and `tests/issue_watch/test_shadow_acceptance.py` (and `test_first_run.py` where the dry-run bytes are checked).

Acceptance criteria:
- With the gate False, a cycle behaves as before (`test_retry_gate_closed_is_today`: outputs equal today's apart from the schema number, the new keys and the new status fields); the tests that exercise the pass set the gate to True with `monkeypatch`.
- Named cases pass: `test_retry_first_lost_then_retry_launched`, `test_retry_also_lost`, `test_retry_refused_unknown_id`, `test_retry_skipped_marker_present`, `test_retry_write_ahead_crash`, `test_retry_never_reaches_failed_state` (no reply reaches `failed`, `abandoned` or T-4), `test_marker_read_failure_defers_unspent`, `test_retained_undiscovered_entry_requires_all_current_guards`, `test_one_replay_halts_all_dispatch`, `test_returned_recovery_text_is_never_executed`.
- Probe cases pass: a stale prompt slot gives `retry_no_prompt` with no replay; stage drift after approval closes the allowance with `retry_stage_changed`; two `unknown` entries, the first closed by a definite no and the second replayed in the next cycle; a clock step does not open a second replay; a malformed id never reaches Orca; and the source's section 4.9.3 step 3 variant: a replay ends `launched`, then `claimed`, and no re-arm follows.
- Crash cases (before the T-14 save, after it, during the replay, before the final save) show at most one replay across restarts.
- A dry run of a replay leaves the bytes of the store unchanged and creates or rewrites no shadow file and no `dry-run.json` (with no prior shadow file, none exists afterwards), adds nothing to `shadow_launches`, and reports through the existing dry-run output (`would_launch: N`, `cli.py:147-148`) plus the `retry_due` decision; a mixed dry-run case (N-01): one replay-eligible `unknown` entry N plus one eligible fresh issue M, with `would_launch` equal to N's issue number, `shadow_launches` empty, and no shadow file or `dry-run.json` written; no test asserts the string "would retry". `test_first_run.py` still passes.
- Further cases named by the source's section 7 and the requirements' section 6 pass: `test_retry_reservation_save_failure_starts_no_process`; `test_retry_deadline_deferral_and_rollback_after_save`; `test_retry_is_not_charged_to_the_day_cap` (`launches` and the day count unchanged); `test_retry_success_then_lease_expiry_and_late_marker`; reply-envelope cases (an id on stderr only, two conflicting ids, a valid id in the wrong envelope) each mapped by `retry_outcome_of` as the source's 4.5 table says and never to `launched` wrongly; and `test_no_fresh_relaunch_across_failures_and_restarts` (over a lost reply, a refused reply and a restart, `launcher.launch` is never called a second time).
- `test_retained_undiscovered_entry_requires_all_current_guards`: before writing it, read how discovery selects issues and how `set_seen_status` prunes `seen_status` for issues that left discovery (`record.py:794-799`, `predicates.py:349-355`). If the entry's `seen_status` is pruned, the replay is deferred by `implement_source_unknown` and the test asserts exactly that and says so in `./artifacts/t9-notes.md`; otherwise it asserts the replay proceeds through every current guard.
- `uv run pytest tests/issue_watch -q` passes.

## Phase 5: Status and CLI

## Task 10: Report the retry state in `status` and print it in the CLI

Depends on: Task 5, Task 6

In `status_report` (`src/superclaude/cli/issue_watch/cycle.py:1584-1651`) keep building the `retry` list from `unknown` entries that carry an id and a `launch_cwd` (decision D-10) and add to each item `retry_state` (`pending` when `record.retry_due` is None and the gate is on; `closed` when `retry_at` is set; otherwise `not_possible`), `retry_at` (UTC string or null) and `retry_reason` (the `retry_due` reason, or `gate_closed` while `AUTO_RETRY_ALLOWED` is False, or the entry's `last_reason` for `closed`, or, for `pending`, the issue's last skip reason found in the audit tail when there is one). `argv` is printed while the gate is closed and the retry is not closed, as today, and is null while the gate is on and once the retry is closed; the printed prompt comes from `entry.launch_prompt` first and from `launch-prompts.json` for older entries (`cycle.py:1636`). The status command stays read-only. In `src/superclaude/cli/issue_watch/cli.py` (`cli.py:177-185`) print the new fields in the text form; for a closed retry the line says to inspect the session in Orca first and to run `reset N --forfeit-guarantee` only after confirming that no session runs, and says "closed", never "replayed". Update the exact-fields test `test_status_json_has_exactly_the_design_fields` (`tests/issue_watch/test_cli.py:893`) with the three new keys and add cases for each state.

Acceptance criteria:
- `status --json` items carry `retry_state`, `retry_at` and `retry_reason`; a test per state (`pending`, `closed`, `not_possible` with `gate_closed`, `not_possible` with a `retry_due` reason) passes.
- With the gate on, no item has an `argv`; with the gate closed an open item keeps today's argv (the existing cases at `tests/issue_watch/test_cli.py:1006`, `:1034`, `:1202`, `:1213`, `:1222` still pass).
- `status` writes nothing: the existing no-write assertions pass and no store or audit file changes.
- `uv run pytest tests/issue_watch/test_cli.py tests/issue_watch/test_cycle.py -q` passes.

## Phase 6: Gate test and documents

## Task 11: Add the gate coupling test

Depends on: Task 6

Add `tests/issue_watch/test_auto_retry_gate.py`, modelled on the coupling test that guards `GOVERNED_LEVELS_ALLOWED` (find it by searching `tests/` for that constant and its un-skip comment, referenced in the docstring at `launch.py:53-54`). The new test passes while `launch.AUTO_RETRY_ALLOWED` is False and fails when it is True unless `docs/designs/issue-watcher-live-test.md` exists and records a result for each of U1, U2 and U9 (the live-test steps of the source's section 5, listed in `./source.md`). That file does not exist yet and this task does not create it.

Acceptance criteria:
- The test passes in the repository as it stands (gate False) and a second case that sets the constant True with `monkeypatch` and no live-test file fails as designed, shown by `pytest.raises` or an expected-failure marker the file explains in a comment.
- `uv run pytest tests/issue_watch/test_auto_retry_gate.py -q` passes.

## Task 12: Update the watcher design document

Depends on: Task 9

Precondition: the owner has approved the edits to the two design documents in chat (source section 8). If that approval is not recorded in the source's section 12 or in the session by the time this task is reached, do not start it: leave it not started and list it as an open step.

In `docs/designs/issue-watcher.md`, re-read each location and then edit it as the source's section 8 lists: NG-5 (line 76) keeps "no daemon mode, no in-cycle retry" and replaces "no automatic Orca retry" with "at most one automatic Orca replay, next cycle, gated; never a fresh launch"; AC-9 (line 903) is rewritten to the behaviour of Tasks 5, 9 and 10; the design's FR-015 and C20 (line 107) state the full-argv form, because the owner answered Q2 as A; FU-8 (line 881) points to this change; Q2 (line 887) records "A, answered by the owner on 2026-12-02"; the section 7.3 note "unknown: leaves only via claimed or reset" (line 478) gains the replay exit to `launched`; the section 7.4 transition table (from line 481) gains T-14 and T-15 as specified in the source's section 3.3; the section 7.2 entry field table (near line 429) gains `retry_at` and `launch_prompt` and the schema number 3 with its migration.

Acceptance criteria:
- Each of the locations above is changed and no other line of the file is changed.
- The new T-14 and T-15 rows match the behaviour tested in Task 5 (from-state, trigger, to-state and fields).
- A search of the file for "no automatic Orca retry" finds no remaining statement that contradicts the revised NG-5.

## Task 13: Update the setup runbook

Depends on: Task 10

Precondition: the same owner approval as Task 12. Without it, do not start this task and list it as an open step.

In `docs/designs/issue-watcher-setup.md`, re-read each location and then edit it as the source's section 8 lists: section 10 (exit codes and reason codes, starting at line 345; the reason table in 10.2 from line 378) lists the new reasons of Task 7 and `implement_move_not_newer` with their exit codes; section 10.4 (the status command, line 466) lists `retry_state`, `retry_at` and `retry_reason`; section 11.4 (lines 552-562) says the watcher tries the replay once by itself when the gate is on, how `status` shows a closed retry, that the printed command appears only while the gate is closed and is to be run only then, and that a person must inspect the session in Orca before any `reset N --forfeit-guarantee`; the FU-8 row (line 769) points to this change and says the live test (U1 to U12) is still open and the gate is closed.

Acceptance criteria:
- Each of the locations above is changed and no other line of the file is changed.
- The runbook states, in section 11.4, that the live test has not been run and the gate is False, so the watcher does not replay yet.
- The reason names and exit codes in section 10 equal the rows of `REASON_TABLE` after Task 7.

## Task 14: Add the security invariants tests

Depends on: Task 9

In `tests/issue_watch/test_security_invariants.py` (find the file; it exists beside the other watcher tests, and create it only if it does not), add the three cases the source's section 7 lists for it, using the existing fakes: no text of an Orca reply is ever executed or split into a command (a reply carrying `recoveryCommand`, `nextSteps` or `launchRequest` text leaves the argv and the runner calls unchanged); the argv of a replay holds only stored values (the orca path, the stored worktree, the stored prompt and the stored operation id); and a hostile operation id (a shell metacharacter string, an id of the wrong length) never reaches a command because `retry_due` stops it.

Acceptance criteria:
- The three cases exist and pass with `AUTO_RETRY_ALLOWED` set to True by `monkeypatch`, and each fails if the behaviour it names is removed (shown by reading the assertion; no mutation run is required).
- `uv run pytest tests/issue_watch/test_security_invariants.py -q` and `uv run pytest tests/issue_watch -q` pass.
