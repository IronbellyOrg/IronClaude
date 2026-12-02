# Revision 3 log

- old package: TASK-WF-foldDiffgate2-20261202-000149
- new package: TASK-WF-foldDiffgate2-20261202-000932
- old plan sha256: b4f962d37b86eee2e00c3b0b5ddd59ea81a72ed5236a5edee9cc7b625cd9af47
- review report: .dev/reflect/pre-foldDiffgate2-20261201230459/rereview-1/card.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 0, "note": 2}

## Fix map

## Fix map

Source: output of the `workflow-reviser` agent (reflect2-reviser-2), copied verbatim. Rename edits made afterwards by the coordinator on the same copy (not blocking findings, mechanical consequences of the new package id): the two occurrences of the previous package id in the plan text (Constraints locate command, Task 6 hand-off) and the Task 6 allow-list wording, which now names three archived predecessor packages.

```fixmap-v1
{"id": "NF-1", "action": "applied", "reason": "Assertion (b) now counts only the non-blank lines after the heading line, so the six listed lines stay exactly six."}
{"id": "NF-2", "action": "applied", "reason": "The gh pr view check moved into the owner's hand-off as step (5), using the branch name as the pull request argument, and the clause that could not run inside Task 6 is deleted from the acceptance bullet."}
```
