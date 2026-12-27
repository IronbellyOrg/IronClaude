**Earlier blocking finding**

F1.4 resolved

The saved run now has a check for each clause of the new rules section, including the clause the finding named (the rule about which findings block, D1). It exits 0 and ends with "every clause has a check; words left over:" and nothing after it. I read the section against `catch.py`, `robustness.py` and `passrule.py` and found no statement that is wider or narrower than the code. I did not rerun the script or any test.

**Acceptance criteria**

Paths below are inside `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/`.

- **T5.AC1 (the purity and model-name tests catch bad copies): met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_score_purity.py:99`, with the model-name case at line 106 of the same file.
- **T5.AC2 (the README names each new file, and the rules section is true and checked by a saved run): met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/README.md:35`, `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:96`, `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-doc-checks.md:74`
- **T5.AC3 (the check runs, or the quoted message, are saved): met.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/`:
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-all-tests.md:3` (971 passed)
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-lint.md:3`
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-verify-sync.md:3`. This run failed with exit code 2 and is recorded as a failure. The differences it shows are in skill folders this task did not touch.
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-ruff.md:3`
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-make-test.md:5`
- **T5.AC4 (line counts below 1,500 and the scope check): met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-counts.md:16` (1,168 lines; the rows add up).
- **T5.AC5 (the failing run of the new test file is saved): met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-red.md:2`

**Findings**

F3.1 ac=T5.AC2 at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-doc-checks.md:5 anchor="`./artifacts/t5-doc-checks.md` holds that run" chk=n,n,n,n family=rules-doc-evidence fix=Optionally save the check script and the full output beside the record. covers="holds that run": The saved record shows 65 of the run's 76 output lines, and the check script exists only at `/tmp/ic1671/impl6/doc_checks.py`. The exit code and last line still show that every check passed, so nothing required is missing.

I did not confirm the two coordinator message ids against the original messages. The check script and the full run log are outside the files being published, so a later reader of the pull request cannot rerun that check.
