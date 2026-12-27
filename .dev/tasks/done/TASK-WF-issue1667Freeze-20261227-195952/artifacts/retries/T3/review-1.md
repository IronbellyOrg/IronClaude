**Spend cap: I found no way for live runs of this version to go past `--cap-usd` without a new go**, within the known allowance that a session may overrun its own limit by one request.

Attack paths checked:

- **By hand or by schedule:** both go through the same check in the job itself, and it runs before any session starts.
- **Two jobs at once:** the check and the writing of `started.json` happen under one lock.
- **Crash or interrupt:** a run with no `run.json` stays counted at 30 USD.
- **Odd cap values:** missing, 0, negative, `nan` and `inf` are all refused.
- **Known-good and baseline commands:** neither starts a live session.
- **Old proof folders:** the six in the real `runs/` folder count 0 USD (run against them), so they do not block the planned runs.
- **The 10 planned runs:** the four faults use four different jobs, so their locks do not collide. With the expected costs they fit under 150 USD.

I ran `test_schedule.py`, `test_limits.py` and `test_proof_note.py`: 88 passed.

**Earlier blocking findings:** none were given.

**Findings** (all paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/`)

F1.1 ac=scope at=run.py:7 anchor=run.py:697 chk=n,y,n,n family=exit4-docs fix=Say "2 when refused, 4 when refused at the money cap" in the module description: The description at the top of `run.py` still says a refusal before any work exits 2. A refusal at the cap now exits 4.

F1.2 ac=scope at=PROOF.md:16 anchor=run.py:697 chk=n,y,n,n family=exit4-docs fix=Add "exit 4: refused at the cap, nothing spent"; the plan only allows changing the cap option in this file, so the coordinator must allow that sentence: `PROOF.md` says any exit code other than 0 or 2 can come after the sessions ran, and to read the cost from the newest run folder. After exit 4 nothing ran and no folder was made, so the reader would take an older run's cost as this one's.

F1.3 ac=T3.AC3 at=tests/test_limits.py:520 anchor=tests/test_limits.py:526 chk=n,n,n,n family=weak-lock-test fix=Before writing the "first" folder, wait briefly and assert that `seen` is still empty: The lock test does not prove there is a lock. With the lock removed in a temporary probe, its assertion still held in at least 154 of 200 tries. The lock code itself is correct.

F1.4 ac=T3.AC1 at=schedule.py:84 anchor=schedule.py:84 chk=n,n,n,n family=cap-rounding fix=Pass `repr(cap)` and expect "150.0" in the test: `f"{cap:g}"` rounds to six digits, so a cap of 99.999999 reaches the job as 100. The effect on money is negligible, and 150 is passed exactly.

**Acceptance criteria**

- **T3.AC1 (no valid cap exits 2, no session): met.** `run.py:667-668`, `tests/test_schedule.py:399`.
- **T3.AC2 (what is counted; exit 4 with no `started.json`): met.** `run.py:84-106`, `tests/test_limits.py:485`, `tests/test_limits.py:496`.
- **T3.AC3 (two jobs cannot both pass): met.** `run.py:101-108`; its test is weak (F1.3).
- **T3.AC4 (a job exiting 4 stops the set with 4): met.** `schedule.py:141-143`, `tests/test_schedule.py:380`.
- **T3.AC5 (first broken run stops the set, no retry): met.** `schedule.py:111-117`, `schedule.py:152-153`, `tests/test_schedule.py:144`.
- **T3.AC6 (changed tests pass, summary saved): met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t3-test.md:2-8`, plus my run above.

**Operating risks (not findings)**

- **The money record is only this checkout's `runs/` folder.** Starting from another checkout, or deleting run folders, resets what is counted. Start every paid command from this worktree, as the plan says.
- **Running J1 by hand during the calibration set can stop the set.** It uses the same lock as the first fault's run, so the set would exit 2. Use the set command for J1, as planned.
- **An interrupted set with two leftover runs may need two restarts.** The second restart can start one paid job before it finds the second broken run. That job finishes normally, so its money is not wasted.
- **Exit 4 can be hidden.** If the other running job then ends with no run at all, the set exits 2 instead of 4. Nothing more is started and no extra money is spent.
- **Near the cap, a set can stop early.** A running job is held at 30 USD until it finishes. This is what the plan asks for.
- **The grader probe script (`probe_grader.py`) is outside this cap.** Its paid calls are not counted.

Not checked: the line budget, and the real `claude` program (no live job was started). I changed nothing in the repository.

END REVIEW
