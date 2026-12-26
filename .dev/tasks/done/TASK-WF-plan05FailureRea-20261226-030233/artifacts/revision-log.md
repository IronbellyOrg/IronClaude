# Revision 2 log

- old package: TASK-WF-plan05FailureRea-20261226-024729
- new package: TASK-WF-plan05FailureRea-20261226-030233
- old plan sha256: 5a36ac076a544c39132c9903e5f8c87b4cf38730d00c33ca71cc9823fca7db5e
- review report: .dev/reflect/rereview2-plan05FailureRea-20261226/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 6, "note": 0}
- changed sections: preamble, Constraints, Task 2, Task 4
- route: medium

## Fix map

pass_kind: medium

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| R2:M1 | 152 | 66 |
| R2:M2 | 192 | 0 |
| R2:M3 | 197 | 16 |
| R2:M4 | 123 | 0 |
| R2:M5 | 96 | 0 |
| R2:M6 | 146 | 39 |

The reviser counted the bytes by hand and ran no command.

## Fix map

```fixmap-v1
{"id": "R2:M1", "action": "applied", "reason": "The Task 2 background sentence now says no log file is written on any ending where run_eval returns an outcome, instead of saying a passed run's file is deleted with the HOME."}
{"id": "R2:M2", "action": "applied", "reason": "The Goal line now promises the row link only when the runner returns an outcome, and the Not built line names the exception raised outside the six step blocks."}
{"id": "R2:M3", "action": "applied", "reason": "The Task 2 instruction and the t2-red acceptance line now add the unused log_path argument before the first failing run, so the four tests fail because no file exists."}
{"id": "R2:M4", "action": "applied", "reason": "The Not built line now says a failing teardown gets only its teardown_error event and no harness_failure event."}
{"id": "R2:M5", "action": "applied", "reason": "The Known limit line now says a step that fails after a timeout may leave no harness_failure event in the file."}
{"id": "R2:M6", "action": "applied", "reason": "The two Task 4 acceptance lines now rest the no-log claim on the return before any EvalRunner is built and state what the commands.py diff may show without needing an unsaved earlier state."}
```
