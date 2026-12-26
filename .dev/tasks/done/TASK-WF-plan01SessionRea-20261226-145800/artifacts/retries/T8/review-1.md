2a0e252b6376ed97b535ff934e12c0d8b8039409 tree=d67553f2493fbb65021666cf5b517bde12338f6b review=r1-1
No earlier blocking findings were given, so there is nothing to mark resolved, open or regressed.

All 13 acceptance criteria are met, and I found no blocking finding. I ran the plan's test command myself with cache writing switched off: 144 passed. I also re-did the hand count of the big made-up package independently, and it agrees with the expected values in the test.

All paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1666/`.

**Acceptance criteria**

- T8.AC1 met: `.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t8-test-1.md:100` (15 failed, all with "module 'expcost.record' has no attribute 'rows'"). The raw log's sha256 matches the value in the artifact header.
- T8.AC2 met: `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:64` (every row compared to a written-out value; code at `.dev/eval-workspaces/exp-cost-recording/expcost/record.py:200`).
- T8.AC3 met: `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:100` (215 and 14 replies inside the window, 232 and 18 with the `other` row).
- T8.AC4 met: `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:110` (review rows for task 1, task 1 and empty task id; the early review has no row; `record.py:278` filters by the window).
- T8.AC5 met: `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:120`.
- T8.AC6 met: `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:134` (60, not 120) and `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:146` (300 for a 301-second gap); the rule is at `record.py:164`.
- T8.AC7 met: `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:156`.
- T8.AC8 met: `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:164`.
- T8.AC9 met: `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:176` (code at `record.py:261`).
- T8.AC10 met: `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:188`.
- T8.AC11 met: `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:210` (raised through `record.py:206`).
- T8.AC12 met: `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:88` (`main`) and `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:220` (`none`).
- T8.AC13 met: `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:238` (parses line by line) and `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:239` (no marker string); writer at `record.py:300`.

**Findings (none blocking; every check is no)**

T8-F1 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/record.py:278 anchor=none chk=n,n,n,n family=review-numbering fix=sort same-instant reviews by the position of their start call in the reply instead of by helper id: Two reviews started by one reply are numbered in alphabetical order of their helper ids, not in the order of the calls. A probe with helper ids `zz` (first call) and `aa` (second call) gave `aa` review number 1. The brief's instant rule gives both calls the same instant, so this does not contradict the brief. With real helper ids the order among reviewers started together is arbitrary but stable.

T8-F2 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/record.py:285 anchor=none chk=n,n,n,n family=review-row-round fix=leave as is, or say in the brief that a review row carries the round it was placed in: A `review` row placed inside a task also gets that task's round number in `round`. The brief names only `task_id` and `review` for this row and says fields are "empty when they do not apply". The test pins the filled value (`.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:79`). This is a reading of an unclear sentence, not a contradiction.

T8-F3 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/record.py:164 anchor=none chk=n,n,n,n family=number-form fix=start the sum at 0.0: A row with no events gets `work_s` as the whole number 0 instead of 0.0, so the written file shows `0` in one place and `0.0` in others. The values are equal and no criterion depends on the form.

**Constraints checked**

- `record.py` imports only `json`, `collections`, `datetime`, `pathlib` and its own package `expcost` (`record.py:6` to `record.py:18`).
- The diff touches only `.dev/eval-workspaces/exp-cost-recording/` and `.dev/tasks/`.
- No network or model call appears in the code or the tests.
- The one new error message names a reply id only (`record.py:230`).

Not checked: behaviour on real session files, more than one session file in a single call, and a reply copied into two helper files. My probes covered a nested review, a helper with no start call, a helper with no replies, and a helper nested under a helper with no start call; all behaved as the brief says.