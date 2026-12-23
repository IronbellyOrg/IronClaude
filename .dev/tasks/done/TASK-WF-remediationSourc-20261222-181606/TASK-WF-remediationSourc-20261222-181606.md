---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-181606
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Make Orca's exited verdict a claim that is checked, and give a closed worker a way to report (issue 1620)

Source: ./source.md
Goal: A coordinator no longer settles, restarts or replaces a worker on Orca's exited word alone, a worker whose Dispatch Orca closed can deliver a recovery notice that points at its report file, and the sweep report shows when an exit is contradicted by a later transcript record.

## Constraints

- Only the files named in the tasks change: src/superclaude/core/WORKER-CONTRACT.md, docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, src/superclaude/cli/sweep/classify.py, and the test files tests/skills/test_worker_contract.py, tests/sweep/test_classify.py, tests/coord_watch/test_observation.py, tests/sweep/test_inbox_source.py.
- No pinned wording changes: the contract edits are additive and leave these intact: the first sentence of WC-6 and the phrase "after Orca's positive proof that the worker exited" (line 92), line 94, the L4 row (line 213) and the phrases "A sleeping worker is not dead." and "waits for the person (L5); that alone is never proof of death" (line 216), WC-5 (line 69), WC-14 (line 73), the wait line (line 137), the `[ASK-RELAY]` and `[SWEEP-CHANGE]` clauses of the per-type bullet (line 145), the S9 row prefix, lines 49 and 494. The worker brief (src/superclaude/cli/issue_pipeline/worker-brief.txt) is not changed, because its Report line and line order are pinned in tests/issue_pipeline/test_brief.py.
- The sweep stays read-only and recommends nothing; the 12 Orca read templates are unchanged. The classify.py change is display only: no class, rule result, evidence string or fenced_evidence value changes.
- The exact wording of every contract edit is in the merged fix named in ./source.md; where this plan and that wording differ, the "Self-review adjustments" section of the merged fix wins.
- Never edit anything under .claude/ by hand: edit src/superclaude/ and run make sync-dev.

## Phase 1: Contract rules for the exit check and the refused report

## Task 1: Add the exit check to WC-6 and rewrite the S8 row in WORKER-CONTRACT.md

This is the first part of the fix: an exited verdict, Orca's exit escalation and a worker-list row with state failed and liveness exited are Orca's claim, not proof. In src/superclaude/core/WORKER-CONTRACT.md add one new bullet to the WC-6 list directly after line 94 (the "A live attempt (its terminal still open)" bullet), titled "The exit check (issue 1620)". It says: before settling, L4 or creating a replacement Task, the coordinator makes an L1 only check with three live signs, a screen read that shows the agent's own interface, a read-only process listing that finds a running agent of the worker's own session (found through its ccsession tab record, described at line 111), and an assistant record of the worker's own session more than 60 seconds newer than the Dispatch close time, both compared in UTC (user, queue and system records do not count). One live sign in one read contradicts the exit. Confirming takes two reads at least 5 minutes apart that show none of the signs with no source disagreeing. Unreadable or disagreeing sources give unknown. Contradicted or unknown means a live attempt (line 94 applies): no replacement Task, no L4, one L5 report to the person with both read times. Confirmed goes on to WC-6 settlement. The coordinator records both reads in its run notes. Then reword the S8 row (line 180, "| S8 exited | Liveness `exited` | Settle under WC-6, then L4 or L5 |") so that its second cell reads "Liveness `exited`, or an Orca exit notice for the worker" and its third cell starts with the exit check of WC-6 and goes to settlement, L4 or L5 only when the check confirms. Do not touch lines 92 and 94 themselves. Dependents that must keep working: tests/skills/test_worker_contract.py (pins on lines 92, 94 and the S9 row prefix), tests/skills/api_error_coordinator_sim.py (matches the L2 row by regex), and the src/superclaude/core copy is the only copy of the contract in the repository.

Acceptance criteria:
- src/superclaude/core/WORKER-CONTRACT.md holds a bullet named "The exit check (issue 1620)" directly after the WC-6 live attempt bullet, naming all three live signs, the 60 second margin, UTC, assistant records only, the rule that one live sign in one read contradicts, the two reads at least 5 minutes apart, the unknown outcome and the L5 report with no replacement Task.
- The S8 row names an Orca exit notice and runs the exit check before settlement; the text of lines 92 and 94 is byte for byte unchanged.
- Running uv run pytest tests/skills/test_worker_contract.py and tests/issue_pipeline/test_brief.py passes with no existing pin edited.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:92

## Task 2: Say that exited counts as proof only after the exit check, and add the process listing to the L1 reading

Depends on: Task 1

In src/superclaude/core/WORKER-CONTRACT.md append sentences to the paragraph that follows the ladder table (the paragraph that starts "When the ladder is exhausted, the coordinator reports to the person (L5)", line 216), without editing any existing sentence and without inserting any line between the ladder table rows (lines 207 to 214). The appended text says: in WC-6, S3, S6, L4 and this paragraph, Orca's positive proof that the worker exited means an exited verdict or exit notice that the exit check of WC-6 has confirmed; an exited word alone is a claim; the exit escalation's "Start it again" is a suggestion, not an instruction; the read-only process listing of the worker's own session, found through its ccsession tab record, is an L1 read of that session only, so the project filter of WC-19 still holds, and no new Orca verb is added. WC-10's "Orca's stall proofs" (line 49) is a different proof and stays unchanged. Dependents that must keep working: the L4 pin at tests/skills/test_worker_contract.py:567 and the phrase pins for line 216, the ladder table row matches in tests/skills/test_worker_contract.py (prefix checks near lines 452 and 1844) and tests/skills/api_error_coordinator_sim.py:68.

Acceptance criteria:
- The paragraph at line 216 keeps every original sentence unchanged and ends with the appended sentences naming WC-6, S3, S6, L4, the process listing as an L1 read of the worker's own session only, WC-19 and the "Start it again" suggestion.
- No line is inserted between the ladder table rows, so the table at lines 207 to 214 still renders as one table.
- Running uv run pytest tests/skills/test_worker_contract.py passes.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:216

## Task 3: Add the refused-report notice for the coordinator and the new worker rule WC-22

Depends on: Task 1

In src/superclaude/core/WORKER-CONTRACT.md add two things. First, in the coordinator per-type list (the "Per type:" bullet at line 145) add a new, separate bullet directly after it for a `status` whose subject and first body line start `[REPORT-REFUSED]`: it is a recovery notice, never a completion (WC-5 stays true), handled before S9; the coordinator verifies that the Dispatch is closed, runs the exit check of WC-6, reads the report path named in the body 80 lines at a time and shows the person at L5; S9 goes straight to L5 for that Dispatch; the notice arrives as an inbox row through the change watcher (src/superclaude/cli/coord_watch/changes.py lines 66 to 80) and is handled at the next check; no instruction relies on waiting for a wake, because an unthreaded status does not wake the coordinator. Do not edit the existing per-type bullet, so the `[ASK-RELAY]` and `[SWEEP-CHANGE]` clauses stay intact. Second, add WC-22 in section 3 directly after the WC-20 sub-bullets (line 77) and before WC-15 (line 78): after Orca refuses a worker_done or an ask with dispatch_inactive, the worker sends one `status` without --to, --run, --task-id or --dispatch-id, with `[REPORT-REFUSED]` in the subject and in the first body line, the report path, the task id, the dispatch id and the outcome in the body, then ends its turn; it says this is a named exception to the turn rule of WC-14 (WC-14 also allows the S6 handoff interrupt, so WC-22 does not claim to be the only exception besides consumer_fenced), that the status is a pointer to the report file and not the closing report, that a refused ask is handled as a session with no live Dispatch by ending the message with the DECISION NEEDED marker line (WC-20), and that the report file on disk stays the source because acceptance of a closed handle's status was observed only on Orca 1.4.295. WC-22 names the marker but does not repeat the sentence that must occur exactly once in the contract (tests/skills/test_launch_prompt_handoff.py lines 267 to 278). Dependents: tests/skills/test_worker_contract.py (WC-5 at line 715, WC-14 at lines 246 to 249, `[ASK-RELAY]` at line 368, `[SWEEP-CHANGE]` at line 407, the no `--to` checks around lines 810 to 822), tests/skills/test_launch_prompt_handoff.py, and any test that enumerates WC ids in the section headings.

Acceptance criteria:
- A separate coordinator bullet for a status starting `[REPORT-REFUSED]` exists next to the per-type bullet, states recovery notice never a completion, handled before S9, verification of the closed Dispatch, the exit check, the 80 line reads and the L5 report, and contains no wake by waiting instruction.
- A bullet "WC-22" exists in section 3 between WC-20 and WC-15, naming the marker in subject and first body line, no --to, --run, --task-id or --dispatch-id, ending the turn, the named exception to WC-14, the refused ask route through the DECISION NEEDED marker, and the report file as source.
- The existing per-type bullet, WC-5 and WC-14 are unchanged; uv run pytest tests/skills/test_worker_contract.py tests/skills/test_launch_prompt_handoff.py tests/issue_pipeline/test_brief.py passes.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:73

## Phase 2: Display note for a contradicted exit in the sweep

## Task 4: Add NOTE_EXITED_CONTRADICTED and the contradiction check to classify.py

In src/superclaude/cli/sweep/classify.py: change line 13 to import timedelta with datetime; add NOTE_EXITED_CONTRADICTED = "exit contradicted: transcript has records after the Dispatch closed" beside the other notes (lines 58 to 94; it must not start with any of the strings that the watcher treats as unread notes, see UNREAD_NOTES in src/superclaude/cli/coord_watch/observation.py); add EXIT_CONTRADICTION_MARGIN = timedelta(seconds=60) with a comment in the form `shortcut: unmeasured, <when to upgrade>`; add a function _exit_contradicted(row, ctx) next to _exit_proof (line 273) that is true only when row.orca is not None, row.orca.liveness_verdict is "exited", row.orca.dispatch_ended is not None, row.transcript_readable is True, row.last_activity is not None and ctx.now >= row.last_activity > row.orca.dispatch_ended + EXIT_CONTRADICTION_MARGIN. Its comment records the known limit: last_activity counts every timestamped record (queue-operation, user and system records included, src/superclaude/cli/sweep/probes.py lines 1064 to 1078) while the contract's third live sign counts assistant records only, and the note text says "records", not "assistant records". In classify() (line 516) append NOTE_EXITED_CONTRADICTED to the notes list beside the _exit_proof(row)[1] call at line 525 when _exit_contradicted(row, ctx) is true; in _rule_orca_exit_proof (line 297) return None when _exit_contradicted(row, ctx) is true, else return _exit_proof(row)[0] as before. Class, rule name, evidence strings, fenced_evidence, the 12 Orca templates and src/superclaude/cli/coord_watch/observation.py stay untouched; the row keeps NOTE_EXITED_UNREADABLE and its fallback class. Dependents that must keep working: _rule_orca_exit_proof (called from RULES at line 491), classify (line 516) and classify_all (line 1052); tests/sweep/test_classify.py lines 788 to 855 (exited rows, exact notes tuples at lines 836 and 843), tests/sweep/test_report.py, tests/sweep/test_probes_allowlist.py and tests/coord_watch/test_observation.py lines 301 to 405.

Acceptance criteria:
- classify.py defines NOTE_EXITED_CONTRADICTED, EXIT_CONTRADICTION_MARGIN (60 seconds, with a shortcut comment) and _exit_contradicted(row, ctx) as described, and classify() and _rule_orca_exit_proof use it as described.
- A row with verdict exited, dispatch_ended set, a readable transcript and last_activity more than 60 seconds after dispatch_ended gains the note; a row without those conditions gains nothing.
- uv run pytest tests/sweep/test_classify.py passes unchanged (lines 788 to 855 included) and uv run ruff check src/superclaude/cli/sweep/classify.py reports no new errors.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/classify.py:516

## Task 5: Test the contradicted-exit note in test_classify.py, including a replay through classify_all

Depends on: Task 4

In tests/sweep/test_classify.py add new tests after the exited-row tests (the group that ends near line 855), using the helpers make_ctx (line 137), orca (line 149) and row (line 162) and the existing imports; edit no existing test. The new tests are: the literal note text and that it does not start with any UNREAD_NOTES string; a later record gives the note and keeps NOTE_EXITED_UNREADABLE and the fallback class; margin bounds (exactly 60 seconds gives no note, 61 seconds gives the note); a genuine exit with last_activity before dispatch_ended gives no note; no contradiction when dispatch_ended, last_activity or a readable transcript is missing, or the verdict is not exited; rule 2 declines STALLED when later records exist; an ended turn with no later record stays unconfirmed; the note survives the forced could-not-determine path (_force_unknown, line 505); a path B old session is flagged; a replacement session does not contradict; the note changes nothing but the notes tuple; a last record of type queue-operation only still gives the note (documenting the known limit). At least one test goes through classify_all(inp, ctx) (line 1052) with a joined transcript, using the row with the contradiction, and checks that the resulting row has the display-only note and that rule 2 declines STALLED; this positive replay is the test that must fail when the Task 4 detector is reverted, and it is the runtime replay for the pipeline hardening check HC1 (F4). A control test shows that the same row without the contradiction (last_activity before the close) has no note; it also passes with an always-false detector, so it is a control only (F4).

Revert proof (F4): once the tests pass, revert the Task 4 change to _exit_contradicted so that it always returns false, run the positive replay test, save the failing output as ./artifacts/revert-proof.log inside the plan package, then restore the Task 4 change and run the test again to see it pass.

Acceptance criteria:
- tests/sweep/test_classify.py holds the tests above under clear names and uv run pytest tests/sweep/test_classify.py passes, with the existing tests at lines 788 to 855 unchanged.
- At least one new test calls classify_all; the positive replay (the row with the contradiction) is the test that fails if _exit_contradicted is reverted to always false, and the no-contradiction row is only a control (F4).
- ./artifacts/revert-proof.log in the plan package is the evidence of the revert proof (F4); it records the deliberately reverted state, is not a statement that this task passed, and is not attached to any task's complete line.
- uv run pytest tests/sweep passes in full.

## Task 6: Test that the watcher ignores the new note in test_observation.py

Depends on: Task 4

In tests/coord_watch/test_observation.py add tests near the exit-note tests (lines 301 to 405 and 531 to 546) without editing any existing test: a row whose notes contain NOTE_EXITED_CONTRADICTED is not treated as an unread note (src/superclaude/cli/coord_watch/observation.py line 360 uses note.startswith(UNREAD_NOTES)), so it creates no trigger and blocks no seeding (issue 1443); a row that only gains NOTE_EXITED_CONTRADICTED between two observations is not a change under the watcher fingerprint (FINGERPRINT_FIELDS, observation.py lines 100 to 107). Dependents: src/superclaude/cli/coord_watch/changes.py (detect) and the watcher tests in tests/coord_watch.

Acceptance criteria:
- The two new tests exist and pass, and uv run pytest tests/coord_watch passes in full with no existing test edited.
- The first test fails if NOTE_EXITED_CONTRADICTED were changed to start with an UNREAD_NOTES string.

## Phase 3: Report route and pins

## Task 7: Test that the sweep inbox source keeps a refused-report status

Depends on: Task 3

In tests/sweep/test_inbox_source.py add a test using the helpers message (line 52), reply (line 67), procs (line 133), root (line 145) and read (line 161): a `status` message whose subject and first body line start `[REPORT-REFUSED]`, sent by a worker handle, is kept by inbox_source.parse (src/superclaude/cli/sweep/inbox_source.py lines 37 to 65 and 103 to 107, which drop only the coord-watch and ask-relay senders), so it appears as an inbox row for the change watcher (src/superclaude/cli/coord_watch/changes.py lines 66 to 80 announce a new inbox row as inbox_new). Edit no existing test.

Acceptance criteria:
- The new test in tests/sweep/test_inbox_source.py passes and checks that the message is kept and carried as one line with its subject.
- uv run pytest tests/sweep/test_inbox_source.py tests/coord_watch passes.

## Task 8: Pin the new contract sentences with a new test group

Depends on: Task 1, Task 2, Task 3

In tests/skills/test_worker_contract.py add a new group of tests (a new section at the end of the file or after the WC-6 pins) that read CONTRACT_PATH (line 19) through _contract() (line 1419) and check phrases of the new text: the exit check bullet name and its three signs, the 60 second margin and assistant records only, the two reads at least 5 minutes apart, the S8 row's exit check, the appended paragraph sentences (WC-6, S3, S6, L4 named, "Start it again" a suggestion, the process listing as an L1 read of the worker's own session), the coordinator bullet for `[REPORT-REFUSED]` before S9, and the WC-22 bullet (no --to, marker in subject and first body line, named exception to WC-14). Add a test that the pinned phrases listed in the Constraints of this plan are still present, and a test that WC-22 does not repeat the one-occurrence marker sentence. Edit no existing pin or the RULE_PHRASES table (line 25).

Acceptance criteria:
- The new tests exist as a separate group, pass, and fail when the matching sentence is removed from src/superclaude/core/WORKER-CONTRACT.md.
- uv run pytest tests/skills/test_worker_contract.py passes with every existing test unchanged.

## Phase 4: Documentation and sync

## Task 9: Update the technical reference where exited is called durable proof

Depends on: Task 1, Task 2, Task 3

In docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md read each line before editing and update: the S8 table row (line 890) to say that exited is Orca's claim and the exit check of WC-6 comes first; the L4 row (line 905) to say that Orca's positive proof means an exit the exit check confirmed; item 9 and item 11 of the worker-side list (lines 948 and 950: "`exited` is durable proof of stop or release" and the text on Orca's failActiveDispatchOnExit, stage process_exited, the "Agent exited unexpectedly" message and the rejected late worker_done) to record the observed false exits (38 of 43 Dispatches kept writing, Orca 1.4.295) and the recovery notice route; the glossary row "Stall proof" (line 2249) to say that an exit counts only after the exit check. State UNVERIFIED where a line says Orca reopens the Task, because the observed Tasks stayed ready, completed or failed with no later Dispatch of the same Task. Do not edit the late worker_done row at line 1715 (it concerns a sibling Dispatch). After the docs change run make sync-dev and make verify-sync so the .claude copy of the contract agrees with src/superclaude.

Acceptance criteria:
- The five places named above no longer call an exited word durable or final proof by itself, and each names the exit check of WC-6; line numbers are re-read before editing because they come from a draft map.
- make verify-sync exits 0 after make sync-dev, and nothing under .claude/ other than .claude/settings.json is staged.
- make lint reports no new errors, and uv run pytest tests/skills tests/sweep tests/coord_watch tests/issue_pipeline passes.
- The final review of the plan performs the off path review required by the pipeline hardening check HC5, and records it (F1).

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)
