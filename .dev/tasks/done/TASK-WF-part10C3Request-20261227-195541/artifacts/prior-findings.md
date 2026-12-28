review: 2 of 4

## Prior finding G1: a finished study could be run again from scratch

**Resolved** for the two cases it named: a new checkout that has the earlier results, and a deleted `private/` folder (where the saved model replies live).

- The new decision (P13, "run a study from one checkout only", candidate line 40) refuses before any call when results exist and the saved-calls folder `private/<study>/runs/` is missing.
- The new Task 3 check (line 88) tests both kinds of result: scored rows, and the record written before a call. It removes only `runs/`, so code that looked for the wrong folder would fail it. "Writes nothing" also catches a refusal placed after the study lock, which writes files (`runner_supervisor.py:243-271`).
- **Resume:** I found no normal resume that P13 refuses. Every scored row comes after a launch, and each launch leaves a folder under `runs/`.
- **Other rules:** P13 does not conflict with the refused-start rule (P8) or the file-placement rule (P11). With `runs/` missing, both P8 and P13 write nothing.

## New findings

**F1, Blocking (Missing): no check covers the order that protects a resume.**
- P13 says the pre-call checker (the "guard") creates `runs/` before it writes its "before a call" record.
- Task 2 builds that checker, but neither its text (line 62) nor its checks (lines 65-70) mention this. The new Task 3 check does not test it either.
- Without it, every listed check still passes. The supervisor runs the checker first and only then creates the folder (`runner_supervisor.py:554` and `:565`).
- **Consequence:** a kill between those two steps on a study's first call leaves the record without the folder. P13 then refuses that study on every later run, although nothing was sent.
- The window is very narrow and no data is lost. It still blocks under the review rule, because a stated behaviour can be absent while every check passes.
- **Fix:** add one Task 2 check that `runs/` already exists when the record is written. Also check that a check file holding only a start record, with no `runs/`, is not refused.

**F2, Medium: an emptied `runs/` folder gets past P13.**
- P13 only asks whether the folder exists. If someone deletes its contents, or one case's folder, those calls run again and can be rerolled.
- This takes deliberate deletion, and the same person could delete the results too. It is not the situation G1 described.
- A simple "folder is empty" test would wrongly refuse the narrow-kill case above. A safer test is: scored rows exist but `runs/` holds no completion record. That still would not catch deleting a single case.

**F3, Note: Task 3's list of run steps leaves out P13.**
The list (line 76) goes from the start check to the failed-record refusal to the supervisor. The Task 3 check would catch a wrong placement.

I did not run any code. The added Task 4 sentences raise no finding, and their reference to `SPEC.md:194` (the list of outside faults) is correct.

FAIL

## Findings block

```findings-v1
{"prior": "G1", "status": "resolved"}
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "the guard creates `private/<study>/runs/` before it writes a `before-call` record", "refs": ["candidate:40", "candidate:62", "candidate:65-70", "candidate:88", "src/superclaude/cli/review/decide/eval/runner_supervisor.py:554", "src/superclaude/cli/review/decide/eval/runner_supervisor.py:565"], "claim": "No task step or acceptance check covers the guard creating runs/ before its before-call record, so an implementation without it passes every check and a kill on the first call makes P13 refuse a legitimate resume for good."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "safety", "anchor": "and `private/<study>/runs/` is missing. So that a kill cannot leave such a record", "refs": ["candidate:40", ".dev/eval-workspaces/exp-find-then-disprove/ftd/freeze.py:292-298"], "claim": "P13 tests only that runs/ exists, so deliberately emptying it or removing one case folder lets those calls be run again while results are present."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`check_start` (P8), the failed-check refusal (P7), one `Supervisor` with `calls.call_deps`", "refs": ["candidate:76", "candidate:88"], "claim": "Task 3's ordered list of run steps does not say where the P13 refusal goes."}
```
