```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.74
citations_total: 83
citations_revalidated: 83
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: null
```

## In plain words

Background: this is the second review, made before anything is built, of the plan for issue 1264 (a program that notices agent sessions stuck retrying a failed model request and, only if the owner allows it, presses Escape and tells them to carry on). The first plan failed its review and was rebuilt; this review reads the rebuilt plan. Two independent reviewers read the plan and the code, a debate merged their reviews, and a last step re-read every cited line. The verdict on the plan is FAIL: 12 findings block it.

What each answer does: No answer needed. The 12 blocking findings are repaired on a copy of the plan, the copy replaces the plan, and the changed parts are reviewed again; nothing here asks a person to decide.

Risks: built as written, the plan can miss real hangs, can type into a session that should be left alone, and holds checks that cannot pass. The run status is partial because two of the blocking findings came from a late search for untested assumptions and were never debated; the evidence check confirmed both. No test and no live capture was run by this review, and how Claude Code retries and times out is still unmeasured.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Check every session (coordinators, workers and subagents) every 5 to 10 minutes for a hung API wait or retry." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-030742/source.md:23` | Task 5 (ratio 0.69); quote verified |
| INF-002 | "On positive evidence, press Escape once or twice, send a resume prompt, cap the attempts per incident and report when the cap is reached." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-030742/source.md:23` | Task 8 (ratio 0.67); quote verified |
| INF-003 | "Never act on a healthy session, amend the worker contract for this one exception, and prove it with one supervised live run before turning the sender on." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-030742/source.md:23` | no task matched (ratio 0.50); quote verified |
| INF-004 | "Read-only; must stay so" | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-030742/source.md:34` | Task 3 (ratio 0.75); quote verified |

All four rows survived the evidence check, so no coverage number was recomputed. Coverage of the seven numbered requirements is 100% by task assignment; over the union with the four inferred rows it is 91% (unmatched: INF-003). The unmatched row is a text match that fell under the threshold, not missing work: its content is the same as the numbered requirements REQ-1264003, REQ-1264004 and REQ-1264007, which all have tasks.

## How this review was made

- Reviewed plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-030742/TASK-WF-issueSummary-20261225-030742.md` (sha256 `8e04db98dd352cdcee8c56d740c0cb7621a1472d6bb9e03238f70360ec49cecc`) against `source.md` in the same folder (sha256 `07b161fa6083e2494f4ec7e9eb397ed1d0aa97adec214fd35bdbf80464cba3b5`). The input files did not change during the review (tree hash `32dd8091...61fddd`, 44 files, rechecked before this report).
- Tier 2 by rule 4 (the plan touches code, tests and documents). Reviewer 1 (analyzer) ran on claude-sonnet-5-6. Reviewer 2 (qa) was pinned to claude-haiku-5-5 but its transcript shows gpt-6.1-sol served it; the mismatch is recorded in `panel/notes.md`.
- Blind calibration of the two cards: 0.74 and 0.84. The lower value is reported as the confidence.
- Merge: structured debate (two rounds, a search for untested assumptions, scoring by a separate judge on claude-opus-5-6). The two reviews agreed on 9 of 11 debated points (0.82, above the bar of 0.80); the debate still ended as partial because two HIGH items of the search were never debated. Base card: reviewer 2. Artifacts: `adversarial/adversarial/`.
- Evidence check: 83 citations re-read, none dropped; 2 findings narrowed (M-05, M-17); both findings from the search (M-16, M-17) confirmed. Its record: `raw/evidence-validator.md`.
- Grades: 12 blocking (M-01 to M-10, M-16, M-17), 1 with the label CRITICAL (M-01), 0 Medium, 5 Notes (M-11 to M-15).

## Verdict
<!-- Source: variant-2 (verdict and coverage paragraph), refactor-plan.md Change 10 and "Verdict by task group", debate answers to assumption A-001 -->

**FAIL.** 17 findings: 12 blocking (10 from the two review cards, 2 from the probe, both confirmed by the evidence check) and 5 minor. A blocking finding must be fixed before the plan is carried out. The probe is a third pass that looked for unstated assumptions about edge cases.

### Verdict by task group
<!-- Source: refactor-plan.md "Verdict by task group"; both advocates answered assumption A-001 with QUALIFY (debate-transcript.md) -->

The plan has a group of tasks that can start without the owner's answers ("ungated") and a group that waits for them ("gated"). A defect in the sender (the script that types into a hung session) blocks the sender tasks, not the independent reporting tasks. Both groups fail on their own findings.

| Tasks | Verdict | Findings that block them |
|---|---|---|
| 1 to 4 (ungated) | FAIL | M-01, M-03, M-16, M-17 |
| 5 to 9 (gated on the owner) | FAIL | M-02, M-04 to M-10 |

The whole plan fails either way. The split does not permit anyone to start Tasks 1 to 4 before their findings are fixed.

### Coverage
<!-- Source: variant-2 "Coverage and acceptance", corrected as refactor-plan.md "Shape of the merged output" item 2 requires -->

Every numbered requirement has a task, but the coverage matrix (the table linking requirements to tasks that this review built from the plan's `Covers:` lines) overstates the protection against unsafe input. The declared-wait requirement (a session that announced it would be silent for a while must not be interrupted) has no data source, refusal rule or acceptance test. The sender also checks full eligibility (all the conditions that allow it to act on a session) only before its first Escape key press, despite the planned contract requiring another check immediately before anything is sent. The plan's coverage of REQ-1264001 (the requirement on detecting and reporting hung sessions) is also overstated (M-03, M-16).

The plan reviewed is `/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-030742/TASK-WF-issueSummary-20261225-030742.md`. Its driving specification is `/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-030742/source.md`.

## Findings
<!-- Source: refactor-plan.md "Merged finding list" -->

Terms used below:

- "plan" is the plan file named under Coverage, and "spec" is `source.md` beside it. `plan:75` means line 75 of the plan.
- Paths starting with `src/`, `tests/` or `.dev/` are under `/home/coder/workspaces/worktrees/IronClaude/issue-1264/`.
- The sweep is the read-only pass that classifies sessions; a row is one session's line in its report.
- The coordinator is the session that manages the workers, and the watcher is the timed job that wakes it when a row changes.
- The mark is the `hung` value (the session is hung) or `helper_hung` value (one of its helpers is hung) on a row. A helper is a subagent.
- A retry record is a line in the session log saying a failed model request will be tried again.
- variant-1 is the analyzer reviewer's card and variant-2 is the qa reviewer's card. F numbers are each card's own finding numbers.
- "Class" says what kind of defect it is: safety (an unsafe action is possible), unpassable-check (a test or proof cannot succeed as written), missing (something required is absent) or decision (a choice or stated behaviour is wrong).

| Id | Title | Severity | Blocking | Class | Plan tasks | Source |
|---|---|---|---|---|---|---|
| M-01 | One silence number cannot both catch a hang and prove a request is dead | CRITICAL | yes | safety | 1, 3 | variant-1 F1 (threshold part), variant-2 F5 |
| M-02 | The live proof has no setup that reaches the marked state | MAJOR | yes | unpassable-check | 9 | variant-1 F1 (live-proof part) |
| M-03 | Some marked rows never wake the coordinator | MAJOR | yes | missing | 3 | variant-1 F4 |
| M-04 | The report at the attempt limit can never be made | MAJOR | yes | unpassable-check | 7, 8 | variant-1 F3, variant-2 F1 |
| M-05 | The attempt limit does not hold across a repeat hang | MAJOR | yes | safety | 5, 7, 8 | variant-1 F2, variant-2 F2 |
| M-06 | Declared waits are not protected | MAJOR | yes | safety | 5, 7 | variant-1 F7, variant-2 F3 |
| M-07 | Only the terminal is checked again between sends | MAJOR | yes | safety | 8 | variant-2 F4 |
| M-08 | The live run relies on an exception that no task builds | MAJOR | yes | decision | 7, 8, 9 | variant-2 F6 |
| M-09 | The sender can type into an idle session | MAJOR | yes | safety | 6, 7, 8 | variant-1 F5 |
| M-10 | Two terminal samples have no described setup | MAJOR | yes | missing | 6 | variant-1 F6 |
| M-16 | Helpers started by workflows are neither checked nor counted | MAJOR | yes | missing | 2 | invariant-probe INV-001 |
| M-17 | A dead helper can mark a healthy session and hide a later helper hang | MAJOR | yes | missing | 2, 3 | invariant-probe INV-002 |
| M-11 | The new report key breaks two tests that pin exact keys | MINOR | no | missing | 3 | variant-1 F8 |
| M-12 | A row already hung at first sight wakes nobody | MINOR | no | missing | 3 | variant-1 F9 |
| M-13 | The mark has no age limit | MINOR | no | missing | 2, 3 | variant-1 F10 |
| M-14 | The new value is filled before its input is known | MINOR | no | decision | 3 | variant-1 F11 |
| M-15 | The saved halt log is described wrongly | MINOR | no | decision | 2 | variant-2 F7 |

The ids `M-01` to `M-17` belong to this merged list. The first review of the plan also used `M-nn` ids; those are written here as `first-review M-nn`.

### M-01: One silence number cannot both catch a hang and prove a request is dead
<!-- Source: refactor-plan.md Change 1; variant-2 finding 5 (F5); variant-1 F1 (threshold part) -->

CRITICAL, blocking, safety. Plan tasks 1 and 3. Plan lines 36, 42, 75. Spec lines 48, 74, 79.

**What is wrong.** Task 3 marks a log as hung after the announced retry delay plus the larger of 900 seconds and the measured request timeout plus 60. That is wrong in two directions. If Claude Code (the client) cuts an attempt off, it writes a record at its limit, and the threshold always lies beyond that limit, so this kind of hang is not marked. If the client does not cut it off, nothing shows that a healthy long reply has ended by then. Task 1 also measures the wrong thing: time until any new log record, not until the request timed out.

**Evidence.**

- From the cards: `plan:75`; plan lines 36-42 and 75; spec lines 48 and 74-79; `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:138-139` (a repository comment that puts the timeout at 10 minutes).
- From the merge plan: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:127-129` (a reply may stream for hours) and `:137-139` (the comment on Claude Code's own request timeout).

**Consequence.** Some real hangs are never marked, and recovery could be allowed against a request that is still working.

**Limits.** The client's real timeout and logging have not been measured. This finding does not claim that nothing is ever marked. The severity was not settled: variant-1 says CRITICAL and variant-2 says MAJOR. CRITICAL is kept because the plan's goal (plan:15) rests on this test and it sits in a task that is built first.

Repair:

1. Task 1 (plan:36, 42): record which record type ended each silent attempt, and call the number a request timeout only when that record shows a timeout. Add a behaviour to the gateway (the test server that stands in for the model service) that gives a slow but healthy long reply, and record whether the session log stays silent during it.
2. Task 3 (plan:75): replace the single number with a test per kind of hang. A run of attempts that each end in another retry record needs a test on the run (its count or its age since the first retry record). A single attempt with no record needs the silence test. Raising or lowering the 900 does not fix this.
3. State in the plan that sending stays disabled while the upper bound of a healthy request is unknown.
4. Take at least one confirmed-hang test case from a Task 1 capture, not from made-up timestamps.

### M-02: The live proof has no setup that reaches the marked state
<!-- Source: refactor-plan.md Change 1; variant-1 F1 (live-proof part) -->

MAJOR, blocking, unpassable-check. Plan task 9. Plan lines 196, 36, 75, 26. Spec line 52.

**What is wrong.** Task 9 (the live proof) uses the Task 1 gateway in its `error` behaviour. An error answer produces a new retry record, which restarts the silence clock, or an error notice, which ends the run of retries. Neither gives the long silence that Task 3 asks for, so no row is marked.

**Evidence.**

- From the cards: `plan:75`; `plan:196`; plan lines 36-38; spec lines 46-52.

**Consequence.** The shipped sender has nothing to act on, so the live proof cannot succeed as written.

Repair: name a gateway behaviour for which a Task 1 capture shows that the row reaches the marked state under the repaired test of M-01, and make that capture a precondition of Task 9. M-08 is a second, separate reason why the same run fails; both must be fixed.

### M-03: Some marked rows never wake the coordinator
<!-- Source: refactor-plan.md Change 2; variant-1 F4 -->

MAJOR, blocking, missing. Plan task 3. Plan lines 15, 79, 84. Spec line 46.

**What is wrong.** Every row whose `person_started` value (the sweep's answer to "did a person start this session") is True carries an "origin not proved" note. The watcher counts that note as "row not fully read" and never compares such a row, so the mark reaches the report but wakes nobody.

**When it happens.** `person_started` is True only when the scope holds no Dispatch row (a record of a task handed to a worker) other than `ready` ones, the session has no terminal record, and the worker list was read without a gap.

**Evidence.**

- From the cards: `src/superclaude/cli/sweep/classify.py:1084-1085` (the note is added); `src/superclaude/cli/coord_watch/observation.py:91-101` (the note makes the row unread); `src/superclaude/cli/coord_watch/changes.py:418-419` (unread rows are skipped); plan lines 15 and 84; spec line 46.
- From the merge plan and the debate judge: `src/superclaude/cli/coord_watch/observation.py:91-102` and `:383-389`; `src/superclaude/cli/sweep/classify.py:48`, `:1055-1062`, `:1082-1083` (the condition above).

**Consequence.** A hung session of this kind is never reported to the coordinator, while the planned Task 3 test with a hand-made row would still pass.

Repair: Task 3 says how a change of the mark reaches the watcher on a row whose only unread reason is this note, and adds a test whose input comes from the real classification and report functions (`classify_all` and `report.to_json`), not from a hand-made row. If such rows are deliberately left out, the plan and the report say so.

### M-04: The report at the attempt limit can never be made
<!-- Source: refactor-plan.md Change 3; variant-2 finding 1 (F1) extended with variant-1 F3 -->

MAJOR, blocking, unpassable-check. Plan tasks 7 and 8. Plan lines 152, 154, 174, 176, 181. Spec line 47.

**What is wrong.** There are three faults, and all of them matter for the repair. An incident is one hang episode, and it is "spent" once its recovery attempt has been used.

- (a) Eligibility refuses a spent incident, the timed job skips refused rows, and the sender stops at the first failed step, so the reporting step is never reached.
- (b) A sender run by a coordinator has no trigger for a later call, because an unchanged row causes no wake.
- (c) The interrupt notice written by the sender's own Escape ends the run of retries and clears the mark.

**Evidence.**

- From the cards: plan lines 152-154, 174 and 181; spec line 47.

**Consequence.** The report that the attempt limit was reached is never sent, and a failed recovery looks like a recovery.

Repair: handle spent incidents before eligibility and before any terminal read; name what triggers the later call for each answer to the owner's decision on who runs the sender; define what the row shows between the Escape and the outcome, so that a failed recovery is still reported.

### M-05: The attempt limit does not hold across a repeat hang
<!-- Source: refactor-plan.md Change 4; variant-2 finding 2 (F2) extended with variant-1 F2 -->

MAJOR, blocking, safety. Plan tasks 5, 7 and 8. Plan lines 26, 56, 116, 157. Spec line 70.

**What is wrong.** The plan's Constraints section names an incident by the first retry record of a run of retries, and the sender's own Escape and typed prompt end a run. A repeat hang is then a new incident with a fresh attempt. The Task 7 test demands the opposite, and nothing the plan collects can tell a real reply from an error notice that Claude Code writes itself.

**Evidence.**

- From the cards: plan lines 26, 116 and 157; spec line 70; `src/superclaude/cli/sweep/probes.py:1309-1310` (the existing "last reply" time counts every assistant record, the error notice included).

**Consequence.** The plan holds two rules that conflict (the incident definition at plan line 26 and the test at plan line 157) and no task stores the time of a real reply. Code that follows line 26 can press Escape and retype again and again on the same stuck session, past the limit; the test at line 157 would fail that code. (Narrowed by the evidence check.)

Repair: define one durable accounting identity for the limit, separate from the identity of a retry run, that only a real reply (an assistant record whose model is not `<synthetic>`, the value used for notices Claude Code writes itself) can renew. Say which task reads that reply time and where it is stored. If the field is added in Task 2, this repair also changes an ungated task.

Severity note: MAJOR. Variant-1's advocate conceded that CRITICAL was high, because the required test would force the limit to hold. The class stays safety.

### M-06: Declared waits are not protected
<!-- Source: refactor-plan.md Change 5; variant-2 finding 3 (F3) with variant-1 F7 -->

MAJOR, blocking, safety. Plan tasks 5 and 7. Plan lines 75, 116, 152. Spec lines 48, 66.

**What is wrong.** The spec forbids poking a session in a declared wait (a stated period of expected silence). No task reads a declared silence window, refuses on it or tests it. The announced retry delay is a different thing. The protections for sleeping workers and frozen plans (plans that must not be changed for now) are missing from the new contract block as well.

**Evidence.**

- From the cards: plan lines 75, 116 and 152-158; spec lines 48 and 66; `src/superclaude/core/WORKER-CONTRACT.md:237` (declared silence, sleeping workers and frozen plans are protected).

**Consequence.** The sender can interrupt a session that is waiting on purpose.

Repair: name the data source for a declared window, a sleeping worker and a frozen plan; add a refusal and a test for each in Task 7; add each to the list of conditions that must all hold in Task 5. Where no source exists, the answer is "unknown", and unknown refuses.

### M-07: Only the terminal is checked again between sends
<!-- Source: variant-2 finding 4 (F4), refactor-plan.md Change 6 -->

MAJOR, blocking, safety. Plan task 8. Plan lines 116, 174, 180. Spec line 48.

**What is wrong.** The contract block requires full eligibility immediately before anything is sent. The sender runs it once, before the first Escape. Before the second Escape and the resume prompt it rereads only the terminal.

**Evidence.**

- From the cards: plan lines 116 and 174-180; spec line 48.

**Consequence.** A changed pairing between the session and its terminal, a new open question to a person, or a helper that became active does not stop the later sends.

Repair: state in Task 8 which conditions are checked before each of the three sends. The first Escape itself ends the retry run, so the log condition cannot be the same after it; the pairing, open-question, helper and terminal conditions can. Add a test in which each condition changes between two sends.

### M-08: The live run relies on an exception that no task builds
<!-- Source: variant-2 finding 6 (F6), refactor-plan.md Change 6 -->

MAJOR, blocking, decision. Plan tasks 7, 8 and 9. Plan lines 152, 172, 174, 196. Spec line 52.

**What is wrong.** Task 9 says a session listed in the switch file (the list of sessions the sender may act on) is acted on whatever the answer to "did a person start it" is. Tasks 7 and 8 have no such exception, and an unknown value counts as started by a person.

**Evidence.**

- From the cards: plan lines 152-158, 172-174 and 196-202; spec line 52.

**Consequence.** If the owner's answer for person-started sessions is "report only", the shipped sender can refuse the supervised test session, and the live proof cannot pass.

Repair: either write the exception, limited to one listed session, into the contract block, the eligibility check and its tests, or choose a test session that passes the unchanged check. If the exception is chosen, it falls under the owner's answer on person-started sessions. M-02 is a second, separate reason why the live run fails.

### M-09: The sender can type into an idle session
<!-- Source: variant-1 F5, refactor-plan.md Change 7 -->

MAJOR, blocking, safety. Plan tasks 6, 7 and 8. Plan lines 137, 152, 174, 180. Spec line 48.

**What is wrong.** `empty_prompt` (the screen reader's value for an idle, empty input box) is not among the terminal states refused before the first Escape. Nothing says whether a busy screen with typed text reads `busy` or `input_present` (text is in the box), and no sample covers it.

**Evidence.**

- From the cards: `plan:137`; `plan:152`; `plan:174`; spec line 48.

**Consequence.** The sender can send Escape and the resume prompt to a session that is idle.

Repair: before the first Escape only `busy` is accepted. Give typed text priority over busy in the Task 6 screen-reading rules. Add a seventh sample (busy with text in the box) and a sender test for an idle first read.

### M-10: Two terminal samples have no described setup
<!-- Source: variant-1 F6, wording narrowed per refactor-plan.md Change 7 -->

MAJOR, blocking, missing. Plan task 6. Plan lines 36, 135, 140, 142.

**What is wrong.** Task 6 needs screen samples at a permission prompt and at a question dialog from a session on the Task 1 gateway. That gateway only errors, stays silent or returns one plain answer. Both dialogs need the model to request a tool, and no setup for that is described.

**Evidence.**

- From the cards: `plan:36`; `plan:135`; plan lines 140-142.

**Consequence.** The check over six samples cannot be met with the setup as written, and Tasks 7 to 9 wait on it.

Repair: add a gateway behaviour that returns a fixed tool request for each dialog, or describe another setup for these two samples. If the behaviour is added to the Task 1 test harness, an ungated task changes too.

### M-16: Helpers started by workflows are neither checked nor counted
<!-- Source: invariant-probe.md INV-001, refactor-plan.md Change 9; source: invariant-probe, provisional: true -->

MAJOR, blocking, missing. Plan task 2. Plan line 58. Spec line 46.

**Confirmed by the evidence check.** This came from the probe and was not debated. The evidence check read the code: `src/superclaude/cli/sweep/probes.py:1419-1424` lists only `agent-*.jsonl` files directly in `subagents/`, and a failed or unsafe listing returns nothing (lines 1416-1417 and 1427-1428). It did not check whether logs in the deeper folder ever hold retry records.

**What is wrong.** Helper logs in the deeper folder `subagents/workflows/wf_*/` are never candidates, so a hang there is missed and the report does not count it. When the folder listing itself fails, it returns nothing (`None`), and the plan does not say this counts as unscanned.

**Evidence.**

- From the probe: plan line 58; `sweep/probes.py:1411-1429` (here `sweep/` means `src/superclaude/cli/sweep/`); such a folder exists on this machine.
- From the merge plan: `src/superclaude/cli/sweep/probes.py:1408-1428` lists only files directly in `subagents/`. The debate judge saw one folder of the kind `subagents/workflows/wf_*/` with `agent-*.jsonl` files.

**Consequence.** A hung helper started by a workflow goes unnoticed, although REQ-1264001 asks for incomplete discovery to be reported.

Repair: include the workflow folder in the listing or report it as unscanned, count a failed listing as unscanned, and test both.

### M-17: A dead helper can mark a healthy session and hide a later helper hang
<!-- Source: invariant-probe.md INV-002, refactor-plan.md Change 9; source: invariant-probe, provisional: true -->

MAJOR, blocking, missing. Plan tasks 2 and 3. Plan lines 56, 58, 75.

**Confirmed and narrowed by the evidence check.** This came from the probe and was not debated. Checked against the plan text (lines 56, 58, 75 and 79): nothing asks whether a helper is still alive, and the mark is a single value. Narrowed in two ways: the mark starts only after the waiting period and lasts until the helper log leaves the scan window, and only a later helper hang is hidden (when the parent itself hangs, the value changes and the coordinator is woken).

**What is wrong.** A helper that was killed or abandoned while retrying leaves a log that ends on retry records. Its healthy parent session then shows `helper_hung` for the whole scan window.

**Evidence.**

- From the probe: plan lines 56-58 and 75.

**Consequence.** A healthy session is marked, and a second helper that really hangs later leaves the value unchanged, so it wakes nobody.

**Unverified.** What Claude Code logs when it stops a helper is not known; a killed process writes nothing.

Repair: say how a dead helper is told apart from a hung one (for example by the parent log's record that the helper ended), and make a newly hung helper change the value the watcher compares.

### M-11: The new report key breaks two tests that pin exact keys
<!-- Source: variant-1 F8, refactor-plan.md Change 8 -->

MINOR, not blocking, missing. Plan task 3. Plan lines 82-86.

**What is wrong.** The new `retry` key breaks two tests that fix the exact list of keys in `detail.dimensions` (the report's per-row set of values). Task 3 names only one of the two files and neither of the fixed key lists.

**Evidence.**

- From the cards: `tests/sweep/test_cli_contract.py:979-986`; `tests/sweep/test_report.py:1921-1931`; plan lines 82-86.

**Consequence.** Two existing tests fail when Task 3 is built as written.

Repair: name both as edits.

### M-12: A row already hung at first sight wakes nobody
<!-- Source: variant-1 F9, refactor-plan.md Change 8 -->

MINOR, not blocking, missing. Plan task 3. Plan lines 79-84.

**What is wrong.** A row that is already hung at the watcher's first complete read, or that is first seen in a class that joins silently (is recorded without a wake), is stored as hung.

**Evidence.**

- From the cards: plan lines 79-84.
- From the merge plan: `src/superclaude/cli/coord_watch/changes.py:233-241` and `:377-381`.

**Consequence.** The coordinator is not woken for that hang. The planned tests cover only the change from not hung to hung.

Repair: state the intended behaviour and test it.

### M-13: The mark has no age limit
<!-- Source: variant-1 F10, refactor-plan.md Change 8 -->

MINOR, not blocking, missing. Plan tasks 2 and 3. Plan lines 58, 75. Related to M-17.

**What is wrong.** The mark never expires. A session that exited can stay `hung`, and `helper_hung` drops to `none` when the helper log leaves the scan window.

**Evidence.**

- From the cards: `plan:58`; `plan:75`.

**Consequence.** A dead session keeps looking hung, and a helper that merely aged out reads as a recovery. The case of a session that exited is not verified.

Repair: state the limit and what the row shows after it.

### M-14: The new value is filled before its input is known
<!-- Source: variant-1 F11, refactor-plan.md Change 8 -->

MINOR, not blocking, decision. Plan task 3. Plan lines 73-75.

**What is wrong.** Task 3 fills `retry` where the rows are built, but `waiting_kind` (whether the session is waiting on a person) is known only after the later `classify` call.

**Evidence.**

- From the cards: plan lines 73-75.
- From the merge plan: `src/superclaude/cli/sweep/classify.py:1246-1302` against `:1319`.

**Consequence.** Task 3 cannot apply its own waiting condition at the place it names.

Repair: compute the value after classification.

### M-15: The saved halt log is described wrongly
<!-- Source: variant-2 minor note (F7), kept as base content -->

MINOR, not blocking, decision. Plan task 2. Plan line 61.

**What is wrong.** Task 2 says the last record of the saved halt log (a kept sample of a session that stopped on a request error) is the error notice Claude Code wrote itself. The notice is at line 11; a retry, a successful answer (line 16) and bookkeeping records follow.

**Evidence.**

- From the cards: `tests/skills/fixtures/api_error_halt/halt-fd66f37f-c51e-42e8-8da7-2fbadd59f7d8.jsonl:11`, records at lines 13-19; plan lines 61-62.

**Consequence.** Only the description is wrong. The expected result, no retry evidence, stays right.

Repair: correct the sentence.

## How the two HIGH probe items are carried
<!-- Source: refactor-plan.md "How the HIGH unaddressed invariant items are carried" -->

The probe rated two items HIGH and found the plan does not address them. Because of them the debate ended as blocked, not converged.

- The first (workflow helpers, INV-001) is finding M-16 and the second (dead helper, INV-002) is finding M-17. Both are marked `source: invariant-probe`, `provisional: true` and blocking.
- No advocate debated them. The evidence check then confirmed both (M-17 with a narrower wording), so neither was dropped.
- They do not decide the verdict: without them Tasks 1 to 4 still fail on M-01 and M-03.

## Warnings
<!-- Source: invariant-probe.md INV-003 to INV-009; table columns from refactor-plan.md -->

These are the probe's other items. They are warnings, not findings, and they do not block. In the evidence column, `sweep/` and `coord_watch/` mean `src/superclaude/cli/sweep/` and `src/superclaude/cli/coord_watch/`.

| Item | Severity | Plan tasks | Related finding | What could go wrong | Evidence |
|---|---|---|---|---|---|
| INV-003 | MEDIUM | 2 | M-16 | Only the 20 most recently changed helper logs are read. A hung helper is silent, so it is among the first dropped when there are more than 20. The report only counts it as unscanned. | Plan 58 |
| INV-004 | MEDIUM | 2, 3 | none | The count of unscanned helpers is part of the fingerprint that decides "has anything changed", so a moving count publishes a new report while the incident is unchanged. The planned test would not see this. | `sweep/contract.py:65-66,74`; plan 58, 85 |
| INV-005 | MEDIUM | 3 | M-01 | "Woken once per incident" does not hold. Recovery also wakes, and `hung`, `none`, `hung` can repeat wakes. | Plan 15, 73-75, 84; `coord_watch/changes.py:84,420-439` |
| INV-006 | MEDIUM | 3 | none | Any open question to a person blocks the mark, not only the poke, so a coordinator that asked, carried on and then hung is never reported. | Plan 75; `sweep/probes.py:1314-1315` |
| INV-007 | MEDIUM | 2, 3 | none | Reading helper logs can use up the shared time budget. Later session logs then go unscanned, and the watcher skips every session without a worker record. The cost has not been measured on real data. | `sweep/probes.py:3368-3384`; `coord_watch/observation.py:352,394-395` |
| INV-008 | MEDIUM | 3, 7 | M-04 | Task 7 adds a fourth value, `hung_attempt_spent` (hung, and the attempt is used up), without editing the watcher's reader, which may turn it into `none`. Hand-built watcher tests would still pass. | Plan 79, 154, 159; `coord_watch/observation.py:212-214` |
| INV-009 | LOW | 3 | none | The "row gone" message has a fixed field list that omits the new field, and the plan says not to edit that file. | `coord_watch/changes.py:495-507`; plan 79 |

## What happened to each finding of the first review
<!-- Source: variant-1 table "The first review's findings", updated per refactor-plan.md Change 10 -->

This table replaces the prose account in the base card. It follows the analyzer card, with its references changed to the merged ids.

| Status | First-review findings |
|---|---|
| Fixed | Watcher compares the mark (first-review M-01), switch limited to named sessions (first-review M-04), both copies of the coordinator rule (first-review M-05), busy helpers refused (first-review M-07), self-refusing order (first-review M-09), medium items (first-review M-12 to M-16), run-ending, grace and shell safety items (first-review M-17, M-18 and M-20) |
| Partly fixed | Announced retry delay and timeout measurement (first-review M-02 and M-19, see M-01); live proof (first-review M-03, see M-02); terminal read before Escape, but declared waits dropped (first-review M-06, see M-06); screen rules (first-review M-11, see M-09 and M-10) |
| Not fixed | Report at the attempt limit (first-review M-08, see M-04); incident and reply definition (first-review M-10, see M-05) |

## What was not checked
<!-- Source: both cards' closing notes, invariant-probe.md, refactor-plan.md Changes 8 and 9 -->

- No tests and no live sessions were run by either reviewer or by the probe. This is a read-only review of the plan, not a check of an implementation.
- The 10-minute request timeout comes from a repository comment, not a measurement. Claude Code's retry and timeout behaviour is unmeasured.
- The advocates did not debate the minor findings M-11 to M-15. The debate judge read the code cited for M-11, M-12 and M-14. The exited-session case in M-13 is not verified.
- M-16 and M-17 were not debated; the evidence check confirmed them afterwards. What Claude Code logs when it stops a helper is unknown.
- In M-04, the claim that the sender's own Escape writes an interrupt record during a retry is unverified.
- The warning INV-004 holds only if the count of unread helper logs is written into the text of the "unscanned" reason; plan line 58 does not say where the count goes.


## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 83` = 0.00

## Recommendations

Every recommendation targets the plan file (a repaired copy, never an edit in place) and gives one concrete repair for one blocking finding, so that a reviser who sees only the plan and this report can apply it. "Verifier" is what shows the change landed. The findings M-11 to M-15 are Notes and are not repaired. Plan line numbers are those of the reviewed plan.

### Recommendation R-001: Replace the silence rule with one test on the age of the retry run

- **File:** the plan, Task 1 (lines 36, 42) and Task 3 (lines 75, 82), and the words "the grace of Task 3" in Task 9 (line 196)
- **Change:** In Task 3, a log is hung in retry when its current run of retries is not empty and the scan time minus the timestamp of the run's first retry record is at least `RETRY_RUN_AGE_S` (900 seconds): the session has failed its model request for 15 minutes with no assistant or user record in between. This one test covers attempts that each end in another retry record and an attempt that stays silent, and it uses no measured timeout; `ATTEMPT_GRACE_S` and every use of "the measured request timeout" as a threshold are removed. The plan states the two limits: a hang with no retry record before it is not detected, and a healthy reply that writes no record for 15 minutes after a retry would be marked. In Task 1, the harness records for each silent attempt the type and subtype of the record that ended the silence, and calls a number a request timeout only when that record is a retry record. Task 1 gains a gateway behaviour `slow` (a valid answer sent in small pieces over 20 minutes) and a third scenario (one `error` answer, then `slow`); `./artifacts/t1-escape-reaction.md` records the longest stretch without an assistant or user record during that healthy slow reply. When that stretch is 900 seconds or more, the mark cannot tell a slow healthy reply from a hang: the report section says so and Tasks 5 to 9 are not built. The capture during the hang runs until 16 minutes after the first retry record, or 40 minutes in all. The Task 3 test list replaces the cases on the announced wait, the grace and `maxRetries` by: run age under 900 seconds (`none`); run age of 900 seconds or more with retry records still arriving (`hung`); the same age with no further record (`hung`); and at least one `hung` case parses a Task 1 capture, not made-up timestamps.
- **Verifier:** Task 3 names `RETRY_RUN_AGE_S` and no grace constant; the acceptance list holds the three cases and the capture-based case; Task 1 names the `slow` behaviour and the stop rule.
- **Linked finding(s):** M-01
- **Priority:** P0

### Recommendation R-002: Make a capture that reaches the mark a precondition of the live run

- **File:** the plan, Task 9 (line 196) and Task 1 (line 42)
- **Change:** `./artifacts/t1-escape-reaction.md` names, for each scenario, whether its capture reaches the mark under the rule of R-001. Task 9 starts the test session against the gateway behaviour that file names as reaching the mark (not `error` by default), and is `not run` with the reason when no scenario reached it. "Once the grace of Task 3 has passed" becomes "once the sweep marks the row".
- **Verifier:** Task 9 names the precondition and its `not run` case.
- **Linked finding(s):** M-02
- **Priority:** P0

### Recommendation R-003: Say plainly which marked rows wake nobody, and test with a real payload

- **File:** the plan, Goal (line 15), Task 3 (lines 77, 79, 84)
- **Change:** The Goal says the coordinator is woken once per incident for every row the change watcher reads in full. A row that carries a note the watcher lists as unread (today every row whose `person_started` is True carries the "origin not proved" note, `src/superclaude/cli/sweep/classify.py:1084-1085`) is shown in the report section only and wakes nobody; the report section prints how many marked rows are in that state. In line 84, the "same two cases for a row with no Orca worker record" are replaced by one test whose payload comes from `classify_all` and `report.to_json`: a worker row that becomes `hung` gives exactly one change, and a row with `person_started` True that becomes `hung` appears in the report section and gives no change.
- **Verifier:** The Goal and Task 3 carry the limit; the acceptance list names the payload-based test.
- **Linked finding(s):** M-03
- **Priority:** P0

### Recommendation R-004: Let the sweep derive the report at the limit, with no second sender call

- **File:** the plan, Task 7 (lines 152, 154, 159) and Task 8 (lines 174, 181), and the matching clause of the Task 5 block (line 116)
- **Change:** Remove `reported_at` and the sender's "already spent" reporting step. `incidents.py` stores `spent_at` for the attempt. The sweep's read of `unstick/incidents.json` gives a row the value `hung_attempt_spent` in place of `hung` when the row meets the hung test and the file holds, for the row's session id, an attempt whose `spent_at` is later than the session's newest reply. That covers both outcomes of a failed recovery: the Escape did nothing (the row stays marked and changes to `hung_attempt_spent` at the next scan), or the Escape ended the run and the session hung again (the row goes to `none` and comes back as `hung_attempt_spent`). The change watcher then wakes the coordinator once, with no later sender call and no trigger to name. A sender call for a spent incident starts no process and writes nothing. The watcher's reader in `src/superclaude/cli/coord_watch/observation.py` passes any non-empty string value of `retry` through unchanged (it maps only a missing value to `none`), with a test for `hung_attempt_spent`. The cap sequence test becomes: first call sends; the next sweep of the still-failing session gives `hung_attempt_spent`; a second sender call starts no process and writes nothing.
- **Verifier:** No `reported_at` remains in the plan; Tasks 7 and 8 name `spent_at`, the two outcomes and the reader test.
- **Linked finding(s):** M-04
- **Priority:** P0

### Recommendation R-005: Count the attempt limit per session, renewed only by a real reply

- **File:** the plan, Constraints (line 26), Task 2 (line 56), Task 5 (line 116), Task 7 (lines 152, 157)
- **Change:** Task 2 adds to `TranscriptTail` the field `last_real_reply_at` (timestamp of the newest assistant record whose `message.model` is not `<synthetic>`, None when the tail holds none), filled in the same pass. In the Constraints, an incident is the stretch of one session, from one reply to the next, in which a run of retries was marked; it is named by the session id, and a new incident begins only after a reply newer than the last attempt. `incidents.py` keys the record by session id, and its one locked call starts an attempt only when the session has no stored attempt or `last_real_reply_at` is later than the stored `spent_at`; a tail with no reply in it (None) never renews. The Task 5 block and the Task 7 test at line 157 then say the same thing.
- **Verifier:** Line 26, the Task 5 block and the Task 7 test use the same definition; Task 2 names the field and a test for it.
- **Linked finding(s):** M-05
- **Priority:** P0

### Recommendation R-006: Refuse on a declared wait, a sleeping worker and a frozen plan, and refuse when unknown

- **File:** the plan, Task 5 (line 116), Task 7 (lines 152, 158), Task 8 (line 176)
- **Change:** Add three items to the conjunction of the Task 5 block and three named refusals with tests to Task 7. Frozen plan: the row's `policy` is `frozen` (`POLICY_FROZEN`, `src/superclaude/cli/sweep/classify.py:114`). Declared wait and sleeping worker: no program can read these today (the declared window is kept in the coordinator's own heartbeat record, `src/superclaude/core/WORKER-CONTRACT.md:150-152`), so `eligibility.py` takes a caller-supplied value `declared_wait` of `none`, `active` or `unknown`, and `active` and `unknown` both refuse. The coordinator-session entry point of Task 8 has a required option `--declared-wait none|active` that the coordinator fills from its heartbeat record. The engine-job entry point has no source and passes `unknown` for worker rows, so it only records `would send` for them; under the engine-job answer the executor reports this to the coordinator as an open point before Task 8 is built.
- **Verifier:** Task 5 lists the three items; Task 7 has one refusal test each, including `unknown`; Task 8 names the option.
- **Linked finding(s):** M-06
- **Priority:** P0

### Recommendation R-007: Run the eligibility check again before every send

- **File:** the plan, Task 7 (line 152) and Task 8 (lines 174, 180)
- **Change:** `eligibility.py` takes a `stage` value. Stage `first` (before the first Escape) checks everything. Stage `after_escape` (before the second Escape and before the resume prompt) checks everything except the hung test on the log and the "already spent" item, because the sender's own Escape changes both: the pairing of the handle, the declared wait and frozen items, the open ask, helper activity, the person-started rule and the terminal state (`busy` for a second Escape, `empty_prompt` for the prompt). The sender runs it before each of its three sends. Task 8 gains a test in which each of those conditions changes between two sends and nothing further is sent.
- **Verifier:** The sender order names three checks; the acceptance list names the between-sends test.
- **Linked finding(s):** M-07
- **Priority:** P0

### Recommendation R-008: Build the listed-session exception that the live run relies on

- **File:** the plan, Task 5 (line 116), Task 7 (lines 152, 158), Task 9 (lines 194, 196)
- **Change:** State the exception in the Task 5 block: a session whose id is listed in the switch file is covered whatever the person-started answer is, and only that session. `eligibility.py` takes the listed ids and skips the person-started refusal for a listed id only; Task 7 tests a listed id with unknown `person_started` (eligible) and an unlisted one (refused). The gate of Task 9 adds that the owner's go for the one run must say the listed session may be acted on; without those words Task 9 is `not run`.
- **Verifier:** The exception appears in Tasks 5, 7 and 9 with the two tests.
- **Linked finding(s):** M-08
- **Priority:** P0

### Recommendation R-009: Accept only a busy screen before the first Escape

- **File:** the plan, Task 6 (lines 135, 137, 140), Task 7 (line 152), Task 8 (line 180)
- **Change:** At stage `first` the only accepted terminal state is `busy`; `empty_prompt` joins the refusals. In the Task 6 rules, typed text wins: a busy screen with text in the input box is `input_present`. Task 6 gains a seventh sample (busy in a retry with text typed and not submitted) and its expected value; Task 8 gains a test that an `empty_prompt` first read sends nothing.
- **Verifier:** Task 6 lists seven samples and the priority rule; Tasks 7 and 8 name the idle refusal.
- **Linked finding(s):** M-09
- **Priority:** P0

### Recommendation R-010: Give the test gateway a way to produce the two dialogs

- **File:** the plan, Task 1 (lines 36, 43) and Task 6 (line 135)
- **Change:** The Task 1 gateway gains a fourth switchable behaviour, `tool_request`, that returns one fixed valid answer holding one tool call: a shell command that needs permission (for the permission prompt) or the question tool (for the question dialog), chosen by a word in the control file. The gateway unit test covers it. Task 6 says the session for the two dialog samples is started without any permission bypass and with the gateway in that behaviour.
- **Verifier:** Task 1 names the behaviour and its test; Task 6 names the setup for both samples.
- **Linked finding(s):** M-10
- **Priority:** P0

### Recommendation R-011: List helper logs in the workflow folders and count a failed listing

- **File:** the plan, Task 2 (lines 58, 63)
- **Change:** The candidates are the files `agent-*.jsonl` directly in `subagents/` and in each folder `subagents/workflows/<name>/` (one fixed level, no deeper search, never following a symlink), through a new listing function beside `_helper_logs`, whose existing callers stay unchanged. A listing that fails (returns None) lists the source `helper logs` as unscanned with the reason `listing failed`. Task 2 gains one test for a workflow folder and one for a failed listing.
- **Verifier:** Task 2 names both folders, the failed-listing rule and the two tests.
- **Linked finding(s):** M-16
- **Priority:** P0

### Recommendation R-012: Do not let a dead helper mark its parent

- **File:** the plan, Task 3 (lines 75, 77, 82)
- **Change:** A helper log counts toward `helper_hung` only when it meets the hung test of R-001 and the parent's own log holds no record newer than that helper's newest retry record. A parent that has written anything since has moved on, so the helper is dead or abandoned and is not marked. The plan states the limits: a helper that hangs in the background while its parent keeps working is not marked, and a second helper that hangs under a row already marked `helper_hung` causes no second wake, because the row is already flagged; the report section lists every hung helper log by file name. Task 3 gains test cases for a dead helper under a parent that moved on (`none`) and for two hung helpers (both listed in the report section).
- **Verifier:** Task 3 carries the parent rule, the two limits and the two cases.
- **Linked finding(s):** M-17
- **Priority:** P0
