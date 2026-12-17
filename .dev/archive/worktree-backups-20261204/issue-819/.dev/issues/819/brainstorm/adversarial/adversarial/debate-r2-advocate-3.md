## Rebuttals

The strongest opposing argument is simplicity: V1 makes consumption explicit; V2 avoids disturbing first launch. I accept both disciplines, not every proposed shortcut.

Citation aliases identify files actually read:
- **L** = `/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/launch.py`
- **R** = `/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/record.py`
- **C** = `/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/cycle.py`
- **J** = `/opt/Orca/resources/app.asar.unpacked/out/cli/agent-launch-request.js`
- **H** = `/opt/Orca/resources/app.asar.unpacked/out/shared/agent-session-host-authority.js`
- **F** = `/opt/Orca/resources/app.asar.unpacked/out/shared/agent-launch-replay-refusal.js`

1. **Too much storage and first-launch change:** conceded. Drop V3's boolean/result pair and speculative host fields; prefer V1's timestamp. Exact-key validation requires migration regardless (R:187-203).
2. **Missing transition table, named operations and code gate:** conceded. Adopt V1's reservation/completion rows and separate policy/outcome functions; add the reviewed, default-off gate. Release-process promises alone are insufficient.
3. **Proven failure hidden in unknown:** partly conceded. Existing `abandoned` still receives marker reconciliation and cannot fresh-launch (C:1117-1128); `failed` with one launch is invalid (R:225-228). Prefer `abandoned` for proven original-operation failure. Against both Round 2 advocates, retain spent `unknown` for ambiguous refusal: F:20-33 distinguishes refusals but does not establish the original operation's outcome. Their `abandoned retry_refused` is safe mechanically, but less truthful unless explicitly defined as automation stopped, not operation failed.
4. **No timing thresholds:** concede underspecification, not arbitrary safety claims. Agree with advocate 2: next-cycle separation suffices; ten minutes cannot prove absence. A proposed 24-hour cutoff needs boundary tests and FU-1; H:32-35 supplies source constants, not live evidence.
5. **Id-path warning:** concede. Both extractors use the same paths (L:347-373,399-401): today's miss blocks retries. Only a partial parser repair creates needless replay candidates. V1 is clearer.

## Positions on Q-A..Q-D

### Q-A (storage)

Prefer nullable `retry_at`, like both advocates. Define it as allowance reserved/closed at, not proof a process ran: reservation can precede a crash. Use `last_reason` for explanation, never permission; its validation is string-or-null only (R:240-242). No separate result field is necessary.

No host identity is needed under the stated single-host, nonportable-store constraint. A request hash is unnecessary only if the kept request is preserved and FU-1 verifies changed-parameter rejection. A matching prompt pattern and issue number do not prove unchanged pipeline/stage; advocate 2 acknowledges file mutation. Reject missing or inconsistent context, never reconstruct from current Project values.

Keep legacy entries inspection-only. Advocate 1's migration timestamp works only as allowance closure, never “replayed at”; advocate 2's null migration silently grants eligibility. Status must distinguish closure from observed execution, using migration/audit evidence where available.

### Q-B (reach)

Keep V3's bounded retained-entry pass; agree with advocate 1, disagree with advocate 2. Discovery-driven candidates omit retained issues (C:851-858). Being omitted is not itself proof of revoked permission; fresh checks prevent the closed/unlabelled launch advocate 2 fears.

Before replay require enabled gate, non-disabled store, valid unspent id, age/deadline/call budgets, complete marker read without a hit, open issue, trigger label, intended owner, unchanged valid approval and request, matching launch account, original existing directory and correct origin. Failed reads defer without spending; definite ineligibility blocks. One replay ends dispatch (existing pattern C:874-875).

Otherwise retain `unknown`, showing the specific blocked/deferred reason. Local-only status (C:1600-1603) must label eligibility as last observed, not claim fresh GitHub knowledge; suppress spent commands (currently offered at C:1634-1650).

### Q-C (no id)

Feasible in source, not verified operationally. J:52-57 accepts a supplied id; J:93-103 substitutes it before the RPC. H:36-43 defines timestamp-plus-hex syntax. The watcher could generate and durably save that id before first dispatch, then pass it through the existing replay flag. This would cover lost output, including watcher timeout, without manufacturing an id after uncertainty.

Unverified: admission of a never-seen client id, supported API commitment, parameter binding, clock/expiry boundaries, host capabilities and refusal behavior. J:80-83 refuses unsupported hosts; J:102 marks supplied-id calls as replays, affecting F:20-33 classification. Agree with both advocates: propose a separate follow-up because first-launch semantics change. The owner decides scope. W11 alone must honestly leave no-id outcomes blocked.

### Q-D (end states)

Yes, as a required new replay transition: recognized same-id success becomes `launched`, with a fresh 60-minute lease, not `claimed` (existing lease rule R:475,629). Expiry produces `abandoned claim_not_observed` (R:662-682); discovered entries can still claim through late markers (C:1117-1127).

Agree with both advocates on visibility: show reservation time, confirmed replay receipt if available, lease expiry and missing marker; explain that no marker proves neither no session nor no submitted prompt. Inspect before any guarantee-forfeiting reset. Do not describe reservation alone as a completed replay.

## Remaining disagreement

Recovery reach, ambiguous-refusal state, legacy timestamp meaning, and whether request preservation needs stronger evidence remain disputed. FU-1 must settle replay/prompt duplication, envelopes, parameter binding and lifetime; Q2 and enablement remain owner decisions. No Orca command or live validation was performed.

## Acceptance tests to keep

- `test_reservation_save_failure_starts_no_process`
- `test_crash_boundary_matrix_never_reopens_retry`
- `test_marker_present_claims_without_replay`
- `test_marker_read_failure_defers_unspent`
- `test_retained_undiscovered_entry_requires_all_current_guards`
- `test_changed_or_missing_request_blocks_replay`
- `test_no_id_or_truncated_timeout_output_blocks_replay`
- `test_reply_envelope_matrix_requires_same_id_success`
- `test_returned_recovery_text_is_never_executed`
- `test_one_replay_halts_all_dispatch`
- `test_deadline_age_and_day_cap_boundaries`
- `test_success_lease_expiry_and_late_marker`
- `test_migration_corruption_dry_run_lock_and_status_matrix`
- `test_t14_table_rejects_unintended_edges`
- `test_no_fresh_relaunch_across_failures_and_restarts`
- `test_live_gate_requires_no_duplicate_session_or_prompt`
