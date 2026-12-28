# Issue 1775, part 12 (last): wording, tidying and the finding list

Refs IronbellyOrg/IronClaude#1775 (part 12). Base: origin/integration 5896dd25c658. Findings C-0747, C-1375, C-0244, C-1292, C-0258, C-0849, C-0009, C-1536, C-1403, and C-0699 (added on the coordinator's order).

## State found on the base

- C-0747, C-1375, C-0244 (hooks README named the plugin folder) and C-1292, C-0849 (scripts README, same) are already fixed by 6f1f7e73 (issue 1786). Both files now name `src/superclaude/` as the source.
- C-0258 (scripts README omits `ic`) is already fixed by part 10 (5896dd25c658): the list is `ic`, the only script in the folder.
- Still open: the fixture (C-0009, C-1536), the example list (C-1403), and the scripts README does not mention `make sync-dev`.

## Required change

- Delete `tests/run_ledger/fixtures/run_create_stdout.json` (no use outside `.dev/`; its content lives inside `posttooluse_run_create.json`).
- `src/superclaude/hooks/auggie-projects.txt.example`: replace the two machine paths with comment lines that say what to put there (one absolute project path per line).
- New test `tests/hooks/test_auggie_projects_example.py`: every line of the example that is not blank is a comment. It fails before the change.
- `src/superclaude/scripts/README.md`: say to run `make sync-dev` after an edit, and that it copies nothing from this folder (`superclaude ic` runs `ic` from the package).
- `src/superclaude/hooks/scripts/launch-level-guard.sh`: the unknown-command rule of the GitHub tool also applies when the tool is the program behind a listed wrapper option and its value. It only adds refusals: the old condition stays and a second one is joined to it. The subcommand table of the version tool gets the same second condition (coordinator's order). Raise the guard version to 11 where the last raise (c01e799b6) did.
- The pull request text holds one outcome for every one of the 39 findings, as in the list below.

Not edited: `src/superclaude/hooks/README.md` (already correct), installed files. An existing `~/.claude/auggie-projects.txt` is never overwritten by the installer, so it keeps its old lines (known note).

## One outcome per finding (39)

Each commit is on `integration`.

| Finding | Outcome |
|---|---|
| C-0009 | fixed in part 12 (fixture deleted) |
| C-0231 | fixed 3f15de4b5 (part 06) |
| C-0232 | fixed 1e5a36018 (part 11) |
| C-0244 | fixed e5d5f5e29 (issue 1786) |
| C-0258 | fixed 5896dd25c (part 10) |
| C-0696 | fixed 44eb82f19 (issue 1853) |
| C-0698 | fixed e15f01228 (part 05) |
| C-0699 | fixed in part 12 (guard version 11): a listed wrapper option is now skipped together with its value, so the command rules of both command-line tools see the program behind it; known note: wrappers and spellings outside that list are still not seen, see section 16 of `docs/designs/sc-issue-launch-level-hook.md` |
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

Also open from part 13, not one of the 39: a failed input read before the launch record is read still allows the command (stated in pull request 2025, which also lists no time limit where `timeout` is missing and on edit and Skill calls).

## Acceptance checks

- The new test fails before the change and passes after.
- The reference search for `run_create_stdout` shows no line outside `.dev/`.
- The finding list in the pull request text holds each of the 39 ids of the issue exactly once, and every commit named in it is on `integration`.
- The only guard change is the added refusals of the two subcommand tables; no check refuses less. `make sync-dev`, `make verify-sync` (on a fresh copy), `make lint`, the format check and the named tests pass.
