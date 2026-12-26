# Revision 1 log

- old package: TASK-WF-plan02WriteGuard-20261225-062736
- new package: TASK-WF-plan02WriteGuard-20261225-070429
- old plan sha256: fa3610da0bb80113c6eab47669bf6070a5212671f130696057395ac316e5c6f0
- review report: .dev/reflect/pre-plan02WriteGuard-20261225063220/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 1, "medium": 2, "note": 1}

## Fix map

Both blocking findings (F1, F2) are repaired in the candidate plan. I do not claim a PASS; it needs a re-review. A launch guard hook blocked my `SendMessage` to `main`, so this reply is the only hand-back and I did not try another route.

| Status | Result |
|---|---|
| DONE | F1 (the first test run read the real `~/.claude`): every run of that test file before the new test passes now uses a temporary stand-in home folder. |
| DONE | F2 (no task required the final checks): the last task now requires the full evaluation test run, `make lint` and the changed-files check. |
| NEXT | Re-review the candidate plan. |

File: `/tmp/sc-workflow-revise.qzkv9qzw/TASK-WF-plan02WriteGuard-20261225-070429/TASK-WF-plan02WriteGuard-20261225-070429.md`

Size: 11922 bytes before, 12933 after. The "before" figure is the size of the reviewed plan in `.dev/tasks/to-do/` (the one ending `062736`), and the difference matches my edits.

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| F1 | 687 | 110 |
| F2 | 434 | 0 |

F3, F4 and F5 were not touched. I ran no tests or commands, so the new test commands in the plan are untried.

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Changed the Task 1 'First add the test' paragraph and the t1-red.log and t1-green.log acceptance lines so every run before the new test passes uses a stand-in HOME made with mktemp -d, and the plain command runs only after that."}
{"id": "F2", "action": "applied", "reason": "Narrowed the Constraints line about the real ~/.claude to the home-guard test file and added one Task 4 acceptance line for the full eval test run, make lint and the changed-files check, with the stop rule for failures outside the seven files."}
```
