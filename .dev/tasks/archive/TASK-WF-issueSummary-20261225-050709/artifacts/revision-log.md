# Revision 2 log

- old package: TASK-WF-issueSummary-20261225-045923
- new package: TASK-WF-issueSummary-20261225-050709
- old plan sha256: ab18ada85ddf872156f163cb44ca2b892b2a58564292a1b9b98b26b0c99f8c02
- review report: .dev/reflect/pre-TASK-WF-issueSummary-20261225-045923/rereview.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 11, "note": 1}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:F1", "action": "applied", "reason": "The compare-commit sentence now applies only to the changed-path step, the committed-copy read keeps the latest .dev commit, and the delete test is pinned after the recorded commit."}
{"id": "R1:F2", "action": "applied", "reason": "Task 9 now compares file content with the merge base when it holds .dev as a plain folder, with one acceptance check."}
{"id": "R1:F3", "action": "applied", "reason": "Task 7 now also observes orca worktree rm after the .dev checkout has been removed."}
{"id": "R2:M9", "action": "applied", "reason": "Deleted the false merged-pull-request reason and the pass condition that could not fail."}
{"id": "R2:M10", "action": "applied", "reason": "Task 15 now compares tracked and pushed files before tracking stops and halts on an unexplained difference."}
{"id": "R2:M11", "action": "applied", "reason": "Task 8 names the branch that counts for Decide results, and the staging-rule question names the worker branch and who pushes it."}
{"id": "R2:M12", "action": "applied", "reason": "Task 13 now searches product code for .dev git queries and writes, fixes wrong ones and covers the issue launcher."}
{"id": "R2:M13", "action": "applied", "reason": "Task 3 now names the archive folder and reads the finish date from git, with a test."}
{"id": "R2:M14", "action": "applied", "reason": "Task 14 now requires the installed wording to stay true where .dev is a plain folder and marks each site."}
{"id": "R2:M15", "action": "applied", "reason": "Task 10 now states what the new repository's ignore rules must hold and tests it."}
{"id": "R2:M16", "action": "applied", "reason": "Task 15 now moves saved files aside and puts them back without overwriting when the fetch is refused."}
```
