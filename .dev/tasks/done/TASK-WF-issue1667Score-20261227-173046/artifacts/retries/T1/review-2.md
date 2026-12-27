Review result: both earlier blocking findings are fixed. I found one more missing limit in the plan file (`PLAN.md`), which the first review also missed.

| Status | Result |
|---|---|
| DONE | Checked both earlier findings and the change since the last review. Re-ran the two affected test files: 38 passed. |
| NEXT | Add the 120-second time limit of the hidden check to `PLAN.md` before the suite is frozen. |

**Earlier findings**

F1.1 resolved
F1.2 resolved

- **F1.1 (wrong "not finished" rule):** `.dev/eval-workspaces/exp-autonomy-suite/PLAN.md:21` now matches what the scorer does at `.dev/eval-workspaces/exp-autonomy-suite/score.py:69-70`. The new assertion at `.dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py:123-126` covers the case of six broken attempts.
- **F1.2 (missing spend and turn limits):** the figures at `.dev/eval-workspaces/exp-autonomy-suite/PLAN.md:37` match `.dev/eval-workspaces/exp-autonomy-suite/run.py:50-51`.

**Acceptance criteria**

All paths below are under `.dev/eval-workspaces/exp-autonomy-suite/`.

- T1.AC1 met: `tests/test_score.py:67`, `tests/test_score.py:94`
- T1.AC2 met: `tests/test_score.py:103`, `tests/test_score.py:110`
- T1.AC3 met: `tests/test_score.py:117`, `score.py:69`
- T1.AC4 met: `tests/test_score.py:130`, `score.py:36`
- T1.AC5 met: `tests/test_score.py:141`, `tests/test_score.py:147`
- T1.AC6 met: `tests/test_score.py:154`, `score.py:63`
- T1.AC7 met: `tests/test_score.py:162`, `score.py:53`
- T1.AC8 met: `tests/test_score.py:162`, `score.py:49`
- T1.AC9 met: `tests/test_score.py:168`, `score.py:50`
- T1.AC10 met: `tests/test_score.py:190`, `PLAN.md:9`
- T1.AC11 met: `tests/test_freeze.py:42`, `freeze.py:99`
- T1.AC12 met: `tests/test_freeze.py:31`, `tests/test_freeze.py:74`, `tests/test_freeze.py:85`
- T1.AC13 met: `tests/test_freeze.py:51`, `tests/test_freeze.py:61`
- T1.AC14 met: `tests/test_freeze.py:74`
- T1.AC15 met: T1.AC15@`tests/test_freeze.py:31`, T1.AC15@`tests/test_score.py:67`. The summary file `.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t1-test.md:4` records a pass, and my own run agrees.

**New finding**

F2.1 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/PLAN.md:37 anchor="the limits of `run.py`" chk=y,n,n,n family=plan-limits-missing fix=Add to the Limits section "The hidden check of a run ends at 120 seconds; running out of time counts as a failed hidden check." covers="`PLAN.md` states ... the limits of `run.py`": The plan leaves out the hidden check's 120-second limit (`.dev/eval-workspaces/exp-autonomy-suite/run.py:52`, applied at `run.py:433`). This limit can change a scored result, because the judge turns a timeout into the reason `hidden-check`, which fails the run (`.dev/eval-workspaces/exp-autonomy-suite/judge.py:445`). The freeze fingerprints `PLAN.md`, so adding it after the first scored run would mean running again.

Not checked: I did not re-review code that has not changed since the last review, apart from what the criteria and this finding needed. I changed no files.

END REVIEW
