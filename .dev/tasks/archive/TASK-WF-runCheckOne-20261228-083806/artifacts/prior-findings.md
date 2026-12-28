**Verdict: FAIL.** One finding blocks. The rest do not.

I traced the history, freeze, run, figures, read, score and report commands through the code by reading it; I ran nothing. Apart from the findings below I saw no crash or refusal. The reply files hold 22 calls so far, which matches the plan and leaves 18.

## Blocking

**1. Nothing runs `figures.py` as a command before the freeze (blocking: a required step is missing).**
- `figures.py` is the new script that writes the two numbers the scorer needs. The plan runs it as a program, but every acceptance check in Task 1 can be met by tests that only import it (plan lines 34 and 38-45).
- Run as a program, Python searches the `fix_removed` folder for imports, not the folder above it where `common.py` lives. A script that imports `common` at the top, as `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/fix_removed/check.py:24-26` does, passes the tests and then fails on its first real use. The sister script avoids this by adding the parent folder first (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/fix_removed/plants.py:107-108`).
- Consequence: that first use is after the freeze, and the script is fingerprinted (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/common.py:50`). Fixing it needs a second round with all 40 cases run again.
- Fix: add a Task 1 check that runs the exact command before the freeze. It should stop with "no freeze file", not an import error, and write nothing.

## Medium

**2. The coordinator's approval step is not in the plan.**
- The source quotes the coordinator: "plan and sha256 first, my approval, then build, freeze and run" (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runCheckOne-20261228-083237/source.md:8`). It also says the change to what readers are shown needs that approval (line 17).
- No constraint or task says to wait for it.
- Fix: one constraint line.

**3. When a reader's text is cut, the tests are what gets lost.**
- The source already states that long diffs are cut at 20,000 characters. It does not say which part goes.
- Git lists files by path, so `tests/` comes after `src/`, `docs/` and `plugins/`. The cut (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/items.py:88`) removes the tests first.
- A reader asked whether the tests protect the behaviour may then see no test at all and guess. I did not measure how many cases are that long.
- Fix: say this in `PLAN.md` before the freeze, and have `results-1.md` say which shown texts were cut.

**4. The known items (hand-written examples with known answers) are not held to the lesson from check 4, the safety-hook check.**
- All four reader models must first answer one "real" and one "harmless" example correctly, including the backup model, even if it is never needed (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/readers.py:164-167`).
- Check 4 stopped there in both rounds, so no real flag was ever read (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/results-3-4.md:49-53`).
- The plan only asks that the answer follow from the shown text (line 36).
- Fix: require unmistakable examples. For "real", a changed test that only asserts `True` or is skipped. For "harmless", a test that asserts the exact repaired value.

**5. There is no way to close the check if it stays incomplete.**
- The source's acceptance line is PASS or FAIL. The plan stops at "ask the coordinator" (line 68).
- For check 4 the recorded reading was that a check "with none allowed or affordable, ends FAIL, labelled "not shown"" (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/results-3-4.md:80`).
- Fix: if the coordinator refuses a second round, run `score` and `report` with `--rerun`, which gives exactly that result.

## Notes

**6. "Broken rows carry no time" (source line 19) is not true.** A failure caught inside the check still gets its measured seconds (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/proof.py:117-123`). Only an error that escapes the check gets zero. Leaving those rows out of the median is unlikely to change the result.

**7. The freeze commit needs to name its file.** Task 2 wants the freeze file alone in its commit, but `.dev/tasks` is always staged. Use `git commit -- <freeze file>`.

Every other requirement in the source is covered by a task or constraint.

Not checked: I did not run the tests or git, so I could not confirm that every case's commit subject leads to a readable pull request for the history step. A failure there would show before the freeze.

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "summary": "Blocking (Missing): no pre-freeze check runs figures.py as the command Task 3 uses; a script that passes every Task 1 test can fail on import after the freeze, forcing a second round."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "summary": "The source's required order (plan and sha256, coordinator approval, then build) and the approval for the change to what readers see are in no task or constraint."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "summary": "The 20,000 character cut removes the end of the diff, which is the tests, so readers may judge test protection without seeing any test; PLAN.md and results should say so."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "summary": "Known items are not required to be unmistakable, although check 4 was never read because reader models failed them; a failed probe leaves every flag unread."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "summary": "No closing path if the check stays incomplete and no second round is allowed or affordable; the frozen --rerun option gives FAIL (not shown)."}
{"id": "F6", "severity": "MINOR", "blocking": false, "summary": "The source's reason 'broken rows carry no time' is false: broken rows returned by the check carry measured seconds."}
{"id": "F7", "severity": "MINOR", "blocking": false, "summary": "The freeze commit must be limited to the freeze file, because .dev/tasks is always staged."}
```
