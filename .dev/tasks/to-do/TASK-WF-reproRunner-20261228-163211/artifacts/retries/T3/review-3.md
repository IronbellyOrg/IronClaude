1e69c83c1abd4532f86b71e466d8468cd3c93353
# Spec compliance review: Task 3 (one session of the reproduce-first check)

I found no new problems, and the one earlier blocking problem is fixed. I give no verdict, as instructed.

## Earlier blocking finding

F2.1 resolved. This was the saved test file being cut at 200,000 bytes, with non-UTF-8 bytes replaced.

- **Reading:** the test file is now read with no size limit, and odd bytes are carried through unchanged (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py:135`, `:242`).
- **Saving:** it is written back the same way, and only the gateway's secret values are replaced (`session.py:257-261`, same folder).
- **Scoring:** the scorer reads and writes it the same way (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/repro.py:21`, `:29`).
- **New test:** it writes a file of about 240,000 bytes with a non-UTF-8 byte and compares the saved copy byte for byte (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py:497-504`). The old size limit would have failed it.
- **Test run:** the recorded result went from 77 passed to 78 passed (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-reproRunner-20261228-163211/artifacts/t3-test-4.md:8`).

## Acceptance criteria

In this table, `S` is `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/session.py` and `T` is `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py`.

| Criterion | What it requires | Mark | Citation |
|---|---|---|---|
| T3.AC1 | The session runs its own copy of the code and gets none of the parent's tokens | met | `S:188`, `T:291-302` |
| T3.AC2 | The two prompts differ by one paragraph and both end with the bug text | met | `S:109-110`, `T:307-316` |
| T3.AC3 | Sessions are isolated, edits are caught, and processes are stopped | met | `S:75-85`, `S:230-233`, `T:319-357`, `T:448-464` |
| T3.AC4 | Hitting a limit is told apart from a broken session | met | `S:152-177`, `T:365-393`, `T:467-473` |
| T3.AC5 | Saved outputs hold no secrets or linked files, and the test file changes only where a gateway value appears | met | `S:249-264`, `T:396-411`, `T:497-504` |
| T3.AC6 | The live path works against a stand-in proxy | met | `S:88-106`, `T:433-445` |
| T3.AC7 | No runtime id is read at start | met | `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/proof.py:192` |

## Deviations

Total: 0. There are no finding lines and no advisory correctness gaps.

## What the change could break

- The only other reader of saved session files that I found in the judging script reads the answer file, not the test file (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/repro_first/judge.py:48`).
- The saved figures leave the test text out, so the unusual bytes never reach the JSON output (`S:263`).

I did not run any tests or compare against the previous tree; I relied on the recorded test result and the current files. Criteria the change does not touch rest on the previous review, with only their locations spot-checked.
