# Revision 3 log

- old package: TASK-WF-subIssue1855Part-20261225-155010
- new package: TASK-WF-subIssue1855Part-20261225-155530
- old plan sha256: ee6d7f537714f54f17f43edc53aa7068a569338a6163886dfca40e4087785bd7
- review report: .dev/reflect/rereview-TASK-WF-subIssue1855Part-20261225-155010/review-3.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 4, "note": 0}
- route: medium

## Fix map

pass_kind: medium

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| R2:N2 | 99 | 16 |

```fixmap-v1
R2:N2 applied: The reader case file's first line now marks only Blocks 2 to 6 as data, so the labelling rules in Block 7 are no longer covered by it, and the plan is told to record that this narrows the copied design wording.
```
