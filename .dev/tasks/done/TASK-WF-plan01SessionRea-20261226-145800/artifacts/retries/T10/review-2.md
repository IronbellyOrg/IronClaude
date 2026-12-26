d4fadf0833463a6fe8cc853ba0f6ea7af6ff5a0d tree=18d2de63542702e0861339f4e351400ad0e81998 review=r2-1
Repository root for every path below: `/home/coder/workspaces/worktrees/IronClaude/issue-1666/`

**Earlier blocking findings**

T10-F1 resolved
T10-F2 resolved

- T10-F1: the reader now follows a file the session wrote with a `Write` call when a later shell command names it (`.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:293-320`), with made-up tests, an updated README rule (`README.md:61`) and a rerun capture. The same four packages are still rejected, so I read their session files in place. All four wrote their start lines through a `q0.sh` script of the form `echo "T$t: start sha=$start" >> "$pkg/progress.md"`. That is the task's own named limit: a record line whose task id is built from a shell variable (N8). The claim at `README.md:102` is true.
- T10-F2: `side=` is gone from `expcost/realcheck.py:54`, from `tests/test_realcheck.py:54` and from the recaptured output.

**Acceptance criteria**

- T10.AC1 met:
  - failed first: `T10.AC1@.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t10-test-1.md:17` (import error before `realcheck.py` existed)
  - ok, rejected, no session files and the counts: `.dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:50-58`
  - left-out session's error name and file name: `.dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:55`
  - totals unchanged with both mention sessions: `.dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:63-67`
- T10.AC2 met:
  - sections: `.dev/eval-workspaces/exp-cost-recording/README.md:3`, `:9`, `:47`, `:53`, `:85`, `:89`, `:93`
  - every named limit is present: `.dev/eval-workspaces/exp-cost-recording/README.md:95-105`
  - type list compared with `KNOWN_TYPES`: `.dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:93`
  - function names checked against the code: `.dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:100`
  - survey counts at `README.md:91` equal `.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t2-survey.md:8-21`
- T10.AC3 met: `T10.AC3@.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t10-real-package.md:12-13`.
  - Header lines 1-7 are the evidence writer's, and the raw copy's sha256 matches the one I computed.
  - I recomputed the sums: 58+69895=69953, 5747493+46129495=51876988, 191172+2745097=2936269, 29031+266883=295914. All four equal `merged`.
  - The last line shows `rejected=UnmatchedRecord:4`.
- T10.AC4 met: `T10.AC4@.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t10-real-package.md:8-13`. Only listed items appear, and the error line prints name, task id and kind only (`.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:50-59`).
- T10.AC5 met: `T10.AC5@.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t1-baseline.md:9-21`.
  - A live `git status --short` prints 14 paths: the 13 of the baseline plus `.dev/eval-workspaces/exp-cost-recording/`.
  - No `.jsonl` file exists under the workspace folder or the package folder.
  - `.dev/evidence/` is ignored at `.gitignore:94`.
- T10.AC6 met: `.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:1`
- T10.AC7 met: `T10.AC7@.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t10-test-3.md:8`. My own run of the test command, with cache writing off, gave 179 passed.

**New findings** (one, non-blocking)

T10-G1 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:311 anchor=.dev/eval-workspaces/exp-cost-recording/README.md:61 chk=n,n,n,n family=named-file-overcount fix=Add one line to "Known limits" in the README: a shell command that only names a written script or line file (shows it, makes it runnable, lists it) counts that file's record lines as written by that call, and so can reject the package: The new rule adds a written file's text to any later shell command whose text holds its path, whether or not the command runs it. The README rule states this ("names it"), so nothing delivered is false, but the over-count is not listed among the limits and has no test. It errs towards rejecting a package, never towards wrong totals.

Not checked: I did not rerun `realcheck` end to end on the real files; I relied on the raw copy's hash and my own read of the four sessions. The rules written by earlier tasks (README lines 55-83) were not re-verified line by line against `record.py`.