## T1 card excerpt

## Root cause / deviation section

1. Each prior blocking finding has a matching edit in the plan: B1 and B2 in Task 9 (`would_retry` attribute, `_commit_shadow` return, dry-run output named as `would_launch: N` plus the `retry_due` decision); B3 as a Precondition under Tasks 12 and 13 and a line in Constraints; B4 in Task 4 (migration passes damaged entries through) with a new acceptance bullet; B5 in Task 3 acceptance (entry still `claimed`, no second launch, no whole-file byte check); B6 in Task 9 acceptance (six named cases) and the new Task 14.
2. Not verified by this card: whether an early return in `_commit_shadow` when `would_retry` is set skips any other bookkeeping the same dry-run cycle needs (cycle.py:1403-1419 was read only in the first review); whether a dry run prints a `retry_due` decision line at all (the existing dry-run decision output was not read); whether `tests/issue_watch/test_security_invariants.py` exists (Task 14 says to find it and create it only if absent).
3. Tasks 7 and 13 now agree on nine audit rows; Task 9's probe case still names `retry_no_prompt` as the result of a stale prompt slot, which is a status-only reason (read from `retry_due`), not an audit row.
4. The medium finding M-12 (retained undiscovered Implement entry) is handled by a read-first instruction in Task 9, not by a decision.

This is a scoped re-review. The plan was regenerated after a first review (prior merged card: .dev/reflect/pre-issueWatcherW11R-20261202063418/merged-card.md, 6 blocking findings B1-B6 are listed in .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/source.md lines 445-465 as the Revision 1 section). The plan diff against the first plan is in .dev/reflect/pre-issueWatcherW11R-20261202065600/artifacts/plan.diff. For each of the six prior blocking findings decide `resolved`, `open` or `regressed` by comparing the defect with the changed text, and grade any NEW finding by the rule below. Do not re-raise the Medium findings M-07..M-15 unless the new text makes one worse.

Return one reflection card in your reply (the orchestrator saves it). Begin with `persona: analyzer`. First list the six prior blockers B1..B6 with a verdict each (resolved|open|regressed) and one line of evidence with a file:line. Then new findings as `F<n> [Blocking|Medium|Note] <claim>` with a file:line citation and the consequence (what changes if the text is corrected). Blocking only for Decision (a named decision, acceptance check or quoted number would change), Missing (a spec-named deliverable absent) or Safety (data loss, exposure, or acting outside declared scope); say which. Check any file:line you cite by reading it. A zero-new-finding result is valid if you state what you checked. End with `calibrated self-confidence: <0-1>`.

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

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/source.md:445-465

````markdown
## Revision 1: findings of the review of the first plan, to be fixed by this regenerated plan

The plan generated from this design first (package `TASK-WF-issueWatcherW11R-20261202-062844`) was reviewed by `/sc:reflect --mode pre` (report `.dev/reflect/pre-issueWatcherW11R-20261202063418/REPORT.md`, merged card `merged-card.md` in the same folder). The design above is unchanged. The new plan must fix these six blocking findings:

- **B1 (dry run and the shadow file).** `_commit_shadow` (`cycle.py:1407-1419`) treats a non-null `would_launch` as a launch and then saves the shadow file, so a replay dry run that sets `would_launch` writes it. The plan must say how the replay dry run reports without that save: carry the report in a separate attribute, or make `_commit_shadow` ignore a replay report; and the acceptance check must test that the store bytes and the shadow file are unchanged.
- **B2 (dry-run output).** No source text says a dry run "prints 'would retry'". The dry run prints `would_launch: N` (`cli.py:147-148`). The plan must name the real output the test asserts (the `retry_due` decision line and the `would_launch` report) or name the `cli.py` change that prints something new.
- **B3 (docs approval).** Section 8 says docs edits need the owner's approval in chat before they are made. The plan's two document tasks must carry that as a precondition: they do not start until the approval is recorded in chat; without it they stay not started and are listed as open.
- **B4 (damaged store and the migration).** `migrate` runs before validation and the loaders catch only `ValueError` and `RecursionError` (`record.py:399-400`). `_migrate_2_to_3` must pass through unchanged any `entries` that is not a dict and any entry that is not a dict or lacks `state` or `updated_at`, so that validation still rejects the file (`store_invalid`, exit 6); a test must cover `{"schema_version": 2}` and an entry without `state`, and the existing cases `tests/issue_watch/test_cycle.py:1690` and `tests/issue_watch/test_no_text.py:692` must keep their result.
- **B5 (re-arm refusal acceptance).** The refusal test must show that the refusal does not perform the re-arm (the entry stays `claimed`, `rearmed` is unchanged, no second launch); it must not require the whole `dispatch.json` to be byte-identical across a cycle, because a normal cycle still updates the considered time and the last-completed time (`cycle.py:1391-1400`).
- **B6 (test inventory).** The plan's acceptance criteria must name each case of section 7 and of the requirements' section 6 tests: reservation-save failure starts no process; deadline deferral and rollback after the save; no day-cap charge; successful replay then lease expiry and a late marker; replies with an id on stderr, conflicting ids, and a valid id in the wrong envelope; no fresh relaunch across failures and restarts; and a task for `tests/issue_watch/test_security_invariants.py` (no reply text is run, the argv holds only stored values, a hostile id never reaches a command).

The new plan must also not repeat these Medium findings:

- **M-07.** `retry_no_prompt` and `retry_id_unusable` are status-only reasons (section 5): they are not rows of `REASON_TABLE` (source counts nine audit rows).
- **M-08.** The recovery pass stops after `_replay` whatever its result, and first stops when `halt` is set or `timeout_for` is None (section 4.2 steps 3.1 and 3.3).
- **M-09.** In `_replay` a definite no is only `revalidation_failed` or an owner or Project skip; `budget_exhausted` and the `implement_source_*` skips defer without spending the retry.
- **M-10.** The test edits for schema 3 also include `tests/issue_watch/test_record.py` lines 86-106, 420, 453, 477, 509 and 2417 and `tests/issue_watch/test_cycle.py` lines 3473 and 5146.
- **M-11.** `_Cand.issue` has two readers that need a value: `_approve` (`cycle.py:962`) and `_examine` (`cycle.py:1135`).
- **M-12.** A retained undiscovered Implement entry may fail the replay's source check, because `set_seen_status` prunes `seen_status` for undiscovered issues (`record.py:794-799`) and `implement_source_check` gives `implement_source_unknown` for a missing status (`predicates.py:349-355`). Section 7.2's case for it is unconfirmed: the plan's task must first read how discovery selects issues and then either keep the case or state what the test expects.
- **M-14.** Step 1 of section 9 (the operation-id path fix) is not in this plan; W11 is harmless to merge while `AUTO_RETRY_ALLOWED` is False, and the pull request says the gate stays closed until step 1 and the live test are done.
- **M-15.** Section 7.2's case "Implement entry skipped" contradicts D-8 and section 4.9 and is not a test of this plan.
````

### src/superclaude/cli/issue_watch/cycle.py:1385-1420

````python
    def _commit_store(self) -> None:
        doc = self.doc
        if doc is None:
            return
        now = self.now()
        changed = self.dirty
        if self.examined and self.discovered is not None:
            numbers = [i.number for i in self.discovered]
            doc = record.set_considered(doc, self.examined, numbers, now)
            changed = True
        if self.stop_reason is None and self._exit() == 0:
            doc = record.set_last_completed(doc, now)  # step 14
            changed = True
        if changed:
            self.doc = record.prune_consumed_log(doc, now)
            self.deps.store.save(self.doc)
            self.dirty = False

    def _commit_shadow(self) -> None:
        shadow = self.shadow
        if shadow is None or self.discovered is None:
            return
        launched = self.would_launch is not None
        if not (self.examined or launched or self.shadow_reset):
            return
        now = self.now()
        keep = {i.number for i in self.discovered}
        considered = {n: t for n, t in shadow.considered.items() if n in keep}
        considered.update((n, now) for n in self.examined if n in keep)
        cutoff = now - record.DAY_CAP_WINDOW
        launches = tuple(t for t in shadow.shadow_launches if t > cutoff)
        record.save_dry_run(
            self.deps.store.state_dir,
            record.DryRunDoc(considered=considered, shadow_launches=launches),
        )

````

### src/superclaude/cli/issue_watch/cli.py:120-190

````python
    "--dry-run",
    is_flag=True,
    help="Read and decide, but write no store and never call Orca.",
)
@_config_option
def once_command(dry_run: bool, config_path: Path) -> None:
    """Run one poll cycle and exit with its code (design 4.3)."""
    config = _load_config(config_path)
    try:
        result = cycle.run_cycle(build_deps(config), dry_run)
    except Exception as exc:  # never SystemExit, KeyboardInterrupt or BaseException
        # [PROPOSAL] (Gate C fix C-3, executor decision): reason cycle_crashed,
        # exit 1. The lock is already released by its context manager. Only the
        # exception class name is printed, never its message (it may hold text).
        audit.stderr_fallback("cycle_crashed", _EXIT_CRASH)
        click.echo(f"issue-watch: cycle_crashed: {type(exc).__name__}", err=True)
        sys.exit(_EXIT_CRASH)
    click.echo(f"cycle: {result.reason}")
    click.echo(f"exit: {result.exit_code}")
    # One line each, only the number: the dispatcher reads these from a child's output (R26).
    if result.launched_issue is not None:
        click.echo(f"launched: {result.launched_issue}")
    if result.attempted_issue is not None:
        click.echo(f"attempted: {result.attempted_issue}")
    if dry_run:
        if result.probe is not None:
            click.echo(f"probe: {result.probe}")
        if result.would_launch is not None:
            click.echo(f"would_launch: {result.would_launch}")
    sys.exit(result.exit_code)


def _print_status(report: dict) -> None:
    """The text form of ``status`` (design 10.2)."""
    age = report["last_completed_cycle_age_seconds"]
    click.echo(f"healthy: {'yes' if report['healthy'] else 'no'}")
    click.echo(f"last completed cycle age: {'never' if age is None else f'{age}s'}")
    click.echo(f"disabled since: {report['disabled_since'] or 'no'}")
    click.echo(f"next permitted at: {report['next_permitted_at'] or 'now'}")
    click.echo(f"day cap used: {report['day_cap_used']}")
    streak = report["cycle_streak"]
    streak_line = f"bad cycles in a row: {streak['count']}"
    if streak["alert"]:
        streak_line += " (alert)"
    if streak["evidence"] != "complete":
        streak_line += f" [evidence: {streak['evidence']}]"
    click.echo(streak_line)
    counts = report["counts"]
    click.echo(
        "counts: " + (", ".join(f"{k}={counts[k]}" for k in sorted(counts)) or "none")
    )
    click.echo(f"stale: {len(report['stale'])}")
    for item in report["stale"]:
        click.echo(
            f"  issue {item['issue']} {item['state']} {item['last_reason']}"
            f" updated {item['updated_at']}"
        )
    click.echo(f"retry: {len(report['retry'])}")
    for item in report["retry"]:
        click.echo(f"  issue {item['issue']}: run from {item['cwd']}")
        if item["argv"] is None:
            click.echo("    (no claim prompt was recorded for this launch)")
        else:
            click.echo(f"    {shlex.join(item['argv'])}")


@issue_watch_group.command("status")
@click.option("--json", "as_json", is_flag=True, help="Print the report as JSON.")
@_config_option
def status_command(as_json: bool, config_path: Path) -> None:
    """Report health, counts, stale entries and retry commands (read-only)."""
````

## Coverage slice

| Requirement | Source line | Status | Tasks | Method |
|---|---|---|---|---|
| T-14 | 23 | covered | [5, 9, 12] | exact |
| T-15 | 23 | covered | [5, 9, 12] | exact |
| T-10 | 67 | covered | [1] | exact |
| T-4 | 82 | covered | [9] | exact |
| R-1 | 287 | UNMAPPED | [] | none |
| T-11 | 292 | UNMAPPED | [] | none |
| INF-004: Option a: a nullable `launch_prompt` in the entry, written in the `mar | 20 | UNMAPPED | [] | none |
| INF-021: carry the report in a separate attribute | 449 | UNMAPPED | [] | none |
