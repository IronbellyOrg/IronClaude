review: 2 of 3

Verdict: FAIL. Blocking findings F1 and F2 (the leftover of prior blocker M3). M1 and M2 resolved. Candidate: .dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-180908/TASK-WF-planTheFixForIss-20261202-180908.md. Baseline: .dev/tasks/archive/TASK-WF-planTheFixForIss-20261202-174248/TASK-WF-planTheFixForIss-20261202-174248.md. Reviewer: sonnet reflect-reviewer, read-only. Saved verbatim in substance from the reviewer's reply (evidence block shortened: seven hunks changed besides the slug line: Task 1 line 31, Task 5 lines 78 and 82-83, Task 6 line 90, Task 11 lines 144 and 148, Task 14 lines 177 and 179).

## Prior blockers

- M1: resolved. Tasks 5 and 6 no longer settle an ask on any user record; Task 5 acceptance has a new unrelated-user-record case.
- M2: resolved. Task 1 settles the scheduled job and the file or command that creates it; Task 11 defines the re-arm rule and has an expiry test.
- M3: open (partly resolved). Task 14 now depends on Tasks 2, 3, 4, 9, 10 and 13 and has a sync and copy step; two gaps remain (F1, F2).

## New findings

F1. Blocking (Missing), M3 leftover. Task 11 is not an ancestor of Task 14. Where it comes from: the changed line "Depends on: Task 2, Task 3, Task 4, Task 9, Task 10, Task 13". Task 11 depends only on Task 7; only Task 15 depends on both 11 and 14. Wrong outcome: Task 11 edits `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/report.py`, which the paid sessions load and Task 14's repair loop also edits; if Task 11 runs after Task 14 the recorded hashes describe a contract that is then changed with no rerun, and the paid proof does not cover decision 4. Fix: add Task 11 to Task 14's dependency line (the prior M3 asked for Tasks 2 to 11).

F2. Blocking (Missing), M3 leftover. The new copy step cannot reach the scratch worktree and does not cover the repair loop. Where it comes from: the new Task 14 step "copy the changed `src/` files and the synced `.claude/` files into the scratch worktree", and Task 13, which creates "one scratch worktree at Orca's default location" inside the test itself. Wrong outcome: the worktree is created by the paid test when it runs, so nothing exists to copy into beforehand; Task 13 has no overlay hook and its acceptance does not mention one; if the worktree is created fresh from a ref the sessions still load unedited files; the step runs once "before the first paid session", but Task 14's own repair loop edits `probes.py`, `classify.py` or `WORKER-CONTRACT.md` and reruns, and that rerun loads the stale copy; Task 14's acceptance does not require the recorded hashes or check that they match the files the sessions loaded. Fix: add an overlay step to Task 13 so the suite copies the files in right after it creates the worktree; re-run sync, copy and hash recording before every rerun in Task 14; add acceptance that `summary.md` lists the hashes and that they equal the edited files.

## Follow-up candidates (Medium and Note; do not fail the review)

F3. Medium. Task 11's test subject is unnamed: no task lists the scheduler file or command as an edit and the re-create test names no code under test, so it could pass on contract wording alone.
F4. Medium. The "matching answer" has no defined form (a typed owner reply carries no id), so an ask can be relayed twice until a newer assistant record appears; Task 6 and Task 8 have no unrelated-user-record case.
F5. Note. The Task 14 step copies gitignored `.claude/` files into the scratch worktree; staging is untouched, the scratch worktree must never be staged.

## Findings block

```findings-v1
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "open"}
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "Depends on: Task 2, Task 3, Task 4, Task 9, Task 10, Task 13", "refs": ["M3"], "claim": "Task 11, which edits the contract and the sweep report the paid sessions load and prove, is not an ancestor of Task 14, so the paid run can precede or miss the safety-net edits and Task 14's repair loop can then change a contract that Task 11 later alters."}
{"id": "F2", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "copy the changed `src/` files and the synced `.claude/` files into the scratch worktree", "refs": ["M3"], "claim": "The scratch worktree is created inside the paid test (Task 13), so a pre-run copy has no target, there is no overlay hook, the copy is not repeated for repair reruns, and Task 14's acceptance does not check the recorded hashes."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "created by the file or command that Task 1 settles (M2), that runs the sweep and re-creates itself after every expiry", "refs": ["M2"], "claim": "No task lists the scheduler file or command as an edit and the re-create test names no code under test, so the test could pass on contract wording alone."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "(a matching answer, or the selection's own tool result)", "refs": ["M1"], "claim": "A matching answer to a marker ask has no defined form, so it can be relayed twice until a newer assistant record appears, and Task 6 and Task 8 have no unrelated-user-record case."}
```
