# Revision 2 log

- old package: TASK-WF-plan02StopGuardN-20261226-201309
- new package: TASK-WF-plan02StopGuardN-20261226-202000
- old plan sha256: 2ced2749be2489c08e756ac0ca4373e486389e30a3b38c5cd7d99906a8b2efbb
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/reflect/rereview-plan02StopGuardN-20261226-2/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 5, "note": 1}
- changed sections: Task 1, Task 2, Task 3
- route: medium

## Fix map

# Fix map of the Medium pass

Copied from the reviser's reply. Bytes added and deleted per id (hand-counted by the reviser, not measured): R1:F1 135 and 0; R2:M3 542 and 10; R2:M4 98 and 29; R2:M5 131 and 0; R2:M6 649 and 0.

## Fix map

```fixmap-v1
{"id": "R1:F1", "action": "applied", "reason": "Task 1 now requires the three-stop test to be written and run with the other tests that fail before the script changes, and Task 3 keeps its bullet and check."}
{"id": "R2:M3", "action": "applied", "reason": "Added the case where orca ends with status 124 and the case with only orca-ide exiting 3, added the page-marker and call checks to the slow case, and widened the failing-first list to every both-present block case."}
{"id": "R2:M4", "action": "applied", "reason": "The slow case now names a delay of about 0.3 s per page and requires at least two seconds of the budget to remain for orca-ide."}
{"id": "R2:M5", "action": "applied", "reason": "The row comparison now says orca-ide answers with no row for the handle and must have been called once in the closed-row case."}
{"id": "R2:M6", "action": "applied", "reason": "Both capture commands now give the output stand-in, the owner and the test command, with one sentence saying where to run them and what the stand-in means."}
```
