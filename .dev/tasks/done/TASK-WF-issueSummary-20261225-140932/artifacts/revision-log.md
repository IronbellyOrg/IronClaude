# Revision 2 log

- old package: TASK-WF-issueSummary-20261225-140429
- new package: TASK-WF-issueSummary-20261225-140932
- old plan sha256: 8a08b7dddbd01184d5814107b9e296a9f73f3b4e78d5c09864c1fed4f729b11f
- review report: .dev/reflect/rereview-issueSummary-20261225-140429/review-2.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 4, "note": 1}
- route: medium

## Fix map

# Fix map: Medium pass (pass_kind: medium)

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| R2:M2 | 47 | 0 |
| R2:M3 | 210 | 0 |
| R2:M4 | 125 | 0 |
| R2:M5 | 110 | 0 |

Byte counts are the reviser's own hand count, not measured.

```fixmap-v1
R2:M2 applied The note-file check in Task 3 now also requires the completion report to say the real claim run has not been observed.
R2:M3 applied The note file must now say a later run counts only with an allowed read in the log followed by finished pieces, and how the coordinator is to start the estimator with a placeholder.
R2:M4 applied Task 3 now says it only partly covers the requirement, at script level, and that the pull request body uses `Refs`, not `Fixes`, while the real run is unobserved.
R2:M5 applied The plan's constraints now require `make lint` and a formatting check of the changed test files after adding test code.
```
