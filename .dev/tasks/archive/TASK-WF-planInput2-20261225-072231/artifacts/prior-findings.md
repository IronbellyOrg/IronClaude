```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.72
citations_total: 49
citations_revalidated: 49
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the first review, made before anything is built, of the replacement plan for issue 1264 (a read-only check that notices agent sessions stuck repeating a failed model request and reports them; nothing in this plan presses a key in any session). Two independent reviewers read the plan and the code, a debate merged their reviews, and a last step re-read every cited line. The verdict on the plan is FAIL: 2 findings block it.

What each answer does: No answer needed. The 2 blocking findings are repaired on a copy of the plan, the copy replaces the plan, and the changed parts are reviewed again; then the 3 Medium findings get one repair pass and one final review.

Risks: built as written, the plan records 34 false alarms that do not exist (a counting script cut long lines), and it promises the coordinator a wake for every stuck session when the unchanged watcher gives that wake only in some cases. The run status is partial because the two reviewers agreed on only 7 of 10 debated points (0.70, bar 0.80) and the grade of the second blocking finding was disputed. The corrected count comes from one read-only rerun on one machine; the helper-log count was not rerun. No test and no live capture was run by this review.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Check every session (coordinators, workers and subagents) every 5 to 10 minutes for a hung API wait or retry." | `.dev/tasks/to-do/TASK-WF-planInput2-20261225-063203/source.md:23` | Task 1 (ratio 0.62); quote verified |
| INF-002 | "On positive evidence, press Escape once or twice, send a resume prompt, cap the attempts per incident and report when the cap is reached." | `.dev/tasks/to-do/TASK-WF-planInput2-20261225-063203/source.md:23` | no task matched (ratio 0.33); quote verified |
| INF-003 | "Read-only; must stay so" | `.dev/tasks/to-do/TASK-WF-planInput2-20261225-063203/source.md:34` | Task 3 (ratio 1.00); quote verified |
| INF-004 | "A log is hung when the run holds at least 2 records, every record of the run follows the one before by at most 420 seconds" | `.dev/tasks/to-do/TASK-WF-planInput2-20261225-063203/source.md:130` | Task 3 (ratio 1.00); quote verified |
| INF-005 | "No sender, no Escape, no resume prompt, no change to the worker contract, the coordinator skill or the coordinator command, no engine job." | `.dev/tasks/to-do/TASK-WF-planInput2-20261225-063203/source.md:131` | Task 4 (ratio 0.67); quote verified |
| INF-006 | "The report section must say, in plain words, what the count found: that 4 of 9 marked loops recovered by themselves" | `.dev/tasks/to-do/TASK-WF-planInput2-20261225-063203/source.md:133` | Task 3 (ratio 0.80); quote verified |
| INF-007 | "Task 1 of the replaced plan is already built and is carried over, not rebuilt" | `.dev/tasks/to-do/TASK-WF-planInput2-20261225-063203/source.md:134` | Task 1 (ratio 0.78); quote verified |
| INF-008 | "Tests of the new rule parse the real captures" | `.dev/tasks/to-do/TASK-WF-planInput2-20261225-063203/source.md:135` | Task 3 (ratio 0.67); quote verified |
| INF-009 | "The pull request therefore refers to the issue and does not close it." | `.dev/tasks/to-do/TASK-WF-planInput2-20261225-063203/source.md:136` | Task 5 (ratio 0.86); quote verified |

All nine rows survived the evidence check (each quote is at its cited line), so no coverage number was recomputed. Coverage of the seven numbered requirements is 100% by task assignment; over the union with the nine inferred rows it is 94% (unmatched: INF-002). The unmatched row describes the sender (Escape, resume prompt, attempt cap), which the spec orders not to be built in this plan (`source.md:131`, `source.md:136`), so it is not missing work. The 100% counts requirement references, not delivery: the sender, the rule exception and the supervised live run stay open by instruction, and the plan says so.

## How this review was made

- Reviewed plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-063203/TASK-WF-planInput2-20261225-063203.md` (sha256 `ce5d2fdd01e5c9eb14509713389f44e189184576a5e7789dd1cf6b3d09ce3ec2`) against `source.md` in the same folder (sha256 `c6fcaccd6cb632360c21c4f6573cba2693f10b7c24fca5c495794b0ca8e284f0`). The input files did not change during the review (tree hash `4cf1852e...7706d0`, 33 files, rechecked before this report).
- Tier 2 by rule 4. Reviewer 1 (analyzer) ran on claude-sonnet-5-6 and found 5 defects (verdict FAIL). Reviewer 2 (qa) was pinned to claude-haiku-5-5 but its transcript shows gpt-6.1-sol served it; it found none (verdict PASS). The mismatch is recorded in `panel/notes.md`.
- Blind calibration of the two cards: 0.81 and 0.72. The lower value is reported as the confidence.
- Merge: structured debate (two rounds, a search for untested assumptions, scoring by a separate judge on claude-opus-5-6). Both advocates ended on FAIL. They agreed on 7 of 10 debated points (0.70, under the bar of 0.80), so the debate ended as partial. Base card: reviewer 1. Artifacts: `adversarial/adversarial/`, merged review `adversarial/merged-review.md`.
- A read-only recount settled the first blocking finding: `artifacts/f3-recount.py` ran the plan's count script as written and again reading whole lines (output `artifacts/f3-recount.txt`, 1123 session logs).
- Evidence check (claude-sonnet-5-6): 49 citations re-read (40 in the findings, 9 inferred rows), none dropped; 4 findings confirmed, 2 narrowed (M-02, M-05), none refuted. Its record: `raw/evidence-validator.md`. The narrowed wording is the wording used below.
- Grades: 2 blocking (M-01, M-02), 0 with a HIGH or CRITICAL label, 3 Medium (M-03, M-04, M-05), 1 Note (M-06).

## Verdict

**FAIL.** 6 findings: 2 blocking, 3 Medium, 1 Note. A blocking finding must be fixed before the plan is carried out.

Terms used below: "plan" is the reviewed plan file and "spec" is `source.md` beside it; `plan:24` means line 24 of the plan. Paths starting with `src/`, `tests/` or `.dev/` are under `/home/coder/workspaces/worktrees/IronClaude/issue-1264/`. The sweep is the read-only pass that classifies sessions; a row is one session's line in its report. The watcher is the timed job that wakes the coordinator (the session that manages the workers) when a row changes. The mark is the value on a row that says the session, or one of its helpers, is stuck in repeated requests.

## Findings

| Id | Grade | Title | Plan tasks | Sources | Evidence check |
|---|---|---|---|---|---|
| M-01 | Blocking (Decision) | The plan pins 34 false marks that the count script only reports because it cuts long lines | Task 1, Task 3 | reviewer-1:F3, probe INV-001, INV-009 | confirmed |
| M-02 | Blocking (Decision) | The Goal promises one wake per incident for every fully read row, but the unedited watcher does not give it | Goal, Task 3, Task 4 | reviewer-1:F5, probe INV-003 | narrowed |
| M-03 | Medium | The mark is filled before the value it needs exists, and the row does not carry the request runs | Task 3 | reviewer-1:F1, probe INV-002 | confirmed |
| M-04 | Medium | The plan does not say where the moving count of unread helper logs goes, so an unchanged incident can publish again | Task 2, Task 3 | reviewer-1:F2, probe INV-008 | confirmed |
| M-05 | Medium | The printed limits leave out four cases in which a real hang is not marked or the mark comes and goes | Task 3 | probe INV-004 to INV-007 | narrowed |
| M-06 | Note | An existing test pins the exact compared fields and the plan does not say it is updated | Task 3 | reviewer-1:F4 | confirmed |

### M-01: The plan pins 34 false marks that the count script only reports because it cuts long lines

- **What is wrong**: the count script looks for the record type only in the first 3000 characters of a line (`.dev/tasks/archive/TASK-WF-issueSummary-20261225-040844/artifacts/false-mark-count.py:69-76`), so it drops long reply lines. Run as written it gives 43 marks under the plain rule, 34 of them ending in a user record; reading whole lines it gives 9 marks and none ends in a user record (`.dev/reflect/pre-issue1264-20261225063817/artifacts/f3-recount.txt:9-11`, `:30-32`). The plan says 34 false marks at `plan:24` and "32 of 34" at `plan:48`, `plan:41` requires the findings file to equal the old outputs, and `plan:34-36` copies the old script and outputs again. `plan:90` calls a test case "the false-mark shape of the count". The spec carries the same figures (`source.md:124`) and the copy order (`source.md:134`).
- **Why this grade**: Blocking (Decision). A builder who follows Task 1 as written records 34 false marks and passes its checks, and that is wrong because the same script gives 0 when it reads whole lines. Both advocates agreed.
- **What stands**: 9 marks and 0 false marks under the full rule, and 4 of 9 recovered by themselves. The detection rule is ordered by the spec (`source.md:130`) and stays.
- **Note from the evidence check**: `source.md:135` also uses the words "false-mark shape"; the repair does not need to change the spec, only to say what the plan's new figures replace.

### M-02: The Goal promises one wake per incident for every fully read row, but the unedited watcher does not give it

- **What is wrong**: the Goal (`plan:15`) says the coordinator is woken once per incident for every row the watcher reads in full, and `plan:106` has the builder write into the engine guide that a change is produced once when the mark appears. `plan:87` forbids editing `src/superclaude/cli/coord_watch/changes.py`. That code records without a wake every row of the first scan of a new state (`src/superclaude/cli/coord_watch/changes.py:233-241`), a worker row first seen already marked (`:377-381`) and a held row that is promoted (`:401-402`). A change also needs two scans at least 240 seconds apart that both show the mark (`:317-323`, `:430-439`); a mark that clears sooner is dropped (`:421-422`). Two of the nine real loops in the recount lasted 905 and 1136 seconds (`.dev/reflect/pre-issue1264-20261225063817/artifacts/f3-recount.txt:33-34`); with a mark that starts at 900 seconds they could not have reached a second scan. In the other direction, a worker row that is still hung after 45 minutes turns "live but silent" (`src/superclaude/cli/sweep/classify.py:429-446`) and wakes a second time.
- **Why this grade**: Blocking (Decision). A builder who follows the text builds a watcher that does not wake for such rows, and that is wrong because the Goal and the engine guide note promise it. The grade was disputed: the advocate of reviewer 1's card held Medium, because the case is rare and the spec asks only for silence on an unchanged incident. The judge ruled it blocking at 65% confidence. The verdict does not depend on it.
- **Narrowed by the evidence check**: the merged review's repair said "one wake when the mark appears on a row it already holds unmarked". That left out the two-scan condition above. The recommendation below carries it.

### M-03: The mark is filled before the value it needs exists, and the row does not carry the request runs

- **What is wrong**: `plan:81` fills the mark where the rows are built (`src/superclaude/cli/sweep/classify.py:1246` and `:1285`). The rule at `plan:83` needs `waiting_kind`, which first exists at `src/superclaude/cli/sweep/classify.py:1319` and is cleared for doubtful rows (`:632-640`, applied inside the loop at `:1318-1342`). The row type has no field for a request run (`src/superclaude/cli/sweep/models.py:332-369`), so neither a later fill nor the report has the counts and ages.
- **Why this grade**: Medium. The plan states the exclusion (`plan:83`) and its test (`plan:90`), so a wrong mark needs the guess that the builder ignores both. Both advocates agreed.

### M-04: The plan does not say where the moving count of unread helper logs goes, so an unchanged incident can publish again

- **What is wrong**: `plan:64` lists the unread helper logs "as unscanned with the count" and names no field. The quiet comparison reads the source name and the `unscanned` text (`src/superclaude/cli/sweep/contract.py:65-66`), so a count written there makes an unchanged incident publish new reports, against `source.md:51`. The test at `plan:93` does not vary the count. One row per session would make the number of rows a moving value as well.
- **Why this grade**: Medium. The words also allow the safe build that the code already uses elsewhere: the count in `coverage` and a fixed reason in `unscanned` (`src/superclaude/cli/sweep/probes.py:2583-2591`). Both advocates agreed.

### M-05: The printed limits leave out four cases in which a real hang is not marked or the mark comes and goes

- **What is wrong**: `plan:83` lists limits that the report must print, and four are missing. A client that retries more slowly than every 420 seconds is never marked (the rule of `source.md:130`). A session with one old unanswered question is never marked (`src/superclaude/cli/sweep/asks.py:121-125`). A settled worker that was resumed and hangs is never marked (`src/superclaude/cli/sweep/classify.py:437-443`). A helper's mark can clear and return when its parent writes any record, which can give extra wakes (`src/superclaude/cli/coord_watch/changes.py:317-323`).
- **Why this grade**: Medium. The rule itself is ordered by the spec or chosen by the plan, and no check rests on the missing lines. It comes from the search for untested assumptions alone and was not debated, so it is provisional.
- **Narrowed by the evidence check**: the extra wakes of the fourth case are possible but narrow (they need two scans 240 seconds apart inside one gap), so the wording is "can give". `tests/skills/api_retry_hang_harness.py:281-287` is only indirect support for the first case; whether any real client retries more than 420 seconds apart is unverified.

### M-06: An existing test pins the exact compared fields and the plan does not say it is updated

- **What is wrong**: `tests/coord_watch/test_observation.py:916-924` pins the exact list of compared fields without `retry`. `plan:91` says that the file gains cases, not that this list is updated.
- **Why this grade**: Note. It is a missing reminder; the full test run of `plan:26` shows the failure at once. Not repaired.

## Not checked

- The helper-log count was not rerun with whole lines; only the session-log count was.
- Whether any real client retries more than 420 seconds apart.
- The task matches and ratios of the inferred rows beyond the quotes.
- No test was run and no session was started by this review.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 49` = 0.00

## Recommendations

Every recommendation targets the plan file (a repaired copy, never an edit in place) and gives one concrete repair for one finding, so that a reviser who sees only the plan and this report can apply it. "Verifier" is what shows the change landed. M-06 is a Note and is not repaired. Plan line numbers are those of the reviewed plan.

### Recommendation R-001: Rebuild the count with whole lines and restate the figures from it

- **File:** the plan, Task 1 (lines 34 to 36, 41, 48), the Constraints figure at line 24 and the Task 3 case name at line 90
- **Change:** Change Task 1 so that it copies only the findings file, writes a corrected count script to `./artifacts/false-mark-count.py` that tests whole lines for reply, user and request records, reruns it once for session logs and once for helper logs and saves both new outputs in `./artifacts/`; restate lines 24, 41 and 48 and the findings file from those outputs, say that they replace the figures at source.md line 124, the copy order at source.md line 134 and the "32 of 34" wording of review finding F2.6, stop calling the case at line 90 the false-mark shape of the count, and keep the detection rule and the "4 of 9" sentence.
- **Verifier:** no "34" and no "32 of 34" remains as a stated result; Task 1 names the corrected script, its two reruns and what they replace; line 41 compares the findings file with the new outputs.
- **Linked finding(s):** M-01
- **Priority:** P0

### Recommendation R-002: Narrow the wake promise to what the unchanged watcher does

- **File:** the plan, Goal (line 15), Task 3 printed limits (line 83) and the engine guide note (line 106)
- **Change:** Keep `changes.py` unedited and narrow the Goal at line 15, the note at line 106 and the printed limits at line 83 to what the watcher does: one wake when the mark appears on a row the watcher already holds unmarked and is still there at a second scan at least 240 seconds later; no wake when the mark clears before that second scan; no wake of its own for a row that is already marked when it is first recorded (the first scan of a new watcher state, a worker row that joins already marked, a held row that is promoted); and one more wake when a worker row that is still hung turns live but silent after 45 minutes. Such rows still appear in the report section.
- **Verifier:** the Goal no longer says "once per incident for every row"; lines 83 and 106 carry the two-scan condition, the three silent cases and the second wake.
- **Linked finding(s):** M-02
- **Priority:** P0

### Recommendation R-003: Fill the mark after classification and carry the request runs on the row

- **File:** the plan, Task 3 (lines 81 to 85)
- **Change:** Say in Task 3 that the two row constructions copy the log's request run and its helper request runs onto the row, and that `retry` is set with `replace` in the loop after classify(), from the `waiting_kind` that classify() returned before the doubtful-row override clears it, with the runs used by the report text and never published in the JSON.
- **Verifier:** Task 3 names the fill point after classify() and the row fields for the runs.
- **Linked finding(s):** M-03
- **Priority:** P1

### Recommendation R-004: Put the unread helper-log count where the quiet comparison does not read it

- **File:** the plan, Task 2 (line 64) and Task 3 (line 93)
- **Change:** Say at line 64 that one `helper logs` row per scan carries the total count in `coverage` and a fixed reason without a number in `unscanned`, and let the test at line 93 change the number of unread helper logs between its two scans.
- **Verifier:** line 64 names both fields; the test at line 93 varies the count.
- **Linked finding(s):** M-04
- **Priority:** P1

### Recommendation R-005: Print the four missing limits

- **File:** the plan, Task 3 (line 83)
- **Change:** Add four sentences to the limits at line 83 that the report prints: a client that retries more than 420 seconds apart is not marked, a session with an open ask is not marked however old the ask is, a settled worker that was resumed is not marked, and a helper's mark can clear and return, and can give extra wakes, when its parent writes any record.
- **Verifier:** line 83 carries the four sentences.
- **Linked finding(s):** M-05
- **Priority:** P1
