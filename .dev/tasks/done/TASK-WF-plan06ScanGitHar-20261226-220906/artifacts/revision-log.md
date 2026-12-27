# Revision 5 log

- old package: TASK-WF-plan06ScanGitHar-20261226-121059
- new package: TASK-WF-plan06ScanGitHar-20261226-220906
- old plan sha256: 08bb885e94ac7d452414fa1f430ed5da511c12fd606bdb73de5e449a905361ba
- review report: .dev/reflect/pre-TASK-WF-plan06ScanGitHar-20261226-121059-review/REPORT.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 0, "note": 1}
- changed sections: Task 1, Task 2

## Fix map

Reviser output (agent reviser-c5, pass_kind: blocking, ids H8, H9, H2, H10), copied from its reply.

Size: 48669 bytes before, 49656 after.

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| H8 | 583 | 0 |
| H9 | 190 | 0 |
| H10 | 118 | 0 |
| H2 | 139 | 43 |

Reviser's note, not in any finding and not tested: in a bare repository, a `core.bare` value that git rejects may still get a plain "not a repository" answer.

## Fix map

```fixmap-v1
{"id": "H8", "action": "applied", "reason": "Changed Task 2's settings bullet (refuse objectFormat or refStorage unless the version is 1, and partialClone, objectFormat or refStorage with no value), added cases to test_guarded_call_names_what_it_does_not_check, and added the accepted cost to the end of the cost sentence in Task 1's Decision bullet."}
{"id": "H9", "action": "applied", "reason": "Added one sentence to Task 2's work tree bullet refusing a core.worktree record with no value in an ordinary repository, and added that case to the same test."}
{"id": "H2", "action": "applied", "reason": "Reworded the bare repository sentence in Task 2's repository-finding bullet so every settings rule, typed reads included, applies before the answer, and added bare cases with version 2 and abc to the same test."}
{"id": "H10", "action": "applied", "reason": "Narrowed the version comparison in Task 2's settings bullet to refuse any printed number below 0 or above 1, and added the case -3g to the same test."}
```

Digest check by the coordinator of the run: the checkout digest differed after the reviser returned. The only file with a newer change time is .dev/decisions/issue-1779.jsonl, whose new lines are records of the asks engine (by engine:asks, 22:10:37Z); the old plan and the review report are unchanged. No edit by the reviser outside the copy was found.
