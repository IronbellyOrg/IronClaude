# Variant B

Persona: refactorer. Aim: the smallest change that closes the gap, from parts that already exist. Contract: `/home/coder/workspaces/worktrees/IronClaude/issue-771-2/src/superclaude/core/WORKER-CONTRACT.md` (line numbers read in this worktree).

## 1. Decisions

### Q1. Does release need the person's yes?

Recommendation: yes, and it is the same yes as the cleanup question, not a second question. Line 446 says nothing is removed without the person's own yes, and line 318 says no standing order changes the rule that only the person's answer settles a terminal ask, so the smallest edit keeps both rules intact and widens one existing question.

This is the owner's decision and the owner has not answered it. What each answer would do:

- Same yes as cleanup (recommended): the Cleanup question (line 451) names a third step, the release, and the release runs only after that yes, before archive. No yes means no release and a recorded retention reason.
- Separate yes: a second question and a second pending mark per pull request. A person who declines worktree deletion can still get the terminal released, but every finished issue costs two answers.
- Exemption as accounting, not removal: the coordinator releases on its own at the wake after closeout. This needs a new dated standing order next to O4 (line 312) and a reconciling sentence at line 318, and it changes what line 446 means. Fastest, and it strands no rows, but only the owner can grant it.

### Q2. Order, and what if there is no cleanup yes?

Recommendation: ask once, and after the yes run release, then archive, then retire. With no yes, or any other answer, run none of the three and record the retention reason `no-yes`. Releasing first means the terminal is accounted for before its worktree goes, and a failed release stops the run exactly as a failed archive does at line 451 (nothing further removed).

### Q3. What counts as "retain with a reason", and where is it kept?

Recommendation: a retained row is a worker row the coordinator chose not to release, recorded in the run note, keyed by pull request number (the store line 446 already names for every mark). The reason is one word from a closed list: `no-yes`, `release-failed`, `not-done`, `not-releasable`, `other-run`, `unowned`. The coordinator does not write into Orca's `resource.retainedReason`; whether it may is UNVERIFIED. The Run check reports one line per retained row with its reason, and reports a project-owned `reclaimable` row with neither a release mark nor a reason as unexplained, once.

### Q4. How is a finished worker holding a reclaimable terminal found?

Recommendation: reuse the read the Run rule already uses (line 440), `worker-list --run <id>` with the Run id from Orca. A row is releasable only when all hold: its `runId` is the bound Run, its `dispatchId` equals the Dispatch id recorded in `handoff.execution` and the adoption row for that issue (line 441), `terminalState` is `reclaimable` and `projection.nextAction.kind` is `release`. This is the same pair the sweep already treats as releasable (`/home/coder/workspaces/worktrees/IronClaude/issue-771-2/src/superclaude/cli/sweep/classify.py` lines 584 to 586). Rows in the Run with no recorded Dispatch are reported as `unowned` and never released.

### Q5. Interaction with the Closure clause?

Recommendation: none, by construction. The Closure clause (line 439) closes a claim session terminal by handle with `orca terminal close`, under four conditions including two idle reads 5 minutes apart. Settlement acts on a Dispatch row through the release operation, never closes a terminal by handle, and its gate is Orca's own `reclaimable` plus `release` pair. The idle-read conditions do not carry over, and the Closure clause text is not edited.

## 2. Functional requirements

- FR-1. Add one new sub-bullet "Terminal settlement" to Post-merge finish, directly after Cleanup (line 451). It is the only new home for this duty.
- FR-2. Trigger: the same condition that arms Cleanup, a closeout whose issue item is `closed_now` or `already_closed`. Any other result (`left_open`, `remaining`, `partial`, `stopped`) runs no settlement and writes no release mark; the reason `not-done` is recorded when the issue item is `remaining`.
- FR-3. Edit the Cleanup question text to name the release as its first step. It stays one question, asked once, and the same exact-worktree yes covers it.
- FR-4. Identify the row as in Q4 from one `worker-list --run <id>` read per wake. Zero or several matching rows: release nothing, tell the person once.
- FR-5. After the yes, run the release operation for that one Dispatch (exact syntax: UNVERIFIED, needs a verified read at implementation time), report its printed result, then go on to archive only when the release reported success or the row already shows `released`.
- FR-6. A failed or unreadable release records `release-failed`, tells the person once, runs no archive and no retire, and is not retried by a later wake.
- FR-7. Never use stop, abandon or `orca terminal close` as a fallback for a failed release.
- FR-8. Idempotence: set a `terminal-settled` mark keyed by pull request number when the outcome is known (released or retained with reason). A set mark makes every later wake skip the step silently.
- FR-9. Scope: only rows of the bound Run and the recorded Dispatch are touched. Other Runs stay read-only (line 440).
- FR-10. Add "release a terminal" to the Never list (line 457), beside "start closeout or cleanup without the person's yes".
- FR-11. Line 446 stays unchanged. The closed reason list and the Run check line (Q3) go in the new sub-bullet.
- FR-12. `/sc:closeout` and its command file get no edit (that closeout never controls terminals comes from the brief; `closeout.md` was not read here, UNVERIFIED).

## 3. Boundaries and non-goals

- No change to closeout, `/sc:closeout`, or the Dispatch or Task lifecycle.
- No new watcher, no new CLI, no new state machine, no new script. Only contract wording and tests.
- No stop or abandon path, and no use of the Closure clause for Dispatch terminals.
- No action on other Runs; they are read and reported only.
- No release of rows that Orca does not mark `reclaimable` with `release`, including `retained` rows (classify.py line 580).
- The old launch-guard `release.py` is unrelated and untouched.
- No edit under `.claude/`; edit `src/superclaude/` only.

## 4. Acceptance tests

Style: phrase-presence, section-bounded scans and negative mutation, in `/home/coder/workspaces/worktrees/IronClaude/issue-771-2/tests/skills/test_worker_contract.py` (not read here; its helper names come from the enrichment note, UNVERIFIED).

- `test_terminal_settlement_subbullet_exists_after_cleanup`: the new sub-bullet sits inside Post-merge finish and after Cleanup. Mutation: remove the bullet, expect failure.
- `test_settlement_scoped_to_run_and_dispatch`: the bullet names `runId`, `dispatchId`, `terminalState`, `reclaimable` and `nextAction`. Mutation: drop `dispatchId`, expect failure.
- `test_settlement_never_on_not_done_or_pending_handback`: the bullet names `left_open`, `remaining`, `partial` and `stopped` as no-release cases. Mutation: delete `remaining`, expect failure.
- `test_settlement_needs_same_yes_no_second_question`: the Cleanup question names the release, and the bullet says no yes means no release. Mutation: delete the no-yes sentence (the no-consent case).
- `test_settlement_release_after_yes_before_archive`: order text present. Mutation: swap the order, expect failure.
- `test_settlement_failed_release_stops_and_reports`: `release-failed`, "runs no archive" and "not retried" present. Mutation: delete the stop sentence.
- `test_settlement_retained_with_reason_closed_list`: all six reasons present and keyed by pull request number in the run note. Mutation: remove one reason.
- `test_settlement_repeat_wake_sets_mark`: `terminal-settled` mark text present. Mutation: delete it (the repeat-wake case).
- `test_settlement_no_stop_abandon_or_terminal_close`: negative scan that the bullet contains no `stop`, `abandon` or `terminal close` as an action.
- `test_never_list_includes_release`: line 457 equivalent names release.
- `test_closure_clause_unchanged`: the four conditions and the `terminal close` command still appear once, in the Closure clause only.
- `test_closeout_command_still_never_controls_terminals`: reuse the existing closeout assertion if one exists (UNVERIFIED), else add one phrase check.

## 5. Risks and unknowns

- The installed Orca release and retain syntax is NOT verified; this session's guard blocks `orca`. FR-5 must be finished with a verified `--help` read, and the test phrases must stay role names, not flags.
- UNVERIFIED: whether release on a Dispatch whose Task is completed behaves as expected, whether it can fail on a busy terminal, and whether the coordinator may write `retainedReason` into Orca.
- Observed on 2026-12-03 (769 rows): 76 reclaimable (73 completed and succeeded, 3 failed) and 149 retained (131 plus 18), per `/home/coder/workspaces/worktrees/IronClaude/issue-771-2/tests/hooks/fixtures/worker_stop/README.md` lines 17 and 19 to 20. The new bullet stops new strays; it does not clear the old backlog, which needs its own decision.
- Ownership of a row with no recorded handoff cannot be proven from Orca alone, so such rows are reported as `unowned` and not released. That leaves some reclaimable rows by design.
- The same-yes design can strand a terminal when the person wants the worktree kept but the terminal released. That is the cost of the one-question choice and is the main argument for the owner to pick the separate-yes or exemption answer instead.
