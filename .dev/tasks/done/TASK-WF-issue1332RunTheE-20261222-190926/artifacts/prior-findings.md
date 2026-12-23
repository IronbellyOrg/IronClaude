review: final, outside the 4-review cap

# Reflect report (UC-1, pre-execution), final review after the Medium pass

- candidate: .dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190558/TASK-WF-issue1332RunTheE-20261222-190558.md (sha256 bf8e1a07a2841a0f995b4a9ee073b0ee63f05ae76ead56c6cbdfcc5b4216afb7)
- baseline: .dev/tasks/archive/TASK-WF-issue1332RunTheE-20261222-190308/TASK-WF-issue1332RunTheE-20261222-190308.md (sha256 e63236febd0d700fba60ec0c22385533c6b3500f811ffe2fb7aad92b40494965)
- reviewer: one read-only `reflect-reviewer` pass; its findings are copied here without change
- verdict: FAIL (two blocking findings, both on the blocked-start path that the Medium repair of P-05 introduced)

## Covered

The diff of the Medium pass, the whole candidate, the real docstring of tests/paid/test_terminal_asks_real.py (lines 3 to 8 hold the "What a pass proves" paragraph, line 19 closes the docstring), the free test at tests/paid/test_harness.py lines 2067 to 2074, and .gitignore lines 246 to 275 (`.dev/eval-runs/` is ignored at line 246). Checks that pass: every raw-folder path in the plan body uses `.dev/eval-runs/issue-1332-paid-run/`; "after line 8" is correct and keeps the two phrases the free test asserts; the Task 2 command is valid bash with `${PIPESTATUS[0]}` in the same list.

## Findings

Blocking R-01, Task 5 (origin changed): on the blocked-start path Task 5 writes `not run` rows and a verdict with no free-test counts, so its acceptance criteria that each target row carries "the word passed, failed, skipped or error" and that the verdict "include the free-test counts" cannot be met.

Blocking R-02, Task 2 (origin changed): a file holding only `not run: <reason>` does not satisfy Task 2's first criterion (the pre-run checks plus the command with absolute paths), and criteria 2 to 5 (finished log, coordinator start, `t2-git-status.txt`) cannot hold on the blocked path; they are not marked conditional on a run having happened.

Medium R-03, Task 2 (follow-up candidate, not repaired): the `;`-joined line is told to be started detached but not to be grouped for backgrounding; a trailing `&` backgrounds only the `echo`, pytest runs in the foreground, and a tool time limit can kill the single paid run.

Note R-04, Task 5 (origin unchanged): "Depends on: Task 4" while the blocked-start path skips Tasks 3 and 4 and still runs Task 5.

finding_counts: blocking 2, label_high 0, medium 1, note 1.

## Findings block

```findings-v1
{"id": "R-01", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "with the word passed, failed, skipped or error, and no case that was skipped or errored is called a pass", "claim": "On the blocked-start path Task 5 writes `not run` rows and a verdict with no free-test counts, so its acceptance criteria 1 (the word passed/failed/skipped/error) and 3 (verdict includes the free-test counts) cannot be met.", "origin": "changed"}
{"id": "R-02", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "which satisfies the first acceptance criterion below", "claim": "A file holding only `not run: <reason>` does not satisfy Task 2's first criterion (pre-run checks plus the command with absolute paths), and criteria 2 to 5 (finished log, coordinator start, t2-git-status.txt) also cannot hold on the blocked path.", "origin": "changed"}
{"id": "R-03", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "The coordinator starts it detached (in the background, appending to the log)", "claim": "The `;`-joined line is not told to be grouped for backgrounding, so a trailing `&` backgrounds only the `echo` and pytest runs in the foreground, where a tool time limit can kill the single paid run.", "origin": "changed"}
{"id": "R-04", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Depends on: Task 4", "claim": "Task 5 declares a dependency on Task 4, but the blocked-start path skips Tasks 3 and 4 and still runs Task 5, which a dependency-checking executor could read as unrunnable.", "origin": "unchanged"}
```
