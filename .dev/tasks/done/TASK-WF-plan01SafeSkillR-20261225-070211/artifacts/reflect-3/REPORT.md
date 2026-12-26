review: final, outside the 4-review cap

verdict: PASS (with notes)

There is no blocking finding and there is one Medium. All four earlier Medium ids (R1:F1, R2:M1, R2:M2, R2:M3) are repaired. A launch guard blocked sending this to `team-lead` as a message, so it exists only in this reply.

Candidate: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/TASK-WF-plan01SafeSkillR-20261225-070211.md`

## Step 1: evidence block

BEFORE (baseline; long lines shortened with "...", quoted parts are word for word)
```
< slug: TASK-WF-plan01SafeSkillR-20261225-065637
< ... and always passes `target_path` (or `--target`) under `tmp_path`. ...
< - `test_interrupted_swap_keeps_the_old_skill` (B3): ... asserts the old skill is at its place with its old bytes.
< - Delete the temporary folder when both renames succeeded with no exception, ... on standard error before an interrupt is raised again. (B3)
```
AFTER (candidate)
```
> slug: TASK-WF-plan01SafeSkillR-20261225-070211
> - For whoever opens the pull request (M3): paste the failing lines of `./artifacts/t1-failing.log` into it, and close sub-issue 1799 with those lines, the passing run (`./artifacts/t4-passing.log`) and the by-hand results (`./artifacts/t2-by-hand.log`, `./artifacts/t3-by-hand.log`).
> ... always passes `target_path` (or `--target`) inside that temporary home. ... files are put in the home before the first snapshot, and the copy, swap and put-back tests call with `force=True` on an installed old skill (M1).
> ... A third case (the second rename raises `KeyboardInterrupt` and the put-back rename raises `OSError`) asserts instead that the old copy is still at `<temp>/old` and that standard error holds that path (R1:F1).
> ... Every delete of the temporary folder uses `ignore_errors=True`, so a failed delete never raises or changes the result (M2).
```

## Findings

- **F1. Medium, origin=changed: the plan does not say when to close sub-issue 1799.**
  - Candidate line 28 gives the closing to "whoever opens the pull request" with no timing.
  - Someone following it could close the sub-issue when the pull request opens, before the fix is merged.
  - `source.md:125` says what to close it with, not who does it or when.
  - Fix: add "after the pull request merges".

## Checked and found sound

- **Third interrupt case:** it agrees with the replace rules (candidate lines 92-93). A failed put-back must still pass the Ctrl-C on and print the old copy's path. Today's code renames nothing, so this case fails before the fix.
- **Target inside the compared temporary home:** on today's code the `..` and `../hooks` cases delete only folders the test itself created (`src/superclaude/cli/install_skill.py:47-48`). The snapshot sees the loss and nothing real is at risk. The `../x` case, which is meant to pass already, still does.
- **Ignoring delete errors:** this is consistent with the copy-failure rule, the checks that no `.install-*` folder is left, and the handling of a failed first rename.
- **Considered and not reported:** the full-path case only requires its scratch folder to be under the test folder, so the snapshot may not cover it. The result check still fails on today's code, and no plausible fix would pass it wrongly.

## Coverage

- **Read:** the candidate, the supplied diff, `source.md`, baseline lines 1-95 (the removed lines are there), `install_skill.py`, `install_skills.py`, the revision log, both earlier review reports (the older one by search) and the package's hooks folder listing.
- **Scope:** the four changed hunks and what they touch.
- **Not done:** nothing was run, and I did not verify the sha256 values.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "close sub-issue 1799 with those lines", "refs": ["source.md:125"], "claim": "Medium: the line gives closing the sub-issue to the pull request opener with no timing, so it could be closed before the fix is merged."}
```
