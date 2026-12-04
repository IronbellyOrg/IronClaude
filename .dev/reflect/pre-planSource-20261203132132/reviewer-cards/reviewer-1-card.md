persona: analyzer
model_class: sonnet
model: claude-gw-tier1b

# Reviewer 1 (analyzer) card: pre-execution review of the issue 753 plan

## Verdict

**FAIL.** The plan does not deliver the spec safely as written, for four reasons.
- T1's three BLOCKING findings are all real (F-01, F-02, F-03 below).
- I found one more BLOCKING defect: a failed roster read can permanently close a worker's retry allowance (R1-01).
- The task order and the import graph are otherwise sound, and `release.py` and FR-021 stay out of scope.

All plan lines below are in `.dev/tasks/to-do/TASK-WF-planSource-20261203-131231/TASK-WF-planSource-20261203-131231.md`. Spec lines are in `source.md` in the same folder.

## Verification of T1 findings

- **F-01 CONFIRMED.**
  - `classify` returns `timeout`, `transient`, `scope_missing` and `failed` (`github.py:482-508`). Only `failed` is in the plan's closed eight-word set (plan:25).
  - `_failed` copies `reply.kind` straight into `Read.kind` (`github.py:717-718`).
  - With `timeout_for()` returning None, `_call` gives None and `_rest_read` returns `_NO_CALL`, whose kind is `budget_exhausted` (`github.py:173`), not `gh_timeout`.
  - Plan:103 says "existing kinds" and plan:105 says `gh_timeout`, so a role-read timeout would write a word the audit check rejects.
  - Task 7's acceptance check (plan:146, a call that times out) also expects `gh_timeout`, but the real kind there is `timeout`.
  - The fix is an explicit table in Task 5 that maps every `Reply` kind and `_NO_CALL` onto the eight words.
- **F-02 CONFIRMED.**
  - `retry_after` and `_g1_header` read headers only when `"--include"` is in the command's argv (`github.py:518-519`). `_rest_read` passes no `include_headers`, and the planned argv has no `--include` (plan:87).
  - `_failed` therefore always yields `retry_after_s=None`, so `rate_limit_wait` returns the 3600 s clamp. The check at plan:111 (`wait_s` 120) cannot pass.
  - Adding `--include` also means the success path must split headers from the body. Whether it combines with `--jq` is [INFERRED].
- **F-03 CONFIRMED.**
  - `test_no_text.py:76-82` holds its own `CLOSED_KEYS` without `approver_source`, `approver_detail`, `role_read_kind` or `wait_s`.
  - `assert_no_text` calls `assert_closed_audit` at `test_no_text.py:211`. Task 10 puts the detail keys on every decision line, also with the rule off (plan:197). Neither Task 3 nor Task 10 lists the file.
  - The suite goes red at Task 10 wherever a scenario writes a decision line. The one scenario I read (the 803 scenario, a failed discovery) writes none. The `assert_no_text` scenarios behind line 211 would, but I did not open them [INFERRED].
- **F-04 CONFIRMED.** The dependency line is plan:151, and the Task 7 helper is used at plan:157.
- **F-05 CONFIRMED.** Plan:129-130 add the transitional tests, and Task 11 (plan:205) names only the old callers.
- **F-06 CONFIRMED in substance.** The count line and the launch warning are split between plan:221 and plan:222. The count-line point rests on T1's reading of `first_run.py` and I did not recheck it.
- **F-07 CONFIRMED.** `FakeRunner.timeouts` exists (`conftest.py:92`) and `FakeClock.advance` exists (`conftest.py:73`), but no task says how the 60 s helper reads a clock.
- **F-08 PARTLY.** The "10 calls" check (plan:112, spec:340) holds only if the second read still runs after the first fails. Plan:102 and plan:103 do not say. Medium.
- **F-09 CONFIRMED.**
  - Stale statements remain at `docs/designs/issue-watcher-setup.md:661` ("only list of who can approve") and `docs/designs/issue-watcher.md:157`.
  - `docs/designs/issue-watcher-setup.md:126` ("nothing else about its content") is outside Task 16's named range of lines 107-122.
- **F-10 CONFIRMED.** Spec:388 says a report other than `readable` blocks activation. Plan:282 omits the rule and no code enforces it. This is a runbook sentence only.
- **F-11 CONFIRMED.** `classify_argv` fullmatches `_REST_PATH` against `repos/.../issues/N[/events|/comments]` (`test_security_invariants.py:90-92`, `:310-319`). It accepts nothing under `collaborators` yet.
- **F-12 to F-20:** I did not check these individually. None changes a decision or a safety boundary, and I take them as T1 graded them.

## New findings

### R1-01. BLOCKING (Safety): an unreadable roster permanently closes the retry allowance of role-approved entries

- **Plan.** Task 9 passes the snapshot to `_revalidate` and `_approval_still_binds` with no special case for `roles_unreadable` (plan:173).
- **Code.**
  - `_revalidate` raises `_Skip("revalidation_failed")` when `approval_of` is not approved (`cycle.py:1271-1275`).
  - `revalidation_failed` is in `_DEFINITE_NO` (`cycle.py:526-528`), and `_replay` then calls `_close_unspent` (`cycle.py:1566-1568`).
  - `_approval_still_binds` returns `retry_not_attempted` on a denial (`cycle.py:1353-1358`). `_replay` then calls `_close_unspent` (`cycle.py:1576-1578`, `:1601-1603`).
  - `_close_unspent` calls `record.mark_retry_closed` and saves (`cycle.py:1533-1540`).
- **Consequence.**
  - A transient 5xx, a timeout or a rate limit on the roster read at the start of a cycle makes every role-only approved entry in retry fail the re-check.
  - Each such entry's allowance is permanently spent (`retry_not_attempted`) with no replay. The existing design defers on read failures ("every other failure ... defers", `cycle.py:1551-1552`).
  - The spec requires fail-closed (no approval through roles) and a cycle that keeps going (plan:172, FR-018). It names `retry_not_attempted` only for demotion (spec:341). Following the plan turns a read outage into a permanent loss of work.
  - The Task 9 acceptance criteria (plan:176-180) never test an unreadable roster on the retry or revalidate paths.
  - Whether the spec intends this closure is [INFERRED]. It never says what an unreadable roster does at the retry re-check.
- **Fix.**
  - In Task 9, when the denial detail is `roles_unreadable` at `_revalidate` or `_approval_still_binds`, defer. Raise a non-`_DEFINITE_NO` skip, or `_Transient`, and write nothing to the store.
  - Add an acceptance check: an unreadable roster with a role-approved retry entry leaves the allowance unspent.
  - Task 6 must expose the verdict detail on `ApprovalResult` for this (it already adds `approver_detail`).

### R1-02. Medium: the spec contradicts itself on where `roster_report` lives, and the plan resolves it silently

- Spec:73 (DD-9) says "New module `roster_report.py`: three rule-table edits." Spec:82 and spec:126 say no new module.
- The plan follows spec:82 and its Constraints (plan:21).
- That is the right choice, because a new module would break the import-graph test. But the spec text is wrong and the plan does not say it overrides DD-9. Record the override in Task 12.

### R1-03. Medium: the Task 5 acceptance check on `shared_calls` depends on the caller's timeout function

- Plan:112 expects `CallBudget.shared_calls` to rise per call. `_call` with `budget=None` counts nothing. Counting happens only inside the cycle's `_tf_shared` (`cycle.py:637-642`), which calls `spend_shared` when it hands out a timeout.
- A unit test of `repo_role_holders` with a plain `timeout_for` sees `shared_calls` unchanged.
- The check holds only if Task 5's test passes `_tf_shared` or an equivalent counter. State that in the task.
- Plan:177 ("exactly 2 more calls") works through `_tf_shared` in the cycle and is fine.

### R1-04. Medium: unreadable-roster behaviour on the re-arm and stage routes is untested

- Plan:176-180 test an unreadable roster only for the first approval.
- `_rearm` denies with `implement_mover_unauthorized` (`cycle.py:1086-1092`). That is a skip before `record.rearm`, so it is safe.
- It needs an acceptance line so a later change cannot start closing entries.
- This is the companion to R1-01, and it is Medium on its own.

## Checked and found sound

- **Task order.**
  - Every symbol a task needs exists at that point, except the F-04 dependency gap.
  - Task 6 is additive and keeps the legacy keywords until Task 11. Tasks 7 to 9 move the consumers. Task 11 removes the legacy forms only after Tasks 8 and 9.
  - The only production callers of `approval_of`, `implement_mover_check`, `validate_approvers` and `approvers_summary` are the sites plan Tasks 2 to 14 name. I grepped `src`: `claim_status.py:129`, `cycle.py:984/1086/1261/1344`, `issue_pipeline/cli.py:523/750`, `issue_watch/cli.py:230/240`, `generate.py:273`.
- **Import graph.**
  - `issue_pipeline/cli.py` already imports `cycle` and `github` (`cli.py:18-20`).
  - `claim_status.py` already imports `github` and `predicates`.
  - `stage_predicates.py` imports only `predicates` today, which fits Task 7.
- **Launch-account consistency.**
  - The watcher stops on `account_id_mismatch` when `owner_account_id` differs from the live account (`cycle.py:827-828`).
  - So the watcher's launch ids (`account_id` plus owner) and the verbs' owner-only launch ids cannot disagree when the key is set. With the key unset the verbs report `launch_account: unknown`, as the plan says.
- **Call counting.** `_tf_shared` counts shared calls and never refuses them (`github.py:593-595`, `cycle.py:637-642`). So the role read cannot stop a cycle by exhausting the per-issue cap, and plan:172's "no `_val`, no `_Stop`" fits.
- **Existing `_rest_read` callers.** `reads.py` keeps today's behaviour with the new defaults in Task 4.
- **Fail-closed paging.** `_rest_read` drops everything on a mid-list failure or on a repeated id (`github.py:195-214`), which gives the no-partial-result rule.
- **Owner decisions.** No task touches `release.py`, FR-021, `release-worker` or T-REL. Task 14 generator and Task 2 empty-file mode match decisions 4 and 6 (plan:19). The 2026-12-03 read-only check is recorded as owner-approved (plan:20).
- **Task 4 argv.** Nothing in the planned projection matches the text-field regex (`test_security_invariants.py:89`).
- **Task 6 fixture.** The `FakeRunner` and `FakeClock` helpers it needs exist in `tests/issue_watch/conftest.py`.

reviewer_model_self_report: claude-gw-tier1b
