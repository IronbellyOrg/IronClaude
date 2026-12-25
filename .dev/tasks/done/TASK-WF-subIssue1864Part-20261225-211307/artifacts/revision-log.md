# Revision 2 log

- old package: TASK-WF-subIssue1864Part-20261225-210849
- new package: TASK-WF-subIssue1864Part-20261225-211307
- old plan sha256: e1999bfdcfb7d7dbdbe2e88ddf0face690033299f523d0a91d8d04be7b307e0d
- review report: .dev/reflect/rereview-subIssue1864-20261225211200/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 15, "note": 0}
- route: medium

## Fix map

# Fix map of the Medium pass (reviser output, 2026-12-25)

Reports: R1 = .dev/reflect/rereview-subIssue1864-20261225211200/REPORT.md; R2 = .dev/reflect/pre-subIssue1864-20261225191500/medium-findings-block.md

Bytes added / deleted per finding, as the reviser reported them (counted by hand): R1:F1 9 / 6; R2:M3 0 / 0; R2:M4 404 / 410; R2:M5 478 / 4; R2:M6 62 / 20; R2:M7 377 / 91; R2:M8 296 / 120; R2:M9 0 / 0.

```fixmap-v1
{"id": "R1:F1", "action": "applied", "reason": "In the Task 4 failing-case criterion, 'words of 3 or 4 characters' is now 'words of exactly 4 characters'."}
{"id": "R2:M3", "action": "rejected", "reason": "declined R2:M3: anchor text no longer in the copy."}
{"id": "R2:M4", "action": "applied", "reason": "The single-gh-command test moved from the Task 4 criteria to the Task 1 criteria, now requiring a whole quoted string, and the matching words were dropped from the Task 4 title."}
{"id": "R2:M5", "action": "applied", "reason": "Task 2 now defines OUT_DIR as the default of main, creates missing parent folders, and tests the default and two-level temporary folders."}
{"id": "R2:M6", "action": "applied", "reason": "The first Task 3 criterion now says the issue body holds only the file name of the cited path, not the full path."}
{"id": "R2:M7", "action": "applied", "reason": "The write_snapshot bullet now writes snapshot.json last and covers a retry, and a new Task 2 criterion checks that a failed write leaves no snapshot.json."}
{"id": "R2:M8", "action": "applied", "reason": "The write_snapshot and main bullets now refuse an existing folder, main doing so before calling run, and the Task 2 criteria check the folder name in the error and a single runner call."}
{"id": "R2:M9", "action": "rejected", "reason": "declined R2:M9: the report puts this finding off and proposes no plan text."}
```
