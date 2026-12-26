# Revision 1 log

- old package: TASK-WF-buildSubIssue188-20261225-153931
- new package: TASK-WF-buildSubIssue188-20261225-162147
- old plan sha256: 14635c182cbb88739569580702dabc0de79bb2856973b4b196fa8e3f4eccab6a
- review report: .dev/reflect/pre-buildSubIssue188-20261225154726/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 5, "note": 1}

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired both blocking findings in the candidate plan. It has not been re-reviewed. |
| DONE | Tried to message the main session, but a launch guard hook blocked `SendMessage`. I did not work around it, so this reply is the only hand-off. |
| NEXT | Run the re-review on the repaired candidate. |

The plan is at `/tmp/sc-workflow-revise.klh7gsnb/TASK-WF-buildSubIssue188-20261225-162147/TASK-WF-buildSubIssue188-20261225-162147.md`.

It was 17,620 bytes before and is 19,457 bytes after (1,837 more).

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| The check that an archive is complete could miss a missing file (M1) | 1,032 | 107 |
| The case filter had three conditions the specification does not have (M2) | 992 | 80 |

I left the Medium and minor findings and the plan's code size target unchanged. I ran no commands, so the git behaviour and the 26 and 22 case counts are unverified. The new real archive restore in Task 7 writes about 1.1 GiB to a temporary folder.

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "The Task 3 proof paragraph now walks and type-checks the whole tree in the new repository instead of reading it into the index and writing it back, the Task 3 tests add a symbolic link, a submodule link and a failing-first missing-object test, and the Task 7 text and acceptance criteria add one real restore with a tree id comparison."}
{"id": "M2", "action": "applied", "reason": "The `eligible` paragraph in Task 1 drops the three extra conditions, its test keeps a row without a second review, and the Task 2 paragraph and acceptance criteria add the starting-list option, the named and recorded left-out cases, the error for an absent list file and their tests."}
```
