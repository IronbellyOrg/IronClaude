```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.67
citations_dropped: 0
coverage_degraded: null
```

## In plain words

Background: This is the review of the second plan for the leftovers of issue 716 (the coordinator command and its skill), made before anything is built. Two reviewers on different models read the plan, their cards were debated and merged, and the quoted files and lines were read again.
What each answer does: No answer needed. The plan is repaired on a copy and the copy is reviewed again.
Risks: Built as it stands, one existing test would fail and one sentence would contradict the plan's own check. The review ran no tests.

Verdict: FAIL. The review found 7 findings: 2 blocking (M1, M2), 1 medium (M3), 4 notes (M4 to M7). Two further blocking items (D1, D2) were added after the review, because the open questions were decided on 2026-12-27.

Words used: "plan" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md`; "spec" is `source.md` in the same folder.

How the review ran: Tier 2. Reviewer 1 (analyzer, pinned to `claude-sonnet-5-6`), reviewer 2 (qa, pinned to `claude-haiku-5-5`; it described itself as a different model, so the two are not verified to be independent). Blind grades 0.30 and 0.75. The first debate agent stalled after round 1; a second one finished it, arguing both sides of the rebuttal itself, so its agreement figure (1.0) is weak evidence. Coverage: 27 of 27 listed requirements; 47 of 52 with inferred ones (0.9038).

## Blocking findings

| Id | Grade | What is wrong | Where |
|---|---|---|---|
| M1 | Blocking (Missing): | The plan takes the allowed-commands table from three rows to six, but `tests/skills/test_coordinator_decide_step.py` line 111 expects three, and lines 116 and 119 pin wording the plan rewrites. No task updates that test file, and Task 2 does not run it. | plan lines 68, 81 to 83, 145 |
| M2 | Blocking (Decision): | Task 2 rewrites only the first sentence of `refs/return-contract.md` line 34. The kept sentence "Do not add either one before those issues land." still makes the Run id field wait for issue 786. | plan lines 72, 82 |
| D1 | Blocking (Decision): | Decided 2026-12-27 (`.dev/decide/20261227T062024Z-716-owner-queue/result.json`, question q24, relayed in coordinator message msg_a8cab34d1b23): drop the `--take` option of `/sc:coordinator`. The plan must record it as dropped by that decision, not as unanswered (Constraints, Task 1 text and its acceptance lines). Build nothing for it. File no follow-up issue. | plan lines 22, 24, 40, 46 |
| D2 | Blocking (Decision): | Same decision: the coordinator specification stays in the worker rules file and the skill. The plan must record that as the answered home of the specification, not as an open question. File no follow-up issue. | plan lines 23, 24, 40, 46 |

## Medium findings (follow-up candidates)

| Id | Grade | What is wrong | Where |
|---|---|---|---|
| M3 | Medium: | `docs/user-guide/flags.md` line 323 and `docs/user-guide/orchestrator-mode.md` line 105 will still say only Wave 0 is built; Task 6 forbids changing them. | plan lines 179, 186 |

## Notes

| Id | Grade | What is wrong |
|---|---|---|
| M4 | Note: | The guide quotes "Wave 0 is built." but the command file reads "Wave 0 is built: it reads..."; Task 6's fallback covers it. |
| M5 | Note: | Task 2 does not say how a first start is told apart from a resume; always rebinding is safe. |
| M6 | Note: | Task 3 does not say how the coordinator reads the proxy port value from the worker process. |
| M7 | Note: | The review's own coverage table maps two rows to the wrong task. |

## Checked and found consistent

The skill file table goes from 14 rows to 13; the startup ordering test still holds with a `## Run rule step` section; line 3 of each placeholder file must keep "issue 716"; the generated copy of the deleted template exists, so removing it by hand is needed.

## Findings block

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Table goes to six rows but test_coordinator_decide_step.py:111 asserts three; no task edits that file or runs it in Task 2.","refs":["REQ-716005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md","line_start":81,"line_end":83}]}
{"id":"M2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The kept second sentence of return-contract.md line 34 still makes the Run id field wait for issue 786.","refs":["REQ-716005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md","line_start":72,"line_end":72}]}
{"id":"D1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Decided 2026-12-27: drop the --take option; the plan still records it as unanswered.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md","line_start":22,"line_end":24}]}
{"id":"D2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Decided 2026-12-27: the specification stays in the worker rules file and the skill; the plan still records the home as unanswered.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md","line_start":23,"line_end":24}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"flags.md:323 and orchestrator-mode.md:105 will still say only Wave 0 is built; Task 6 forbids changing them.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md","line_start":179,"line_end":179}],"anchor":"Change no other paragraph and no other document"}
{"id":"M4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Quoted command-file sentence is not word for word; fallback covers it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md","line_start":176,"line_end":176}]}
{"id":"M5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"First start and resume are not told apart.","refs":["REQ-716005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md","line_start":62,"line_end":63}]}
{"id":"M6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Proxy clause does not say how the port is read.","refs":["REQ-716012"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md","line_start":99,"line_end":99}]}
{"id":"M7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The review's coverage table maps two rows to the wrong task.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md","line_start":120,"line_end":120}]}
```
