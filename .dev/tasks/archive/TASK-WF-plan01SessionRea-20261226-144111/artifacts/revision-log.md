# Revision 1 log

- old package: TASK-WF-plan01SessionRea-20261226-134114
- new package: TASK-WF-plan01SessionRea-20261226-144111
- old plan sha256: 1b3c8cbb4fc0f7dbb6b7e8459767f38471f888d2e97e66884f200ca926f1f43a
- review report: .dev/reflect/pre-plan01SessionRea-20261226135200/REPORT.md
- finding_counts: {"blocking": 6, "label_high": 0, "medium": 10, "note": 4}
- changed sections: Constraints, Task 4, Task 7, Task 8, Task 9, Task 10

## Fix map

I repaired all six blocking findings on the candidate copy, and nothing else: `/tmp/sc-workflow-revise.y7ruru8_/TASK-WF-plan01SessionRea-20261226-144111/TASK-WF-plan01SessionRea-20261226-144111.md`

**Size:** 46661 bytes before, 48672 bytes after (2011 more).

| Finding | What was wrong | Bytes added | Bytes deleted |
|---|---|---|---|
| N1 | The task-overlap rule rejected one call that ends a task and starts the next | 81 | 53 |
| N2 | The import rule forbade the package from importing its own modules | 186 | 133 |
| N3 | Sessions that only mentioned a package added their tokens to it | 929 | 17 |
| N4 | Longer `superclaude ... run` commands were not seen as starting a model client | 85 | 8 |
| N5 | Reviews from outside the package's time window got review rows | 447 | 0 |
| N6 | Elapsed time left out the wait before a task's first reply | 545 | 51 |
| **Total** | | **2273** | **262** |

A replaced phrase counts as deleted in full and added in full, even where some words stayed the same.

Two risks in the session-selection repair (N3):
- **Unreadable file paths:** a session is chosen only if one of its task-record writes has a path the reader can work out. A package written only through paths it cannot work out now shows as `no session files`. The medium finding about path resolution (N15), which I left alone, makes this more likely.
- **Where the selection happens:** it is in the real-package check (`realcheck`), not in the row builder (`rows`). Anyone calling the row builder directly must pass it only the right sessions.

I ran no code, and the other medium findings and the notes are unchanged.

## Fix map

```fixmap-v1
{"id": "N1", "action": "applied", "reason": "Task 7's 'Overlap' rule now raises only when start_a <= start_b < end_a, and Task 7's acceptance line about an open task and overlap now says the start must also fall before the other task's end."}
{"id": "N2", "action": "applied", "reason": "The Constraints import bullet, the import test line in Task 9, the 'imports nothing from the repository' sentence under work_s in Task 8 and the realcheck opening sentence in Task 10 now allow the package's own expcost modules."}
{"id": "N3", "action": "applied", "reason": "Task 10's session-finding paragraph now selects sessions by a resolved task-record write, and its last-line output, README 'Known limits' list and test_realcheck acceptance line report left-out sessions, state the limit and test a session that only mentions the package."}
{"id": "N4", "action": "applied", "reason": "Task 4's client-start paragraph now matches superclaude, any number of words, then run, and its starts_client acceptance line adds superclaude review decide eval run."}
{"id": "N5", "action": "applied", "reason": "Task 8's 'review' row kind now limits rows to reviews started inside the package window and numbers them afterwards, and the two row-test acceptance lines add the FINAL record line and a review before the first start line."}
{"id": "N6", "action": "applied", "reason": "Task 8's wall_s wording has a new paragraph defining it for every row kind and its relation to work_s, and a new acceptance line tests the 0-to-60 second case."}
```
