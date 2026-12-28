1e69c83c1abd4532f86b71e466d8468cd3c93353
**Reflect review: Task 2 (score a reproduction by script), first review**

There are no earlier blocking findings, so there are no status lines.

**Acceptance criteria**

All paths below start with `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/`.

- **T2.AC1 (which test files score right or wrong): unmet (F1.1).**
  - The right, always-fails, always-passes, missing-name, hang and process-exit cases are coded and tested: `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py:189-204`.
  - The linked-file case has neither code nor a test in this task: `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/repro.py:17-20`.
- **T2.AC2 (the "CANNOT REPRODUCE" answer): met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/repro.py:38-40` and `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py:207-219`.
- **T2.AC3 (the two control rows): met.**
  - Code: `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/check.py:73-75` and `:98-106`.
  - Test: `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py:222-233`.
  - Each row is judged on its own test. The caller refuses any row that is not `ok` (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/proof.py:79-80`), so both tests must be scored wrong.

**Findings**

F1.1 ac=T2.AC1 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/repro.py:17 anchor="a linked test file is wrong" chk=y,n,n,n family=linked-test-file fix=Add a test where `test_repro.py` is a link to an otherwise good test and assert it scores wrong, reading it through code that refuses links (the `plain` helper now at `repro_first/session.py:98-102` can be reused) covers="a linked test file is wrong": The scorer receives only the file's text and nothing in this task refuses a link, and none of the 45 tests covers a linked file.

F1.2 ac=T2.AC1 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py:193 anchor="one that fails only for a missing name" chk=n,n,n,n family=missing-name-test fix=Make the made-up fix also add `double`, so the test fails before the fix only because the name is missing and passes after it: The current case calls a function that is missing both before and after the fix, so it scores wrong even if the missing-name rule at `repro.py:32` is deleted. The rule itself is present and correct on reading.

**Correctness gaps (advisory, non-gating)**

| # | Correctness gap | Location | Sibling disagreement | Evidence |
|---|---|---|---|---|
| 1 | A fault of this machine during the test run (for example pytest failing to start) is scored as a wrong reproduction. Both controls still report `ok`, because they only expect "wrong". | `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/repro.py:29-30` | A failed import check raises an error (lines 24-25), but a failed test run returns "wrong" | `repro.py:24-30`, `check.py:102-105`. The plan asks only for the two negative controls. A third control with a test that should score right would catch this. |

**Notes**

- **The files changed while I was reviewing.** `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py` was 34 lines on my first read and 229 lines later. It now holds what looks like Task 3 work (running one session). I did not audit that code as part of Task 2, and someone should confirm that writing during this review was intended.
- **Test evidence:** `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/artifacts/t2-test.md` records 45 passed, which matches the number of test cases I counted in the test file. I could not rerun them.

Not checked: lint, the full test suite and the Task 3 code. The main risk is that the tree was still changing, so line numbers may have moved.
