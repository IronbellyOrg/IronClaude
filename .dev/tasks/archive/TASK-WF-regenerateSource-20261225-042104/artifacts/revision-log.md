# Revision 1 log

- old package: TASK-WF-regenerateSource-20261225-032917
- new package: TASK-WF-regenerateSource-20261225-042104
- old plan sha256: 4731e87e36b4594dfc39d1c1ad49e289445f2a2788006821649c2eeae2c7bcb9
- review report: .dev/reflect/pre-regenerateSource-20261225033401/REPORT.md
- finding_counts: {"blocking": 6, "label_high": 0, "medium": 6, "note": 1}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "The lock now follows the scheduled job's folder in Task 1 (call options, printed keys, update bullet, Limits and grep list), the Task 4 signature, lock sentence and engine-lock test cases, and the Task 5 `--engine-root` option and command tests."}
{"id": "F2", "action": "applied", "reason": "The Task 4 behaviour paragraph now calls `merge --ff-only --no-overwrite-ignore --no-autostash` with no `-c` setting, and the recording-test case requires `--no-autostash`."}
{"id": "F3", "action": "applied", "reason": "Task 1 (options, reason list, update bullet, grep list), the Task 4 signature, pre-lock interpreter check, 60 second start check and new test cases, and the Task 5 `--python` option and command tests now tie the check to the checkout."}
{"id": "F4", "action": "applied", "reason": "The Task 2 gate has the 10 and 300 second limits, Task 4 has the `merge-interrupted` answer, test and count of eleven reasons, Task 1 has the reason, refusal promise, exit 6 and Limits text, and Task 5 has exit 6 and its command test."}
{"id": "F5", "action": "applied", "reason": "The Task 2 test paragraph now names `test_status_leaves_the_index_bytes_unchanged` with its plain `git status` control, and the acceptance line that counted the word \"index\" was replaced."}
{"id": "F6", "action": "applied", "reason": "The last test sentence of the Task 5 test paragraph now names every place searched, requires each to exist and be read, and allows only the definition and the one command call."}
```
