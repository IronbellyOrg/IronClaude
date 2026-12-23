# Revision 3 log

- old package: TASK-WF-issue1420Stage2R-20261222-200209
- new package: TASK-WF-issue1420Stage2R-20261222-200827
- old plan sha256: 522b01342512e7a0227ba6a6505489fe726a762e2e7e55a25502d4ea809fc12d
- review report: .dev/reflect/rereview-TASK-WF-issue1420Stage2R-20261222-200209/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 10, "note": 2}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:N1", "action": "applied", "reason": "Task 13 step six now says the mapped manifest is saved on its branch over tests/ci_support/trials/S-xx.txt because ci-trial.yml accepts no other path."}
{"id": "R1:N2", "action": "applied", "reason": "The Task 13 acceptance bullet now requires the old-to-new map, the saved path of the mapped manifest and the real-lane evidence for S-05 and S-06."}
{"id": "R2:F5", "action": "applied", "reason": "Task 13 step five now prints and saves the removed and added test-defining lines of the edited test files so each expected note can be matched to a deleted line."}
{"id": "R2:F6", "action": "applied", "reason": "Task 12 now names branch-protection.md line 138 and test-suite-and-ci.md line 101, and its acceptance bullet checks both."}
{"id": "R2:F7", "action": "applied", "reason": "Task 7 now splits the expected entry's reason at the first tab and adds a test with ' # ' inside a parameter id."}
{"id": "R2:F8", "action": "applied", "reason": "Task 5 shard_assignment now returns an empty set for every shard lane when no file remains, without calling shard_bins, and a test covers it."}
```
