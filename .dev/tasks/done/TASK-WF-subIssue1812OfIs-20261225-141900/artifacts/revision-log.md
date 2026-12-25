# Revision 2 log

- old package: TASK-WF-subIssue1812OfIs-20261225-141143
- new package: TASK-WF-subIssue1812OfIs-20261225-141900
- old plan sha256: 1f065187bd70ba23560546b58da57e0fc21c730993e09cd6c7b58a4ca8b70088
- review report: .dev/reflect/rereview-TASK-WF-subIssue1812OfIs-20261225-141143/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 4, "note": 1}
- route: medium

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired all four medium findings (R2:F4 to R2:F7) in the candidate plan. |
| NEXT | The team lead takes the candidate to the next review step. |

Candidate plan: `/tmp/sc-workflow-revise.bfi8fs0b/TASK-WF-subIssue1812OfIs-20261225-141900/TASK-WF-subIssue1812OfIs-20261225-141900.md`

I tried to send this result to `team-lead` with SendMessage, but the launch-level guard hook blocked it. I did not try another route, so this reply is the only copy.

| Finding | Bytes added | Bytes deleted | Where |
|---|---|---|---|
| R2:F4 | 295 | 0 | Task 5 old-record test, and the two old-record tests in Task 6 |
| R2:F5 | 175 | 0 | Task 8 list of stated limits |
| R2:F6 | 278 | 0 | Task 7 test of the background run, and its reason for failing before the change |
| R2:F7 | 524 | 0 | Tasks 3, 6 and 8 |
| Total | 1272 | 0 | |

I counted the bytes by hand from the inserted text and ran no tests. Task 5's resume test for a new record still does not say to remove a worker's files. The review report's correction says that test cannot pass without testing anything, so I left it. If every worker file is kept, the test will fail after the code change and whoever builds the plan will see it.

## Fix map

```fixmap-v1
{"id": "R2:F4", "action": "applied", "reason": "The three resume tests that could pass without testing anything now need real model names, one removed worker and a check that the transport builder was called, and the Task 5 old-record test keeps its outcome that passes today."}
{"id": "R2:F5", "action": "applied", "reason": "The pull request notes now say that the pool-size refusal points to environment model slots that are not read when the job's own names form the pool, and the message text itself is unchanged."}
{"id": "R2:F6", "action": "applied", "reason": "Task 7 now has a background-run test whose model names are all skipped ones, using the existing helper _refused_before_launch, with its own reason for failing before the change."}
{"id": "R2:F7", "action": "applied", "reason": "Tasks 3 and 6 now reword the three code documentation passages that become false, and Task 8 lists the two docs/swarm passages as a follow-up without editing them."}
```
