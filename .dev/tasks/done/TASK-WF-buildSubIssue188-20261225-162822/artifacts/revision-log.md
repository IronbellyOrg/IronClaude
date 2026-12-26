# Revision 2 log

- old package: TASK-WF-buildSubIssue188-20261225-162147
- new package: TASK-WF-buildSubIssue188-20261225-162822
- old plan sha256: 400bc2c588bdcab773e4ef7d4778e794b9a014df40ef082c66135ef11036ae0e
- review report: .dev/reflect/rereview-buildSubIssue188-2/re-review-2.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 7, "note": 1}
- route: medium

## Fix map

The seven Medium findings are repaired in the candidate plan. It has not been reviewed again, and I give it no PASS. My copy of this result to `team-lead` was blocked by the session's launch guard, so this reply is the only hand-off.

| Status | Result |
|---|---|
| DONE | Repaired all seven findings in `/tmp/sc-workflow-revise.qw963mbr/TASK-WF-buildSubIssue188-20261225-162822/TASK-WF-buildSubIssue188-20261225-162822.md` |
| NEXT | The team lead has the repaired plan reviewed |

| Finding | Repair | Bytes added / deleted |
|---|---|---|
| R1:F1 and R2:M3 (one shared edit) | Cases are matched to the starting list on all three snapshot ids, not just the name | 284 / 31 |
| R1:F2 | `prepare` keeps a copy of the starting list in the `frozen/` folder, which gets committed | 345 / 28 |
| R2:M4 | Stronger test of how past tasks are read | 240 / 0 |
| R2:M5 | A person's ruling is matched on the exact task number | 334 / 0 |
| R2:M6 | `save` keeps earlier hash entries whose archives are still good | 290 / 0 |
| R2:M7 | The second copy of the archives is compared by hash | 302 / 0 |

I counted the bytes by hand, covering changed text only.

A past case whose snapshot ids differ from the starting list is now left out, not only reported. I did not check whether any case differs today. If one does, the plan's counts of 26 and 22 eligible cases will drop, and the plan already says the real numbers stand.

```fixmap-v1
{"id": "R1:F1", "action": "applied", "reason": "Task 2 now matches a case to the starting list on package, task and all three snapshot ids, names any differing id and leaves the case out, with a test clause (same edit as R2:M3)."}
{"id": "R1:F2", "action": "applied", "reason": "prepare now writes the list it read to frozen/snapshot-list.tsv and reads that copy when the default list is absent, with a test clause."}
{"id": "R2:M3", "action": "applied", "reason": "The starting list is now compared with every eligible case on all three snapshot ids, in the same edit as R1:F1."}
{"id": "R2:M4", "action": "applied", "reason": "The census test now includes a halted task, a ruled task and two candidate accepted ids, and checks every field."}
{"id": "R2:M5", "action": "applied", "reason": "Task 1 now matches a ruling on the whole task number, ignores a 'no Ruling recorded' line and tests both."}
{"id": "R2:M6", "action": "applied", "reason": "save now keeps an existing entry whose archives are on disk with the recorded hash, with a test."}
{"id": "R2:M7", "action": "applied", "reason": "Task 7 now asks for the second copy's hashes and compares them with snapshots.json, with an acceptance check."}
```
