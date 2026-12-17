persona: refactorer
model_class: opus
model: claude-gw-tier1a

**FAIL**: one blocking finding. The Constraints line at plan:23 forbids writing any role data to disk, but Task 12 requires the first-run report, which is a file on disk, to list role holders.

## Verification of the first review's blocking findings

- **F-01 (closed kind table): fixed.** `_ROLE_KINDS` (plan:105) maps every kind that `classify` returns (github.py:489-508), plus `incomplete`, `non_json` and `_NO_CALL`/`budget_exhausted` (github.py:170, 201, 207, 210). It maps any unknown kind to `failed`. The map is applied to the finished `Read`, so results that never go through `on_fail` are covered too. The test at plan:115 runs every kind through both `ROLE_READ_KINDS` and `audit.line`.
- **F-02 (header path for the wait): fixed, with U-10 still open.** `--include` goes directly before `--jq` (plan:88), and `include_headers` reaches `_call` and then `classify` (github.py:694-714). `_failed` gets `Retry-After` from `retry_after`, which needs `--include` in `result.argv` (github.py:517-535). The scripted replies in the `role_reply` fixture must therefore set `argv`, because `conftest.result()` defaults it to `()` (conftest.py:40). If they don't, the check `wait_s 120` at plan:114 fails, so the plan's own check catches this. If U-10 turns out false, the `_split_include` step returns None, the reply becomes `non_json`, and the read fails closed (github.py:446-451).
- **FR-024 keys: fixed** at plan:147 and plan:165: `approver_role_state`, `approver_evidence_read_at`, conditional `role_read_kind`, `launch_account`, `approver_evidence: verb_snapshot`. There is one wording slip, listed below as N2.
- **Invalid-id parity rows: fixed.** `implement_mover` judges the actor through `verdict`, which replaces `actor_id > 0` (plan:128). Typed inputs `None`, `True`, 0 and -5 are tested at plan:135 and plan:274. `claim_status` refusing them at parse is real: `_pos_int` rejects them at github.py:657-661, and `_event` uses `_pos_int` for both ids at github.py:852 and :855.
- **Status roster warning: fixed as the spec words it** (plan:202 matches spec:449). The warning line is written before the cycle line (cycle.py:1707), so the pending-then-last-cycle rule works. One side effect is listed below as M3.

## New findings

**B1: Blocking (Decision).**
- **Plan lines:** plan:23 says "No role data is ever written to disk, to a cache file or to the store (NFR-006)". Task 12 at plan:242 says "The first run writes nothing new". But plan:246 requires the first-run report to contain "the roster line and the gains and loses lines". Through `roster_report` (plan:223), that report also gets `approvers_file_id_without_role: <id>`.
- **Code lines:** `first_run.done()` joins `lines` into the report and writes it with `_write_report(directory, text, report_name)` (first_run.py:224-225). After the config step, `directory` is `config.state_dir` (first_run.py:240). The QA step of `/sc:implement` treats a breach of any quoted `## Constraints` line as blocking (`quoted-constraint-breach`, sc-implement-protocol/SKILL.md:111, refs/qa.md:52 and :61).
- **Consequence:** Task 12 cannot meet its acceptance check (plan:246) without breaking plan:23. A QA reviewer can quote plan:23 and stop Task 12. The alternative is that the builder drops the role lines and fails plan:246.
- **Fix:** In the Constraints, reword plan:23 to the wording of NFR-006 ("no new file, cache or state key holds role data"; merged-requirements.md:457-459). State that the existing first-run report may carry the `roster_report` lines. Delete "writes nothing new" from Task 12.

**M1: Medium.**
- **Plan lines:** plan:107 defines `bounded_timeout_for(timeout_for, now: Callable[[], datetime], total_s)` with no lower limit on the timeout. The watcher wraps `_tf_shared` with it (plan:180).
- **Code lines:** The cycle already has this mechanism. `Deadline` (cycle.py:427-456) uses `clock.monotonic()` and returns None below `GH_FLOOR_S`, which is 5 s (design 8.5, FR-029). `gh_world` asserts that every timeout is between 5 and 20 s (conftest.py:1137-1143).
- **Consequence:** The new helper duplicates `Deadline` but uses the wall clock and has no floor. A role call can start with a timeout under 5 s, for example when 4 s of the 60 s remain. That breaks the floor rule, and a `gh_world` test with uneven clock steps would fail. The 35 s steps in plan:118, plan:155 and plan:190 happen not to hit this.
- **Fix:** In Task 5, have `bounded_timeout_for` return None when the time left is below `GH_FLOOR_S`, and take a monotonic callable. Add one test where 4 s are left.

**M2: Medium.**
- **Plan lines:** plan:181 says `_approve` "already denied a role-only candidate with the same snapshot, so no first launch reaches these re-checks with an unreadable roster".
- **Code lines:** `_revalidate` reads the events again (cycle.py:1259) and judges the newest approval (the r33 test at test_cycle.py:2948-2969 shows a later approval replacing an earlier one). `_launch` catches `_Transient` as `self._fail(c, "revalidation_transient")` (cycle.py:1402-1405). `_fail` writes `record.fail` and adds an exit-7 condition (cycle.py:1298-1304).
- **Consequence:** Here is a race. A static approver's approval passes `_approve`. A role-only maintainer then re-applies the approval before the re-read, while the roster is unreadable. That first launch now records a failure that counts toward abandoning the issue, instead of today's `revalidation_failed` skip. This contradicts the plan's own "no store write" for this case. No launch happens, so the fail-closed rule still holds.
- **Fix:** In Task 9, raise `_Transient` for `roles_unreadable` only on the retry path (for example a `retrying` keyword on `_revalidate`, set by `_replay`), and add a test of the first-launch path.

**M3: Medium.**
- **Plan lines:** plan:202 says a cycle that wrote no warning clears `approver_roles_warning`.
- **Code lines:** Cycles that stop before the snapshot step still write a `cycle` line: `lock_held`, `not_enabled` and config stops (cycle.py:749-760), and `rate_limited` at `_load` (cycle.py:807-809).
- **Consequence:** During a global rate-limit wait, or on another host's held lock, `status` shows null even though the roster outage was never re-checked. This follows the spec's own rule (spec:449), so it is advisory.
- **Fix:** In Task 10, clear the pending warning only on a cycle line whose reason is not one of these pre-snapshot stops, or record the gap as accepted.

**M4: Medium.**
- **Plan lines:** Task 5 says "Depends on: Task 1, Task 4" (plan:99), but its check at plan:115 calls `audit.line` with `role_read_kind` and reason `approver_roles_unreadable`. Both exist only after Task 3.
- **Consequence:** The dependency list claims Task 5 does not need Task 3, which is false. This is the same kind of finding as F-04. The executor runs tasks in order and ignores dependency fields (SKILL.md:97, :115), so it does not break the run today.
- **Fix:** Add "Task 3" to Task 5's Depends on line.

**N1: Note.** Task 6 lists its edited files at plan:126 without `tests/issue_watch/test_cycle.py`, but its check at plan:135 needs a `_rearm` test in that file. Fix: add the file to Task 6's list.

**N2: Note.** plan:147 says `approver_evidence_read_at` is null "when the state is `off` or unreadable". It is also null for `rate_limited`, because `read_at` is set only on success (plan:106). Fix: add `rate_limited` to that list in Task 7.

**N3: Note.** The grep check at plan:136 will still match `excluded_ids=` in `approver_policy` (Task 2) and in `ClaimInputs` (P/cli.py:760, which stays until Task 8). It needs someone to read the matches. Fix: in Task 6, narrow the grep to calls of `approval_of` and `implement_mover_check`.

**N4: Note.** plan:223 says the `roster_report` clock is "injectable for tests", but the signature at plan:221 has no clock or `now` parameter. The `check-config` caller (plan:225) names no `timeout_for`. This is the same gap as T1 M1 for Task 12. Fix: add `now` to the Task 11 signature and name the timeout for both callers.

**N5: Note.** plan:242 says Task 12 replaces "the count line", but first_run.py has no count line today (first_run.py:242-245 holds only the warning). Fix: in Task 12, say the count line is added.

**N6: Note.** `_rearm` is rewritten three times: Task 6 (plan:129), Task 9 (plan:182) and Task 10 (plan:199). Task 6 defines `implement_mover`, so it could call it directly and Task 9 would not need to touch `_rearm`. This follows the spec's R2-05 and R3-03 order, so it is wasted rework only.

**N7: Note.** `wait_s` at plan:106 ignores the `x-ratelimit-reset` header, which the existing `rate_limit_wait` reads (github.py:555-568). Primary GitHub rate limits will therefore always wait 3600 s. The spec requires this (spec:446).

**N8: Note.** The T1 card cites `Deadline` at "cycle.py:37-43 and :454-456". It is actually at cycle.py:427-456.

**What I checked:** dependencies and file ownership for all 15 tasks; whether each task leaves the suite passing; every production and test caller of `approval_of`, `implement_mover_check` and `_is_allowed_actor`; the imports allowed by `test_module_boundaries`; the remaining `in approvers` and exclusion-subtraction expressions the Task 14 scan targets; the audit reason count of 76 (test_audit.py:251-256); the `maintainers_read_failed` and `no_approvers` references; and how `/sc:implement` orders tasks and runs its QA.

reviewer_model_self_report: claude-gw-tier1a (Claude, Anthropic)
