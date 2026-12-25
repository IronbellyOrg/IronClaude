# Invariant probe: faults the debate did not raise

Paths are from the repo root. "plan" = `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-191125/TASK-WF-issueSummary-20261224-191125.md`; "cli" = `src/superclaude/cli`. "Local logs" = counts over 449 session logs from the last 14 days (no content quoted). No tests or Orca commands run.

| ID | category | assumption | status | severity | evidence |
|---|---|---|---|---|---|
| P1 | guard condition | The newest worker of an old Run has a finish time. A worker that exited without reporting has none, so its Run is never counted idle and every worker in it is still read: the time limit problem stays for abandoned Runs | UNADDRESSED | HIGH | plan:32 (needs both times; no time = not idle); tests/sweep/fixtures/captured-worker-show-running.json:27 (`completedAt` null while in progress); cli/sweep/probes.py:704. Whether a stopped worker has a finish time: not verified |
| P2 | collection boundary | A finished background job's notice is a user record. Often it is only a `queue-operation` record or a `queued_command` attachment. Reading user records only leaves jobs pending for good | UNADDRESSED | HIGH | plan:64 names no record type; cli/sweep/probes.py:1091-1107. Local logs: 1730 of 6831 shell jobs and 3303 of 7688 helpers have no notice in a user record; turn ends with nothing pending drop from 1805 to 579 |
| P3 | interaction | The proposed fix for a failed idle read (card 1, not settled in round 2) is harmless. It adds an unread worker-list source, and any one such source cancels the "this worker ended" proof for every row, so stopped workers can keep the watcher degraded | UNADDRESSED | MEDIUM | cli/coord_watch/observation.py:287-293 |
| P4 | other resume path | A scheduled wake always has its `ScheduleWakeup` or `CronCreate` call in the same log. A forked session kept a schedule with no such call | UNADDRESSED | LOW | plan:65. Local logs: 131 scheduled fires with no earlier call, all in 1 file |
| P5 | state variable | Every started job ends with a status notice. Team-member helpers never send one, so such a session is never shown early (fails safe) | UNADDRESSED | LOW | plan:64. Local logs: 801 such helpers in 47 files, none ended by a status notice or `TaskStop` |
| P6 | sufficiency | The idle rule's own Orca calls (worker list plus one worker detail per idle Run, one after another) fit the 90 s limit: about 8 s for 15 Runs at the measured 0.23 to 0.27 s per call | ADDRESSED | LOW | .dev/tasks/done/TASK-WF-findingsAndFixPr-20261214-233955/source.md:18; plan:32 |
| P7 | data assumption | Logs carry the `end_turn` stop reason and the pending-helper count the plan reads | ADDRESSED | LOW | Local logs: 11662 of 11664 turn-duration records follow an `end_turn` reply; 3673 carry `pendingBackgroundAgentCount` |
| P8 | wiring | The new kept-Runs list reaches the reader on both the command and the background-engine path | ADDRESSED | LOW | cli/sweep/module.py:62 and :281-282; cli/sweep/commands.py:606-616; plan:37 |
| P9 | sufficiency | Counting stopped as ended is enough for the watcher, given a worker list read with no gap (see P3) | ADDRESSED | LOW | cli/coord_watch/observation.py:287-299 and :374-383 |

## Plan fixes for the unaddressed items

- P1: date an idle Run by the later of whichever of `dispatchedAt` and `completedAt` exists on its newest worker (live rows are kept anyway), and make the 15-Run test include Runs whose newest worker exited with no `completedAt`.
- P2: in Task 3, read notices from user message text, `attachment.prompt` of `queued_command` attachments and `queue-operation` content, with one test per form.
- P3: do not add an `orca worker-list` gap row on a failed idle read; treat the Run as not idle (the plan's rule), and give the `orca idle Runs` row no `unscanned` reason.
- P4: also claim no ended turn when the log holds a `system` record with subtype `scheduled_task_fire`.
- P5: name it in the Task 3 `shortcut:` comment: a session that started team-member helpers is never shown early.
