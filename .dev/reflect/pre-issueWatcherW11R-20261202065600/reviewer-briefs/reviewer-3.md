## T1 card excerpt

## Structural / tech-debt section

- Task order is acyclic (Task 14 depends on Task 9; Tasks 12 and 13 on 9 and 10). The docs tasks are gated on an approval not yet recorded, so a run without it ends with two open tasks.
- Task 9 grew (dry-run attribute, stop rules, definite-no list, four extra case groups); it is the largest task and the one most likely to be split.

This is a scoped re-review. The plan was regenerated after a first review (prior merged card: .dev/reflect/pre-issueWatcherW11R-20261202063418/merged-card.md, 6 blocking findings B1-B6 are listed in .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/source.md lines 445-465 as the Revision 1 section). The plan diff against the first plan is in .dev/reflect/pre-issueWatcherW11R-20261202065600/artifacts/plan.diff. For each of the six prior blocking findings decide `resolved`, `open` or `regressed` by comparing the defect with the changed text, and grade any NEW finding by the rule below. Do not re-raise the Medium findings M-07..M-15 unless the new text makes one worse.

Return one reflection card in your reply (the orchestrator saves it). Begin with `persona: refactorer`. First list the six prior blockers B1..B6 with a verdict each (resolved|open|regressed) and one line of evidence with a file:line. Then new findings as `F<n> [Blocking|Medium|Note] <claim>` with a file:line citation and the consequence (what changes if the text is corrected). Blocking only for Decision (a named decision, acceptance check or quoted number would change), Missing (a spec-named deliverable absent) or Safety (data loss, exposure, or acting outside declared scope); say which. Check any file:line you cite by reading it. A zero-new-finding result is valid if you state what you checked. End with `calibrated self-confidence: <0-1>`.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-02T06:28:44Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-819 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-819

### .dev/reflect/pre-issueWatcherW11R-20261202065600/artifacts/plan.diff:1-57

````markdown
6c6
< slug: TASK-WF-issueWatcherW11R-20261202-062844
---
> slug: TASK-WF-issueWatcherW11R-20261202-065326
23c23,24
< - The source's section 12 records the owner's answers: Q2 is A, OQ-ID is yes (filed as issue 1062), OQ-IMPL is no (the repair is part of this work), DQ-1 is yes (design decisions D-2, D-3 and D-6 stand).
---
> - The source's section 12 records the owner's answers: Q2 is A, OQ-ID is yes (filed as issue 1062), OQ-IMPL is no (the repair is part of this work), DQ-1 is yes (design decisions D-2, D-3 and D-6 stand). The source's section 8 also says edits to the two design documents need the owner's approval in chat first; no such approval is recorded in section 12, so Tasks 12 and 13 do not start until it is recorded in chat, and a run without it leaves them not started and lists them as open.
> - The source's Revision 1 section lists the findings of the review of the first plan; this plan fixes its six blocking findings and does not repeat its Medium findings. W11 is harmless to merge while `AUTO_RETRY_ALLOWED` is False; the gate stays closed until the operation-id path fix (source section 9, step 1) and the live test are done, and the pull request says so.
54c55
< - In the refusal test, the bytes of `dispatch.json` are identical before and after the cycle, which is the rule stated in the comment at `cycle.py:1046-1049`.
---
> - In the refusal test, the refusal does not perform the re-arm: the entry is still `claimed`, its `rearmed` record and `launches` are unchanged, and the fake launcher received no second call. This is the rule in the comment at `cycle.py:1046-1049`; the test does not require the whole `dispatch.json` to be byte-identical, because a normal cycle still updates the considered time and the last-completed time (`cycle.py:1391-1400`).
61c62
< In `src/superclaude/cli/issue_watch/record.py`: add `retry_at: datetime | None = None` and `launch_prompt: str | None = None` at the end of `Entry` (`record.py:72`); set both to None in `_new_entry` (`record.py:501`); validate them in `_entry` (`record.py:187`) with `_opt_time` for `retry_at` and a check for `launch_prompt` of "a `str` of at most 200 characters" (this module does not import `PROMPT_PATTERN`; `cycle.py` applies it at use); add `launch_prompt: str | None = None` to `PendingContext` (`record.py:110`) so `mark_pending` writes it through `**asdict(ctx)` with no other change. Raise `SCHEMA_VERSION` to 3 (`record.py:31`) and register `_migrate_2_to_3` in `MIGRATIONS` (`record.py:277`): every entry gains `launch_prompt: null`; every entry gains `retry_at`, set to that entry's own `updated_at` string when its state is `unknown` and null otherwise (the migration is a pure function with no clock); `schema_version` becomes 3. In `src/superclaude/cli/issue_watch/cycle.py`, make `_launch` pass the `prompt` it built (`cycle.py:1295`) into `PendingContext` (`cycle.py:1321-1328`). Update the tests that hard-code store schema 2: `tests/issue_watch/test_cycle.py:5161`; `tests/issue_watch/test_record.py` at lines 132, 181, 461, 559, 1820, 1825, 2406 and 2411; and the case at `tests/issue_watch/test_record.py:484`, which patches `SCHEMA_VERSION` to 3 and needs a number higher than the new real one. The `schema_version=2` arguments at `tests/issue_watch/test_cycle.py:204` and `tests/issue_watch/test_cli.py:1145` describe a config file, not the store, and stay. Add tests for the round trip, a hostile `launch_prompt` (a non-string and a string over 200 characters are refused), `mark_pending` writing the prompt, and the migration (legacy `unknown` entry stamped from its `updated_at`, other states null, `launch_prompt` null).
---
> In `src/superclaude/cli/issue_watch/record.py`: add `retry_at: datetime | None = None` and `launch_prompt: str | None = None` at the end of `Entry` (`record.py:72`); set both to None in `_new_entry` (`record.py:501`); validate them in `_entry` (`record.py:187`) with `_opt_time` for `retry_at` and a check for `launch_prompt` of "a `str` of at most 200 characters" (this module does not import `PROMPT_PATTERN`; `cycle.py` applies it at use); add `launch_prompt: str | None = None` to `PendingContext` (`record.py:110`) so `mark_pending` writes it through `**asdict(ctx)` with no other change. Raise `SCHEMA_VERSION` to 3 (`record.py:31`) and register `_migrate_2_to_3` in `MIGRATIONS` (`record.py:277`): every entry gains `launch_prompt: null`; every entry gains `retry_at`, set to that entry's own `updated_at` string when its state is `unknown` and null otherwise (the migration is a pure function with no clock); `schema_version` becomes 3. The migration runs before validation and the loaders catch only `ValueError` and `RecursionError` (`record.py:399-400`), so `_migrate_2_to_3` must leave unchanged any `entries` that is not a dict, and any entry that is not a dict or lacks `state` or `updated_at`, so that validation still rejects the file as `store_invalid` (exit 6) and a damaged store never becomes an uncaught `KeyError` or `TypeError` (exit 1); the existing step at `record.py:272-274` is safe only because it copies the dict. In `src/superclaude/cli/issue_watch/cycle.py`, make `_launch` pass the `prompt` it built (`cycle.py:1295`) into `PendingContext` (`cycle.py:1321-1328`). Update the tests that hard-code store schema 2: `tests/issue_watch/test_cycle.py:5161`; `tests/issue_watch/test_record.py` at lines 132, 181, 461, 559, 1820, 1825, 2406 and 2411; and the case at `tests/issue_watch/test_record.py:484`, which patches `SCHEMA_VERSION` to 3 and should use a number higher than the new real one so the patch stays meaningful. Also update, by reading each: `tests/issue_watch/test_record.py:86-106` (`entry_raw` needs the two new keys, because `_entry` checks the exact key set at `record.py:189`), `:420`, `:509` and `:2416-2417` (these treat version 3 as too new; use 4), `:453` (`V0_STEPS` needs a step for version 2) and `:477` (`set(record.MIGRATIONS) == {1}`); and in `tests/issue_watch/test_cycle.py`, `:3473-3493` (the exact pending-entry dict gains the two keys) and `:5146` (the migrations map needs the step for version 2). Other loaders of the store pass through `migrate` and gain the step with no edit of their own: `cycle.py:1504`, `cli.py:278`, `dispatch.py:233` and `:273`, `first_run.py:294`. The `schema_version=2` arguments at `tests/issue_watch/test_cycle.py:204` and `tests/issue_watch/test_cli.py:1145` describe a config file, not the store, and stay. Add tests for the round trip, a hostile `launch_prompt` (a non-string and a string over 200 characters are refused), `mark_pending` writing the prompt, and the migration (legacy `unknown` entry stamped from its `updated_at`, other states null, `launch_prompt` null).
66c67,68
< - Existing `PendingContext(...)` callers (`tests/issue_watch/test_cycle.py:2476` and `:2030`, `tests/issue_watch/test_dispatch.py:227`, `tests/issue_watch/test_record.py:961`) still construct without change.
---
> - A damaged store (`{"schema_version": 2}` with no `entries`, and an entry with no `state`) still ends as `store_invalid` (exit 6), and the existing cases at `tests/issue_watch/test_cycle.py:1690` and `tests/issue_watch/test_no_text.py:692` keep their result; a new test covers the two inputs.
> - Existing `PendingContext(...)` callers (`tests/issue_watch/test_cycle.py:2477` and `:2034`, `tests/issue_watch/test_dispatch.py:230`, `tests/issue_watch/test_record.py:961`) still construct without change.
99c101
< In `src/superclaude/cli/issue_watch/audit.py` add to `REASON_TABLE` the rows of the source's section 5: entry reasons `retry_started` (exit 0), `retry_launched` (0), `retry_unknown` (7), `retry_refused` (7), `retry_protocol_fault` (7), `retry_spawn_error` (7) and `retry_not_attempted` (0); skip reasons `retry_due` (0), `retry_stage_changed` (0), `retry_no_prompt` (0) and `retry_id_unusable` (0). `exit_for` (`cycle.py:507-509`) raises `KeyError` for an unlisted reason, so every reason the pass can write must be present. Update the pinned reason lists and any exit-code table in `tests/issue_watch/test_audit.py` (near lines 85 and 154).
---
> In `src/superclaude/cli/issue_watch/audit.py` add to `REASON_TABLE` the rows of the source's section 5: entry reasons `retry_started` (exit 0), `retry_launched` (0), `retry_unknown` (7), `retry_refused` (7), `retry_protocol_fault` (7), `retry_spawn_error` (7) and `retry_not_attempted` (0); skip reasons `retry_due` (0) and `retry_stage_changed` (0): nine rows in all, as the source's section 5 counts them. `retry_no_prompt` and `retry_id_unusable` are status-only reasons (source section 5): they are not written to the audit log and get no row. `exit_for` (`cycle.py:507-509`) raises `KeyError` for an unlisted reason, so every reason the pass can write must be present. Update the pinned reason lists and any exit-code table in `tests/issue_watch/test_audit.py` (near lines 85 and 154).
110c112
< In `src/superclaude/cli/issue_watch/cycle.py` make two behaviour-preserving moves out of `_launch` (`cycle.py:1261-1369`): `_find_orca_or_skip(self) -> str` takes the deadline timeout, `probe_allowance`, `launch.find_orca`, and the `_Skip("budget_exhausted")` or `_Stop("orca_not_found", stamp=True)` outcomes (`cycle.py:1271-1287`); `_origin_gate(self) -> None` takes the tail of the guards: `store.disabled()`, `launch_allowed()`, the origin timeout and `_origin_ok`, and the second `launch_allowed()` (`cycle.py:1302-1318`). `_launch` calls both in the same order as today, keeps its day-cap checks and its `_revalidate` call where they are, and does not change its results. Change `_Cand.issue` (`cycle.py:548`) to `DiscoveredIssue | None`; the only reader that needs a value is `_approve` (`cycle.py:954-974`), which the new pass never calls, and any type-checker complaint must be answered without changing behaviour.
---
> In `src/superclaude/cli/issue_watch/cycle.py` make two behaviour-preserving moves out of `_launch` (`cycle.py:1261-1369`): `_find_orca_or_skip(self) -> str` takes the deadline timeout, `probe_allowance`, `launch.find_orca`, and the `_Skip("budget_exhausted")` or `_Stop("orca_not_found", stamp=True)` outcomes (`cycle.py:1271-1287`); `_origin_gate(self) -> None` takes the tail of the guards: `store.disabled()`, `launch_allowed()`, the origin timeout and `_origin_ok`, and the second `launch_allowed()` (`cycle.py:1302-1318`). `_launch` calls both in the same order as today, keeps its day-cap checks and its `_revalidate` call where they are, and does not change its results. Change `_Cand.issue` (`cycle.py:548`) to `DiscoveredIssue | None`; the two readers that need a value are `_approve` (`c.issue.labels`, `cycle.py:962`, inside `cycle.py:954-974`) and `_examine` (`c.issue.assignees`, `cycle.py:1135`), and the new pass calls neither (it reads `snap.assignees` from a fresh `_revalidate` read, `cycle.py:1211`); guard both without changing behaviour, for example with `assert c.issue is not None`.
121c123
< In `src/superclaude/cli/issue_watch/cycle.py` add `_recover_unknown(self)` and `_replay(self, c)` exactly as the source's sections 4.2 to 4.4 and 4.7 specify, and call `_recover_unknown` in `_steps` after `_discover` and before `_candidates` (`cycle.py:758-772`). `_recover_unknown` returns at once when `launch.AUTO_RETRY_ALLOWED` is False; builds the work list from `self.doc.entries` with `record.retry_due(e, now) is None` and `e.launch_cwd == str(cfg.worktree)` (that directory existing), in ascending issue number; reads the claim marker for each entry through `github.marker_comments` and `self._val` (an unreadable marker defers that entry; a hit calls `self._claim(c, None)` and writes a `claimed` decision line); and stops after the first entry that reaches revalidation. `_replay` builds `_Cand(n, issue=None, entry=e, approval=<ApprovalResult from the stored approver_id, approval_event_id and approved_at>)` with `c.seen_prior = self.doc.seen_status.get(n)`, then runs the ten steps of the source's 4.4 table: dry-run report (`retry_due` decision, `would_launch` set, nothing written); `_find_orca_or_skip`; `_revalidate` (a transient read defers with no write; a definite no closes the allowance with T-14 reason `retry_not_attempted`); prompt equality, where `launch.build_claim_prompt(n, item.status_name, item.pipeline_name)` must equal the entry's `launch_prompt` (else T-14 `retry_not_attempted` with the skip reason `retry_stage_changed`) and `PROMPT_PATTERN` must match it; the ship gate (`level_gated`, deferred); `_origin_gate`; T-14 `retry_started` and `self._save()`; the second `launch_allowed()` check that restores the previous document without spending the retry; `launcher.retry(orca, cfg.worktree, e.launch_prompt, e.operation_id, LAUNCH_TIMEOUT_S)`; T-15 from the outcome, then `self.halt = True`, `launched_issue` or `attempted_issue`, and `self._cond(reason)`. Add the tests listed under Acceptance criteria to `tests/issue_watch/test_cycle.py`, `tests/issue_watch/test_crash_injection.py` and `tests/issue_watch/test_shadow_acceptance.py` (and `test_first_run.py` where the dry-run bytes are checked).
---
> In `src/superclaude/cli/issue_watch/cycle.py` add `_recover_unknown(self)` and `_replay(self, c)` exactly as the source's sections 4.2 to 4.4 and 4.7 specify, and call `_recover_unknown` in `_steps` after `_discover` and before `_candidates` (`cycle.py:758-772`). `_recover_unknown` returns at once when `launch.AUTO_RETRY_ALLOWED` is False; builds the work list from `self.doc.entries` with `record.retry_due(e, now) is None` and `e.launch_cwd == str(cfg.worktree)` (that directory existing), in ascending issue number; reads the claim marker for each entry through `github.marker_comments` and `self._val` (an unreadable marker defers that entry; a hit calls `self._claim(c, None)` and writes a `claimed` decision line); and stops as the source's 4.2 steps 3.1 and 3.3 say: before each entry it stops when `halt` is set or `timeout_for` is None, and it stops the pass after `_replay` returns, whatever the result (a step-2 deferral and a dry-run report included). `_replay` builds `_Cand(n, issue=None, entry=e, approval=<ApprovalResult from the stored approver_id, approval_event_id and approved_at>)` with `c.seen_prior = self.doc.seen_status.get(n)`, then runs the ten steps of the source's 4.4 table: dry-run report (the `retry_due` decision is reported like the other dry-run decisions, `self.would_launch = n` is set as the source says, and nothing is written; because `_commit_shadow` treats a non-null `would_launch` as a launch and then saves the shadow file (`cycle.py:1407-1419`), also set a second attribute `self.would_retry = True` and make `_commit_shadow` return before any shadow or dry-run save when it is set); `_find_orca_or_skip`; `_revalidate` (a transient read defers with no write; a definite no, meaning only `revalidation_failed` or an owner or Project skip, closes the allowance with T-14 reason `retry_not_attempted`; a `budget_exhausted` skip (`cycle.py:1189-1190`) and the `implement_source_unknown` and `implement_source_invalid` skips (`cycle.py:1247-1250`) defer without spending the retry); prompt equality, where `launch.build_claim_prompt(n, item.status_name, item.pipeline_name)` must equal the entry's `launch_prompt` (else T-14 `retry_not_attempted` with the skip reason `retry_stage_changed`) and `PROMPT_PATTERN` must match it; the ship gate (`level_gated`, deferred); `_origin_gate`; T-14 `retry_started` and `self._save()`; the second `launch_allowed()` check that restores the previous document without spending the retry; `launcher.retry(orca, cfg.worktree, e.launch_prompt, e.operation_id, LAUNCH_TIMEOUT_S)`; T-15 from the outcome, then `self.halt = True`, `launched_issue` or `attempted_issue`, and `self._cond(reason)`. Add the tests listed under Acceptance criteria to `tests/issue_watch/test_cycle.py`, `tests/issue_watch/test_crash_injection.py` and `tests/issue_watch/test_shadow_acceptance.py` (and `test_first_run.py` where the dry-run bytes are checked).
128c130,132
< - A dry run leaves the bytes of the store and the shadow file unchanged, prints "would retry", and adds nothing to `shadow_launches`; `test_first_run.py` still passes.
---
> - A dry run of a replay leaves the bytes of the store unchanged and creates or rewrites no shadow file and no `dry-run.json` (with no prior shadow file, none exists afterwards), adds nothing to `shadow_launches`, and reports through the existing dry-run output (`would_launch: N`, `cli.py:147-148`) plus the `retry_due` decision; no test asserts the string "would retry". `test_first_run.py` still passes.
> - Further cases named by the source's section 7 and the requirements' section 6 pass: `test_retry_reservation_save_failure_starts_no_process`; `test_retry_deadline_deferral_and_rollback_after_save`; `test_retry_is_not_charged_to_the_day_cap` (`launches` and the day count unchanged); `test_retry_success_then_lease_expiry_and_late_marker`; reply-envelope cases (an id on stderr only, two conflicting ids, a valid id in the wrong envelope) each mapped by `retry_outcome_of` as the source's 4.5 table says and never to `launched` wrongly; and `test_no_fresh_relaunch_across_failures_and_restarts` (over a lost reply, a refused reply and a restart, `launcher.launch` is never called a second time).
> - `test_retained_undiscovered_entry_requires_all_current_guards`: before writing it, read how discovery selects issues and how `set_seen_status` prunes `seen_status` for issues that left discovery (`record.py:794-799`, `predicates.py:349-355`). If the entry's `seen_status` is pruned, the replay is deferred by `implement_source_unknown` and the test asserts exactly that and says so in `./artifacts/t9-notes.md`; otherwise it asserts the replay proceeds through every current guard.
160a165,166
> Precondition: the owner has approved the edits to the two design documents in chat (source section 8). If that approval is not recorded in the source's section 12 or in the session by the time this task is reached, do not start it: leave it not started and list it as an open step.
> 
171a178,179
> Precondition: the same owner approval as Task 12. Without it, do not start this task and list it as an open step.
> 
177a186,195
> 
> ## Task 14: Add the security invariants tests
> 
> Depends on: Task 9
> 
> In `tests/issue_watch/test_security_invariants.py` (find the file; it exists beside the other watcher tests, and create it only if it does not), add the three cases the source's section 7 lists for it, using the existing fakes: no text of an Orca reply is ever executed or split into a command (a reply carrying `recoveryCommand`, `nextSteps` or `launchRequest` text leaves the argv and the runner calls unchanged); the argv of a replay holds only stored values (the orca path, the stored worktree, the stored prompt and the stored operation id); and a hostile operation id (a shell metacharacter string, an id of the wrong length) never reaches a command because `retry_due` stops it.
> 
> Acceptance criteria:
> - The three cases exist and pass with `AUTO_RETRY_ALLOWED` set to True by `monkeypatch`, and each fails if the behaviour it names is removed (shown by reading the assertion; no mutation run is required).
> - `uv run pytest tests/issue_watch/test_security_invariants.py -q` and `uv run pytest tests/issue_watch -q` pass.
````

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/TASK-WF-issueWatcherW11R-20261202-065326.md:25-60

````markdown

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
````

### src/superclaude/cli/issue_watch/record.py:255-300

````python
    if not isinstance(seen_status, dict) or not isinstance(rearmed, dict):
        raise _invalid()
    if not isinstance(consumed_log, list):
        raise _invalid()
    return StoreDoc(
        schema_version=raw["schema_version"],
        created_at=_time(raw["created_at"]),
        next_permitted_at=_opt_time(raw["next_permitted_at"]),
        last_completed_cycle_at=_opt_time(raw["last_completed_cycle_at"]),
        considered={_issue_key(k): _time(v) for k, v in considered.items()},
        consumed_log=tuple(_time(t) for t in consumed_log),
        entries={_issue_key(k): _entry(k, v) for k, v in entries.items()},
        seen_status={_issue_key(k): _seen(v) for k, v in seen_status.items()},
        rearmed={_issue_key(k): _time(v) for k, v in rearmed.items()},
    )


def _migrate_1_to_2(doc: dict) -> dict:
    """Version 1 to 2: add the empty ``seen_status`` and ``rearmed`` maps."""
    return {**doc, "schema_version": 2, "seen_status": {}, "rearmed": {}}


MIGRATIONS: dict[int, Callable[[dict], dict]] = {1: _migrate_1_to_2}
"""Version v -> pure function producing the v + 1 document."""


def migrate(
    doc: object, migrations: Mapping[int, Callable[[dict], dict]] = MIGRATIONS
) -> dict:
    """Return ``doc`` raised to ``SCHEMA_VERSION`` by chaining ``migrations``.

    A document already at ``SCHEMA_VERSION`` is returned as is; this function
    never mutates ``doc``. A ``schema_version`` that is not an ``int``, is
    higher than ``SCHEMA_VERSION`` or has no registered step, or a step whose
    result is not a dict at the next version, raises
    ``StoreError("store_invalid")``. ``migrations`` is the test seam (design
    section 7.2).
    """
    if not isinstance(doc, dict):
        raise _invalid()
    version = doc.get("schema_version")
    if not _is_int(version) or version > SCHEMA_VERSION:
        raise _invalid()
    while version < SCHEMA_VERSION:
        step = migrations.get(version)
        if step is None:
````

### src/superclaude/cli/issue_watch/record.py:385-410

````python
        Raises ``StoreError("store_missing")`` for a missing file and
        ``StoreError("store_invalid")`` for an unreadable, unparseable or invalid
        one (NFR-011). ``migrated`` tells the caller whether a save is due.
        """
        self.migrated = False
        try:
            data = (self.state_dir / STORE_FILE).read_bytes()
        except FileNotFoundError:
            raise StoreError("store_missing") from None
        except OSError:
            raise _invalid() from None
        try:
            raw = json.loads(data)
            version = raw.get("schema_version") if isinstance(raw, dict) else None
            doc = validate(migrate(raw, self.migrations))
        except (ValueError, RecursionError):  # deep nesting is a RecursionError
            raise _invalid() from None
        self.migrated = version != SCHEMA_VERSION
        return doc

    def save(self, doc: StoreDoc) -> None:
        """Write ``doc`` atomically, force mode 0600, then fsync ``state_dir``."""
        from superclaude.cli.swarm.atomic import write_prepared_bytes  # C18

        text = json.dumps(_to_raw(doc), sort_keys=True, indent=2, ensure_ascii=True)
        path = self.state_dir / STORE_FILE
````

## Coverage slice

| Requirement | Source line | Status | Tasks | Method |
|---|---|---|---|---|
| T-14 | 23 | covered | [5, 9, 12] | exact |
| T-15 | 23 | covered | [5, 9, 12] | exact |
| T-4 | 82 | covered | [9] | exact |
| INF-001: One new method `_recover_unknown`, called in `_steps` after `_discover | 17 | covered | [9] | containment |
| INF-002: How many entries the pass revalidates per cycle | At most one | 18 | covered | [9] | containment |
| INF-003: Closes the entry's allowance with reason `retry_not_attempted`; the en | 19 | covered | [9] | containment |
| INF-005: After `_revalidate` returns the live Project item, rebuild the prompt  | 21 | covered | [9] | containment |
| INF-006: The schema 3 step stamps each `unknown` entry's `retry_at` with that e | 22 | covered | [4] | containment |
| INF-008: Extract two helpers from `_launch` and call them from both `_launch` a | 25 | covered | [8] | containment |
| INF-009: Unchanged: the `retry` list holds only `unknown` entries with an id an | 26 | covered | [9] | containment |
| INF-012: Change it to `DiscoveredIssue | None`. | 154 | covered | [8] | containment |
| INF-015: `_Cand.issue` optional; `_find_orca_or_skip` and `_origin_gate` extrac | 372 | covered | [9] | containment |
| INF-026: and a task for `tests/issue_watch/test_security_invariants.py` | 454 | covered | [14] | containment |
