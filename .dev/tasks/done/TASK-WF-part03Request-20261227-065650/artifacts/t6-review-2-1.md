**Earlier blocking findings**

F1.1 resolved
F1.2 resolved
F1.3 resolved

**Acceptance criteria**

- **T6.AC1: met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_b_purity.py:149-153` covers the added `import os` and the added `formats.read_records` call. Lines 162-164 of the same file cover the added model name.
- **T6.AC2: unmet (F2.1, F2.2).** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:86` and `:88` each hold a statement the code contradicts. The README names all the new files (`/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/README.md:55-64`), and D1 to D12 are all recorded (`LEFT-OUT-RULES.md:71-82`).
- **T6.AC3: met.** All five records are in `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/artifacts/`:
  - `t6-all-tests.md:8` shows 849 passed.
  - `t6-lint.md:68` shows lint passing.
  - `t6-verify-sync.md:2-3` records the failure of the local mirror check.
  - `t6-ruff.md:8` shows ruff passing.
  - `t6-make-test.md:5` quotes the coordinator's answer to skip the full test run.
- **T6.AC4: met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/artifacts/t6-counts.md:23-26` shows 1209 added, 13 deleted, 1222 total (under 1500) and nothing changed out of scope.
- **T6.AC5: met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/artifacts/t6-red.md:17-18` shows the new test file failing (1 failed, 7 passed).

The added instruction is also met. `access_control` and `HTTPUnauthorized` are now protected, each has a test (`tests/test_protect.py:153-161`), and `LEFT-OUT-RULES.md:76` records the change.

**Findings**

F2.1 ac=T6.AC2 at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:88 anchor="each statement about a module is true of it"; /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:70 chk=y,y,n,n family=left-out-capitals fix=Say "a listed word joined directly behind capitals is not matched when it is all capitals or starts with a small letter (`DBPASSWORD`, `DBpassword`)". covers="each statement about a module is true of it": The known limit says a listed word joined directly behind capitals is not matched by the list. That is too wide. `DBPassword` and `HTTPToken` are also joined directly behind capitals, and the module matches both. Line 76 of the same file says so. The examples in brackets do not narrow the sentence.

F2.2 ac=T6.AC2 at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:86 anchor="each statement about a module is true of it"; /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:326 chk=y,y,n,n family=left-out-any-line fix=Say "any other line that is not blank and not a code-fence line" in both sentences. covers="each statement about a module is true of it": The text says any line that is not a ruling line, anywhere in a disprove reply, makes the reply unreadable. Blank lines and code-fence lines are not ruling lines, and the reader skips them. The find sentence has the same wording, although blank and fence lines are skipped there too (`reply.py:260`). This text was not changed since the last review.

I did not run any code or open the raw logs behind the saved run records. Both findings come from reading the source, and each is a one-sentence wording fix.
