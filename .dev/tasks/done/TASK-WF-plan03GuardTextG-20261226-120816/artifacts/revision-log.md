# Revision 2 log

- old package: TASK-WF-plan03GuardTextG-20261226-120201
- new package: TASK-WF-plan03GuardTextG-20261226-120816
- old plan sha256: 3014a0b71acf4eb9039a78b7c5e552e60252df097a965dd8aa9de1c7259b5837
- review report: .dev/reflect/rereview-plan03GuardTextG-20261226-3/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 4, "note": 0}
- changed sections: Constraints, Task 6, Task 7
- route: medium

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired all four Medium findings (M2 to M5) in the plan copy. No other file was edited. This is not a PASS; the plan still needs its final review. |
| NEXT | Run the final review, and add the note below to the plan's approval request. |

Plan copy: `/tmp/sc-workflow-revise.grewzj33/TASK-WF-plan03GuardTextG-20261226-120816/TASK-WF-plan03GuardTextG-20261226-120816.md`

**For the approval request.** The M4 fix in the second review report (R2) also asks the approval request to tell the coordinator that two command forms hide a merge call in today's guard:
- a `gh` word that comes from a quoted variable value before the program;
- a `gh` word read inside quoted text after a `;`.

That is not plan text, so I did not add it. The plan's pull request notes already report both.

**Bytes, counted by hand from line lengths before and after (I have no shell):**

| Finding | Added | Deleted |
|---|---|---|
| R2:M2 | 537 | 0 |
| R2:M3 | 249 | 69 |
| R2:M4 | 1441 | 235 |
| R2:M5 | 192 | 0 |
| Total (net +2115) | 2419 | 304 |

**Not checked:** I ran no tests and did not run the guard. What today's guard allows or refuses comes from the review report's runs. The plan says that the changed guard's handling of the `timeout` command was worked out by reading the code, not run.

My attempt to send this to `team-lead` with SendMessage was blocked by the launch guard, which does not let this session message other agents. I did not try another route, so this reply is the only copy.

```fixmap-v1
R2:M2 | applied | A new acceptance check in Task 6 requires all nine newly refused commands to show as differences at all four permission levels (36 results), and the control merge command to get the merge message from both scripts.
R2:M3 | applied | Task 6 now says only inputs sent through the `_run` test helper are recorded, the summary states that the rest are not replayed, and inputs with a session id the guard would not accept are replayed with no launch record and counted separately.
R2:M4 | applied | The last Constraints bullet now lists the three missing forms and names which forms today's guard allows, the design document bullet carries the extra over-block, and the pull request notes item refers to those forms instead of counting four.
R2:M5 | applied | Task 7 and its acceptance check now identify the technical reference row by its content (versions 6 and 7, line 230) and say the row at line 208 stays as it is.
```
