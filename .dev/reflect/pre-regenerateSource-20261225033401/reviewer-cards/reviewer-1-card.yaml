# reviewer-1 card (persona analyzer, pinned model claude-sonnet-5-6); text below is the reviewer's reply, unedited
verdict: FAIL
confidence: 0.9

The plan should not be executed as written. The merge step cannot get through the plan's own git filter, both safeguards for running code miss their target, and the command can itself leave a merge half done.

## Findings

- **F1, Blocking (Safety). The engine lock is not the one the scheduled job takes.**
  - The "engine tick" is the job cron starts every minute, and its lock is named after the folder it scans (`src/superclaude/cli/engine/worker.py:556-562`, `src/superclaude/cli/engine/state.py:127-129`).
  - The last recorded cron line (2026-12-23) runs the Coordinator checkout's own `superclaude` with `--root /home/coder/workspaces/IronClaude`, the main checkout (`docs/developer-guide/sweep-engine-runbook.md:38`).
  - The plan locks the Coordinator checkout's path instead (plan line 96).
  - Consequence: the job keeps starting and running while the merge changes its code. The tests at plan lines 107 and 109 still pass, because they hold the same wrong lock. The limits list (plan line 45) does not mention this.
  - This confirms the first-pass card's T1-F1.

- **F2, Blocking (Decision). The git filter rejects the merge call.**
  - Plan line 62 raises an error when the first argument after the fixed options is not one of six git commands.
  - Plan line 96 sends `-c merge.autoStash=false merge ...` through that filter, so the first argument is `-c`.
  - Consequence: every update raises before git runs. A builder must change the filter in a way the plan does not define. Accepting any `-c` setting would open the closed list.
  - This confirms T1-F2.

- **F3, Blocking (Decision). The start check can test the wrong copy of superclaude.**
  - It imports `superclaude.cli.main` with whatever Python is running the command (plan line 96), and is never told which checkout was updated.
  - The documented call line uses `/home/coder/.local/bin/superclaude` (plan line 38, `docs/developer-guide/coordinator-standing-interface.md:24`), not the checkout's own copy.
  - Consequence: called that way, `starts: true` says nothing about the new code, and exit code 6 does not fire for it. No test runs the default check against broken code.
  - This confirms T1-F3.

- **F4, Blocking (Safety). The command's own time limit can kill a merge half way.**
  - Every git call has a time limit with no value given (plan line 62). A timeout during the merge exits 3 and prints nothing (plan line 126).
  - Consequence: the checkout that scheduled jobs run can be left with mixed old and new files and a leftover git lock. The previous commit is not reported, against source line 75. No test covers it.
  - The limits text names the leftover lock but not the mixed files (plan line 45, source line 76).
  - This confirms T1-F4.

- **F5, Blocking (Decision). The "status writes no git index" check cannot fail as described.**
  - The git index is git's record of tracked files. `git status` rewrites it mainly when a file's timestamp is stale but its content is unchanged.
  - No listed test creates that case (plan line 66). A really modified file does not.
  - Consequence: the byte comparison would pass with the protective options removed, although source line 62 says "check it". `grep -c "index"` (plan line 70) proves only that the word appears.
  - I raise this above the card's Medium (T1-F6). I reasoned it from git's behaviour and did not run it.

- **F6, Medium. Existing documentation becomes false and no task fixes it.**
  - `coordinator-standing-interface.md:9` says the command writes only its own state files, while plan line 36 keeps existing text unchanged.
  - `docs/user-guide/cli-groups.md:119` says the same, and the exit-code list at line 129 would lack code 6 (plan line 145).
  - Consequence: readers are told these commands cannot change a checkout.

- **F7, Medium. The branch is not checked again once the locks are held.**
  - The branch is checked before the locks (plan line 96), and the second lock can wait up to 10 seconds.
  - Consequence: if the session working in that checkout switches branch meanwhile, the merge moves the other branch whenever it can move forward.

- **F8, Medium. A file deleted locally but not staged can silently come back.**
  - As I understand git, a fast-forward (moving the branch forward without a merge commit) treats a missing file as unchanged and writes the new version.
  - Consequence: the local deletion is undone with no `git-refused`, contrary to plan line 41 and source line 64. No test case covers it (plan lines 100-111). I did not run this.

- **F9, Medium. The run-ledger lock story is incomplete.** The run ledger is the file listing active coordination runs.
  - The analysis says the scheduled job is `sweep ledger --add` (`.dev/issues/1368/analysis/analyze-coordinator-ensure.md:15`).
  - That path holds the lock for its whole read and write (`src/superclaude/cli/sweep/ledger.py:697`). Only the full rebuild locks just the final write (lines 802-813).
  - Consequence: the sentence required at plan line 45 is wrong for that job. Also, holding the lock across the merge and an unbounded-value start check can make `--add` calls time out and fail to record a run.

- **F10, Medium. The "nothing calls it" test is narrower than the definition.** It searches only `src/superclaude/` (plan line 128). Plan line 22 also covers scripts, scheduled jobs and hooks, so a caller under `scripts/` would pass.

- **F11, Medium. The fetch claim is too narrow.** Plan lines 42 and 64 say a fetch updates only the remote-tracking reference. It also writes `FETCH_HEAD` and new objects. The untrue sentence would go into the page. This confirms T1-F7.

- **F12, Medium. A fetch that times out has two different outcomes.** Plan line 64 reports a failed fetch as `fetch-failed`. Plan line 126 sends any git timeout to exit 3 with no answer. A builder has to guess.

- **F13, Note.** Plan line 36 says the section adds no absolute path, but line 38 requires the absolute install path in the call lines. The existing page test allows that one path.

On the rest of the first-pass card:
- T1-F9 (the "Covers" line) is wording only, because plan line 21 states the partial delivery. I grade it Note.
- T1-F8 (an outer cron lock on the ledger job) rests on a crontab line I could not check.

## Checked and found sound

- No default target and no merge commit anywhere, and the two owner questions are left open (plan lines 23-25, 96).
- Partial delivery is stated plainly (plan line 21).
- The behind/ahead count reads the right way round (plan line 64).
- Both lock calls match the real signatures. A lock held by a test in the same process will conflict as the tests expect.
- The branch name constant exists (`src/superclaude/cli/asks/decision_store.py:57`).
- No file under `src/`, `scripts/`, `tests/` or `docs/` contains `branch-status`, `branch-update` or `fast_forward(` today.
- The existing test that bans `subprocess` in `commands.py` is compatible, because the git and start-check calls live in `branch.py`.
- The process-start inventory test scans only the engine, sweep, asks and watcher folders, not this one.
- The new page section does not break the existing section-splitting test.
- The coverage rows marked unmapped by word overlap (INF-005, 006, 007, 009, 022, 026) are honoured in meaning. INF-026 has the timeout exception in F4.

Not checked: nothing was run, the live crontab was not read, and codegraph was not used. F1 rests on the runbook's 2026-12-23 reading of the cron line.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Update locks the Coordinator checkout's engine key, but the recorded cron tick locks the main checkout while running Coordinator code, so the two never exclude each other and tests pass anyway.","refs":["REQ-1368001","INF-008","INF-019"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":65,"line_end":65}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 2's git filter rejects any first argument outside six commands, but Task 4 sends '-c merge.autoStash=false merge' through it, so every update raises before git runs.","refs":["REQ-1368003","INF-022"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":62,"line_end":62},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Start check imports superclaude with the calling Python, not the updated checkout's; via the documented install path it can report starts true for broken new code.","refs":["INF-008","INF-019","INF-024"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":38,"line_end":38},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":75,"line_end":75}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"A git time limit can kill the merge half way, leaving mixed files and a git lock, and the command then exits 3 without reporting the previous commit; no test covers it.","refs":["INF-026","INF-027"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":62,"line_end":62},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":126,"line_end":126},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":75,"line_end":76}]}
{"id":"F5","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"No test makes a tracked file's timestamp stale with unchanged content, so the index byte comparison passes even without the no-index-write protection the spec says to check.","refs":["INF-016"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":66,"line_end":70},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":62,"line_end":62}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Existing doc text saying the command writes only its own state files, and the user guide's exit-code list without 6, become false and no task corrects them.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":36,"line_end":36},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":145,"line_end":145}]}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"safety","lens":"reflect-pre","claim":"The branch is checked before the locks and not again after them, so a branch switch during the wait lets the merge move a branch other than Coordinator.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96}]}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"data-loss","lens":"reflect-pre","claim":"An unstaged local deletion of a file the update changes is likely restored by git without refusal (not run); no test case covers it.","refs":["REQ-1368003","INF-018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":41,"line_end":41},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":100,"line_end":111}]}
{"id":"F9","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"'Ledger job locks only for its final write' is untrue of the --add path, and holding the ledger lock across merge and start check can make --add calls time out.","refs":["INF-021"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":45,"line_end":45},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96}]}
{"id":"F10","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The nothing-calls-it test searches only src/superclaude although 'not switched on' also covers scripts, scheduled jobs and hooks.","refs":["INF-028"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":22,"line_end":22},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":128,"line_end":128}]}
{"id":"F11","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The page is told to say a fetch updates only the remote-tracking reference, but a fetch also writes FETCH_HEAD and new objects.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":42,"line_end":42},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":64,"line_end":64}]}
{"id":"F12","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"A timed-out fetch is a failed fetch reported as fetch-failed in Task 2, but any git timeout exits 3 with no answer in Task 5.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":64,"line_end":64},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":126,"line_end":126}]}
{"id":"F13","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 1 says the section adds no absolute path, yet requires call lines with the absolute install path.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":36,"line_end":38}]}
```

reviewer_model_self_report: claude-gw-tier1b[1m]
