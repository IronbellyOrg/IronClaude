Part 12, the last part of issue 1775.

## What changed

- **Launch-level guard (version 11).** It now refuses more: an unrecognised `gh` command, and the git command table, also apply when the program stands behind a listed wrapper option and its value. Behind those forms this includes commit-making actions such as `revert` and `update-ref`, adding a remote and writing settings.
- Nothing the old guard refused is allowed now (12,072 runs of old and new over the test commands).
- Each machine needs `superclaude install --force` before a new `/sc:issue --claim` passes, because the claim requires guard version 11.
- Some quoted text is now refused that was allowed before (design section 16, R23).
- The unused test fixture `run_create_stdout.json` is deleted, the project list example holds comments instead of one machine's paths, and the scripts README says what `make sync-dev` does.

## Tests

- New guard rows: failing on the old guard (247 failed, 146 passed), passing now.
- Two older test commands (`timeout -s KILL 30 git send-pack ...`) now expect the unrecognised-command message, the same as without the wrapper. Both are still asserted refused at all four levels.
- The new example-list test failed before the change and passes now.

## One outcome per finding

| Finding | Outcome |
|---|---|
| C-0009 | fixed in part 12 (fixture deleted) |
| C-0231 | fixed 3f15de4b5 (part 06) |
| C-0232 | fixed 1e5a36018 (part 11) |
| C-0244 | fixed e5d5f5e29 (issue 1786) |
| C-0258 | fixed 5896dd25c (part 10) |
| C-0696 | fixed 44eb82f19 (issue 1853) |
| C-0698 | fixed e15f01228 (part 05) |
| C-0699 | fixed in part (part 12, guard version 11): a listed wrapper option is now skipped together with its value, so the command rules of both command-line tools see the program behind it; known note: wrappers and spellings outside that list are still not seen, see section 16 of `docs/designs/sc-issue-launch-level-hook.md` |
| C-0700 | fixed in part a419ac2aa (part 03); known note: some forms are still allowed, see pull request 1941 |
| C-0701 | fixed in part a419ac2aa (part 03); the forms still not seen are known notes in pull request 1941 |
| C-0702 | fixed 44eb82f19 (issue 1853) |
| C-0703 | fixed ccba5a81e (part 07) |
| C-0709 | fixed ccba5a81e (part 07) |
| C-0747 | fixed e5d5f5e29 (issue 1786) |
| C-0748 | fixed in part ccba5a81e (part 07); known note: a task command that holds quotes, among other forms, still starts Python, see pull request 1910 |
| C-0749 | fixed 3f15de4b5 (part 06) |
| C-0750 | fixed e15f01228 (part 05); known note: a writer that waits more than half a second still appends, and a machine without `flock` is unchanged |
| C-0751 | fixed e15f01228 (part 05) |
| C-0752 | fixed e15f01228 (part 05) |
| C-0753 | fixed in part 71565a9fd (part 08); known notes: a session with pipe input, or with a launch record, among other cases, still starts Python, and the hook's time limit still lets the command run when it stops the hook |
| C-0754 | fixed in part c01e799b6 (part 04); known note: unusual spellings are still allowed, see section 16 of `docs/designs/sc-issue-launch-level-hook.md`, and a command that reads the stored login file is not blocked (pull request 1999) |
| C-0775 | fixed 1e5a36018 (part 11) |
| C-0776 | fixed 1e5a36018 (part 11) |
| C-0849 | fixed e5d5f5e29 (issue 1786) and 5896dd25c (part 10, which added `ic` to the file list) |
| C-0867 | fixed in part 44eb82f19 (issue 1853) and 2e8e3d343 (parts 01 and 02); known note: the launch guard, the worktree guard and the worker stop guard still do not read `ORCA_CLI_COMMAND`, listed open in pull request 1907 |
| C-0868 | known note, guarded by a4953a948 (part 09): the scanner copy stays; a test fails when the copies drift |
| C-0869 | fixed e15f01228 (part 05) |
| C-1052 | not a defect: `tests/hooks/test_launch_level_observations.py:453`, the seven skips record checks that need a real governed session |
| C-1053 | fixed a4953a948 (part 09) |
| C-1054 | fixed a4953a948 (part 09) |
| C-1096 | fixed in part a4953a948 (part 09): the push-hook tests no longer skip for finished work (skips for the machine they run on remain); known note: skip conditions for finished work remain elsewhere, among them `tests/vcs/conftest.py:505-506`, `tests/sweep/test_cli_contract.py:494-497`, `tests/review/test_review_handoff_prepare.py:328-330` and `tests/swarm/test_reduce.py:494-496` |
| C-1150 | fixed 5896dd25c (part 10) |
| C-1237 | fixed 1e5a36018 (part 11) |
| C-1292 | fixed e5d5f5e29 (issue 1786) |
| C-1375 | fixed e5d5f5e29 (issue 1786) |
| C-1376 | fixed 3f15de4b5 (part 06) |
| C-1402 | known note, guarded by a4953a948 (part 09): as C-0868 |
| C-1403 | fixed in part 12 (example list holds comments only) |
| C-1536 | fixed in part 12 (fixture deleted) |

## Known notes

- An existing `~/.claude/auggie-projects.txt` is never overwritten by the installer, so it keeps its old lines.
- From part 13 (pull request 2025): a failed input read before the launch record is read still allows the command; there is no time limit where `timeout` is missing, or on edit and Skill calls.

Refs IronbellyOrg/IronClaude#1775 (part 12)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
