# Revision 3 log

- old package: TASK-WF-issueSummary-20261225-040253
- new package: TASK-WF-issueSummary-20261225-040844
- old plan sha256: 46afa6324f82f43f9c21de9f176ec222f5b8c3a8a3a733aac38419a0119a54af
- review report: .dev/reflect/rereview-issue1264-4/review-4.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 8, "note": 1}
- route: medium

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired all eight medium-severity review findings in the revised copy of the plan. |
| NEXT | The lead session checks the copy. I have not graded it. |

The edited copy is `/tmp/sc-workflow-revise.0wdw7pwn/TASK-WF-issueSummary-20261225-040844/TASK-WF-issueSummary-20261225-040844.md`; I changed no other file. The message guard blocked my send to the lead session, so this reply is the only copy of the report.

Bytes added and deleted per finding, counted by hand from the edit text:

| Finding | What it was about | Added | Deleted |
|---|---|---|---|
| R1:P-01 | Report section for a used-up attempt with no retry numbers | 225 | 0 |
| R2:N-02 | Saved log may hold no retry run by the time it is captured | 244 | 0 |
| R2:N-03 | A slow reply in one block may trigger the stop rule | 124 | 0 |
| R2:N-04 | Unreadable worker contract could hide a frozen plan | 151 | 0 |
| R2:N-05 | Declared-wait value for sessions that are not workers | 182 | 74 |
| R2:N-06 | "Evidence changed" was not defined | 110 | 0 |
| R2:N-07 | Unknown limit on a healthy request was not passed to the owner | 211 | 34 |
| R2:N-08 | Reading only the end of a helper log can miss a hang | 138 | 0 |

No tests were run. The slow-reply and helper-log findings are settled by stating the limit in the plan, not by changing how anything behaves.

## Fix map

```fixmap-v1
{"id": "R1:P-01", "action": "applied", "reason": "Task 7 now says the report prints the attempt time and outcome for a used-up row with an empty retry run, and its test list has a report case for it."}
{"id": "R2:N-02", "action": "applied", "reason": "Task 1 now also saves the log at the first retry record, and the Task 2 capture check may use that copy."}
{"id": "R2:N-03", "action": "applied", "reason": "Task 1 now says the long gap is a possible result for a one-block reply and is reported to the coordinator, with the stop rule unchanged."}
{"id": "R2:N-04", "action": "applied", "reason": "The eligibility check now also refuses a row whose worker contract could not be read."}
{"id": "R2:N-05", "action": "applied", "reason": "The background job now passes none only for a row known to have no Orca worker record and unknown for every other row."}
{"id": "R2:N-06", "action": "applied", "reason": "Evidence changed is now defined as the fresh read no longer meeting the hung test, so further retries alone do not cause a refusal."}
{"id": "R2:N-07", "action": "applied", "reason": "The limit sentence now admits owner-named sessions can still be listed, and the runbook step and each request for the owner's go state the unknown healthy-request limit."}
{"id": "R2:N-08", "action": "applied", "reason": "Task 2 now states that a run longer than the 64 KiB read can go unmarked and that the report section says so."}
```
