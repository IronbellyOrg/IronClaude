---
topic: "Coordinator release-or-retain duty for finished worker terminals after closeout (issue 771 remainder)"
source_brief: seed-brief.md
adversarial_status: partial
convergence_score: 1.00
convergence_note: "27 of 27 diff points agreed (19 unanimous, 8 by majority); blocked by 5 HIGH invariants the probe found after Round 2"
unaddressed_invariants: [INV-001, INV-004, INV-005, INV-014, INV-016]
invariant_note: "Resolved as requirements FR-2, FR-4, FR-6, FR-7 and FR-14 in the merge; tagged 'from the invariant probe, not debated'. Review them in the design step."
owner_decision_q1: "Answered 2026-12-04 (owner, in chat to the coordinator): standing order, no separate yes per terminal. See Q1 and section 6. FR-8, FR-10, FR-13, FR-16 and FR-17 and the acceptance tests below still read against the old recommended answer and are rewritten in the next stage."
generated: 2026-12-04
---

<!-- Provenance: merged by the merge-executor agent from three variants, the debate rounds and the invariant probe, following refactor-plan.md (14 planned changes) -->
<!-- Base: Variant A (opus:architect) -->
<!-- Merge date: 2026-12-04 -->

# Release or retain finished worker terminals (issue 771): merged requirements

<!-- Source: Base (original, modified) - source list shortened to a line-number convention -->
Line numbers are those of the worker contract (`core/WORKER-CONTRACT.md`) unless another file is named; every one was rechecked for this merge.

## 1. Decisions

### Q1. Does release need the person's yes?

<!-- Source: Base (original, modified) - exact-target consent per Change #3, from Variant C (haiku:qa) -->
Recommendation: a separate yes in chat, asked once per pull request before the cleanup question, naming its exact targets: the Run id, and each Dispatch id with its terminal handle. Line 446 says the duty "never removes anything without the person's own yes in chat", and O4 (line 312) sends "destructive or outward actions not ordered" to the owner, so release fits the existing rule without a new exception. A cleanup yes, a closeout yes, an old answer or an answer for another Dispatch does not count.

**Owner decision (2026-12-04, in chat to the coordinator): the third answer, a standing order with no separate yes per terminal.** After a closeout with verdict `done`, a merged pull request and no hand-back pending, the coordinator closes that issue's worker terminal itself and tells the owner afterwards. A `not_done` or unclear closeout keeps the terminal (FR-2's `handback-open` and `not-releasable` marks still apply). The owner also asked for a separate issue that adds this step to the closeout command; the coordinator files it, and FR-15 (closeout untouched) holds for this work until that issue lands.

Reading to confirm in the next stage: the owner's word is "closes". This record reads it as the release operation of FR-9 (reread, release once, readback), not the terminal close command that FR-11 and the Closure clause forbid for settlement. If the owner meant the close command, FR-11 changes too.

What the decision changes, to be written in the next stage (the requirements below are still worded against the old recommended answer): FR-8 loses its question and its consent sentence and becomes a conditions check plus an after-the-fact report; FR-10's person-initiated yes after `release-failed` and FR-13's late yes lose their consent meaning; FR-16's Never entry and the line 446 clause named in FR-17 change; and a dated standing order (an O9) must name that clause. The `terminal-pending` mark, the reread, readback, shared-handle guard, Run scope and accounting rules (FR-3 to FR-7, FR-9, FR-12, FR-14) stand. Effect of each answer as first offered:

- Same yes as cleanup: one question covers archive, retire and release; a "no" to cleanup keeps every terminal too.
- Separate exact-target yes (recommended): one extra question per merged pull request; release and cleanup succeed or fail independently.
- Exemption as terminal accounting: the coordinator releases without asking and reports each release in one line; needs a dated owner standing order (an O9) changing the three places of FR-17.

### Q2. Order relative to cleanup

<!-- Source: Base (original, modified) - worktree matching replaced by Dispatch-id keying; late-yes sentence per Change #12 (Invariant probe INV-013) -->
Recommendation: ask the release question at the same wake as, and before, the cleanup question; the answer to one never changes the other. Asking first means a release normally runs while the worktree still exists, so it does not depend on the UNVERIFIED behaviour of a release after a retire (section 5). Release is keyed by Dispatch id, never by worktree; what a late yes does after the worktree is gone is set by FR-13. [from the invariant probe, not debated]

### Q3. What "retain with a reason" means and where it lives

<!-- Source: Variant C (haiku:qa) - merged per Change #10, replacing the base reason set -->
Recommendation: a run-note mark `terminal-retained`, keyed by Dispatch id and holding the pull request number, with exactly one code from a closed set of eight: `person-declined`, `person-kept`, `handback-open`, `release-failed`, `not-releasable`, `identity-uncertain`, `shared-handle`, `other-run`. Optional reconsideration text may follow a code, never replace it. A row with a code is "locally retained"; "Orca-confirmed retained" is reserved for an observed `retained` state. Orca's `resource.retainedReason` is read and reported, never required or written, and no retain operation is assumed (FR-12).

### Q4. Identifying a finished worker that still holds a terminal

<!-- Source: Base (original, modified) - Dispatch-id source per Change #5 (Invariant probe INV-004, INV-009), zero-or-several rule per Change #1 from Variant B (sonnet:refactorer), shared handle per Change #7 (Invariant probe INV-005) -->
Recommendation: one read of the bound Run's worker list, matched against every Dispatch id recorded for the issue (FR-4). A row is a candidate when `terminalState` is `reclaimable` and `projection.nextAction.kind` is `release`, the pair the sweep classifier tests (`classify.py` line 584). That pair is a necessary signal only: the classifier returns "could not determine" for it (lines 585-586), so only an eligible closeout shows the work is done. The full rule is FR-5 and FR-6. The fixture README records 73 succeeded and 3 failed reclaimable rows on 2026-12-03 (README lines 18 and 20), so no new tooling is needed.

### Q5. Interaction with the Closure clause

<!-- Source: Base (original, modified) - "each rule names the other" dropped so the Closure clause stays unchanged (debate C-005, X-002) -->
Recommendation: the Closure clause (line 439) stays unchanged and is never applied to a work agent's terminal: it serves claim-session retirement (H5, line 430) and requires a `handed-off` handoff, a state a started work agent's handoff has already left (lines 432-435). Settlement uses the release operation only. Orca is first in the order of authority (line 442), so its `reclaimable` state, confirmed by the reread of FR-9, stands in for idle reads; a row whose `dispatchStatus` is `dispatched` is never touched.

## 2. Functional requirements

<!-- Source: Base (original, modified) - renumbered FR-1 to FR-17; mark vocabulary reduced to three marks per Change #4 and Change #9 -->
All requirements describe one new contract sub-bullet. It uses three marks only: `terminal-pending`, `terminal-released` and `terminal-retained`.

<!-- Source: Base (original) -->
- **FR-1 Placement.** A new sub-bullet "**Terminal settlement.**" of Post-merge finish in `WORKER-CONTRACT.md`, placed after "Other closeout results" (line 450) and before "Cleanup" (line 451). All settlement wording lives there; other places refer to it by name.

<!-- Source: Base (original, modified) - not-done marks per Change #8 (Invariant probe INV-014, Change #8) -->
- **FR-2 Trigger and the hand-back rule.** Settlement starts only after a closeout whose issue item is `closed_now` or `already_closed`. Nothing is asked and nothing is released on `left_open`, `issue.handback: remaining`, `partial` or `stopped`, nor while a hand-back round started by a remaining-sent mark (line 449) has no result read yet. [from the invariant probe, not debated] So that such a terminal is never unexplained, the coordinator records `terminal-retained` at the moment it writes a hand-back instruction or a `HANDBACK STOPPED` line (line 449) or reports `left_open`, with `handback-open`; and at the moment it reports `partial` or `stopped` (line 450), with `not-releasable`. A later eligible closeout for the same Dispatch replaces such a mark with `terminal-pending`; no other final mark is ever replaced, except `release-failed` under the person's own yes in FR-10.

<!-- Source: Debate Round 2 (all three advocates) - merged per Change #4; one intent per Dispatch from Invariant probe INV-010, Change #4 -->
- **FR-3 Pending mark.** At the wake where closeout reports `closed_now` or `already_closed`, the coordinator sets a `terminal-pending` mark for each Dispatch of FR-4. The cleanup-pending mark cannot carry this duty, because asking the cleanup question and a missing worktree both clear it (line 451). The mark records the pull request number (line 446 keys every Post-merge mark by it), the Run id read from Orca at that moment, and a state: `waiting` before the question, `asked` after it, or `waiting-on-person` (FR-7). Only a `terminal-released` or `terminal-retained` mark clears it. [from the invariant probe, not debated] The mark is keyed by Dispatch id, giving one settlement intent per Dispatch: a Dispatch can span several pull requests through hand-back rounds (line 449), and a later closeout that finds a pending or final mark for the same Dispatch adds none, apart from the replacement in FR-2.

<!-- Source: Invariant probe INV-004, INV-009, Change #5 -->
- **FR-4 Which Dispatches.** [from the invariant probe, not debated] The Dispatch id is read from the adoption row and the `by-dispatch/<dispatch_id>` pointer of H9 (line 434), the id closeout receives (line 441), never from the handoff wake loop, which skips `settled` handoffs (line 425). Settlement covers every Dispatch recorded for the issue (every retry is a new Task, line 328); the question of FR-8 lists them all, with one outcome mark each. A row of a closed-out issue with no recorded Dispatch (an `uncertain` start, lines 422, 434 and 438) is found by the Task title closeout itself uses, `<owner>/<repo>#<N>` (closeout skill `SKILL.md` line 66), reported once, never released, and recorded as `terminal-retained` with `identity-uncertain`.

<!-- Source: Base (original, modified) - zero-or-several rule merged per Change #1 from Variant B (sonnet:refactorer) -->
- **FR-5 Releasable row.** A row is releasable only when all hold: its `runId` is the bound Run (FR-7); its `dispatchId` equals a Dispatch id of FR-4; `terminalState` is `reclaimable`; `projection.nextAction.kind` is `release`; and the guard of FR-6 passes. The sub-bullet defines "releasable row" once and every later sentence uses the term. Zero matching rows, or more than one row for one Dispatch: release nothing for that Dispatch and tell the person once. A `retained` row (`classify.py` line 580) is never releasable.

<!-- Source: Invariant probe INV-005, Change #7; wording from Variant C (haiku:qa) round 2 -->
- **FR-6 Shared handle guard.** [from the invariant probe, not debated] Nine handles own more than one row (README line 26). Before any release, no other row on the same terminal handle may be active or newer than the target row; otherwise nothing is released and the Dispatch is recorded as `terminal-retained` with `shared-handle`. Matching always uses `dispatchId`, never the handle alone.

<!-- Source: Invariant probe INV-001, Change #6, replacing base FR-4 -->
- **FR-7 Run scope.** [from the invariant probe, not debated] Only rows whose `runId` is the coordinator's one Run (Run rule, line 440) may be released; the Run id and the Dispatch id come from Orca, never from a file. A restart rebinds to the Run of the last open handoff (line 440) and a `settled` handoff is not open (line 435), so the bound Run can differ from the Run id on the pending mark. When it differs, or the Dispatch's row sits in another Run, the coordinator reports once with the Dispatch id and handle, sets the pending mark to `waiting-on-person` with reason `other-run`, and never binds to that Run or releases there.

<!-- Source: Variant C (haiku:qa) - merged per Change #3, replacing base FR-5 and FR-9 -->
- **FR-8 Question and consent.** Before asking, the coordinator checks the run note: a final mark for the Dispatch, or a pending mark already `asked`, means nothing is asked again (the person's own yes after `release-failed` in FR-10 is not a question the coordinator asks). Otherwise it asks once, before the cleanup question: "Release the finished worker terminal(s) of pull request <PR>? Run <run id>: Dispatch <id>, terminal <handle>.", with one Dispatch line for each Dispatch of FR-4, and sets the pending mark to `asked`. Only the person's own yes in chat to that exact question, or the person-initiated yes of FR-10, allows the release operation, and only for the targets it names; a cleanup yes, a closeout yes, an old answer or an answer for another Dispatch does not count. A "no" records `person-declined` and a "keep" records `person-kept`. Silence releases nothing and writes no final mark: the question stays waiting, and a later exact yes still releases under FR-9.

<!-- Source: Variant C (haiku:qa) - merged per Change #2, replacing the base one-line readback; recovery from Invariant probe INV-002, Change #2 -->
- **FR-9 Reread, release and readback.** After the yes, for each named Dispatch, the coordinator reads the worker list again just before the release. [from the invariant probe, not debated] After any interruption it reads current state before anything else; a row that already shows `released` gets `terminal-released` with the note "observed released", which clears the pending mark, and is never released again. Any other row that is no longer releasable or has changed, or a new hand-back for the issue, releases nothing: the person is told once and the pending mark stays. Otherwise the coordinator runs the release operation once and reads the worker list again; only a readback showing `terminalState: released` writes `terminal-released`, and a success return without that readback is not settled. Exact syntax of the release operation is taken from a verified read of the installed Orca help at implementation time; installed Orca release and retain syntax is NOT verified.

<!-- Source: Base (original, modified) - mark name aligned with FR-12 -->
- **FR-10 Failure.** A refused or failed release, or a row still `reclaimable` on the readback, is reported once with `resource.releaseError` when present and recorded as `terminal-retained` with `release-failed`. It is never retried in a loop. The coordinator never asks again after a failure. A new release happens only if the person, on their own in chat, names that Dispatch id and terminal handle and says to release it; that yes replaces the `release-failed` mark with `terminal-pending` `asked`, and FR-9 then runs once, with its reread and readback. Any other answer, or none, leaves the mark as it is. A failed release never holds cleanup.

<!-- Source: Base (original) -->
- **FR-11 No substitutes.** Stop, abandon and terminal close are never used to settle a Dispatch terminal, not even after a failure under FR-10, and settlement never closes a claim session terminal.

<!-- Source: Variant C (haiku:qa) - merged per Change #10 -->
- **FR-12 Retention record.** A retained terminal is a `terminal-retained` mark in the run note as Q3 defines it, with exactly one of the eight codes listed there. A blank or unknown code is not a retention. Accounting reports "locally retained" for a coded row and "Orca-confirmed retained" only when a read observes `terminalState: retained`. The three mark names and the eight codes appear once in the sub-bullet.

<!-- Source: Invariant probe INV-013, Change #12 -->
- **FR-13 Late yes.** [from the invariant probe, not debated] A yes that arrives after the worktree was archived and retired releases only when the row is still found by Dispatch id and is still releasable; otherwise the pending mark becomes `terminal-retained` with `not-releasable` and the person is told once.

<!-- Source: Base (original, modified) - accounting scope per Change #9 (debate X-006; Invariant probe INV-016, Change #9) and completeness per Change #11 (Invariant probe INV-011, Change #11) -->
- **FR-14 Run accounting.** At each wake, from the same worker-list read, the report counts released, retained per code, waiting and unexplained rows. The in-scope set is the bound Run's rows whose issue reached a `closed_now` or `already_closed` closeout or that carry a recorded reason; "zero unexplained" is measured on that set and must hold after a finished fixture Run is settled. [from the invariant probe, not debated] Every other reclaimable row of the bound Run (finished level-`none` workers, whose only rule is "releases or reuses the worker" at line 116; rows of open work; `unsupervised` rows) is reported read-only in one count line per wake, naming its Dispatch ids, and nothing is done to it; the report says plainly these rows are outside the settlement rule. [from the invariant probe, not debated] A read is complete only when the rows collected equal the page total and nothing changed during the read, as in the observer snapshot's `collection` block (`collected`, `changedDuringRead`, `state`) in `tests/observe/golden_release1_surface.json`. A failed or incomplete read reports "not complete", never "all accounted".

<!-- Source: Base (original) -->
- **FR-15 Closeout untouched.** `closeout.md` line 76 ("Release, stop, abandon or message a worker or its Dispatch") stays as it is; settlement runs only in the coordinator's own session after closeout returns.

<!-- Source: Base (original) -->
- **FR-16 Never list.** The "Never:" list (line 457) gains "release a worker terminal without the person's yes".

<!-- Source: Base (original, modified) - seam widened to three places per Change #12 (Invariant probe INV-008, Change #12) -->
- **FR-17 Extension seam.** [from the invariant probe, not debated] An owner exemption (Q1 third answer) changes three places: the question sentence of FR-8, the Never entry of FR-16, and the clause of line 446 that the duty "never removes anything without the person's own yes in chat". The exemption order must name that clause; otherwise line 446 would still forbid the release and the contract would contradict itself.

## 3. Boundaries and non-goals

<!-- Source: Base (original, modified) - rules referenced by FR number; last bullet per Change #9 -->
- `/sc:closeout` gains nothing (FR-15).
- No new watcher, CLI verb, state machine or script; the only new state is the `terminal-pending` mark (FR-3).
- No stop or abandon fallback (FR-11), and no change to the Closure clause (Q5).
- No action in other Runs beyond the existing read-only reads (line 440, FR-7); Run lifecycle stays with issues 755 and 786.
- No change to worktree cleanup or its archive and retire order.
- Rows outside the in-scope set of FR-14 are counted and reported, never released or marked. The rule stops new strays; it does not clear the existing backlog (section 5).

## 4. Acceptance tests

<!-- Source: Base (original, modified) - tests added per Change #13 from Variant B (sonnet:refactorer) and Variant C (haiku:qa); line citations rechecked -->
Tests go in `tests/skills/test_worker_contract.py`, using `_post_merge_block()` (line 5225), `_PM_ORDER` (line 5239) and `_PM_PHRASES` (from line 5248). Each phrase test has a deletion or reversal mutation that must fail. They prove contract wording, not live Orca behaviour.

- `test_pm_settlement_subbullet_between_other_results_and_cleanup`: order check after "Other closeout results", before "Archive and then delete worktree".
- `test_pm_settlement_releasable_row_definition`: `runId`, `reclaimable`, `release`, the Dispatch id match and the zero-or-several sentence appear together; mutation drops `runId`.
- `test_pm_settlement_dispatch_id_source`: adoption row, `by-dispatch`, `identity-uncertain`; mutation drops `by-dispatch`.
- `test_pm_settlement_shared_handle_blocks`: `shared-handle` and the "active or newer" guard; mutation drops the guard.
- `test_pm_settlement_scoped_to_bound_run`: `other-run`, `waiting-on-person`, "never binds"; mutation removes the Run sentence.
- `test_pm_settlement_pending_mark_one_per_dispatch`: `terminal-pending` keyed by Dispatch id, cleared only by a final mark; mutation keys it by pull request alone.
- `test_pm_settlement_repeat_wake_asks_once`: the mark check precedes the question; mutation removes the `asked` state.
- `test_pm_settlement_restart_after_question`: a later exact yes is accepted; the question is not asked twice.
- `test_pm_settlement_restart_worktree_gone_dispatch_present`: FR-13 wording; mutation drops the row check.
- `test_pm_settlement_no_release_on_not_done`: `left_open`, `remaining`, `partial`, `stopped`, `handback-open`, `not-releasable`.
- `test_pm_settlement_requires_exact_target_yes`: the yes sentence, the "does not count" list and the FR-16 entry; dropping either, or making silence permission, fails.
- `test_pm_settlement_release_requires_readback`: mutation deletes the readback sentence.
- `test_pm_settlement_failed_release_reported_once`: `release-failed`, `releaseError`, "never retried in a loop".
- `test_pm_settlement_retained_reason_closed_set`: all eight codes and no others; blank and unknown codes rejected.
- `test_pm_settlement_local_retention_without_orca_mutation`: "locally retained", "never required or written".
- `test_pm_settlement_no_stop_abandon_or_terminal_close`: the FR-11 sentence, plus a negative scan for stop, abandon or terminal close as an action elsewhere in the sub-bullet; adding "abandon" as a fallback fails.
- `test_closure_clause_unchanged`: the four conditions and the terminal close command appear once, in the Closure clause only.
- `test_closeout_never_releases_worker_unchanged`: `closeout.md` keeps its line 76 text.
- `test_pm_settlement_incomplete_pages_never_all_accounted`: mutation removes `changedDuringRead`.
- `test_pm_settlement_run_accounting_in_scope`: fixture check that marked in-scope rows yield zero unexplained and out-of-scope rows land in the separate count. The worker_stop fixture lists no `runId` and keeps `projection` and `resource` empty (README lines 7 and 9), so until a real row shape is captured this test proves wording only.

## 5. Risks and unknowns

<!-- Source: Base (original, modified) - backlog per Change #14 from Variant B (sonnet:refactorer); fixture shape per Change #11; Task title per Change #5 -->
- Installed Orca release and retain syntax is NOT verified, nor whether a retain operation exists or lets the coordinator write `resource.retainedReason`; the launch guard blocked every `orca` command in the enrichment session.
- UNVERIFIED: live release behaviour on a Dispatch whose Task is completed, and after the worktree is retired (why Q2 asks first and FR-13 exists).
- UNVERIFIED: that the Task title `<owner>/<repo>#<N>` always matches (FR-4).
- UNVERIFIED: the live worker-list row shape (README lines 7 and 9); if it differs, FR-5 could match zero rows.
- `unsupervised` rows (README line 19) have no recorded Dispatch, so they are never releasable; they appear in the separate count of FR-14.
- Backlog: on 2026-12-03 the Run held 769 rows: 76 reclaimable (73 succeeded, 3 failed; README lines 18 and 20), 175 retained, 517 released, 1 active (README lines 17-22). The rule stops new strays and does not clear the 76; that, and any change to the 175, needs its own decision.
- A separate question adds one ask per merged pull request; FR-17 keeps the exemption open.

## 6. Open decisions for the owner and the design step

<!-- Source: refactor-plan.md "Changes NOT Being Made" and the open sub-points of the debate -->
- **Consent (Q1), answered by the owner on 2026-12-04.** Standing order, no separate yes per terminal: release after a `done` closeout, a merged pull request and no hand-back pending, then tell the owner; keep on `not_done` or unclear. It changes the three places of FR-17. Still to confirm: that "closes" means the release operation (see Q1).
- **One question or one per Dispatch (design step).** This spec keeps one question per pull request that lists every Dispatch, with one outcome mark each (FR-8); the alternative asks once per Dispatch.
- **Workspace-loss acknowledgement (design step).** This spec adds no explicit acknowledgement before cleanup when a terminal is kept; the alternative requires one.
- **Invariant-probe HIGH items, resolved here as requirements, not debated:** INV-001 bound Run after a restart (FR-7); INV-004 Dispatch with no recorded id (FR-4); INV-005 shared terminal handle (FR-6); INV-014 hand-back stops and not-done closeouts (FR-2); INV-016 accounting scope (FR-14).
