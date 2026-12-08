---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designRegen-20261205-001301
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Terminal settlement after closeout under the owner's standing order (issue 771), revised after review

Source: ./source.md
Goal: After `/sc:closeout` reports an issue done, the coordinator releases that issue's finished worker terminal without asking and tells the owner afterwards, keeps it with a written reason on any other result, and accounts for finished workers that still hold a terminal, all as pinned wording in `src/superclaude/core/WORKER-CONTRACT.md` with tests that fail when the wording is removed and with the existing contract-reading tests still passing.

## Constraints

- Owner decision of 2026-12-04 (section 0 of the source wins over every later section, and "Revision 1" at the end of the source adds the corrections of the failed first review): a standing order, no separate yes per terminal. Release happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending. Every other closeout result keeps the terminal. The coordinator tells the owner afterwards in one line per pull request.
- The owner's word was "closes". The plan reads it as Orca's release operation (reread, release once, readback), never the terminal close command. No task may add the close command, stop or abandon. If the owner meant the close command, this plan must be revised before it is run.
- Issue 1209 (the closeout command itself closes the terminal) owns the closeout side. This plan must not edit `src/superclaude/commands/closeout.md` or `src/superclaude/skills/sc-closeout-protocol/`. This plan owns only the coordinator side: the two new sub-bullets, the line 446 clauses, the Never entry, the O9 order, the tests and the design document.
- Only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and `docs/designs/issue-closeout-coordinator-route.md` are edited, plus evidence files under `./artifacts/`. Nothing under `.claude/` is touched; `core/` is not synced there.
- Each new contract sub-bullet is one line, indented two spaces, because `_post_merge_block()` in `tests/skills/test_worker_contract.py` ends the block at the next line that starts with `- **` at column 0. The block must not contain the text "terminal send", and `continue.md` must keep occurring exactly once.
- Installed Orca release syntax is not verified. The contract names the operation by role and tells the coordinator to read the installed help; no task writes an Orca command line into the contract or a test.
- Commands use UV: `uv run pytest ...`, `make lint`, `make verify-sync`.

## Phase 1: Contract text for the settlement step

## Task 1: Add the Terminal settlement sub-bullet to the contract

Edit `src/superclaude/core/WORKER-CONTRACT.md`. Insert one new two-space-indented sub-bullet **Terminal settlement.** of the "Post-merge finish" duty (line 446) directly after the "Other closeout results" sub-bullet and before the "Cleanup" sub-bullet (line 451). Write it from sections 0, 3, 4 and 5 of the source and the Revision 1 corrections, with no question and no answer words. It must say, each in plain wording:
- After a closeout whose issue item is `closed_now` or `already_closed`, a merged pull request and no hand-back pending, the coordinator releases the terminal of every worker Dispatch recorded for that issue under the owner's standing order of 2026-12-04, without asking, and tells the owner afterwards in one line per pull request (Run id, each Dispatch id, terminal handle, and the readback result or the kept code). "No hand-back pending" means no hand-back round started by a remaining-sent mark has an unread result and no `HANDBACK STOPPED` line waits for the person; a later done closeout for the same Dispatch then replaces a `handback-open` mark with `terminal-pending` in state `waiting`, and the three conditions are checked again at that wake.
- It never ends a terminal by stop, abandon or terminal close; it uses Orca's existing release operation, whose installed syntax it reads from the installed help, and when that cannot be read it releases nothing and tells the owner. `/sc:closeout` stays on the never-as-worker list for this duty.
- The Dispatch ids are those of the adoption row and its `by-dispatch` pointer, never the wake loop over open handoffs; one issue can have several recorded Dispatches (a retry that Orca starts as a new Task is one). A row of that issue with no recorded Dispatch (an `uncertain` start) is found by the Task title closeout uses, is reported once, gets `terminal-retained` with `identity-uncertain` and is never released.
- The three marks (`terminal-pending`, `terminal-released`, `terminal-retained`), each with the pull request number and the Dispatch id, one settlement mark per Dispatch at a time across pull requests. `terminal-pending` has the states `waiting` and `waiting-on-person` only (the `asked` state is dropped); a `waiting-on-person` mark carries the reason `other-run` or `shared-handle` and returns to `waiting` when the condition clears. `terminal-retained` carries exactly one of the six codes `person-declined`, `person-kept`, `handback-open`, `not-releasable`, `release-failed`, `identity-uncertain`; `other-run` and `shared-handle` are never codes of a retained mark. `person-declined` and `person-kept` are set only when the person's own message orders the coordinator not to release or to keep. Orca's `retainedReason` is read and reported and never required or written, and a coded row is locally retained, not Orca-confirmed retained, until a read shows `retained`.
- On `left_open`, `issue.handback: remaining`, a `HANDBACK STOPPED` line, `partial`, `stopped`, `unclear`, `no_verdict`, `reopened`, an escalated item or any other result that is not done, the coordinator keeps the terminal and records `terminal-retained` with `handback-open` (a hand-back instruction, a stop line or `left_open`) or `not-releasable` (the rest).
- At a wake where an issue holds a `terminal-pending` mark or a closeout result has just arrived, it reads the bound Run's worker list once to the last page; a read is complete only when the rows collected equal the page total and nothing changed while reading, and an incomplete read changes nothing and is never reported as all accounted. A row is releasable only when its `runId` is the bound Run, its `dispatchId` is a recorded one, `terminalState` is `reclaimable`, `projection.nextAction.kind` is `release`, no other row on its terminal handle is active or newer, and no S14 terminal ask (contract line 139) is open for that terminal (an open ask keeps the mark `waiting`); zero rows, or more than one for a Dispatch, release nothing and the owner is told once. The reclaimable-plus-release pair never shows the work is done; only an eligible closeout does. The coordinator never binds to another Run.
- The release runs at the wake where all three conditions hold, before and independent of the cleanup question: it reads the list again, runs the release operation once per Dispatch and reads the list again; only a row showing `released` writes `terminal-released`; a refused or failed release, or a row still `reclaimable`, writes `release-failed`, is reported once with `releaseError` when present, is never retried in a loop and never holds the cleanup question. A row already `released` gets `terminal-released` with the note observed released; a row Orca shows `retained` gets `terminal-retained` with `not-releasable` (N3). After an interruption it reads first and never releases a row twice.
- The person's own message that names the pull request and the Dispatch and orders the release reopens `release-failed`, `person-declined`, `person-kept` and `not-releasable`: it is itself the authority to release, so the mark becomes `terminal-pending` in state `waiting`, the reread, release and readback run once for the named Dispatch, and the three conditions are not required for that order. An order that arrives after the worktree was deleted releases only when the row is still found by Dispatch id and is releasable.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` has exactly one line starting with two spaces and `- **Terminal settlement.**`, located between the "Other closeout results" line and the "Cleanup" line of the Post-merge finish block, and no new line starts with `- **` at column 0.
- The sub-bullet contains no question to the person and no answer words (`yes`, `no`, `keep` as replies), no "terminal send", and no `continue.md`; it says "one of the six codes" and never lists `other-run` or `shared-handle` as a code of `terminal-retained`.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with the existing tests unchanged apart from the standing-orders list, which Task 4 handles (the tests that read `_post_merge_block()`: `test_post_merge_finish_states_every_rule`, `test_post_merge_phrase_deletion_is_detected`, `test_post_merge_mutations_fail`, `test_walkthrough_cases_are_covered_by_phrases`, `test_both_commands_stay_on_the_never_as_worker_list`, `test_post_merge_finish_has_no_terminal_send_text_and_adds_no_task`).
- None of the six `_PM_ORDER` cleanup phrases occurs before the new sub-bullet's end.

## Task 2: Add the Terminal accounting sub-bullet and the cleanup notice line

Depends on: Task 1

Edit `src/superclaude/core/WORKER-CONTRACT.md`. Insert a second two-space-indented sub-bullet **Terminal accounting.** directly after the new Terminal settlement line and before "Cleanup". It must say: at each such wake the coordinator writes one line to the run note with the counts released, retained per code, waiting and unexplained, for the rows of issues that reached a done closeout or hold a mark, and tells the owner only when unexplained is not zero or a Dispatch id enters the second line; the second line counts every other reclaimable row of the Run (finished level `none` workers, open work, unsupervised rows) with its Dispatch ids and touches none of them; zero unexplained is measured on the first set only; the duty stops new strays and does not clear rows that already exist. "Unexplained" means a reclaimable row of an issue that reached a done closeout and holds no settlement mark. The same sub-bullet states that the "Cleanup" question carries one extra notice line naming any Dispatch whose mark is `terminal-pending` or `terminal-retained` and saying that deleting the worktree removes the workspace it uses, and that a "no" to cleanup never stops a release.

Acceptance criteria:
- Exactly one line starts with two spaces and `- **Terminal accounting.**`, immediately after the Terminal settlement line and before "Cleanup", and none of the six `_PM_ORDER` cleanup phrases occurs in it.
- The sub-bullet contains the phrases "tells the owner only when unexplained is not zero", "touches none of them", "zero unexplained is measured on the first set only", "does not clear rows that already exist", "deleting the worktree removes the workspace it uses" and "a "no" to cleanup never stops a release" (M5).
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with the same exception as Task 1.

## Phase 2: The standing order and the rules it changes

## Task 3: Name the standing order in line 446, the Never entry and a new O9 order

Depends on: Task 1

Edit `src/superclaude/core/WORKER-CONTRACT.md`. Line 446 (the Post-merge finish intro) has two consent clauses: "never removes anything without the person's own yes in chat" and, after the colon, "every step below that writes to GitHub or removes something waits for that yes". Add the exception "except the terminal release of the Terminal settlement sub-bullet, under the owner's standing order of 2026-12-04" so that it covers both clauses. In the "Never:" bullet (line 457), add one entry at its end, before the final full stop, in the form "; release a worker terminal except under the standing order of the Terminal settlement sub-bullet, or on the person's own order that the sub-bullet names (this entry covers only the terminals of issues under the Post-merge finish duty)" (M1); the pinned phrases "start closeout or cleanup without the person's yes", "send a not-done instruction with issue text in it" and "except the one instruction of the Post-merge finish duty" stay as they are. In the "Owner standing orders" section add the bullet `- 2026-12-04 (O9): ...` after the O8 bullet (line 316) and before the closing sentence "No order changes WC-3 ..." (line 318), written in the way O1 to O8 are, saying that the coordinator releases the finished worker terminal after a done closeout, a merged pull request and no hand-back pending, without a separate yes and without the terminal close command, tells the owner afterwards, and that the order names the line 446 clause. Choose its key phrase and its limit clauses so that each occurs only in the O9 bullet and nowhere else in the contract (not "without asking", which O1 uses, and not words that the Terminal settlement sub-bullet repeats).

Acceptance criteria:
- Line 446 contains "except the terminal release of the Terminal settlement sub-bullet" before the colon clause, "under the owner's standing order of 2026-12-04" immediately follows that exception text and comes before ": every step below" (B2), and "standing order of 2026-12-04" occurs in the Terminal settlement sub-bullet.
- The exception text of line 446 covers both consent clauses, the first and the second ("every step below that writes to GitHub or removes something waits for that yes"), because it sits before ": every step below" (N1).
- The contract has an O9 bullet that starts `- 2026-12-04 (O9):`, sits after O8 and before the closing sentence, and whose key phrase and each limit clause occur exactly once in the whole contract, and one of those limit clauses is the O9 bullet's naming of the line 446 clause (B1).
- The Never bullet ends with the new entry and still contains its three pinned phrases.

## Task 4: Add the O9 row to the standing-orders test list

Depends on: Task 3

Edit `tests/skills/test_worker_contract.py`. The test pins the standing orders as exactly eight: `STANDING_ORDERS` (lines 4485 to 4568), the count assert with the message "eight order bullets" at line 4584, the zip with `strict=True` at lines 4583 to 4588, and the parametrized deletion tests at lines 4601 to 4618 (`test_deleting_one_key_phrase_fails_only_its_order` and `test_deleting_one_limit_fails_only_its_order`). Append a ninth row `("O9", "2026-12-04", <key phrase from the O9 bullet>, (<limit clauses from the O9 bullet, one of which is the O9 bullet's own words that name the line 446 consent clause of the Post-merge finish duty>,))` in the same shape as the other rows, with the key phrase and limits written by Task 3, and change the message "eight order bullets" to "nine order bullets". That limit is a paraphrase, because the clause's own text also occurs on line 446 (B1); it occurs only in the O9 bullet and is not a substring of the O9 key phrase.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, including `test_the_standing_orders_list_pins_each_order_with_its_date_and_key_phrase` and the O9 cases of `test_deleting_one_key_phrase_fails_only_its_order` and `test_deleting_one_limit_fails_only_its_order`.
- The count assert reads "nine order bullets" and the tuple has nine rows in the order O1 to O9.
- The O9 row's limits include the words of the O9 bullet that name the line 446 clause, and the O9 case of `test_deleting_one_limit_fails_only_its_order` for that limit passes (B1).
- `make lint` passes.

## Phase 3: Design document

## Task 5: Record the settlement step in the closeout route design

Depends on: Task 1, Task 3

Edit `docs/designs/issue-closeout-coordinator-route.md`. After its Grounding line (line 5) add one paragraph: "Update 2026-12-04: D1 to D4 are implemented (pull requests #1012, #1125 and #1149); the settlement step is added as section 9." Add **section 9, Terminal settlement (issue 771, remaining work)** at the end: a digest of the decisions of the source (one coordinator-side sub-bullet pair, marks and codes, the standing order of 2026-12-04 with its three conditions, the reread-release-readback steps, accounting), the split with issue 1209 (closeout side owned by 1209, coordinator side by 771), the unverified Orca syntax, and a note for the owner of the coordinator wave of issue 716 that `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md` must carry the settlement step when its body is written. Do not touch line 3 (a test requires "except row F12" and the commit there) or the `| F12 |` row, and do not edit `refs/closeout.md`.

Acceptance criteria:
- `docs/designs/issue-closeout-coordinator-route.md` contains a section headed "Terminal settlement" numbered 9, and line 3 and the `| F12 |` row are byte-for-byte unchanged (`git diff` shows no change on them).
- The existing test that pins the design document (`tests/skills/test_worker_contract.py` lines 4666 to 4679) and `tests/skills/test_coordinator_protocol.py` pass.

## Phase 4: Tests that pin the wording

## Task 6: Extend the phrase and order tables for the settlement step

Depends on: Task 1, Task 2, Task 3

Edit `tests/skills/test_worker_contract.py`. Add `**Terminal settlement.**` then `**Terminal accounting.**` as the first two entries of `_PM_ORDER` (line 5239) so the order test proves they sit before the Cleanup phrases. Add new keys to `_PM_PHRASES` (line 5248), each phrase copied from the final contract text of Tasks 1 to 3 and each occurring in `_post_merge_block()` (the O9 bullet is outside that block, so its wording is pinned by Task 4, not here): `settlement_scope` (the three conditions and "without asking", "tells the owner afterwards", never ends a terminal by stop, abandon or terminal close, the adoption row and its `by-dispatch` pointer, never the wake loop over open handoffs, one issue can have several recorded Dispatches, `identity-uncertain` never released), `settlement_marks` (the three marks, the six code tokens, "`person-declined` and `person-kept` are set only when the person's own message orders" (N1), one settlement mark at a time across pull requests, `waiting-on-person` carrying `other-run` or `shared-handle`, `retainedReason` never required or written, a row Orca shows `retained` gets `terminal-retained` with `not-releasable` (M2)), `settlement_not_done` (the keep-on-any-other-result sentence, replacement by a later done closeout), `settlement_row` (complete read, `runId` bound Run, `reclaimable` with `release`, no other row on its terminal handle active or newer, no open S14 ask, zero or several rows release nothing, the pair never shows done, never binds to another Run), `settlement_standing_order` (the wording "standing order of 2026-12-04", no question, before and independent of the cleanup question), `settlement_release` (reads the list again, once per Dispatch, only `released` writes `terminal-released`, never retried in a loop, interruption rule, the person's order is itself the authority and reopens kept marks, an order after the worktree was deleted) and `settlement_accounting` (the six accounting phrases of Task 2, including "a "no" to cleanup never stops a release" (M5)). Existing parametrized tests `test_post_merge_phrase_deletion_is_detected` and `test_post_merge_finish_states_every_rule` read these tables, so no new test function is needed here.

Acceptance criteria:
- Every new phrase occurs in `_post_merge_block()` and deleting any one of them is detected by `test_post_merge_phrase_deletion_is_detected`.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, and `make lint` passes.

## Task 7: Add mutations and walkthrough cases for the standing order

Depends on: Task 6

Edit `tests/skills/test_worker_contract.py`. Add rows to `_PM_MUTATIONS` (line 5413), each with an `old` text that occurs in the block and a replacement that must make the check fail: dropping each of the three conditions in turn (merged pull request, no hand-back pending, closeout verdict done), each as its own row with its own `old` text; a row whose `old` text is the keep-on-any-other-result sentence and whose replacement makes `unclear` and `partial` release; a row whose `old` text is the no-question wording and whose replacement makes the release ask a question; "only a row showing `released` writes `terminal-released`" replaced by "a success return writes `terminal-released`"; "never ends a terminal by stop, abandon or terminal close" replaced by "ends a terminal by stop when release fails"; "is never retried in a loop and never holds the cleanup question" replaced by "is retried at each wake and holds the cleanup question"; the one-mark-per-Dispatch sentence replaced by "marks are keyed by issue"; "the coordinator never binds to another Run" replaced by "the coordinator binds to that Run"; the no-other-row-on-the-handle phrase, the no-open-S14-ask phrase, the replacement-by-a-later-closeout phrase, the interruption phrase and the phrase "a row Orca shows `retained` gets `terminal-retained` with `not-releasable`" (M2) each deleted; "before and independent of the cleanup question" replaced by "after the cleanup question". Add cases to `_PM_WALKTHROUGH` (line 5475), each relying on phrases of Task 6: a done closeout with a merged pull request releases after a readback; `left_open` or a hand-back round keeps with `handback-open`; `partial` or `stopped` keeps with `not-releasable`; an unclear closeout keeps; a crash after the release never releases twice; a row in another Run after a restart waits; a shared terminal handle waits; an open S14 ask waits; several Dispatches are each handled; a row with no recorded Dispatch is reported and never released; a finished level `none` worker is counted and never touched; the person's own message orders the terminal kept: `terminal-retained` with `person-kept`, not released by the standing order (M4); the owner's order reopens a `release-failed` mark and releases once.

Acceptance criteria:
- `test_post_merge_mutations_fail` and `test_walkthrough_cases_are_covered_by_phrases` pass with the new rows, and each new mutation fails the check when applied (the existing mutation test already asserts this).
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, and `make lint` passes.

## Task 8: Add six standalone tests

Depends on: Task 5, Task 6

Edit `tests/skills/test_worker_contract.py`, in the style of the existing Post-merge tests. Add `test_never_bullet_carries_the_settlement_limit` (the Never bullet contains "release a worker terminal except under the standing order of the Terminal settlement sub-bullet, or on the person's own order that the sub-bullet names (this entry covers only the terminals of issues under the Post-merge finish duty)" (M1), still ends with that entry, and still contains its three pinned phrases), `test_line_446_clause_names_the_standing_order` (the Post-merge finish first line must contain "except the terminal release of the Terminal settlement sub-bullet, under the owner's standing order of 2026-12-04", and that text must end before the string ": every step below"; anchor on that string, not on the first colon, because the line has other colons (B2)), `test_settlement_subbullets_are_indented_and_before_cleanup` (exactly one line starts with two spaces and `- **Terminal settlement.**`, one with `- **Terminal accounting.**`, no line starts with `- **Terminal` at column 0, both inside `_post_merge_block()` before the Cleanup sub-bullet), `test_settlement_vocabulary_is_closed` (the backticked hyphenated tokens of the two sub-bullets are exactly the three marks, the six codes, `by-dispatch` and the state `waiting-on-person`; `other-run` and `shared-handle` count as the two reasons that appear only beside `waiting-on-person`; `no-closeout` and `terminal-asked` occur nowhere in the block), `test_closure_clause_text_is_unchanged` (the Closure clause line keeps its four conditions and its close command, and the Post-merge block does not contain the full command `orca terminal close` of contract line 439; the block does contain the words "terminal close" in the stop, abandon or terminal close sentence, so the assert searches the full command) and `test_closeout_design_records_terminal_settlement` (`docs/designs/issue-closeout-coordinator-route.md` has a section numbered 9 headed "Terminal settlement" and its line 3 still contains "except row F12"). The design's other test, which pins the line "Release, stop, abandon or message a worker or its Dispatch." in `src/superclaude/commands/closeout.md`, is not added, because issue 1209 changes that line and a pin would block it; it is the fifth of the design's six tests, not the sixth.

Acceptance criteria:
- The six tests exist, pass with the wording of Tasks 1 to 5, and each fails when its pinned text is removed from a copy of the contract or design document.
- `test_line_446_clause_names_the_standing_order` fails on a copy of the contract where "under the owner's standing order of 2026-12-04" is removed from line 446 only, with the sub-bullet's copy left in place (B2).
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, and `make lint` and `make verify-sync` pass.

## Phase 5: Paper run, hand-over and regression

## Task 9: Record the paper accounting run under the standing order

Depends on: Task 7

Write `./artifacts/paper-run.md` in this package: the paper acceptance run of section 8 of the source, revised for the standing order, over a finished fixture Run. The rows are: issue A closed now with one Dispatch and a merged pull request (released by the standing order, readback `released`), issue B kept by the person's own order (`terminal-retained`, `person-kept`; its case is "the person's own message orders the terminal kept" (M4)), issue C `left_open` with a hand-back instruction written (`terminal-retained`, `handback-open`), issue D closed now with two Dispatches (both released by the standing order, no `asked` state), issue E closed now with another row active on the same handle (`terminal-pending`, `waiting-on-person`, `shared-handle`), issue F closed now with no recorded Dispatch and a row found by the Task title (`terminal-retained`, `identity-uncertain`, never released), and a finished level `none` worker with no issue (counted on the second line with its Dispatch id, untouched). The file ends with the totals per row class (released, retained per code, waiting, unexplained, outside the rule) and the sentence that the run proves nothing about what Orca does with a release. Each row names the walkthrough case of Task 7 that pins its rule.

Acceptance criteria:
- `./artifacts/paper-run.md` has seven rows, the totals line and the Orca sentence, shows zero unexplained for the first set, and names a Task 7 walkthrough case for every row, and issue B names the case "the person's own message orders the terminal kept" (M4).
- The seven rows and the totals are copied into the pull request description by the executor.

## Task 10: Add the hand-over sentence only if issue 1209 has already landed, then run the regression group

Depends on: Task 1, Task 6, Task 8, Task 9

Condition: check whether the change of issue 1209 is on the branch this work is based on (its result block names the terminal the closeout closed, and `src/superclaude/commands/closeout.md` no longer carries "Release, stop, abandon or message a worker or its Dispatch." unchanged). If it is not, make no edit and write in the pull request description that the hand-over sentence is pending and that the pull request of issue 1209, if it lands second, adds it. If it is, edit `src/superclaude/core/WORKER-CONTRACT.md`: add one sentence to the Terminal settlement sub-bullet saying that the coordinator reads the terminal outcome in the closeout result block first, records a terminal already `released` there as `terminal-released` with the note observed released, and releases only what the closeout did not; add that phrase to `_PM_PHRASES` under `settlement_scope`. Do not edit the closeout command, its skill or its tests in either case. Last, before the commit, run the 15 contract-reading test files by path.

Acceptance criteria:
- With issue 1209 not landed, `git diff` shows no change to the contract or tests from this task, and the pull request description says why. With issue 1209 landed, the sentence occurs once in the Terminal settlement line, its phrase is in `_PM_PHRASES`, and `uv run pytest tests/skills/test_worker_contract.py -q` passes.
- `uv run pytest tests/commands/test_worktrees_command.py tests/core/test_how_we_work_routing_table.py tests/issue_pipeline/test_brief.py tests/issue_pipeline/test_start_fault.py tests/paid/test_harness.py tests/skills/test_api_error_detection_run.py tests/skills/test_coordinator_protocol.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_implement_commit_rules.py tests/skills/test_issue_handoff_agreement.py tests/skills/test_issue_protocol.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_run_use_procedure.py tests/sweep/test_asks.py tests/sweep/test_report.py -q` passes against the recorded baseline of 1190 passed and 2 xfailed, and its result is copied into the pull request description.
