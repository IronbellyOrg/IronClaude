# Revision 1 log

- old package: TASK-WF-revisionRequest2-20261130-212206
- new package: TASK-WF-revisionRequest2-20261130-221020
- old plan sha256: 5c4d858534bee5ee915443ff7ca69cc91d36c4dd843357f54e2c98a967dd4c0d
- review report: .dev/reflect/pre-revisionRequest2-20261130212811/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 4, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id": "MC-01", "action": "applied", "reason": "Task 19 now writes the feed, rewrites the Task 17 end block by replacement, re-runs the one-to-one check over typed change records, and checks that every section whose hash changed since T16 is named by a feed record (end and summary exempted)."}
{"id": "MC-02", "action": "applied", "reason": "Task 19 now re-runs Task 18's summary, totals and slot check and Task 16's K-row agreement after any correction, then repeats the log check, before the final hash, and has an acceptance bullet for it."}
{"id": "MC-03", "action": "applied", "reason": "The read-only bullet says 'such as', lists the other commands the tasks use, names the two IronbellyGroup reads beside the IronbellyOrg rule, and Task 2 re-runs S-196 before S-197."}
```
