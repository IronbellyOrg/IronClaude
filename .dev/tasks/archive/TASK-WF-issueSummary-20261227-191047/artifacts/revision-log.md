# Revision 2 log

- old package: TASK-WF-issueSummary-20261227-190556
- new package: TASK-WF-issueSummary-20261227-191047
- old plan sha256: 68f4b1ce56eacec2acaa1b305a6c6e93d569abdd006337bd76a3a2041e3c2899
- review report: .dev/reflect/pre-iterationPart3-20261227190100/coordinator-change.md
- finding_counts: {"blocking": 4, "label_high": 4, "medium": 2, "note": 0}
- changed sections: Task 6

## Fix map

## Fix map

```fixmap-v1
{"id":"K1","action":"applied","reason":"Task 6 clears from wave 1 before carryover.tsv is written, with a test."}
{"id":"K2","action":"applied","reason":"Task 6 clears from wave 1 before ongoing.tsv is written, with tests."}
{"id":"K3","action":"applied","reason":"Task 6 unfinishes between the ruling checks and the append, with tests."}
{"id":"K4","action":"applied","reason":"Task 6 clears from wave 4 before apply links writes, with a test."}
{"id":"K5","action":"applied","reason":"Task 6 says read_files skips .tmp files."}
{"id":"K6","action":"applied","reason":"Task 6 holds the lock until the record.md line is written."}
```
