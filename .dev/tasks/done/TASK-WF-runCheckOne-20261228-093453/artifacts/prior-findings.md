# Pre-execution review: plan for issue 1672 part 09 (freeze and run check 1)

## In plain words

Background: this plan finishes the runner for the "remove the fix, rerun its tests" check, locks its files, runs 40 past fixes and reports PASS or FAIL.
What each answer does: No answer needed. Verdict: FAIL, two blocking points, both small text changes at plan lines 69, 76 and 77.
Risks: unchanged, a route without a paid model reading loses two measured results, and reading can start when the worst-case cost exceeds the money left.

Plan: /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runCheckOne-20261228-091609/TASK-WF-runCheckOne-20261228-091609.md
Spec: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md
Code folder (short names below): /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/

## Blocking

**F1 (Missing). No reading allowed: two measured results are never reported.** Plan lines 69 and 77 skip `read`, `score` and `report` and do not ask results-1.md for the weakened tests caught or the median added seconds. Spec line 69 requires every line of the pass rule to be reported. Only `score.py:89-100` prints them, and `proof.py:177-181` stops without a locations file.
Fix: on that route results-1.md gives both figures against their limits (at least 10; at most 300 seconds) and says real problems and false alarms were not measured.

**F2 (Decision). The cost estimate is not the worst case.** Plan line 69 leaves out repeats of rejected replies; spec line 169 says "worst-case cost". One request can take three calls (`readers.py:137`). With 1 to 6 flags the plan computes 4.62 dollars and reads without asking; with every repeat it is 13.86 dollars for 21 calls against 5.54 left (only 18 calls are left, so the call limit would also stop it). The runner stops new calls at 10 dollars (`readers.py:138`), so overspend is at most one call.
Fix: get the coordinator's written word that "worst case" excludes repeats, or ask before any paid read when there is a flag. Say at line 76 whether a one-call overshoot is accepted.
Dissent: two of three reviewers graded this Medium because the plan states the gap openly. The formula is the fix an earlier review proposed. The merge graded it blocking.

## Medium

- F3. No-reading route: the end fingerprint check runs (`proof.py:221`) but nothing records it. Add one sentence to results-1.md.
- F4. Plan line 34: if no other .md file changed, an empty path list passed to `git diff` shows the whole diff, task records included. Skip that call and add a test.
- F5. The pre-read question shows dollars only; 18 of 40 calls are left. State calls needed and left too.

## Note

- F6. No acceptance check covers the plan-notes update (plan line 38), which cannot be made after the freeze.

## Coverage

13 of 15 requirements fully met by the plan (0.87, floor 0.90). The spec has no requirement ids, so all are inferred: artifacts/coverage-matrix.md. Per-case reporting (spec line 67) is left to part 12 and not counted.

## Inferred requirements (Pass 2)

The table with ids and spec lines is in artifacts/coverage-matrix.md.

## Grounding gaps

None.

## Limits

- Grades: first pass 0.55, reviewers 0.71, 0.66, 0.79. The grader and merge share model classes with the reviewers or are unknown; the plan author's model is unknown.
- The debate ran one round without its separate merge agent (its own status: partial). Its convergence score is 1.00 although reviewers differed on F2's grade.
- The newer review panel was not used (gateway model names).
- The review memory file was not updated, to keep this review-only. No tests, make targets or paid experiment calls were run.
