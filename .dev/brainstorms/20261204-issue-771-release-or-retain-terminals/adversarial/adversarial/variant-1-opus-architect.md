# Variant 1

Persona: architect. Focus: one place for the rule, closed vocabularies, one-sentence extension points.

Sources read for this variant: `seed-brief.md`; `enrichment/codebase-context.md`; `src/superclaude/core/WORKER-CONTRACT.md` lines 305-318 and 436-457; `src/superclaude/cli/sweep/classify.py` lines 572-597; `tests/hooks/fixtures/worker_stop/README.md`; `src/superclaude/commands/closeout.md` line 76; `tests/skills/test_worker_contract.py` lines 5222-5259.

## 1. Decisions

### Q1. Does release need the person's yes?

Recommendation: a separate yes, asked once per pull request, naming the Dispatch ids it covers. Line 446 says the duty "never removes anything without the person's own yes in chat" and O4 (line 312) sends "destructive or outward actions not ordered" to the owner, so release fits the existing rule without a new exception; a separate question also keeps terminal settlement working when the person declines worktree cleanup.

This is the owner's decision; it is not answered yet. Effect of each answer:

- Same yes as cleanup: one question covers archive, retire and release; a "no" to cleanup also keeps every terminal, so retained rows grow with every declined cleanup.
- Separate yes (recommended): one extra question per merged pull request; release and cleanup succeed or fail independently.
- Exemption as terminal accounting: the coordinator releases without asking and reports each release in one line; needs a dated owner standing order (an O9) because line 446 would otherwise forbid it.

### Q2. Order relative to cleanup

Recommendation: ask the release question at the same wake as, and before, the cleanup question; the answer to one never changes the other. Releasing first lets the coordinator match the row by its `resource.worktreeId` while the worktree still exists, and a missing cleanup yes then leaves the worktree but no unaccounted terminal.

### Q3. What "retain with a reason" means and where it lives

Recommendation: a run-note mark `terminal-retained`, keyed by pull request number and Dispatch id, holding one reason from a closed set: `person-declined`, `person-kept`, `handback-open`, `release-failed`, `other-run`, `no-closeout`. The run note is already the store for every Post-merge mark (line 446); whether the coordinator can write Orca's `resource.retainedReason` is UNVERIFIED, so that field is read and reported but never relied on.

### Q4. Identifying a finished worker that still holds a terminal

Recommendation: from one read of the bound Run's worker list, a row is "releasable" when `terminalState` is `reclaimable` and `projection.nextAction.kind` is `release`, its `runId` is the bound Run, and its `dispatchId` equals the Dispatch id recorded for the issue's handoff. This is the same pair the sweep classifier already tests (`classify.py` line 584), and the fixture README records 73 succeeded and 3 failed reclaimable rows on 2026-12-03 (README lines 18 and 20), so no new tooling is needed.

### Q5. Interaction with the Closure clause

Recommendation: the two rules never overlap. The Closure clause (line 439) closes a claim session terminal through terminal close; settlement releases a Dispatch terminal through the release operation only, and each rule names the other as off limits. Orca is first in the order of authority (line 442), so its `reclaimable` state replaces the two idle reads; a row whose `dispatchStatus` is `dispatched` is never touched.

## 2. Functional requirements

- **FR-1 Placement.** A new sub-bullet "**Terminal settlement.**" of Post-merge finish in `WORKER-CONTRACT.md`, placed after "Other closeout results" (line 450) and before "Cleanup" (line 451). All settlement wording lives there; other places refer to it by name.
- **FR-2 Trigger.** Settlement starts only after a closeout whose issue item is `closed_now` or `already_closed`. It never starts for `left_open`, `issue.handback: remaining`, `partial` or `stopped`, nor while a hand-back round started by a remaining-sent mark has no result read yet; such a Dispatch gets `terminal-retained` with `handback-open`.
- **FR-3 Releasable row.** The sub-bullet defines "releasable row" once, as in Q4, and every later sentence uses that term.
- **FR-4 Scope.** Only rows whose `runId` is the coordinator's one Run (Run rule, line 440) may be released. A releasable-looking row in another Run is reported once and marked `other-run`; the coordinator never binds to that Run to release it. The Run id and the Dispatch id come from Orca, never from a file.
- **FR-5 Question.** The coordinator asks once: "Release the finished worker terminal(s) of pull request <PR>? Dispatch <id>, terminal <handle>." Only the person's yes in chat for that pull request allows the release operation. A "no" records `person-declined`, a "keep" records `person-kept`, and silence releases nothing.
- **FR-6 Release and read back.** After the yes the coordinator runs the release operation once per named Dispatch, then reads the worker list again. `terminalState: released` sets a `terminal-released` mark keyed by pull request and Dispatch id. Exact syntax of the release operation is taken from a verified read of the installed Orca help at implementation time.
- **FR-7 Failure.** A refused or failed release, or a row still `reclaimable` on the read back, is reported once with `resource.releaseError` when present and marked `release-failed`. It is never retried in a loop; a new release needs a new yes.
- **FR-8 No substitutes.** Stop, abandon and terminal close are never used to settle a Dispatch terminal, and settlement never closes a claim session terminal.
- **FR-9 Repeat safety.** Before asking, the coordinator checks the run note for any settlement mark for that pull request and Dispatch; a mark means nothing is asked and nothing runs. The question itself sets a `terminal-asked` mark.
- **FR-10 Run accounting.** At each wake, from the same worker-list read, every releasable row in the bound Run with no settlement mark and no settled closeout is reported once with its Dispatch id and handle and marked `no-closeout`. The wake report states counts as released, retained with reason, and unaccounted; unaccounted must be zero after a finished fixture Run is settled.
- **FR-11 Closeout untouched.** `closeout.md` line 76 ("Release, stop, abandon or message a worker or its Dispatch") stays as it is; settlement runs only in the coordinator's own session after closeout returns.
- **FR-12 Never list.** The "Never:" list (line 457) gains "release a worker terminal without the person's yes".
- **FR-13 Extension seam.** The reason set and the mark names appear once in the sub-bullet; an owner exemption (Q1 third answer) changes only the FR-5 sentence and the FR-12 entry.

## 3. Boundaries and non-goals

- `/sc:closeout` gains nothing; it still never releases, stops, abandons or messages a worker.
- No new watcher, CLI verb, state machine or script. Settlement reuses the worker-list read and the run note.
- No stop or abandon fallback, and no change to the Closure clause.
- No action in other Runs beyond the existing read-only reads (line 440); Run lifecycle stays with issues 755 and 786.
- No change to worktree cleanup or its archive and retire order.

## 4. Acceptance tests

Tests go in `tests/skills/test_worker_contract.py`, using `_post_merge_block()` (line 5225) and the `_PM_PHRASES` and `_PM_ORDER` pattern (lines 5239-5259). Each phrase test has a negative mutation that deletes the phrase and expects the check to fail.

- `test_pm_settlement_subbullet_between_other_results_and_cleanup`: order check after "Other closeout results", before "Archive and then delete worktree".
- `test_pm_settlement_releasable_row_definition`: `reclaimable`, `release` and the Dispatch id match appear together; mutation drops `runId`.
- `test_pm_settlement_scoped_to_bound_run`: "other-run" and "never binds"; mutation removes the Run sentence.
- `test_pm_settlement_repeat_wake_asks_once`: the mark check precedes the question; mutation removes `terminal-asked`.
- `test_pm_settlement_no_release_on_not_done`: `left_open`, `remaining`, `partial`, `stopped` and `handback-open` all present.
- `test_pm_settlement_requires_person_yes`: the yes sentence and the FR-12 never entry; mutation drops either.
- `test_pm_settlement_failed_release_reported_once`: `release-failed`, `releaseError`, "never retried in a loop".
- `test_pm_settlement_retained_reason_closed_set`: all six reason codes present and no others in the sub-bullet.
- `test_pm_settlement_no_stop_abandon_or_terminal_close`: forbidding sentence present; a mutation adding "abandon" as a fallback fails.
- `test_closeout_never_releases_worker_unchanged`: `closeout.md` keeps its line 76 text.
- `test_pm_settlement_run_accounting_unaccounted_zero`: fixture-based check that a finished worker-list fixture with marks yields zero unaccounted rows.

## 5. Risks and unknowns

- UNVERIFIED: the installed Orca syntax of the release operation, and whether any retain operation exists or lets the coordinator write `resource.retainedReason`. The launch guard blocked every `orca` command in the enrichment session.
- UNVERIFIED: live behaviour of a release on a Dispatch whose Task is completed, and whether release is still possible after the worktree is retired (this is why Q2 orders release first).
- Nine handles own more than one row (README line 26); matching must use `dispatchId`, never the handle alone.
- A separate question adds one ask per merged pull request; the FR-13 seam allows the exemption answer later.
- Rows with `workerState: unsupervised` (README line 19) are never releasable under FR-3 because they have no recorded handoff Dispatch; they stay reported, not settled.
