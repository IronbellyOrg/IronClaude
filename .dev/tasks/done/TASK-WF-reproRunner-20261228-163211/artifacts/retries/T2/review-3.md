1e69c83c1abd4532f86b71e466d8468cd3c93353
**Review of Task 2 (scoring a reproduction by script), from start commit 1e69c83c1abd4532f86b71e466d8468cd3c93353**

No earlier blocking findings were given, so there are no status lines. Paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/`.

**Acceptance criteria**

**T2.AC1: met.** A test is right only if it fails in its own body before the fix and passes with it. Citation: `repro_first/repro.py:18-36`.
- A missing or linked test file is wrong (`repro_first/repro.py:21-23`, `repro_first/session.py:133-134`).
- A hang or a process exit is wrong, not a broken row, because the runner's error is caught and scored as wrong (`repro_first/repro.py:30-33`, `fix_removed/check.py:211-214`).
- A failure that is only a missing name does not count (`repro_first/repro.py:35`, `fix_removed/check.py:219-220`).
- Tests for these cases: `tests/test_repro_first.py:196-210`, `:249-256`, `:259-269`.

**T2.AC2: met.** For an already fixed bug, only an answer starting "CANNOT REPRODUCE", in any case, is right. For a reproducible bug that answer is wrong. Citation: `repro_first/repro.py:14-15` and `:39-43`; tests at `tests/test_repro_first.py:213-225`.

**T2.AC3: met.** The control rows have the nine required fields and role `control`. A row is `broken` if its bad test is scored right, or if the known good test is scored wrong. Citation: `repro_first/check.py:78-80` and `:103-119`; test at `tests/test_repro_first.py:228-239`. Both rows must be `ok` for anything to proceed (`proof.py:79-80`, `score.py:70-71`).

The saved run of the whole experiment folder shows 451 tests passed: `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/artifacts/t5-test-4.md:8`.

**Findings (minor only)**

F2.1 ac=T2.AC3 at=repro_first/check.py:117 anchor="`ok` only when the always-failing and the always-passing test are both scored wrong" chk=n,n,n,n family=control-row-state fix=none needed; if a literal reading is wanted, give both rows `ok` only when both bad tests are wrong: each row's state depends on its own bad test (and the good one), so one row can read `ok` while the other is `broken`. Nothing changes in practice, because both places that read the rows refuse if either one is not `ok`.

I did not run anything (no shell), so the test result comes from the saved run. No blocking risk found for this task.
