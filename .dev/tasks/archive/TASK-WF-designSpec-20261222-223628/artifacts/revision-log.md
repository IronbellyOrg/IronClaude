# Revision 2 log

- old package: TASK-WF-designSpec-20261222-223220
- new package: TASK-WF-designSpec-20261222-223628
- old plan sha256: 874e12557d91cb4f9a45e26bc1945c2c4caf8dfc93a2425780bcd24d1fadd2a0
- review report: .dev/issues/1456/worker-spec/medium-pass-1/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 12, "note": 13}
- route: medium

## Fix map

```fixmap-v1
R1:R-03 applied: Task 1 golden test now includes a failed timeline-read case.
R1:R-04 applied: Task 6 adds the two Files-table rows; Task 12 keeps only the Wave 1c line.
R1:R-05 applied: the issue-body and issue-summary names moved to Task 11, with an append-block no-summary and no-unsafe-path clause.
R1:R-06 applied: Task 14 says the table carries the source section 5 names and that the test compares them with that list.
R1:R-07 applied: Task 2 applies the 100 cap and safe-path rule to deleted, and Task 6's validator covers deleted.
R1:R-08 applied: the claim is narrowed to the file-inventory test, with the mirror test red from Task 1 and green after Task 5.
R1:R-09 applied: the Task 11 bullet now checks the appended block's surviving files and tests, and claim wiring is left to Task 13.
R1:R-10 applied: brackets added to the command forms in Tasks 2 and 4, and a Form M-only fixture added to Task 2.
R1:R-11 applied: comment-page reads are added to read_failed, its fixtures and Task 3's repeat scan.
R1:R-12 applied: mode comes from the issue type read through read_issue, with an unknown fallback and a fixture.
R1:R-13 applied: surrounding whitespace is stripped, and fixtures cover a trailing newline, a comma and a full stop.
R1:R-14 applied: a Task 2 fixture covers changedFiles above the listed count giving files_truncated true.
```
