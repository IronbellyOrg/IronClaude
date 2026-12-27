# Outside review: the call-time bar restated after the trial

## In plain words

Background: Task 2 ended blocked because some terminal calls took more than 2 seconds. A /sc:decide run (20261227T085757Z-1264-1576), relayed by the coordinator (message msg_9de6ff3a0fdb), picked a new bar.
What each answer does: No answer needed.
Risks: without the revision the plan still blocks the sender.

- Reviewer: the coordinator. Their words: "keep the 4 second limit and restate O6 as: no measured call over 4 seconds; record the measured times; a call that times out stops the step, counts as spent and is never retried. Make that a small plan revision, send me the path and hash, then continue with the two step way."
- Plan: .dev/tasks/to-do/TASK-WF-planInput4-20261227-071225/TASK-WF-planInput4-20261227-071225.md
- Measured times: .dev/tasks/to-do/TASK-WF-planInput4-20261227-071225/artifacts/t2-observations.md
- Verdict: FAIL.

## Findings

| Id | Grade | Where | Finding |
|---|---|---|---|
| F1 | Blocking (Decision) | Task 1 paragraph "Per-call time limit", Task 2 observation O6 and paragraph "Decide from the run", Task 5 step "resume" and its tests | The plan requires the longest measured call to be at most 2 s. New rule: no measured call of the forms the sender uses may be over 4 s; the measured times are recorded; a call that times out (read or send) stops the step, counts as spent and is never retried. The one-command way (line with Enter) took 8 to 10 s, so the sender uses the two-step way: text, display read, Enter. |
