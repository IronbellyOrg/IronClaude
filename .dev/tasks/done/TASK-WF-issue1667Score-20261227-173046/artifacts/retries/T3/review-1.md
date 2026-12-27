**Earlier blocking findings:** none were given.

**Acceptance criteria**

The plan is `.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/TASK-WF-issue1667Score-20261227-173046.md`, written as `PLAN` below. Code paths are under `.dev/eval-workspaces/exp-autonomy-suite/`.

- T3.AC1: **unmet** (F1.1, F1.2). `T3.AC1@PLAN:74`, `schedule.py:60`, `schedule.py:142`
- T3.AC2: **met**. `T3.AC2@PLAN:75`, `schedule.py:87`, `schedule.py:94-97`, `tests/test_schedule.py:151-154`. This rests on reading the code and the made-up launcher; I did not run the real `schedule --set proof` command.
- T3.AC3: **met**. `T3.AC3@PLAN:76`, `run.py:550-563`, `tests/test_schedule.py:225-235`
- T3.AC4: **met**. `T3.AC4@PLAN:77`, `run.py:93-100`
- T3.AC5: **met**. `T3.AC5@PLAN:78`, `run.py:537-545`, `run.py:628-630`
- T3.AC6: **met**. `T3.AC6@PLAN:79`. I counted 3196 lines myself, under the 3203 limit.
- T3.AC7: **met**. `T3.AC7@PLAN:80`. I ran the six named test files: 131 passed.
- T3.AC8 to T3.AC11: **met, nothing is owed by this task**. `PLAN:82-84`. The plan has only seven criteria; these four entries are the "After merge" note, which belongs to part 7.

**Findings**

I reproduced F1.1 to F1.3 with a throwaway script and the test file's made-up launcher. No model or paid call was made.

F1.1 ac=T3.AC1 at=schedule.py:60 anchor="an ended unjudged run is judged and not rerun" chk=y,n,n,n family=rerun-after-kill fix=count the group as alive only if `os.killpg(group, 0)` finds it, as `run.py:111` does: **A finished attempt is run, and paid for, again.** If a job's runner is killed during a session (out of memory, `kill -9`, reboot), its lock still names the session's process group. `unjudged` treats any recorded group as alive, even a dead one, and returns nothing. The cell is then launched again, and `run.py` replaces the stale lock and runs it. The probe (dead runner, dead group) launched one new job and never judged the old folder.

F1.2 ac=T3.AC1 at=schedule.py:142 anchor="the third stops with exit 3" chk=y,n,n,n family=broken-stop-lost fix=count the third broken attempt in a row before the `finished` check can skip it: **The stop after three broken attempts can be lost.** A cell that already has 3 to 5 broken records from earlier starts reaches the cap of 6 during the next start. It then counts as "finished", so the schedule skips the stop, keeps launching other paid cells and can exit 0 with no good run for that cell. In the probe, the first start exited 3 and the second exited 0 after three more broken attempts.

F1.3 ac=scope at=schedule.py:137 anchor="or a job that ends with another error and no run folder, stops the schedule with exit 2" chk=n,n,n,y family=crashed-job-not-judged fix=when no path was printed, look for the cell's unjudged folder, judge it, and stop only if there is none: **A job that crashes but leaves a run folder stops the whole schedule.** `run.py:656` prints the folder only on success. A job that dies with exit 1 after writing `started.json` (for example in `sandbox.collect` or `proxy.stop`) is reported as "no run". It is not judged or retried, and the schedule exits 2. The probe gave exit 2 and judged nothing. The test misses this because its made-up job prints the folder whatever its exit code.

F1.4 ac=scope at=schedule.py:116 anchor="Before every cell of a scored set it runs `freeze.verify` and stops with exit 2 on any difference" chk=n,n,n,y family=judge-before-verify fix=call `freeze.verify()` before every judging in a scored set: **A changed judge can write a counting record.** Left-over folders are judged at lines 115-116, before the check at line 122. A job that just ended is also judged at line 141 with no check. A record made by an edited `judge.py` still carries the old freeze hash, so it counts once the file is put back. Finished cells skip the check altogether.

F1.5 ac=T3.AC1 at=schedule.py:152 anchor=run.py:591 chk=n,n,n,n family=double-signal fix=ignore further signals in `run.py` once clean-up has begun: **Ctrl-C may cut a job's clean-up short (from reading the code, not reproduced).** The terminal sends SIGINT to the schedule and its jobs together, and the schedule then sends each job SIGTERM. The second signal can land in the middle of the first one's clean-up. That could leave a proxy running, a job folder behind, or a lock naming a dead group, which then triggers F1.1.

F1.6 ac=scope at=schedule.py:59 anchor=run.py:112 chk=n,n,n,n family=unreadable-lock fix=treat an unreadable lock as held: **A half-written lock file crashes the schedule.** `json.loads` has no error handling here, whereas `Lock` treats the same file as held. The crash sends SIGTERM to the other running paid job. It takes a narrow timing window.

I found no endless loop: every relaunch is bounded by three in a row or six broken records, and waiting ends once nothing is running or queued. A second schedule, or an orphaned job whose runner is still alive, does not cause a second run.

Skipped: the whole test folder and any real stand-in or live schedule run. The fixes have little room: 513 of this part's 520-line cap is already used.

END REVIEW
F1.1 ac=T3.AC1 at=schedule.py:60 anchor="an ended unjudged run is judged and not rerun" chk=y,n,n,n family=rerun-after-kill fix=count the group as alive only if `os.killpg(group, 0)` finds it, as `run.py:111` does: **A finished attempt is run, and paid for, again.** If a job's runner is killed during a session (out of memory, `kill -9`, reboot), its lock still names the session's process group. `unjudged` treats any recorded group as alive, even a dead one, and returns nothing. The cell is then launched again, and `run.py` replaces the stale lock and runs it. The probe (dead runner, dead group) launched one new job and never judged the old folder. sev=blocking
F1.2 ac=T3.AC1 at=schedule.py:142 anchor="the third stops with exit 3" chk=y,n,n,n family=broken-stop-lost fix=count the third broken attempt in a row before the `finished` check can skip it: **The stop after three broken attempts can be lost.** A cell that already has 3 to 5 broken records from earlier starts reaches the cap of 6 during the next start. It then counts as "finished", so the schedule skips the stop, keeps launching other paid cells and can exit 0 with no good run for that cell. In the probe, the first start exited 3 and the second exited 0 after three more broken attempts. sev=blocking
F1.3 ac=scope at=schedule.py:137 anchor="or a job that ends with another error and no run folder, stops the schedule with exit 2" chk=n,n,n,y family=crashed-job-not-judged fix=when no path was printed, look for the cell's unjudged folder, judge it, and stop only if there is none: **A job that crashes but leaves a run folder stops the whole schedule.** `run.py:656` prints the folder only on success. A job that dies with exit 1 after writing `started.json` (for example in `sandbox.collect` or `proxy.stop`) is reported as "no run". It is not judged or retried, and the schedule exits 2. The probe gave exit 2 and judged nothing. The test misses this because its made-up job prints the folder whatever its exit code. sev=blocking
F1.4 ac=scope at=schedule.py:116 anchor="Before every cell of a scored set it runs `freeze.verify` and stops with exit 2 on any difference" chk=n,n,n,y family=judge-before-verify fix=call `freeze.verify()` before every judging in a scored set: **A changed judge can write a counting record.** Left-over folders are judged at lines 115-116, before the check at line 122. A job that just ended is also judged at line 141 with no check. A record made by an edited `judge.py` still carries the old freeze hash, so it counts once the file is put back. Finished cells skip the check altogether. sev=blocking
