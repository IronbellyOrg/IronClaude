review: 3 of 4

## In plain words

Background: this is the third review of the plan that makes the two safety guards recognise the program name `orca-ide` (sub-issue 1816 of issue 1775). It checks what changed since the second review and whether that review's five blocking faults are fixed.
What each answer does: No answer needed. The verdict is PASS; the three coordinator questions stay inside the plan's approval step.
Risks: nothing was run. Two earlier Medium test gaps are still in the plan.

| Status | Result |
|---|---|
| DONE | All five earlier blocking faults are fixed; no new blocking fault found. |
| NEXT | None for this review. |

Paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1775/`.

- CANDIDATE: `.dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-082253/TASK-WF-plan01GuardNames-20261225-082253.md`
- BASELINE: `.dev/tasks/archive/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md`

## Step 1: evidence (from the supplied `diff -w`)

```text
BEFORE (baseline)
< slug: ...071659
< ... the worker merges `origin/integration`, then runs the full suite once with `make test` ...
< - Handoff to the pull request: ... every verdict that changed; and ...
< - ... The other three test files import both (...)
< ... shows as failing: ... and the new stale case for version 6.
< - The second-pass allowed rows, the allowed `orca-ide` forms and the not-Orca cases pass ...
< ... stay failing until then.
< ... test_issue_orca_worktree.py tests/skills/test_release_testing_baselines.py -q` passes ...
< - `uv run pytest tests/skills/test_release_testing_baselines.py -q` passes ...
< ... If the reply does not allow it, run neither, write that fact ... was not run locally ...
< ... `./artifacts/t6-sync.log` shows either both sync commands passing or the recorded reason ...

AFTER (candidate)
> slug: ...082253
> - One known exception needs a yes. ... If the answer is no, or none is on record, do not start Task 2 ... (M5)
> - ... the worker runs the full suite once with `make test` ...
> - The worker never merges, because the guard refuses a merge at every launch level. ... (M2)
> - After any update, confirm each line this plan names by its text ... (M2)
> - After an update made later than the full run, run `make sync-dev` and `make verify-sync` again ... (M2)
> - Handoff ... every verdict that changed (including the class above that becomes allowed) (M5) ...
> - ... Only `..._worker.py` and `test_require_orca_worktree_agent.py` ... import from there, and each only the names it uses ... (M1)
> - one test of the class that the Constraints say becomes allowed ... (M5)
> ... and the test of the newly allowed class (M5).
> - ... (all but the test of the newly allowed class) (M5) ...
> ... So do the plugin tests of `tests/skills/test_release_testing_baselines.py`; do not change the saved baseline ... (M3)
> ... `-k "not plugin" -q` pass (M3) ...   (Task 2 and Task 5)
> ... If the reply does not allow it, or says nothing about it, run neither, leave Task 6 open, and stop and ask ... (M4)
> - the whole baseline file ... `t6-baselines.log`. (M3)
> - `./artifacts/t6-baselines.log` shows no failure. (M3)
> ... shows both sync commands passing; without that, Task 6 is not done (M4).
```

## Prior blocking findings

| Earlier fault | Status | Why |
|---|---|---|
| M1: an unused import would fail the lint check | resolved | Only the two test files that run lists a second time import the shared names, and only what each uses. No other file is told to use them. |
| M2: the plan ordered a merge the guard refuses | resolved | The merge is gone. The guard allows `git rebase` (guard line 854; test expectation at `tests/hooks/test_launch_level_guard.py:4257`). The follow-up checks, rerun and no-push rule are stated. |
| M3: a test file was required to pass before it could | resolved | All seven test functions that read the plugin copy have "plugin" in their names, and no other test in the file does, so `-k "not plugin"` leaves them out. The whole file runs after the copies in Task 6. Only the two guard scripts have plugin copies among the changed source files. Traced by reading. |
| M4: a written reason could replace passing sync checks | resolved | With no yes, Task 6 stays open. The acceptance line now requires both commands to pass. |
| M5: one command class became allowed without consent | resolved | The plan names the class, needs the owner's yes before Task 2, tests it and lists it in the pull request. |

On the newly allowed command (M5), traced by reading:
- Today the `orca-ide` form is refused and the `orca` form is allowed. After Task 2 both are allowed, so the new test fails before the change and passes after it.
- The described class matches what guard lines 597-679 would newly allow.

## follow-up candidates

No new Medium finding in the changed lines.

- **F1 (Note, origin=changed).** The branch update does not say that the worker must pause and ask the coordinator to update after the commit, or what to do on a rebase conflict.
- **F2 (Note, origin=unchanged).** The list of tests expected to fail leaves out the three refused forms of the same-message comparison test, which also fail before the fix. The next acceptance line still makes the worker record every failure, so nothing is blocked.
- **F3 (earlier M6, origin=unchanged).** Some existing lists still get no second run with `orca-ide`, for example the refused completion messages at `tests/hooks/test_launch_level_guard_worker.py:216-231`.
- **F4 (earlier M7, origin=unchanged).** The second run of blocked worktree commands still does not say it compares the refusal text.

The earlier report graded F3 and F4 Medium. They are Notes here only because of the limited review surface; keep them for the Medium repair pass.

## What I covered

I read the candidate, baseline, prior report and source in full. I also read the relevant parts of the guard, the worker test file, the release baseline test and the launch text. I did not run any test, lint or hook, or recheck the earlier Notes.

Self-check: the quoted AFTER fragments were found in CANDIDATE and the BEFORE fragments in BASELINE, so the roles are not swapped.

verdict: PASS

scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "either the coordinator updates the branch, or the worker runs `git fetch`", "refs": [], "claim": "The plan does not say that the worker pauses for a coordinator-made update after the commit, or what to do on a rebase conflict."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`./artifacts/t1-red.log` shows as failing: the second-pass refused rows", "refs": [], "claim": "The expected-failure list omits the three refused forms of the comparison test, which also fail before the fix."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "the list of every other blocked word (lines 283 to 307) and the read-only allowed list", "refs": [], "claim": "Some existing lists, such as the refused completion messages, are never run a second time with orca-ide."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "in `tests/hooks/test_require_orca_worktree_agent.py`: `BLOCKED` (line 57) and `ALLOWED` (line 101).", "refs": [], "claim": "The second run of blocked worktree commands is not told to compare the refusal text, so an exit-code-only check could pass rows before the fix."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
{"prior": "M4", "status": "resolved"}
{"prior": "M5", "status": "resolved"}
```
