# Revision 2 log

- old package: TASK-WF-subIssue1811OfIs-20261225-100805
- new package: TASK-WF-subIssue1811OfIs-20261225-101352
- old plan sha256: 88905c34fe061f83f7a215a22b5c8abdcfdfcf0b6f046f8dbf864da13b66b20c
- review report: .dev/reflect/rereview-TASK-WF-subIssue1811OfIs-20261225-100805/rereview-1.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 2, "note": 0}
- route: medium

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired the two medium findings (R2:F5 and R2:F7) in the candidate plan. |
| NEXT | None for this repair pass. |

Candidate: `/tmp/sc-workflow-revise.rpxfu1g2/TASK-WF-subIssue1811OfIs-20261225-101352/TASK-WF-subIssue1811OfIs-20261225-101352.md`

| Finding | Change | Bytes added | Bytes deleted |
|---|---|---|---|
| R2:F5 (the test for a staged custom-prompt job could pass even if the check wrote into the job) | Task 4 now requires the job's prompt fields to be empty or different from the prompt folder's text. | 76 | 0 |
| R2:F7 (the pull request notes did not point to the test logs) | Task 5 now adds one line naming the saved failing and passing logs. | 86 | 0 |

I ran no tests and did not grade the result. The byte counts are counted by hand from the inserted text. Task 5's acceptance check still asks only for the three required sentences, not the new log line, because the finding did not ask to change that check.

## Fix map

```fixmap-v1
{"id": "R2:F5", "action": "applied", "reason": "The Task 4 bullet for a passing `custom` lens job now says its prompt fields are empty or differ from the prompt folder's text."}
{"id": "R2:F7", "action": "applied", "reason": "The Task 5 paragraph on `./artifacts/pr-notes.md` now asks for one line naming the saved failing and passing logs."}
```
