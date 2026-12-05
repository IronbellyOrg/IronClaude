# Design: terminal settlement after closeout (issue 771, remaining work)

Status: design for review, 2026-12-04. Component design, spec format. Input: `.dev/brainstorms/20261204-issue-771-release-or-retain-terminals/merged-requirements.md` (its adversarial status is `partial`; read its section 6 first). Nothing here is implemented: no source file, test or document outside `.dev/` was changed to produce this design, and no test was run. Baseline: this worktree at HEAD `6edf3355e`, the commit the issue analysis read as `origin/integration`.

Grounding: `index_state: fresh` (`codegraph_status`, `checked_at` 2026-12-04T06:24:50Z, `worktree_root` `/home/coder/workspaces/worktrees/IronClaude/issue-771-2`); codegraph tools used: `codegraph_callers` (`_post_merge_block`, `_pm_problems`) and `codegraph_node` (`_duties`). The contract, the design document and the README are Markdown and are not indexed, so every line number below comes from a Read or Grep of the file named. Not run: tests, closeout, cleanup, any Orca command (this session's launch-level guard blocks them), any GitHub write.

What is being designed, in one paragraph: after `/sc:closeout` reports an issue done, the coordinator must either release the worker terminal of that issue or keep it on purpose with a written reason, and must check the project's Run for finished workers that still hold a terminal. Earlier pull requests (#978, #987, #1012, #1125 and #1149) built the surrounding route (notice, merge check, hand-back, cleanup) and must not be rebuilt. Only the settlement step is new.

## 0. Owner decision of 2026-12-04 (supersedes the consent parts of this design)

Where this section conflicts with a later section, this section wins. The owner answered Q1 in chat to the coordinator on 2026-12-04: **a standing order, no separate yes per terminal.** After a closeout with verdict done (issue item `closed_now` or `already_closed`), a merged pull request and no hand-back pending, the finished worker's terminal is released without asking, and the owner is told afterwards in one line. A `not_done` or unclear closeout keeps the terminal, with a written reason. Recorded in `.dev/brainstorms/20261204-issue-771-release-or-retain-terminals/merged-requirements.md` (Q1 and section 6). The owner's word was "closes"; this design reads it as Orca's release operation (steps 5a to 5c), never the terminal close command, which FR-11 and the Closure clause keep forbidden. If the owner meant the close command, FR-11 and DS-8 change and the plan must be revised.

**Superseded.** DS-2 (separate yes), DS-3 (numbered question and answer words), DS-4 (extra line in the cleanup question, kept only as a one-line notice, see below), section 5 "The question" and "Answer rules", the question and consent sentences of the section 6 draft, the consent tests and phrases of section 8 (`settlement_consent`, the exact-yes mutations, the walkthrough cases "exact yes", "cleanup yes alone", "restart after the question"), the person-initiated reopen row of section 3 (the person's own message still reopens a kept terminal, but it is an order, not an answer to a question), and the open decision of section 10 (answered: the third row, the exemption).

**New rule (standing order, "O9").** The coordinator releases the terminal of each recorded Dispatch of an issue when all three hold at a wake: the closeout result's issue item is `closed_now` or `already_closed`; the pull request is merged (the merge check of the same duty already read it); no hand-back instruction or `HANDBACK STOPPED` line is pending for the issue. Then, with no question: reread the worker list (5a), release once (5b), read back (5c). It tells the owner afterwards in one line per pull request: the Run id, each Dispatch id, its terminal handle and the readback result (released, or kept with the code). Every other result (`left_open`, `remaining`, `partial`, `stopped`, `unclear`, `no_verdict`, `reopened`, escalated) keeps the terminal with `handback-open` or `not-releasable` as in table A; nothing is asked. Failure (5c) is reported once in the same line, never retried in a loop, and never holds the cleanup question. The release-failed, declined, kept and not-releasable marks reopen only on the person's own message that names the pull request and the Dispatch and orders the release.

**What stays.** The marks and codes, `terminal-pending` (states now only `waiting` and `waiting-on-person`; `asked` is dropped), the Dispatch source, the Run scope, the shared-handle guard, the reread, readback and interruption rules, the late-order rule (an order after the worktree is gone releases only when the row is still found by Dispatch id), the accounting line, and the paper acceptance run (its `yes` and `keep` rows become "released by the standing order" and "kept: not done"). The cleanup question keeps one extra notice line naming any Dispatch whose mark is `terminal-pending` or `terminal-retained`; a "no" to cleanup never stops a release, and the release happens before the cleanup question so the archive step does not meet a held lock file.

**Contract text this design now changes (the coordinator side only).** In `src/superclaude/core/WORKER-CONTRACT.md`: the two sub-bullets of section 6, reworded for the standing order; the clause of line 446 that the post-merge duty "never removes anything without the person's own yes in chat" (it gains "except the terminal release of the Terminal settlement sub-bullet, under the owner's standing order of 2026-12-04"); and the Never entry of line 457, which becomes "release a worker terminal except under the standing order of the Terminal settlement sub-bullet". These are the three places FR-17 named. A dated order O9 must name the line 446 clause.

**Boundary with issue 1209 (only one issue changes the release rule).** Issue 1209 asks that the closeout command itself close the finished worker's terminal after a done closeout and report it in its result block. The split, so that exactly one issue edits each rule:
- Issue 1209 owns the closeout side: `src/superclaude/commands/closeout.md` (line 76), `src/superclaude/skills/sc-closeout-protocol/` (its Will Not Do list and `scripts/settle.sh`), the closeout result block, and the closeout-side sentence in the contract that says closeout never releases a worker. This design does not edit any of these (FR-15 and DS-8 hold until 1209 lands).
- Issue 771 owns the coordinator side: the Terminal settlement and Terminal accounting sub-bullets, the line 446 clause, the Never entry, the marks, the Run scope, the accounting and the one-line notice.
- Until 1209 lands, the coordinator performs the release itself under O9. After it lands, the coordinator reads the terminal outcome in the closeout result block first: a terminal already `released` there is recorded as `terminal-released` with the note "observed released" (the reread already makes a second release impossible), and the coordinator releases only what the closeout did not. Neither issue edits the other's files. The sentence that names this hand-over is added by whichever pull request lands second; the plan carries it as a conditional task and the coordinator confirms the order with the owner of 1209.

**Plan consequences.** The tests of section 8 drop the consent phrases and add: `settlement_standing_order` (the three conditions, "tells the owner afterwards", "keeps the terminal on any other result"), a mutation that drops each condition in turn, a mutation that makes `unclear` release, and a test that the line 446 clause names the standing order. The Never-bullet test pins the new wording. The effort estimate stays near 6 hours.

## 1. What this design decides

| # | Decision | Why |
|---|----------|-----|
| DS-1 | One new indented sub-bullet **Terminal settlement.** of "Post-merge finish" in `src/superclaude/core/WORKER-CONTRACT.md`, between "Other closeout results" and "Cleanup". No new file, script, CLI verb, watcher or state machine. | Keeps the duty in one place; the sub-bullet must be indented because the test helper ends the block at the next line that starts with `- **` at column 0 (section 2). |
| DS-2 | Consent default: a separate, exact-target yes in chat, asked before the cleanup question. This is the recommended default, not an answer from the owner. | Line 446 already says the duty "never removes anything without the person's own yes in chat" and O4 (line 312) sends destructive actions not ordered to the owner, so the default adds no new authority. A "no" to cleanup must not strand a terminal (line 451 clears its pending mark when the question is asked). |
| DS-3 | One message per pull request, with the Dispatches numbered 1 to n. The reply words are `yes`, `no` and `keep`, each optionally followed by the numbers it covers (none named: all). | Settles the merged specification's open sub-point 1. Consent is exact-target by construction; the usual case is one Dispatch, so one line. |
| DS-4 | Disclosure only: the cleanup question carries one extra line naming any Dispatch whose mark is `terminal-pending` or `terminal-retained`, and saying that deleting the worktree removes the workspace it uses. No extra acknowledgement ask. | Settles sub-point 2. A second ask for the same fact adds a decision for the person and nothing a line cannot say. |
| DS-5 | Marks are keyed by pull request number and Dispatch id, and one Dispatch holds at most one settlement mark across pull requests. | Line 446 pins "keyed by pull request number, never by issue alone" and the test pins that sentence, so a mark keyed by Dispatch id alone would contradict it. A hand-back round reuses the same agent on a new pull request (line 449), so the Dispatch-level rule stops a second pending mark for the same terminal. This corrects the merged specification's "keyed by Dispatch id". |
| DS-6 | Counts are written to the run note at every wake and told to the person only when something is unexplained or a new Dispatch enters the "outside the rule" line. | The team's rule against heartbeat chatter; the duty must not become a status message at every wake. |
| DS-7 | Tests extend the existing phrase tables (`_PM_PHRASES`, `_PM_ORDER`, `_PM_MUTATIONS`, `_PM_WALKTHROUGH`) and add six standalone tests. The accounting acceptance is a paper walkthrough over a fixture list, not new code. | The accounting is a rule the coordinator follows, not a function; a test that implemented it would test the test. The repository already proves rules this way (design of issue 771, section 6). |
| DS-8 | Unchanged: `/sc:closeout` and its protocol, the Closure clause, `/sc:worktrees`, the coordinator protocol's `refs/closeout.md` scaffolding, `HOW-WE-WORK.md`, install and sync. | Section 7 gives the reason for each. |
| DS-9 | `other-run` and `shared-handle` are waiting reasons on `terminal-pending`, re-checked at each wake, not final retentions. | Both conditions can clear; a final mark would strand the terminal. Refines the merged specification, which recorded `shared-handle` as final (section 3). |

What stays with the owner: whether the release needs the owner's yes at all (DS-2). The contract text in section 6 can ship on the default without that answer, because the default grants nothing new. The owner may later choose "same yes as cleanup" (one question) or "exemption" (an order O9); section 7 lists the three places an exemption changes.

## 2. Facts that bound the design

All line numbers are read from the files named, in this worktree, on 2026-12-04. "Contract" means `src/superclaude/core/WORKER-CONTRACT.md`, the only live copy (the other copies are frozen experiment snapshots under `.dev/`).

| Fact | Where |
|------|-------|
| "Post-merge finish" has five sub-bullets in this order: Saved number and notice, Merge check, Not-done result, Other closeout results, Cleanup. It "never removes anything without the person's own yes in chat" and keeps every mark in the run note "keyed by pull request number, never by issue alone". | Contract lines 446-451 |
| Cleanup sets a cleanup-pending mark, which is cleared when the question is asked ("Asking clears the cleanup-pending mark") and when the worktree no longer exists; "any other answer, or none, keeps the worktree and runs neither". | Contract line 451 |
| A hand-back round reuses the same worktree and its idle agent on a new branch `issue-<N>-r<n>`; two stop lines (`HANDBACK STOPPED ... why=worktree_unusable` and `why=replan_failed`) start no worker and run no `complete`. | Contract line 449 |
| The Closure clause closes another session's terminal only when four conditions hold, one of them a handoff in state `handed-off`; it serves the claim session retired in H5. After the coordinator starts the work agent the handoff moves through `start-reserved`, `coordinator-agent-started`, `cleaned-up` and `settled`, so a work agent's handoff is never `handed-off` again. | Contract lines 427, 429-430, 432-435, 439 |
| One Run; after a restart the coordinator rebinds to the Run of "the last open handoff's `execution`"; other Runs are read-only (`worker-list --run`, `task-list --run`). | Contract line 440 |
| The Dispatch id the coordinator records in `handoff.execution` and the adoption row is the id passed to `/sc:closeout --dispatch`; the order of authority is Orca, then the adoption row, then `handoff.execution`. H9 writes a `by-dispatch/<dispatch_id>` pointer; an `uncertain` start is never repeated. The wake loop skips handoffs that are `settled`. | Contract lines 422, 425, 434, 441, 442 |
| Every retry is a new Task, so one issue can have several Dispatches. | Contract line 328 |
| Level `none` workers finish through `worker_done`, never through a pull request; the contract's only sentence about them is "releases or reuses the worker". | Contract lines 116, 445 |
| The `Never:` bullet is one line and ends "...send a not-done instruction with issue text in it." | Contract line 457 |
| O4 sends destructive or outward actions not ordered to the owner; O5 lets the coordinator merge and close out the owner's own pull requests under stated conditions. | Contract lines 312-313 |
| Orca's worker-list rows carry `terminalState` (`active`, `reclaimable`, `retained`, `released`), `runId`, `dispatchId`, `agentTerminalHandle`, `projection.nextAction.kind` and a `resource` with `retainedReason` and `releaseError`. On 2026-12-03 the Run held 769 rows: 76 reclaimable (73 succeeded, 3 failed), 175 retained, 517 released, 1 active. Nine handles own more than one row. The captured fixture keeps `projection` and `resource` empty and has no `runId`. | `tests/hooks/fixtures/worker_stop/README.md` lines 7, 9, 15-22, 26 |
| The sweep classifier returns "could not determine" for the pair `reclaimable` plus `release` ("result read not observable") and "no" for a `retained` row. | `src/superclaude/cli/sweep/classify.py` lines 572-598 |
| Closeout completes the named Dispatch's Task "whatever the verdict", so a completed Task or a reclaimable row alone is not proof the issue is done. Closeout itself must never "Release, stop, abandon or message a worker or its Dispatch". | `src/superclaude/skills/sc-closeout-protocol/SKILL.md` line 66; `src/superclaude/commands/closeout.md` line 76 |
| The observer already defines a complete read: rows collected equal the page total and nothing changed during the read (`collection`: `collected`, `changedDuringRead`, `state`). | `tests/observe/golden_release1_surface.json` |
| `_post_merge_block()` returns the "Post-merge finish" line and every following line until the next line that starts with `- **` at column 0. Graph callers of it: `test_post_merge_finish_states_every_rule`, `test_post_merge_phrase_deletion_is_detected`, `test_post_merge_mutations_fail`, `test_walkthrough_cases_are_covered_by_phrases`, `test_both_commands_stay_on_the_never_as_worker_list`, `test_post_merge_finish_has_no_terminal_send_text_and_adds_no_task`. | `tests/skills/test_worker_contract.py` lines 5225-5236 and callers at 5337-5526 |
| The block must not contain the text "terminal send", and `continue.md` must occur exactly once, preceded by "it never uses `". The `Never:` bullet must keep "start closeout or cleanup without the person's yes", "send a not-done instruction with issue text in it" and "except the one instruction of the Post-merge finish duty". `_PM_ORDER` finds the first occurrence of six cleanup phrases and requires them in order. | Tests lines 5358-5366, 5396-5400, 5239-5246, 5328-5330 |
| A test pins the design document `docs/designs/issue-closeout-coordinator-route.md`: its third line must contain "except row F12" and the commit, and its `| F12 |` row must too. A test pins "standing order O5" in the coordinator protocol's `refs/closeout.md`. | Tests lines 4666-4679; `tests/skills/test_coordinator_protocol.py` lines 546-547 |
| `make sync-dev` copies skills, agents, commands, hooks and templates to `.claude/`, not `core/`; there is no `.claude/` copy of the contract. | `Makefile` lines 109-163 |

## 3. Marks, states and reason codes

Three marks, all kept in the run note, as every other Post-merge mark is (line 446). Each carries the pull request number and the Dispatch id; a Dispatch holds at most one settlement mark at a time across pull requests (DS-5).

| Mark | Fields | Meaning |
|------|--------|---------|
| `terminal-pending` | pull request number, Dispatch id, Run id read from Orca when the mark was set, state, and a reason while the state is `waiting-on-person` | Settlement is owed and not yet decided |
| `terminal-released` | pull request number, Dispatch id, optional note | A read of the worker list showed `terminalState: released` |
| `terminal-retained` | pull request number, Dispatch id, one code, optional reconsideration text | The terminal is kept, with a written reason |

States of `terminal-pending`: `waiting` (owed; question not yet sent, or conditions not yet met), `asked` (the question was sent; waiting for the answer), `waiting-on-person` (a condition outside the coordinator's control, with a reason: `other-run` or `shared-handle`).

The eight reason codes (a closed set; a blank or unknown code is not a retention):

| Code | On which mark | Set when |
|------|---------------|----------|
| `person-declined` | `terminal-retained` | the person answered `no` |
| `person-kept` | `terminal-retained` | the person answered `keep` |
| `handback-open` | `terminal-retained` | the coordinator wrote a hand-back instruction or a `HANDBACK STOPPED` line, or reported `left_open` (the agent is still needed) |
| `not-releasable` | `terminal-retained` | closeout reported `partial` or `stopped`; or the row shows Orca `retained`; or a late yes found no releasable row |
| `release-failed` | `terminal-retained` | the release operation was refused or failed, or the row was still `reclaimable` on the readback |
| `identity-uncertain` | `terminal-retained` | a row of a closed-out issue has no recorded Dispatch; reported once, never released |
| `other-run` | `terminal-pending`, state `waiting-on-person` | the bound Run is not the Run on the mark, or the row is in another Run |
| `shared-handle` | `terminal-pending`, state `waiting-on-person` | another row on the same terminal handle is active or newer |

DS-9 (design decision, refines the merged specification): `other-run` and `shared-handle` are waiting reasons, not final retentions, because both conditions can clear (the person rebinds the Run; the newer worker finishes). The coordinator re-checks them at each wake from the same read and returns the mark to `waiting` when the condition is gone, so these terminals are never stranded by a final mark. The two codes still count among the eight for the closed-set test.

Transitions:

| From | Event | To |
|------|-------|----|
| no mark | closeout reports `closed_now` or `already_closed` for a recorded Dispatch | `terminal-pending`, `waiting` |
| `terminal-retained` with `handback-open` or `not-releasable` set at a hand-back or a not-done report | a later done closeout for the same Dispatch | `terminal-pending`, `waiting` (the only replacement of a final mark) |
| `terminal-pending`, `waiting` | the question is sent | `asked` |
| `asked` | exact `yes` and the reread still shows a releasable row | the release operation runs once |
| after the release operation | readback shows `released` | `terminal-released` |
| after the release operation | refused, failed, or row still `reclaimable` | `terminal-retained`, `release-failed` |
| `asked` | `no` / `keep` | `terminal-retained`, `person-declined` / `person-kept` |
| `terminal-pending` (any state) | a read shows the row `released` already | `terminal-released` with the note "observed released", and nothing is released again |
| `terminal-pending` (any state) | a check finds another Run or a shared handle | `waiting-on-person` with that reason; the person is told once |
| `waiting-on-person` | the condition clears at a later wake | `waiting` |
| `terminal-retained` with `release-failed`, `person-declined`, `person-kept` or `not-releasable` | the person's own message names the pull request and the Dispatch and asks for the release | `terminal-pending`, `asked`, then the reread and release steps; this is an exact-target yes |

`handback-open` and `identity-uncertain` are never reopened by the rule: the first ends when a later done closeout replaces it, the second needs the person to act outside this duty.

## 4. What the coordinator does at each wake

The duty runs inside the existing wake, after the merge check and the handling of a closeout result, and adds no wake, loop or timer. It follows the same order as the rest of an issue's work: when the `claim-status` read of step 1 of the Wake order (line 453) fails for an issue, nothing is done for that issue at this wake.

Order of steps at each wake, for every issue that has a settlement mark or a closeout result seen at this wake:

1. **Classify the closeout result** (table A) and write or replace the mark.
2. **Read once.** At a wake where an issue holds a `terminal-pending` mark or a closeout result has just arrived (at any other wake nothing is read, so the duty costs nothing while nothing is owed), one bounded read of the bound Run's worker list, paged to the end, never in a loop. The 2026-12-03 Run needed 8 pages for 769 rows. The read is complete only when the rows collected equal the page total and nothing changed while reading. An incomplete or failed read changes no mark, releases nothing and is reported as "not complete", never as "all accounted".
3. **Check each Dispatch that holds a mark** against its row (table B).
4. **Ask**, once per pull request, for every Dispatch that is `waiting` and releasable (section 5). The question is not held back by the Lessons or pin checks that hold the cleanup question.
5. **Handle an answer** (section 5): reread, release once, read back.
6. **Count and report** (below).

**Table A: closeout result to mark**

| Issue item of the closeout result | Mark for each recorded Dispatch | Question |
|-----------------------------------|----------------------------------|----------|
| `closed_now` or `already_closed` | `terminal-pending`, `waiting` (unless the Dispatch already holds a live mark under another pull request, DS-5) | yes |
| `left_open`, or `issue.handback: remaining` with the hand-back instruction written, or a `HANDBACK STOPPED` line | `terminal-retained`, `handback-open` | no |
| `partial`, `stopped`, `unclear`, `no_verdict`, `reopened`, or any other result | `terminal-retained`, `not-releasable` | no |
| a recorded Dispatch cannot be found for the issue (an `uncertain` start) but a row is found by the Task title closeout itself uses | `terminal-retained`, `identity-uncertain`; reported once; never released | no |

The Dispatch ids are those of the adoption row and its `by-dispatch` pointer, the same ids closeout receives (lines 434 and 441); never the wake loop over open handoffs, which skips `settled` ones (line 425). An issue can have several, because every retry is a new Task (line 328).

**Table B: what the row says to what the coordinator does**

| Situation of the Dispatch's row | Action |
|---------------------------------|--------|
| The bound Run is not the Run id on the mark, or the row is listed only under another Run | Mark `waiting-on-person`, reason `other-run`; tell the person once with the Dispatch id and handle; never bind to that Run, never release |
| No row for the Dispatch, or more than one | No change; tell the person once; release nothing |
| `terminalState: released` | `terminal-released` with the note "observed released"; nothing is released again |
| `terminalState: retained` | `terminal-retained`, `not-releasable` (the classifier treats a retained row as not releasable) |
| `dispatchStatus` is `dispatched` (still working) | No change; no question |
| `reclaimable` with nextAction `release`, and another row on the same terminal handle is active or newer | Mark `waiting-on-person`, reason `shared-handle`; tell once; released only after the other row finishes |
| `reclaimable` with nextAction `release`, no conflict | Releasable; ask if `waiting` |
| any other combination | No change; no question; counted as waiting in the report |

The pair `reclaimable` plus `release` is a necessary signal only: the classifier answers "could not determine" for it, and closeout completes a Dispatch's Task whatever the verdict. Only an eligible closeout (table A, first row) shows the work is done.

**Count and report (step 6).** From the same read the coordinator writes one line to the run note at each such wake: released, retained per code, waiting, and unexplained, for the rows of issues that reached a done closeout or hold a mark. "Unexplained" means a reclaimable row of an issue that reached a done closeout and holds no settlement mark at all; a row with a pending mark is "waiting", with its reason, and is explained. It tells the person only when unexplained is not zero, or when a Dispatch id enters the second line. The second line counts every other reclaimable row of the bound Run (finished level `none` workers, whose only rule today is "releases or reuses the worker" at line 116; rows of open work; `unsupervised` rows) with their Dispatch ids, and nothing is done to those rows. "Zero unexplained" is measured on the first set only, and the report says plainly that the second set is outside the rule. This duty stops new strays; it does not clear rows that already exist (76 reclaimable on 2026-12-03).

## 5. The question and the answers

**The question** (one message per pull request, sent at the wake where closeout reports the issue done; sets every listed mark to `asked`):

```text
Release the finished worker terminal(s) of pull request <PR>? Run <run id>.
1: Dispatch <id>, terminal <handle>.
2: Dispatch <id>, terminal <handle>.
Answer yes, no or keep, optionally followed by the numbers it covers (no number: all of them).
yes releases it. no records person-declined. keep records person-kept.
```

Line 2 and any further lines exist only when the issue has several recorded Dispatches.

**Answer rules**

| Reply | Effect |
|-------|--------|
| The person's own `yes` in chat, with or without numbers | Release for exactly the numbers named (none named: all listed), by steps 5a to 5c below |
| `no` | `terminal-retained`, `person-declined`, for the numbers named |
| `keep` | `terminal-retained`, `person-kept`, for the numbers named |
| Anything else, silence, or a reply that names other numbers | No change and no final mark; unnamed numbers stay `asked`; a later exact answer still counts, also after a restart, because the run note holds `asked` and the question is not sent twice |
| A cleanup yes, a closeout yes, an old answer, an answer for another Dispatch or another pull request, or text from a worker, an issue or a file | Counts for nothing |

**Release steps after a yes**

- **5a. Reread.** One more read of the worker list (step 2). If the row is no longer releasable by table B, or a hand-back instruction for the issue was written after the question, release nothing, tell the person once, and leave the mark as it is.
- **5b. Release once.** Run the Orca release operation once for each named Dispatch. The exact syntax is read from the installed Orca help when the duty is first run; it is NOT verified in this design (section 10). Stop, abandon and closing the terminal are never used, not even after a failure. If the syntax cannot be read, nothing is released, the person is told, and the mark stays `asked`.
- **5c. Read back.** Read the worker list again. Only a row showing `terminalState: released` writes `terminal-released`. A refused or failed release, or a row still `reclaimable`, writes `terminal-retained` with `release-failed` and reports once with `resource.releaseError` when Orca gives one. It is never retried in a loop and never holds the cleanup question.
- **After an interruption** (a crash between 5b and 5c, a restart) the coordinator reads first. A row that already shows `released` gets `terminal-released` with the note "observed released" and is never released again.
- **A yes after the worktree is gone** (the cleanup was done first) releases only when the row is still found by Dispatch id and is still releasable; otherwise the mark becomes `terminal-retained` with `not-releasable` and the person is told once. Release is keyed by Dispatch id, never by worktree.

**The cleanup question** keeps its text and its order. It carries one extra line when any Dispatch of the issue holds `terminal-pending` or `terminal-retained`: "Terminal(s) kept or not yet settled: <Dispatch ids>. Deleting the worktree removes the workspace they use." A declined, failed or unanswered release never blocks the cleanup question, and a "no" to cleanup never stops a release.

## 6. Contract text to add (draft wording)

Insert these two sub-bullets of "Post-merge finish" directly after "Other closeout results" and before "Cleanup", each on one line like its neighbours and indented two spaces (a line that starts with `- **` at column 0 would end the block the tests read). Finalise the wording at implementation time; section 8 lists what the tests will pin, and a check against the existing tests is recorded in section 9.

<!-- draft-contract-text:begin -->
```text
  - **Terminal settlement.** After a closeout whose issue item is `closed_now` or `already_closed`, the coordinator settles the terminal of every worker Dispatch recorded for that issue: it releases the terminal after the person's yes, or keeps it with a written reason. It never ends a terminal by stop, abandon or terminal close, and it uses Orca's existing release operation, whose installed syntax it reads from the installed help; when that cannot be read it releases nothing and tells the person. `/sc:closeout` never does this and stays on the never-as-worker list. The Dispatch ids are those of the adoption row and its `by-dispatch` pointer, the ids closeout receives, never the wake loop over open handoffs; every retry is a new Task, so one issue can have several. A row of that issue with no recorded Dispatch (an `uncertain` start) is found by the Task title closeout uses, is reported once, gets `terminal-retained` with `identity-uncertain` and is never released. Three marks are kept in the run note, each with the pull request number and the Dispatch id, and one Dispatch holds one settlement mark at a time across pull requests: `terminal-pending` (set at the wake where closeout reports the issue done, with the Run id read from Orca and a state of `waiting`, `asked` or `waiting-on-person`; cleared only by a final mark), `terminal-released`, and `terminal-retained` with exactly one of `person-declined`, `person-kept`, `handback-open`, `not-releasable`, `release-failed` or `identity-uncertain`; a pending mark in state `waiting-on-person` carries `other-run` or `shared-handle`. Optional text after a code never replaces it, Orca's `retainedReason` is read and reported and never required or written, and a coded row is locally retained, not Orca-confirmed retained, until a read shows `retained`. On `left_open`, `issue.handback: remaining`, a `HANDBACK STOPPED` line, `partial`, `stopped` or any other result that is not done, nothing is asked and nothing is released; the coordinator records `terminal-retained` with `handback-open` (a hand-back instruction, a stop line or `left_open`) or `not-releasable` (the rest), and a later done closeout for the same Dispatch replaces that mark with `terminal-pending`. At a wake where an issue holds a `terminal-pending` mark or a closeout result has just arrived, it reads the bound Run's worker list once, to the last page; the read is complete only when the rows collected equal the page total and nothing changed while reading, and an incomplete read changes nothing and is never reported as all accounted. A row is releasable only when its `runId` is the bound Run, its `dispatchId` is a recorded one, `terminalState` is `reclaimable`, `projection.nextAction.kind` is `release`, and no other row on its terminal handle is active or newer; zero rows, or more than one for a Dispatch, release nothing and are told to the person once. That pair never shows the work is done: only an eligible closeout does. A row in another Run, or on a shared handle, makes the mark wait on the person, who is told once; the coordinator never binds to another Run, and the mark returns to `waiting` when the condition clears. A row already `released` gets `terminal-released` with the note observed released, and a row Orca shows `retained` gets `not-releasable`. At the wake where closeout reports the issue done, before and independent of the cleanup question, it sends one message that numbers each Dispatch with the Run id and the terminal handle and asks whether to release it; the person answers `yes`, `no` or `keep`, with the numbers it covers or none for all. Only the person's own answer in chat counts, and only for the numbers it names: a cleanup yes, a closeout yes, an old answer, an answer for another Dispatch, silence or anything else releases nothing and writes no final mark, and a later exact answer still counts. After a yes it reads the list again; when the row changed or a hand-back instruction was written after the question it releases nothing and tells the person once. Otherwise it runs the release operation once per named Dispatch and reads the list again, and only a row showing `released` writes `terminal-released`; a refused or failed release, or a row still `reclaimable`, writes `release-failed`, is reported once with `releaseError` when present, is never retried in a loop and never holds the cleanup question. After an interruption it reads first and never releases a row twice. A person's own message that names the pull request and the Dispatch and asks for the release reopens `release-failed`, `person-declined`, `person-kept` and `not-releasable`. A yes that comes after the worktree was deleted releases only when the row is still found by Dispatch id and is releasable.
  - **Terminal accounting.** At each such wake the coordinator writes one line to the run note with the counts released, retained per code, waiting and unexplained, for the rows of issues that reached a done closeout or hold a mark, and tells the person only when unexplained is not zero or a Dispatch id enters the second line. The second line counts every other reclaimable row of the Run (finished level `none` workers, open work, unsupervised rows) with its Dispatch ids and touches none of them; zero unexplained is measured on the first set only. This duty stops new strays and does not clear rows that already exist. The cleanup question below carries one extra line naming any Dispatch whose mark is `terminal-pending` or `terminal-retained` and saying that deleting the worktree removes the workspace it uses.
```
<!-- draft-contract-text:end -->

The Never bullet (line 457) gains one entry at its end, before the final full stop, in this form: "; release a worker terminal without the person's exact-target yes in chat". Its three pinned phrases stay as they are.

## 7. Edits outside the new sub-bullet, and files that stay unchanged

**Edited**

| File | Edit | Constraint from the tests |
|------|------|---------------------------|
| `src/superclaude/core/WORKER-CONTRACT.md` | The two sub-bullets of section 6, and the Never entry at the end of line 457. Line 446 (the intro of Post-merge finish) and line 116 stay as they are. | Indented sub-bullets; no "terminal send"; no `continue.md`; none of the six `_PM_ORDER` phrases before "Cleanup"; the Never bullet keeps its three pinned phrases |
| `tests/skills/test_worker_contract.py` | Section 8 | |
| `docs/designs/issue-closeout-coordinator-route.md` | Add one paragraph after its Grounding line (line 5): "Update 2026-12-04: D1 to D4 are implemented (pull requests #1012, #1125 and #1149); the settlement step is added as section 9." Add **section 9, Terminal settlement (issue 771, remaining work)** at the end: a digest of DS-1 to DS-9 of this design, the one open owner decision, and a note for the owner of the coordinator wave of issue 716 that `refs/closeout.md` must carry the settlement step when its body is written. | Do not touch line 3 (a test requires "except row F12" and the commit there) or the `| F12 |` row |

**Unchanged, with the reason**

| File | Why |
|------|-----|
| `src/superclaude/commands/closeout.md` (line 76) and `src/superclaude/skills/sc-closeout-protocol/` | Closeout reports the issue, entry and Task outcomes and never releases, stops, abandons or messages a worker (design D15 of `docs/designs/sc-closeout.md`). Settlement is the coordinator's own step. |
| The Closure clause (contract line 439) | It serves the claim session; it needs a `handed-off` handoff, which a work agent's handoff has left. It is not edited, and a test now pins that. |
| `src/superclaude/commands/worktrees.md` and `tests/commands/test_worktrees_command.py` | Archive then retire after the person's yes is unchanged; settlement is a separate duty and a separate yes. |
| `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md` | It declares itself scaffolding for a later wave of issue 716 ("The wave body is owned by a later child of issue 716"), and a test pins "standing order O5" in it (`tests/skills/test_coordinator_protocol.py` lines 546-547). Its sentence about hand-back needing re-approval is older than the narrow exception in line 449; reconciling that belongs to the wave, not to this duty. Section 9 of the design document leaves the note for the wave's owner. |
| `HOW-WE-WORK.md` and its mirror under `plugins/superclaude/` | The human route is unchanged. |
| Install and sync | `make sync-dev` does not copy `core/`, so there is no `.claude/` copy of the contract to update or stage; nothing under `.claude/` is touched. `superclaude install` copies the contract to `~/.claude/` and needs no change. |

**Where an owner exemption would change the text.** If the owner picks "exemption" for the consent choice, three places change and nothing else: the sentence of the sub-bullet that says the coordinator "releases the terminal after the person's yes" together with the question and answer sentences; the Never entry; and the clause of line 446 that the duty "never removes anything without the person's own yes in chat". The exemption order must name that clause, otherwise line 446 would still forbid the release and the contract would contradict itself. If the owner picks "same yes as cleanup", the question moves into the cleanup question and the pending mark must be kept (line 451 clears the cleanup-pending mark when it asks).

## 8. Tests

All tests go in `tests/skills/test_worker_contract.py`, in the style already used for Post-merge finish: phrases copied as data, a deletion check for every phrase, a mutation check, and an order check. They prove the contract wording and nothing about live Orca behaviour (section 10).

**How the new checks are added.** The existing parametrized tests `test_post_merge_phrase_deletion_is_detected` and `test_post_merge_mutations_fail` read the tables `_PM_PHRASES` (line 5248) and `_PM_MUTATIONS` (line 5413), so new keys and rows in those tables are covered at once. `_PM_ORDER` (line 5239) gets two new first entries, `**Terminal settlement.**` then `**Terminal accounting.**`, so the order check also proves they sit before the Cleanup phrases. `_PM_WALKTHROUGH` (line 5475) gets the cases below.

**New `_PM_PHRASES` keys** (each phrase is copied from the draft in section 6 and must occur in the block; a phrase list is machine-checked in section 9):

<!-- test-phrases:begin -->
```text
settlement_scope | After a closeout whose issue item is `closed_now` or `already_closed`, the coordinator settles the terminal of every worker Dispatch recorded for that issue
settlement_scope | never ends a terminal by stop, abandon or terminal close
settlement_scope | `/sc:closeout` never does this and stays on the never-as-worker list
settlement_scope | the adoption row and its `by-dispatch` pointer
settlement_scope | never the wake loop over open handoffs
settlement_scope | every retry is a new Task, so one issue can have several
settlement_scope | gets `terminal-retained` with `identity-uncertain` and is never released
settlement_marks | one Dispatch holds one settlement mark at a time across pull requests
settlement_marks | `terminal-pending`
settlement_marks | `terminal-released`
settlement_marks | `terminal-retained`
settlement_marks | `person-declined`
settlement_marks | `person-kept`
settlement_marks | `handback-open`
settlement_marks | `not-releasable`
settlement_marks | `release-failed`
settlement_marks | `identity-uncertain`
settlement_marks | a pending mark in state `waiting-on-person` carries `other-run` or `shared-handle`
settlement_marks | Orca's `retainedReason` is read and reported and never required or written
settlement_not_done | nothing is asked and nothing is released
settlement_not_done | a later done closeout for the same Dispatch replaces that mark with `terminal-pending`
settlement_row | the rows collected equal the page total and nothing changed while reading
settlement_row | an incomplete read changes nothing and is never reported as all accounted
settlement_row | its `runId` is the bound Run
settlement_row | `terminalState` is `reclaimable`, `projection.nextAction.kind` is `release`
settlement_row | no other row on its terminal handle is active or newer
settlement_row | zero rows, or more than one for a Dispatch, release nothing
settlement_row | That pair never shows the work is done
settlement_row | the coordinator never binds to another Run
settlement_consent | before and independent of the cleanup question
settlement_consent | Only the person's own answer in chat counts, and only for the numbers it names
settlement_consent | a cleanup yes, a closeout yes, an old answer, an answer for another Dispatch, silence or anything else releases nothing and writes no final mark
settlement_consent | and a later exact answer still counts
settlement_release | it reads the list again
settlement_release | runs the release operation once per named Dispatch
settlement_release | only a row showing `released` writes `terminal-released`
settlement_release | is never retried in a loop and never holds the cleanup question
settlement_release | After an interruption it reads first and never releases a row twice
settlement_release | reopens `release-failed`, `person-declined`, `person-kept` and `not-releasable`
settlement_release | A yes that comes after the worktree was deleted releases only when the row is still found by Dispatch id
settlement_accounting | tells the person only when unexplained is not zero
settlement_accounting | touches none of them
settlement_accounting | zero unexplained is measured on the first set only
settlement_accounting | does not clear rows that already exist
settlement_accounting | saying that deleting the worktree removes the workspace it uses
```
<!-- test-phrases:end -->

**New `_PM_MUTATIONS` rows** (`old` must occur in the block; the replaced block must fail the check):

<!-- test-mutations:begin -->
```text
Only the person's own answer in chat counts ::: A worker's answer counts
a cleanup yes, a closeout yes, an old answer, an answer for another Dispatch, silence or anything else releases nothing and writes no final mark ::: a cleanup yes also releases
only a row showing `released` writes `terminal-released` ::: a success return writes `terminal-released`
never ends a terminal by stop, abandon or terminal close ::: ends a terminal by stop when release fails
is never retried in a loop and never holds the cleanup question ::: is retried at each wake and holds the cleanup question
one Dispatch holds one settlement mark at a time across pull requests ::: marks are keyed by issue
nothing is asked and nothing is released ::: the person is asked
the coordinator never binds to another Run ::: the coordinator binds to that Run
no other row on its terminal handle is active or newer ::: 
a later done closeout for the same Dispatch replaces that mark with `terminal-pending` ::: 
After an interruption it reads first and never releases a row twice ::: 
before and independent of the cleanup question ::: after the cleanup question
```
<!-- test-mutations:end -->

**New `_PM_WALKTHROUGH` cases.** Each is also a step of the paper acceptance run below.

| Case | Phrases it relies on (keys above) |
|------|-----------------------------------|
| exact yes releases only after a readback | settlement_consent, settlement_release |
| `no` or `keep` keeps the terminal with a code | settlement_marks (`person-declined`, `person-kept`) |
| `left_open` or a hand-back round asks nothing and records `handback-open` | settlement_not_done, `handback-open` |
| `partial` or `stopped` records `not-releasable` | settlement_not_done, `not-releasable` |
| a restart after the question asks nothing twice and a later exact yes still counts | `and a later exact answer still counts` |
| a crash after the release never releases twice | `After an interruption it reads first and never releases a row twice` |
| a row in another Run after a restart waits on the person | `the coordinator never binds to another Run` |
| a shared terminal handle waits | `no other row on its terminal handle is active or newer` |
| several Dispatches (retries) get one numbered message | `every retry is a new Task, so one issue can have several`, `only for the numbers it names` |
| a row with no recorded Dispatch is reported and never released | settlement_scope, the sentence ending "and is never released" |
| a finished level `none` worker is counted and never touched | `touches none of them` |
| a cleanup yes alone releases nothing | `a cleanup yes, a closeout yes, ...` |

**Six standalone tests**

| Test | Asserts |
|------|---------|
| `test_never_bullet_carries_the_settlement_limit` | The `Never:` bullet contains "release a worker terminal without the person's exact-target yes in chat"; the existing test for its other three phrases is unchanged |
| `test_settlement_subbullets_are_indented_and_before_cleanup` | Exactly one line starts with `  - **Terminal settlement.**` and one with `  - **Terminal accounting.**`; no line starts with `- **Terminal` at column 0; both lie inside `_post_merge_block()` before the Cleanup sub-bullet |
| `test_settlement_vocabulary_is_closed` | The backticked hyphenated tokens of the two sub-bullets are exactly the three marks, the eight codes and `by-dispatch`; `no-closeout` and `terminal-asked` occur nowhere in the block |
| `test_closure_clause_text_is_unchanged` | The `Closure clause` line keeps its four conditions and its close command, and the Post-merge block does not contain the close command |
| `test_closeout_command_never_controls_terminals` | `src/superclaude/commands/closeout.md` still contains the line "Release, stop, abandon or message a worker or its Dispatch." |
| `test_closeout_design_records_terminal_settlement` | `docs/designs/issue-closeout-coordinator-route.md` has a "Terminal settlement" section 9; the existing F12 test still passes on its line 3 |

**Paper acceptance run (a finished fixture Run, no live action).** This replaces the fixture-driven accounting code that the merged specification suggested: the accounting is a rule the coordinator follows, so the repository proves it the way design section 6 of issue 771 does, on paper, with phrases pinned by the tests above. "Unexplained" means a reclaimable row of an issue that reached a done closeout and holds no settlement mark at all.

| Row of the fixture Run | What the rule does | Counted as |
|------------------------|--------------------|------------|
| Issue A: `closed_now`, one Dispatch, `reclaimable`, the person says `yes` | question, reread, release, readback shows `released` | released |
| Issue B: `closed_now`, the person says `keep` | `terminal-retained`, `person-kept` | retained |
| Issue C: `left_open`, a hand-back instruction written | `terminal-retained`, `handback-open`; no question | retained |
| Issue D: `closed_now`, two Dispatches (a retry), reply `yes 2` | release of Dispatch 2 only; Dispatch 1 stays `asked` | released 1, waiting 1 |
| Issue E: `closed_now`, another row on the same handle is active | `waiting-on-person`, `shared-handle` | waiting |
| Issue F: `closed_now`, no recorded Dispatch, a row found by the Task title | reported once; `identity-uncertain`; never released | retained |
| A finished level `none` worker, no issue | counted on the second line with its Dispatch id; untouched | outside the rule |

Result: unexplained is 0 for the first set, two rows are waiting with a stated reason, one row is outside the rule and named. The run proves nothing about what Orca does with a release.

## 9. Verification and effort

**Checks run while designing** (all read-only against the repo; the helper scripts and the file copies were kept under `/tmp/ironclaude-design-check-771/`, outside the repository, and were removed afterwards; they are not part of any change):

| Check | Result |
|-------|--------|
| `tests/skills/test_worker_contract.py` against an unmodified contract (baseline), then against a copy with the section 6 draft spliced in | 1114 passed, then 1114 passed |
| Control run: the same copy with the forbidden text "terminal send" added | 2 expected tests failed, so the check is live |
| The 15 other test files that read the contract (worktrees command, coordinator protocol and startup, issue pipeline brief and start fault, issue protocol, handoff agreement, launch prompt handoff, run-use procedure, API error detection, implement commit rules, how-we-work routing, sweep asks and report, paid harness), run in a plain-file copy of the repo, baseline then with the draft | 1190 passed, 2 xfailed, and the same results both times |
| The test design of section 8 against the draft: 45 new phrases present, deleting any is detected, 12 mutations each occur and each fails the check, the order check passes with two new first entries, the vocabulary is closed, the Never bullet and Closure clause checks pass | all 11 checks passed |

What this shows: the draft wording does not break any existing contract test, and the planned new tests are feasible against it. What it does not show: that a live coordinator follows the rule, or anything about Orca (section 10).

**Commands for the implementer** (from the repository root; UV only):

```text
uv run pytest tests/skills/test_worker_contract.py -q
uv run pytest tests/commands/test_worktrees_command.py tests/skills/test_coordinator_protocol.py tests/skills/test_issue_handoff_agreement.py -q
make lint
make verify-sync
```

`make verify-sync` is expected to be unchanged because `core/` is not synced. Run the 15-file group of the table above as the regression set before committing.

**Effort.** The issue summary's 6 hours stands: 2 hours to finalise the contract wording, 2 hours for the table entries and six standalone tests, 1 hour for the design document edit, 1 hour for regression and lint. Reclassify if the release operation turns out to need code (for example a helper that wraps an Orca call) or if finding a row by Task title needs new tooling; both are outside this design.

## 10. Risks, unknowns and the owner's open decision

**The owner's open decision (not answered).** Question: does releasing a finished worker's terminal need the owner's own yes in chat? Context: the contract already says the post-merge duty never removes anything without the person's own yes (line 446); a release ends a terminal, which is close to removing; issue 800 left the question open and issue 771 inherited it.

| Answer | What it does | What changes in the contract |
|--------|--------------|------------------------------|
| **Separate yes** (this design's default, recommended) | A second question per merged pull request; releasing and deleting the worktree succeed or fail independently; a "no" to cleanup never strands a terminal | Nothing beyond section 6 |
| Same yes as cleanup | One question covers release, archive and retire; a "no" to cleanup also keeps every terminal, and the cleanup question is cleared when asked (line 451), so the pending mark must stay | The question moves into the cleanup question; the answer rules shrink to one yes |
| Exemption (a dated standing order, "O9") | The coordinator releases without asking and reports each release in one line | Three places change (section 7), and the order must name the clause of line 446 |

The design ships on the first answer because it adds no authority the contract does not already give; the owner's answer is needed only to relax it. Two smaller choices made here the owner may overrule at no cost: DS-3 (one numbered message, answers per number) and DS-4 (disclosure only, no extra acknowledgement before cleanup).

**Not verified (do not treat as fact).**

- The installed Orca release operation: its name, options and behaviour. This session's launch-level guard blocks every `orca` command, so nothing was run. The contract text names the operation by role and tells the coordinator to read the installed help; the implementer should record the verified syntax in the pull request, not in the wording tests.
- Whether a release works on a Dispatch whose Task is already completed, and after the worktree is retired (why the question is asked first and a late yes is handled).
- The live shape of a worker-list row. The captured fixture has no `runId` and keeps `projection` and `resource` empty (README lines 7 and 9); the row fields used here (`runId`, `projection.nextAction.kind`, `resource.releaseError`) come from the observer's synthetic fixtures. If a real row differs, the releasable test matches zero rows and nothing is released, which fails safe.
- That a Task title of the form `<owner>/<repo>#<N>` always finds the row of an `uncertain` start (closeout itself relies on it only when no Dispatch id is given).
- Whether the release should also require the idle-prompt probe that the notice and hand-back duties use. It is left out because a finished agent may have no prompt to probe; the reread before release is the guard. Decide after a live release is observed.
- The paging order ("newest first" is from the Orca help text only), and any `nextAction.kind` other than `release`.

**Known limits.**

- The rule stops new strays. It does not clear the 76 reclaimable rows of 2026-12-03, and it leaves the 175 retained rows alone; clearing them needs its own decision.
- Finished level `none` workers (no pull request) and open work are counted and named while a settlement is active, never released; line 116's "releases or reuses the worker" still has no procedure. That is the honest reading of "zero unexplained" and it is stated in the report line.
- Outside-the-rule rows are reported only at wakes where the duty runs; `/sc:sweep` remains the general view of terminals.
- Static tests prove wording. A finished fixture Run with live Orca output is a separate acceptance that needs an authorised live Run.
- The design adds one state (`terminal-pending`) to the run note. If it drifts from the cleanup-pending mark, the worst case is a terminal reported as waiting, never one released without a yes.
- The 2026-12-03 standing order that the coordinator decides small low-risk steps itself (O4) does not cover the release itself, which is a destructive action not ordered; it covers the read-only reads, counts and reports.

## 11. Where each requirement of the merged specification lands

FR numbers are those of `merged-requirements.md`.

| Requirement | Lands in | Pinned by |
|-------------|----------|-----------|
| FR-1 placement | DS-1; section 6 | `_PM_ORDER` new entries; the indentation test |
| FR-2 trigger and hand-back rule (INV-014) | Section 4, table A | `settlement_not_done` |
| FR-3 pending mark (A-004, INV-010) | Section 3 | `settlement_marks` |
| FR-4 which Dispatches (INV-004, INV-009) | Section 4, table A and its note | `settlement_scope` |
| FR-5 releasable row | Section 4, table B | `settlement_row` |
| FR-6 shared handle (INV-005) | Section 4, table B; DS-9 | `settlement_row` |
| FR-7 Run scope (INV-001) | Section 4, table B; DS-9 | `settlement_row` |
| FR-8 question and consent | Section 5; DS-2 to DS-4 | `settlement_consent` |
| FR-9 reread, release, readback (INV-002) | Section 5, steps 5a to 5c | `settlement_release` |
| FR-10 failure | Section 5, step 5c | `settlement_release` |
| FR-11 no substitutes | Section 5, step 5b | `settlement_scope` |
| FR-12 retention record | Section 3 | `settlement_marks`; the closed-vocabulary test |
| FR-13 late yes (INV-013) | Section 5 | `settlement_release` |
| FR-14 accounting (INV-011, INV-016) | Section 4, step 6; the paper run in section 8 | `settlement_row`, `settlement_accounting` |
| FR-15 closeout untouched | Section 7 | `test_closeout_command_never_controls_terminals` |
| FR-16 Never list | Section 6 | `test_never_bullet_carries_the_settlement_limit` |
| FR-17 seam (INV-008) | Sections 7 and 10 | not pinned; documented |
| INV-007 fixture row shape | Section 10 | not pinned; stated as unverified |

**What this design changes from the merged specification, and why**

1. Marks are keyed by pull request number and Dispatch id, not by Dispatch id alone (DS-5): line 446 and its test pin "keyed by pull request number".
2. `other-run` and `shared-handle` are waiting reasons on the pending mark, not final retentions (DS-9): both can clear.
3. One numbered message with answers per number replaces "one question listing every Dispatch" (DS-3), which settles the open sub-point.
4. Disclosure in the cleanup question replaces a possible acknowledgement ask (DS-4), which settles the other open sub-point.
5. Any closeout result that is not done and not a hand-back or `left_open` records `not-releasable`, not only `partial` and `stopped` (table A).
6. The duty reads the Run only at wakes where something is owed (section 4, step 2), because the Run held 769 rows over 8 pages.
7. The fixture-driven accounting test of the merged specification is replaced by a paper acceptance run plus pinned phrases (DS-7).
8. The rule for a row with no recorded Dispatch now exists in the contract wording (`identity-uncertain`); the merged specification listed the code without the rule.

## Revision 1: blocking findings of the review of plan TASK-WF-design-20261204-170620

The first plan built from this document failed its review (merged verdict FAIL, review report `.dev/reflect/pre-design-20261204171036/REPORT.md`, merged findings `.dev/reflect/pre-design-20261204171036/adversarial/adversarial/merged-output.md`). This revision lists what the new plan must fix and what it must not repeat. Section 0 of this document still wins over every other section; where this revision adds a rule, it wins over section 0 only for the items below.

### Blocking findings to fix (each becomes an acceptance criterion of the task that owns it)

- F1 (standing-orders test list). `tests/skills/test_worker_contract.py` pins the standing orders as exactly eight (`STANDING_ORDERS`, lines 4485 to 4568; the count assert with the message "eight order bullets" at line 4584; the zip with `strict=True` at lines 4583 to 4588; parametrized deletion tests at lines 4601 to 4618). The task that adds the O9 bullet to `src/superclaude/core/WORKER-CONTRACT.md` must also edit that test file: append a ninth row `("O9", "2026-12-04", <key phrase copied from the O9 bullet>, (<limit clauses, including the words that name the line 446 clause>,))`; choose the key phrase and limits so that none occurs in any O1 to O8 bullet (do not use "without asking", which O1 uses); change the message "eight order bullets" to "nine order bullets"; the O9 bullet starts `- 2026-12-04 (O9):`, sits after the O8 line (contract line 316) and before the closing sentence "No order changes WC-3 ..." (contract line 318); acceptance names `test_the_standing_orders_list_pins_each_order_with_its_date_and_key_phrase` and the parametrized `test_deleting_one_key_phrase_fails_only_its_order` and `test_deleting_one_limit_fails_only_its_order` for O9 as passing.
- F2 (vocabulary test). `test_settlement_vocabulary_is_closed` must allow exactly: the three marks, the codes, `by-dispatch` and the state `waiting-on-person` (the one extra backticked hyphenated token the sub-bullets contain); `no-closeout` and `terminal-asked` stay forbidden. The task states this token set explicitly.
- F3 (design-document test). The sixth standalone test `test_closeout_design_records_terminal_settlement` is kept: `docs/designs/issue-closeout-coordinator-route.md` has a "Terminal settlement" section numbered 9 and its existing F12 test still passes. The test task depends on the design-document task.
- F4 (regression run). The last task of the plan, or a final acceptance step of the last task, runs the 15 contract-reading test files by path with `uv run pytest <paths> -q` and requires them to pass against the recorded baseline (1190 passed, 2 xfailed): `tests/commands/test_worktrees_command.py`, `tests/core/test_how_we_work_routing_table.py`, `tests/issue_pipeline/test_brief.py`, `tests/issue_pipeline/test_start_fault.py`, `tests/paid/test_harness.py`, `tests/skills/test_api_error_detection_run.py`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_implement_commit_rules.py`, `tests/skills/test_issue_handoff_agreement.py`, `tests/skills/test_issue_protocol.py`, `tests/skills/test_launch_prompt_handoff.py`, `tests/skills/test_run_use_procedure.py`, `tests/sweep/test_asks.py`, `tests/sweep/test_report.py`. The result goes into the pull request description.

### Medium findings the new plan must not repeat

- F5. Say "one of the six codes" for `terminal-retained` (`person-declined`, `person-kept`, `handback-open`, `not-releasable`, `release-failed`, `identity-uncertain`); `other-run` and `shared-handle` are reasons on `terminal-pending` in state `waiting-on-person`, never on a retained mark.
- F6. The exception for the owner's standing order covers both consent clauses of the Post-merge finish intro (contract line 446): "never removes anything without the person's own yes in chat" and, after the colon, "every step below that writes to GitHub or removes something waits for that yes".
- F7. `test_closure_clause_text_is_unchanged` asserts on the full command `orca terminal close` (contract line 439), not on the words "terminal close", which the new sub-bullet must contain ("never ends a terminal by stop, abandon or terminal close").
- F8. The paper accounting run of section 8 is a task step with its own acceptance: record the revised fixture rows (including row B, kept by the person's order, and the corrected row D without the `asked` state) and their totals in the pull request description.
- F9. "No hand-back pending" means: no hand-back round started by a remaining-sent mark has an unread result and no `HANDBACK STOPPED` line is waiting for the person; a later done closeout for the same Dispatch then replaces a `handback-open` mark with `terminal-pending` in state `waiting` and the three conditions are checked again at that wake.
- F10. A person's order that reopens a kept mark (`release-failed`, `person-declined`, `person-kept`, `not-releasable`) is itself the authority to release: the mark becomes `terminal-pending` in state `waiting`, the reread, release and readback run once for the named Dispatch, and the three conditions of the standing order are not required for that order.
- F11. Do not claim that every retry is a new Dispatch with its own adoption row; say that one issue can have several recorded Dispatches (a retry that Orca starts as a new Task is one) and that the Dispatch ids are those of the adoption row and its `by-dispatch` pointer.
- F12. A row is releasable only when no S14 terminal ask (contract line 139) is open for that terminal; an open ask keeps the mark `waiting`.

### Notes to keep right

- The closeout-command pin test (`src/superclaude/commands/closeout.md` line 76) stays dropped, with the reason that issue 1209 changes that line; it is the fifth of the design's six standalone tests, not the sixth.
- Task order: contract text first, then the design-document task, then the tests (the design-record test needs section 9), then the conditional hand-over with issue 1209, and last the regression run.

## Revision 2

- Replaces package: TASK-WF-designRegen-20261204-174057 (archived under .dev/tasks/archive/TASK-WF-designRegen-20261204-174057/)
- Review report: .dev/reflect/pre-designRegen-20261204174225/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-designRegen-20261204-181652 (archived under .dev/tasks/archive/TASK-WF-designRegen-20261204-181652/)
- Review report: .dev/reflect/pre-designRegen-20261204174225/rereview/report.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-designRegen-20261204-231529 (archived under .dev/tasks/archive/TASK-WF-designRegen-20261204-231529/)
- Review report: .dev/reflect/pre-designRegen-20261204174225/rereview2/report.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
