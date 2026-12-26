**Task 1 review: adding the two specification copies and the test scaffold**

This is the first review of this start, so there are no earlier blocking findings to mark.

All paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/`. In the citations:
- `E` = `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove`
- `A` = `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts`

**T1.AC1 (the copies match their sources byte for byte): met**
- `T1.AC1@A/t1-copies.txt:2-5` saves both source and copy pairs. I recomputed all four sha256 values and they match the saved ones.
- `T1.AC1@E/tests/test_scaffold.py:12-13` holds the same two digests.

**T1.AC2 (the tests pass, and the earlier failing run and the passing run are saved): met**
- `T1.AC2@A/t1-red.txt:2` records exit code 1, and `A/t1-red.txt:15-18` shows all three tests failing.
- `T1.AC2@A/t1-green.txt:2-5` records exit code 0 and 3 passed.
- I reran the tests with cache writing turned off and got 3 passed, exit 0 (`E/tests/test_scaffold.py:17-23`).
- File times agree with test-first order: the failing run was saved before the two copies and `ftd/__init__.py` were written.

**T1.AC3 (the start state was saved before the folder was created): met**
- `T1.AC3@A/t1-start.txt:2` holds commit `74166bceb2780e625b227a91e27f94e844af838e`, which is the current HEAD.
- `T1.AC3@A/t1-start.txt:3-4` holds an empty untracked-file remainder. Running the same filtered status now also leaves nothing.
- The start file was created at 18:26:02, and the delivery folder at 18:26:16.

**Finding lines:** none.

I did not review the text of `SPEC.md` or `DESIGN.md` beyond their digests, a search for sub-issue 1874 (no hits) and a few common secret patterns (no hits). The old state of the untracked files cannot be rebuilt, so the empty remainder rests on the saved file and today's matching status.
