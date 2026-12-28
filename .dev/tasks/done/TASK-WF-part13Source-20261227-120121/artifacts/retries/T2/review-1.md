c01e799b6ab6661ac8c6790985b6bfe53691f2db tree=none
**Acceptance criteria**

- **T2.AC1 (the new cases fail before the change): met.** Both long quoted `git add` cases fail in the saved run before the change (`.dev/tasks/to-do/TASK-WF-part13Source-20261227-120121/artifacts/t2-red.md`, cases at `tests/hooks/test_launch_level_guard.py:3378-3379`).
- **T2.AC2 (the whole guard test file passes): met.** The saved run shows 4933 passed (`artifacts/t2-green.md`, T2.AC2@`.dev/tasks/to-do/TASK-WF-part13Source-20261227-120121/TASK-WF-part13Source-20261227-120121.md:69`).
- **T2.AC3 (seconds before and after for each timed and deadline input, plus machine load): unmet (F2.1).** The load and all nine rows are there, but both quoted `git add` rows were run with the wrong word length (`artifacts/t2-timing.md`, `tests/hooks/test_launch_level_guard.py:3378`).
- **T2.AC4 (starting point recorded as "launch path unchanged"): met.** The changed quote scan is at `src/superclaude/hooks/scripts/launch-level-guard.sh:300`, and it is still called from the same place (`:355`).

F1.1 sev=blocking trigger=B4 ac=T2.AC3 at=tests/hooks/test_launch_level_guard.py:3378 anchor="`W` is 64,000 letters `a`" chk=y,n,n,y family=timed-input-size fix=use the 64,000 letter word in the two quoted-add timed cases, rerun, and record their rows again covers="for each timed and deadline input" first=A1 origin=unknown: the two quoted-add timed cases use 60,000 letters
