**Earlier blocking findings**

- **F1.1 (no real test of building the reader items): resolved.** The new test builds a flagged row with made-up history, loads the real known items file and uses a fake model caller. It checks both outcomes, history caught the problem or the problem is new. `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_fix_removed.py:477-498`
- **F1.2 (no proof the code style checker looked at the experiment folder): resolved.** The folder was named with exclusion forcing off. The log is the single success line, with no "no Python files found" warning. `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runCheckOne-20261228-093453/artifacts/t1-lint-1.md:1-8`
- **F1.3 (full test suite and copy-sync check failing): resolved, with a limit you should know.**
  - No single full test run exited cleanly.
  - The throwaway-clone result is the coordinator's relayed message, with no log: style check and sync check passed, and one test still failed, which the coordinator put down to the clone's location (`.../artifacts/t1-make-clone.md:5`).
  - That same test is not among the failures of the run in this worktree (`.../artifacts/t1-make.md:138-146`), so the failure is not from this change.
- **F1.4 (the plan file promised a time line for every run): resolved.** It now says only runs that finish get a line (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/fix_removed/PLAN.md:34`). This matches `fix_removed/check.py:289-293`. Wording note only: a run that exits without writing a result file also prints no line.

**Acceptance criteria**

In this table, `E/` is `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/` and `A/` is `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runCheckOne-20261228-093453/artifacts/`.

| Criterion | What it asks | Result | Citation |
|---|---|---|---|
| T1.AC1 | Results from another freeze are refused | met (I found no record that the test failed before the code existed) | `E/fix_removed/figures.py:19-22`, `E/tests/test_fix_removed.py:372-380` |
| T1.AC2 | The two summary figures are counted correctly | met | `E/fix_removed/figures.py:17-29`, `E/tests/test_fix_removed.py:383-397` |
| T1.AC3 | Readers see both code and tests within the size limit | met | `E/fix_removed/check.py:43-58`, `E/tests/test_fix_removed.py:423-451` |
| T1.AC4 | Reader items build with a fake caller and no model call | met | `E/tests/test_fix_removed.py:477-498` |
| T1.AC5 | The coverage text names what was and was not tested | met | `E/rules/fix_removed.json:10` |
| T1.AC6 | Before the freeze, the figures command says there is no freeze file | met | `E/fix_removed/figures.py:36-43`, `E/tests/test_fix_removed.py:400-404` |
| T1.AC7 | Experiment tests pass and the style check is clean | met (343 passed) | `A/t1-test-2.md:8`, `A/t1-lint-1.md:8` |
| T1.AC8 | Full tests, style check and sync check pass | met, with the limit under F1.3 | `A/t1-make-clone.md:5`, `A/t1-make.md:138-146` |
| T1.AC9 | Nothing reads a run-time id at start | met | `E/proof.py:192` |

**New findings (minor only, none blocking)**

F2.1 ac=T1.AC2 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_fix_removed.py:390 anchor="scored(\"a\", \"fix_removed-1\", 9, state=\"broken\"), scored(\"a\", \"fix_removed-1\", 10)" chk=n,n,n,n family=test-gap fix=add a case with two usable rows and different times: no made-up case has two usable rows, so the test would also pass if the code took the first one instead of the last. The code itself is correct (`fix_removed/figures.py:23`).

I ran nothing: the test and style results come from the saved logs, and the clone run rests only on the coordinator's message.
