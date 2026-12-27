persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6
model_observed: "claude-gw-tier1b[1m] (reviewer self-report)"

# Reviewer 1 (analyzer): pre-execution review of the plan for issue 716

One defect blocks. Task 5 makes the user guide keep a false statement about one of the coordinator skill's steps.

**F1, blocking: the guide must keep calling a built step a placeholder.** "Watch the worker" (step 5 of the coordinator skill) is built.
- `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:15` says "Waves 0, 5 and 9 are built". `refs/watch.md:1-12` in the same folder has a full body.
- The plan's own list of seven placeholder files (plan line 20) leaves `watch` out.
- The guide paragraph (`docs/user-guide/commands.md:559`) wrongly lists `watch` as a placeholder. Plan line 111 says to keep that list, and line 114 makes "the seven placeholder step files plus `watch`" a pass condition.
- A builder who follows this ships a user document that is wrong. "Only Wave 0 is built" (lines 48 and 555 of the guide) is also out of date, and Task 5 forbids touching it.
- Fix: drop `watch` from the list, say which steps are built, and allow lines 48 and 555 to be corrected.

**Non-blocking weaknesses**
- **F2:** Task 2 writes into the result-block reference (`refs/return-contract.md`) that no Run id field will ever be added, and gives issue 786 as the reason. The recorded ruling (`.dev/decisions/issue-716.jsonl:4`) says only "no stored Run id". The spec (line 72) lists the Run id in the printed result, and printing it is not storing it.
- **F3:** Task 3 tells the coordinator to probe "the worker's own proxy port" but names no place to find that port. `WORKER-CONTRACT.md` has no proxy port anywhere; its only proxy mentions (lines 235 and 239) are about failure counts.
- **F4:** The test option in Task 3 pins only the new rule's opening words. Deleting the screen read or the refused-connection clause later would still pass.
- **F5:** Task 2's startup step lists the project's Runs only when none is bound. The worker rules (line 105) say to run both `run-current` and `run-list` before any worker start. The outcome is the same when a Run is bound.
- **F6:** Task 1 has the rows for three dropped items name Task 4 as handling them (line 37), while line 44 says no dropped item is marked as work to do.

**Checked and found consistent**
- The counts 15, 2, 9 and 1 match the accuracy check and add up to 27, and every spec item is covered by some task.
- The new skill section does not break the startup-order test or the allowed-command test as written. The command table goes from 3 rows to 6, under the limit of 12.
- Removing the report-entry template matches the file count (14 to 13) and the test edits listed. The result-block tests do not depend on the rewritten lines.
- Task 4 depends on Task 2, so their two edits to the result-block reference do not collide.

**Not checked:** I ran no tests (read-only), did not read issue 786 on GitHub, and did not read the whole of the worker-rules test file.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 5 requires the user guide to keep listing `watch` as a placeholder step, but that step is built (SKILL.md line 15, refs/watch.md), so passing the check ships a false statement.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md","line_start":111,"line_end":115,"quote":"still names the seven placeholder step files plus `watch`"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md","line_start":20,"line_end":20}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 2 records that no Run id field is added to the result block, citing issue 786, whose recorded ruling only says no stored Run id; the spec lists Run id in the printed result.","refs":["REQ-716003","REQ-716005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md","line_start":54,"line_end":54,"quote":"no Run id field is added, because the Run id is always read from Orca (issue 786)"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md","line_start":72,"line_end":72}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3's new rule tells the coordinator to probe the worker's proxy port but names no source for that port, and the worker rules define none, so the rule cannot be followed without guessing.","refs":["REQ-716012"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md","line_start":74,"line_end":74,"quote":"the coordinator probes the worker's own proxy port, read-only"}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 allows a test that pins only the new bullet's opening words, so dropping the screen-read or refused-connection clause would still pass.","refs":["REQ-716012"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md","line_start":74,"line_end":74,"quote":"put the bullet's opening words into the `liveness-acks` phrase list"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md","line_start":79,"line_end":79}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 2's step runs run-list only when no Run is bound, while the worker rules (line 105) say to run run-current and run-list before any task-create or worker-start.","refs":["REQ-716005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md","line_start":54,"line_end":54,"quote":"when none is bound, run `orca orchestration run-list`"}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 1 has rows for dropped items C14, C16 and C17 name Task 4 as handling them, while its acceptance line says no dropped item is marked as work to do.","refs":["REQ-716014","REQ-716016","REQ-716017"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md","line_start":37,"line_end":37},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md","line_start":44,"line_end":44}]}
```
reviewer_model_self_report: claude-gw-tier1b[1m]

# Blind calibration (confidence-calibrator, class opus, self-report claude-gw-tier1a[1m]; card was its only input)
calibration:
  calibrated_confidence: 0.81
  dimensions: {"citation": 0.84, "coverage": 0.78, "deviation_clarity": 0.86, "risk": 0.8, "actionability": 0.74}
  per_finding: {"F1": 0.9, "F2": 0.68, "F3": 0.8, "F4": 0.78, "F5": 0.62, "F6": 0.6}
