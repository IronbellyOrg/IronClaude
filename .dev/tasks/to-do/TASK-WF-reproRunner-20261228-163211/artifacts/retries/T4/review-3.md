1e69c83c1abd4532f86b71e466d8468cd3c93353
**Earlier blocking finding**

F4.2 resolved

The "3 wrong results" check now sits just before each new session starts (`repro_first/check.py:174-178`), so a half-run bug can no longer start one. Bugs whose sessions are all finished are still scored, because `one` returns the recorded session first (`check.py:169-170`). The new test resumes a half-run bug after 3 wrong results and expects a stop with no new session (`tests/test_repro_first.py:719-731`).

**Acceptance criteria**

All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/`.

- **T4.AC1 (which version of the bug session runs, and in what order): met.** `repro_first/check.py:227-230`, `tests/test_repro_first.py:542-551`.
- **T4.AC2 (retries, replacement bugs, resume, which row is returned): met.** `repro_first/check.py:168-190`, `check.py:193-200`, `check.py:222-252`, `tests/test_repro_first.py:580-593`.
- **T4.AC3 (money limit and sessions left half-started): met.** `repro_first/check.py:154-164`, `check.py:173`, `check.py:179-181`, `tests/test_repro_first.py:604-624`.
- **T4.AC4 (stop after 3 wrong results or before a third replacement): met.** `repro_first/check.py:174-178`, `check.py:240-241`, `tests/test_repro_first.py:596-601`, `test_repro_first.py:627-635`, `test_repro_first.py:719-731`.
- **T4.AC5 (new journal per frozen round, no fake run in the real folder, no mixing fake and live): met.** `repro_first/check.py:131-140`, `check.py:258-259`, `tests/test_repro_first.py:638-660`.

**Findings**

None, blocking or minor.

I did not run anything. The test result (95 passed) comes from `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/artifacts/t4-test-3.md`, and I did not open its raw log. With no shell, I also could not confirm that the files the plan says not to edit are unchanged.
