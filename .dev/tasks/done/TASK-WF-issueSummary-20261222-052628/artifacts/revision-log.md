# Revision 1 log

- old package: TASK-WF-issueSummary-20261222-051733
- new package: TASK-WF-issueSummary-20261222-052628
- old plan sha256: 7528897e2aebecd191414cd6024abb0326cd7977ec7cd904729a6d923c22924f
- review report: .dev/reflect/pre-issueSummary-20261222052013/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 2}
- route: medium

## Fix map

```fixmap-v1
R1:F1 applied: Task 4's third acceptance bullet now also requires `uv run pytest` to pass, or to fail identically on a clean copy of `origin/integration`.
R1:F2 applied: the fail-before check now exports the whole `origin/integration` tree to a temporary directory, copies the two edited test files over it and runs the new tests there, and keeps only the summary lines in `artifacts/`.
R1:F3 applied: Constraints gained one bullet naming the two stale docs as follow-up work for the pull request description, not edited here.
```
