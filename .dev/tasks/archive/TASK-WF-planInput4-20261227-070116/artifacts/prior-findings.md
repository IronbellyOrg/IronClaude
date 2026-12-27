# Outside review: the coordinator's reading of the 300 second plan

## In plain words

Background: the coordinator reviewed the plan with hash c50f3dab and did not approve it (message msg_ec2dbc72a1a2).
What each answer does: No answer needed.
Risks: without repair the sender would refuse to act on busy sessions, and could submit text a person typed.

- Reviewer: the coordinator (their verdict: FAIL, one blocking fault). Recorded here by the worker; the listing code was checked (src/superclaude/cli/sweep/probes.py lines 1520 to 1596).
- Plan: .dev/tasks/to-do/TASK-WF-planInput4-20261227-063810/TASK-WF-planInput4-20261227-063810.md
- Verdict: FAIL.

## Findings

| Id | Grade | Where | Finding |
|---|---|---|---|
| F1 | Blocking (Decision) | Plan line 111, line 120, and line 135 through them | `helpers_complete` is false when there are more than 20 helper logs, so line 135 never acts on such a session (a coordinator session had 61 in 6 hours). `_helper_run_logs` lists every log with its write time; only the content reading stops at 20 (`HELPER_RUN_LOGS`). Call the check incomplete only when the listing fails, and change the test at line 120 to match. |
| F2 | Blocking (Safety) | Plan line 167, its test at line 180, and the call count at line 197 | When the line and Enter are sent apart, only the log is read before Enter, so text a person typed into the box in between would be submitted. Read the display again before Enter and send no Enter unless the box holds exactly the fixed resume line (or send both in one command if Task 2 shows that works). The extra read is one more terminal call that Task 6 must count. The worker graded this Safety; the coordinator listed it beside their one blocking fault. |
| F3 | Note, repair requested by the coordinator | Plan lines 33 and 193 | They cite only the section "Revision: the job time budget", which still says 290. Name also "Revision 2: the budget is 300 seconds", which replaces the numbers. |
