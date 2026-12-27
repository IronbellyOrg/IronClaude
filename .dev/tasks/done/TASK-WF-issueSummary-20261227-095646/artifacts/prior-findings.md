review: 2 of 4

B1: resolved. F1: resolved. Verdict: PASS.

## Medium (carried from the second review, not yet repaired)
- M1 Medium: Task 6 must say what "next step" shows when the 40 step cap hides it: `unknown` with the number of hidden tasks.
- M2 Medium: Tasks 6 and 7 must take steps and phase through the existing clock check `progress_for_view` (src/superclaude/cli/observe/view.py:618-635) and mark stale data as stale.
- M3 Medium: Task 2 must update tests/sweep/test_cli_contract.py line 977, which pins pull_request as always null.

## Notes
- N1: Task 7's acceptance criteria do not name the command tests its body requires updating.

## Findings block
```findings-v1
{"id":"M1","severity":"MAJOR","blocking":false,"category":"other","anchor":"name the next step","refs":["REQ-1173002"],"claim":"Next step is undefined when the 40 step cap hides it."}
{"id":"M2","severity":"MAJOR","blocking":false,"category":"other","anchor":"Match a session to a progress worktree","refs":["REQ-1173002"],"claim":"Steps and phase must use the existing progress clock check."}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"other","anchor":"tests/sweep/test_report.py covers: one matching pull request","refs":[],"claim":"tests/sweep/test_cli_contract.py pins pull_request as null."}
{"id":"N1","severity":"MINOR","blocking":false,"category":"other","anchor":"update the pinned command tests in tests/observe/","refs":["REQ-1173002"],"claim":"Acceptance criteria omit the command tests."}
```
