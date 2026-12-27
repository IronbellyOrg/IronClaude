**Earlier blocking finding**

This was the case where too many or missing stand-ins (substitute token counts for calls that timed out), combined with a failed token ratio, gave the reason "lines 3" instead of "incomplete".

F1.1 resolved

Line 3 now gets the word "incomplete" whenever the stand-in condition fails, whatever the token ratio does (`/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/passrule.py:50`). Both cases are tested at `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_passrule.py:87-88`.

**Acceptance criteria**

In the citations below:
- `F` is `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove`.
- `P` is `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709`.

| Criterion | Mark | Citation |
|---|---|---|
| T1.AC1: one test for each numbers-only edge case | met | `F/tests/test_passrule.py:40-46` (line 1 edge cases), `:53-56` ("no signal"), `:59-61` (3 and 4 left-out cases) |
| T1.AC2: token limit, zero tokens for arm A, and stand-ins | met | `F/tests/test_passrule.py:66` and `:72-75`; `F/ftd/passrule.py:33-34` and `:50` |
| T1.AC3: one missed security defect fails line 2, and the reason is not "incomplete" | met | `F/tests/test_passrule.py:84`; `F/ftd/passrule.py:47-48` |
| T1.AC4: "protection", "incomplete", and listed lines for mixed failures | met | `F/tests/test_passrule.py:81-82` and `:89-90`; `F/ftd/passrule.py:57-63` |
| T1.AC5: saved failing and passing runs | met | `P/artifacts/t1-red.md:2-4`; `P/artifacts/t1-green.md:2-4`; the runs after the fix are at `P/artifacts/t1-red-2.md:26` and `P/artifacts/t1-green-2.md:8` |

**Findings**

None.

I did not run the tests or check the raw log hashes. The pass results come from the saved run records.
