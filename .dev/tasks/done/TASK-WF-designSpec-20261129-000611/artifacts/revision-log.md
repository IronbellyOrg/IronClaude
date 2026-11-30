# Revision 1 log

- old package: TASK-WF-designSpec-20261128-225701
- new package: TASK-WF-designSpec-20261129-000611
- old plan sha256: c622227aa40a71f51bb525396fd126d71b275605678a5cffd69e9d3e5503bda0
- review report: .dev/reflect/pre-designSpec-20261128230719/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 6, "note": 4}

## Fix map

# Fix map (reviser output, cycle 1)

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Task 18 now orders the independent review of findings.md, its fixes, the re-run of the section 7 checks and then saving verification.txt, with independent-review.md existing before Task 19."}
{"id": "M2", "action": "applied", "reason": "Task 17 copies .dev/issues-only lines into a committed work file as UNVERIFIED, Task 18 constrains evidence-index paths, and Task 19 checks them with git ls-tree at the findings commit."}
{"id": "OWNER-1", "action": "applied", "reason": "OQ-5 is recorded as closed by Clay's answer with no one asked for the files, the archive-folder gap is stated in Task 18's evidence limits, and no other stop-and-wait instruction needed narrowing."}
```

OWNER-1 is not a review finding: it applies Clay's answer on OQ-5 (29 Nov 2026) and is outside the blocking-finding rule; disclosed in the run report.
Bytes (hand count by the reviser, approximate): M1 +720, M2 +699, OWNER-1 +325 -14.
