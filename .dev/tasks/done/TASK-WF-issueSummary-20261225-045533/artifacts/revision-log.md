# Revision 2 log

- old package: TASK-WF-issueSummary-20261225-044251
- new package: TASK-WF-issueSummary-20261225-045533
- old plan sha256: cb73b3e1a3b8379d4f51f1d9ca4678db8fcac8667bf30d14d0cfbe40d8394086
- review report: .dev/reflect/pre-issue-1740-20261225041456/re-reviews/review-2.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 1}
- route: medium

## Fix map

# Fix map (Medium pass)

Reviser: workflow-reviser agent. Hand-counted bytes: F1 554 added, 327 deleted; M3 242 added, 18 deleted; M7 100 added, 0 deleted.

Coordinator measurement used for F1 (this checkout, 2026-12-25, read-only, HEAD and refs/remotes/origin/integration, no match in each run, single runs on a busy machine): `-a -i` with 150 checksums 84.8 s; `-a` without `-i` 4.6 s for 150 and 4.7 s for 1000; `-a` without `-i` and 1000 checksums in both letter cases 6.1 s.

## Fix map

```fixmap-v1
{"id": "R1:F1", "action": "applied", "reason": "The speed decision, Task 1's permitted command, input rule and refusal criterion, Task 2's search step and Task 6's user guide sentence now drop `-i`, send both letter cases and quote the 4.6 s, 4.7 s and 6.1 s figures."}
{"id": "R2:M3", "action": "applied", "reason": "Task 4's unchanged-output criterion is narrowed to a check with no named file, `problem` or `unread`, and a warning test criterion follows it."}
{"id": "R2:M7", "action": "applied", "reason": "Task 2's search step now gives a `problem` text for exit code 0 with a line that does not parse or a checksum that was not asked for."}
```
