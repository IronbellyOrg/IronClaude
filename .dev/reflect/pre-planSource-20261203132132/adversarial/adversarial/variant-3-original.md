persona: refactorer
model_class: opus
model: claude-gw-tier1a

# Reviewer 3 card (refactorer): issue 753 plan, pre-execution

**Verdict: FAIL.** The order of the tasks is sound. Tasks 1-5 only add code, Tasks 6-11 widen the interface, move the callers and then remove the old form, and Tasks 12-14 change the operator commands. Every task passes the import-boundary test, and `release.py` and FR-021 are left out. But four blocking defects remain: T1's three (F-01, F-02, F-03) and one new one (R3-01). One makes the watcher cycle crash, one makes a stated check impossible to pass, one turns the suite red at Task 10, and one names verb output keys that do not match the requirement the plan cites.

## Verification of T1 findings

- **F-01 CONFIRMED.**
  - `classify` returns the kinds `timeout`, `transient` and `scope_missing` (github.py:482-508).
  - `_failed` copies `reply.kind` straight into `Read.kind` (github.py:604-614 and the brief hunk at :717-718). Only the shared path maps `timeout` and `transient` to `gh_timeout`, through `_SHARED_REASONS` (github.py:626-632).
  - The plan says "unreadable with their existing kinds" (plan:103). Those words fall outside the closed set at plan:25, which `audit.line` enforces after Task 3 (plan:73).
  - The `_warn` line raises `ValueError` inside `_steps`, and `_locked_body` catches only `_Stop` (cycle.py:762-767). So a timeout or a 5xx on the role read crashes the cycle, which breaks FR-018 and NFR-004.
  - The no-time half is PARTLY right. `_NO_CALL` has kind `budget_exhausted` (github.py:725) and `on_fail` never sees it. Both words are in the set, so it does not crash, but plan:105 and plan:146 need an explicit mapping.
- **F-02 CONFIRMED.** Headers are read only when `--include` is in the command (github.py:517-535). `_rest_read` never passes `include_headers` (brief hunk :743-745). So `rate_limit_wait` always returns the 3600 s clamp, and plan:111 and plan:195 (`wait_s` 120) cannot pass.
- **F-03 CONFIRMED.**
  - test_no_text.py:76-82 holds its own copy of the audit key set, and `assert_no_text` applies it to whole cycles (test_no_text.py:191-211). Those scenarios use `APPROVER_ID` and default events (test_no_text.py:38-57).
  - Task 10 adds `approver_source` and `approver_detail` to decision lines even with the rule off (plan:197). No task edits that copy: Task 4 touches the file for argv only (plan:85).
- **F-04 CONFIRMED.** Task 8's dependency list is plan:151, but it uses Task 7's helper (plan:157).
- **F-05 PARTLY.** True as stated (plan:129-130 against plan:205), but the Task 11 green gate (plan:210) forces those tests out, so nothing silent is left behind. Grade it Note.
- **F-06 CONFIRMED.** The first run prints no count line today (first_run.py:230-245). `roster_report` (plan:221) does not produce the launch-account warning, yet Task 13 expects it (plan:237, plan:241). `check-config` would print the count twice (cli.py:236 plus plan:221).
- **F-07 CONFIRMED.** `_timeout` is a constant (P/cli.py:528-529). `FakeRunner` has no clock (conftest.py:95-111), and the `FakeClock.advance` at conftest.py:75-76 is not wired into the verbs.
- **F-08 CONFIRMED.** `PAGE_CAP = 5` (github.py:48). A read that stops at the first failure makes 5 calls, not 10 (plan:112).
- **F-09 CONFIRMED.** The stale doc lines are setup.md:126 and :661, issue-watcher.md:157 and :997, and handoff.md:61.
- **F-10 CONFIRMED.** spec:388 says a report other than `readable` blocks activation; merged-requirements.md:393 puts that gate in the runbook. Task 16 omits it (plan:282).
- **F-11 CONFIRMED** (test_security_invariants.py:90-92, :310-319).
- **F-12 CONFIRMED.** The `gh_stderr_*` fixtures are only in `fixtures/_assumed_shape/`; plan:103 names `fixtures/captured`.
- **F-13 CONFIRMED.** The module's own pattern is the `_RULES` table plus `_check_value` (audit.py:398-427).
- **F-14 CONFIRMED** (cycle.py:978-999 hunk: an accepted approval returns without raising `_Skip`).
- **F-15 CONFIRMED.** Callers left out: test_github.py:1572, test_predicates.py:113-119 and :782-783.
- **F-16 CONFIRMED.** No task builds the `role_reply` fixture.
- **F-17:** not re-checked.
- **F-18 CONFIRMED** (`_make_runner`, cli.py:79-81).
- **F-19 CONFIRMED** (plan:268 has one rule-off row).

## New findings

**R3-01. BLOCKING (Decision): the verb output keys contradict FR-024, which the plan cites.**
- Tasks 7 and 8 list FR-024 as a source (plan:137, plan:153). The keys they define are:
  - Task 7: `roles_state` and `roles_read_at`, with `launch_account` (plan:140).
  - Task 8: a `roles` line only when the rule is on, and `launch_account: unknown` only when unknown (plan:156).
- FR-024 asks for different keys (merged-requirements.md:407-408): `approver_role_state` (with `off` included), `approver_evidence_read_at`, `role_read_kind` when the state is not `ok`, `launch_account` as `known` or `unknown`, and the fixed note `approver_evidence: verb_snapshot`.
- AC-024.1 (merged-requirements.md:411) checks for `approver_role_state: ok`, `approver_evidence_read_at` and `approver_evidence: verb_snapshot`. The plan as written fails it.
- The design does not override FR-024: spec:284 is silent on these keys, and FR-024 is not among the deviations listed at spec:410-419.
- Affected action: the `stage-status` and `claim-status` output contract.
- Fix: use the FR-024 key names in Tasks 7 and 8, add `role_read_kind` and the `verb_snapshot` note, and add the AC-024.1 check. AC-024.2 says `role_read_kind: failed`, but under design R-5 that word becomes `cannot_list` (spec:273); note the difference.

**R3-02. MEDIUM: `roster_report` recomputes who has authority by hand, and Task 15's scan can trip on it.**
- Task 12 says to compare "static ids minus exclusions" with the set when the rule is on (plan:221). That repeats rows 2-6 of `verdict`, including the launch-account rule. DD-4 rejects exactly this second copy (spec:68).
- The natural way to write it, `static_ids - config.approval_excluded_ids` in cycle.py, is the pattern Task 15's scan rejects (plan:269). That would break plan:273 ("the scan finds nothing in the current tree") and force a fix back in Task 12's file.
- Fix: Task 12 builds the "rule off" and "rule on" snapshots and calls `predicates.verdict` for every id in the static list plus the role holders. Both sets then come from the one membership function.

**R3-03. NOTE: `_rearm` is rewritten twice, and the mover wrapper loses its only production caller.**
- Task 9 calls `implement_mover_check(..., self.snapshot)` (plan:173). Task 10 then needs `implement_mover(...).verdict` in the same function (plan:188).
- After Task 10 the wrapper is used only by tests (callers today: cycle.py:1086, test_predicates.py:777-783).
- Fix: have Task 9 call `implement_mover` directly and keep the wrapper as the spec asks (spec:197-198).

**R3-04. NOTE: Task 3 says the existing audit tests pass unchanged.**
- The new reason breaks the fixed count of 76 and the ordered name list (test_audit.py:250-256) and `EXPECTED_TABLE` (test_audit.py:286-290). The file is already listed in Task 3 (plan:69), so only the wording at plan:78 needs a fix.
- test_dispatch.py:700-721 stays green as long as Task 14 removes both reasons from `generate.py` and `dispatch.py` together (plan:250-252).

**R3-05. NOTE: Task 11 expects `implement_mover_check` without a snapshot to raise `TypeError` (plan:209).**
- Passing a collection positionally reaches `verdict`, which reads `snapshot.policy` and raises `AttributeError` instead. This needs an explicit `isinstance` check, or reworded acceptance.

**R3-06. NOTE: the name `snapshot` is already taken in `_stage_status`.**
- It holds the `gh.reread` result there (P/cli.py:577). Task 7 adds the approver snapshot in the same function (plan:140). Use a separate name such as `approver_snap`.

**R3-07. NOTE: the role-list `jq` projection must keep every row.**
- `_rest_read` decides it has reached the last page by `len(items) < PAGE_SIZE` (github.py:763 hunk). A `select(.type=="User")` in the projection (plan:87) would make a full page look like the last one and silently truncate the roster.
- This fails closed (fewer approvers), but it makes the transition report wrong. Say "project fields, never filter rows".

**R3-08. Fix shape for F-01 and F-02 (no new defect).**
- Put one `_ROLE_KINDS` table beside `_SHARED_REASONS` (github.py:626) that maps every Reply kind and `_NO_CALL` into `predicates.ROLE_READ_KINDS`.
- Add a Task 5 test, run over every Reply kind, that `approver_snapshot` can only produce kinds in that set.
- For F-02, either add `--include` with an `include_headers` path through `_rest_read`, and extend `classify_argv` and the no-text scan to accept it (whether `gh api --include` works together with `--jq` is unverified [INFERRED]), or ask the owner to accept the clamp for `wait_s`. `wait_s` only appears on the warning line, because FR-018 leaves `next_permitted_at` alone (plan:172).

## Simplification options (each one lowers risk)

- **Drop the temporary scaffolding of Task 6.** Make `approval_of` and `implement_mover_check` take only a snapshot in Task 6, and update the 5 production call sites in the same task: cycle.py:984, :1086, :1261, :1344 and claim_status.py:129, each passing `ApproverSnapshot.static(...)` (with `cfg.approval_excluded_ids`), plus the test helper `decide()`.
  - This removes Task 11, F-05, F-15, the both-keywords `TypeError` logic, and the Task 6-10 window in which the two sources of truth that DD-4 rejects both exist.
  - The mover-exclusion fix lands one task earlier, as FR-004 intends.
- **One owner for the operator report lines (fixes F-06).** `roster_report` also returns the count line and the launch-account warning, and `check_config_command` only prints what it returns. Then `first_run` and `check-config` cannot drift apart, which is the reason for DD-9 (spec:73).
- **One kind-mapping table (R3-08)** instead of mappings spread across `on_fail` and `approver_snapshot`.

## Checked and found sound

- **Import boundaries hold.**
  - `github` may import only `runner` and `predicates` (test_module_boundaries.py:56).
  - `cycle` already imports `github`, `predicates` and `audit` (:67-71).
  - The watcher `cli` may not import `github` or `predicates` (:105-119), so `roster_report` belongs in `cycle`.
  - `first_run` may import `cycle` and `runner` (:79-83), and `generate` may import `cycle` (:102-104).
  - The pipeline already imports `cycle` and `gh` (P/cli.py:18-19), and `claim_status` imports `gh` and `predicates` (claim_status.py:22-23).
  - No test checks imports under tests/issue_pipeline.
- **Green at each task boundary, apart from F-03 and R3-01.**
  - No task uses a symbol a later task creates, except Task 7's helper (F-04).
  - The production callers of `approval_of` are exactly cycle.py:984, :1261, :1344 and claim_status.py:129. Task 8 moves the last one and Task 9 the rest, before Task 11 removes the old form.
  - The 4 uses of `self.approvers` (cycle.py:609, :746, :992, :1089, :1266, :1349) are all covered by Task 9.
- **Separate `_Cand` fields are the right choice.** Setting `c.approval` on a denial would wrongly add the "re-approved" note (cycle.py:711-717).
- **Shared files do not collide.**
  - Tasks 4 and 14 edit different tests in test_security_invariants.py (:763 and :1136).
  - Tasks 7 and 8 edit different functions in P/cli.py.
  - Tasks 2, 9, 10 and 12 touch different parts of cycle.py.
- **Extra output is backed by the requirements.** The Task 12 warnings `no_approver_evidence`, `approver_roles_on_unreadable` and `owner_account_id_unset` are in merged-requirements.md:379, :393-394. `launch_account: unknown` is at :188.
- **Excluded files.** `release.py`, `approval_record.py`, `record.py` and the other files spec:310 says are not changed appear in no task.

Not checked: F-17's `status_report` lines; whether `gh api --include` works with `--jq`; the content of the docs beyond the grep hits above.

reviewer_model_self_report: claude-gw-tier1a (Claude, 1M context)
