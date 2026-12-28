# Issue 1775, part 12 (last): wording, tidying and the finding list

Refs IronbellyOrg/IronClaude#1775 (part 12). Base: origin/integration 5896dd25c658. Findings C-0747, C-1375, C-0244, C-1292, C-0258, C-0849, C-0009, C-1536, C-1403.

## State found on the base

- C-0747, C-1375, C-0244 (hooks README named the plugin folder) and C-1292, C-0849 (scripts README, same) are already fixed by 6f1f7e73 (issue 1786). Both files now name `src/superclaude/` as the source.
- C-0258 (scripts README omits `ic`) is already fixed by part 10 (5896dd25c658): the list is `ic`, the only script in the folder.
- Still open: the fixture (C-0009, C-1536), the example list (C-1403), and the scripts README does not mention `make sync-dev`.

## Required change

- Delete `tests/run_ledger/fixtures/run_create_stdout.json` (no use outside `.dev/`; its content lives inside `posttooluse_run_create.json`).
- `src/superclaude/hooks/auggie-projects.txt.example`: replace the two machine paths with comment lines that say what to put there (one absolute project path per line).
- New test `tests/hooks/test_auggie_projects_example.py`: every line of the example that is not blank is a comment. It fails before the change.
- `src/superclaude/scripts/README.md`: say to run `make sync-dev` after an edit, and that it copies nothing from this folder (`superclaude ic` runs `ic` from the package).
- The pull request text holds one outcome for every one of the 39 findings, as in the list below.

Not edited: `src/superclaude/hooks/README.md` (already correct), installed files. An existing `~/.claude/auggie-projects.txt` is never overwritten by the installer, so it keeps its old lines (known note).

## One outcome per finding (39)

Each commit is the merge commit on `integration`.

| Finding | Outcome |
|---|---|
| C-0009 | fixed in part 12 (fixture deleted) |
| C-0231 | fixed 3f15de4b5 (part 06) |
| C-0232 | fixed 1e5a36018 (part 11) |
| C-0244 | fixed 6f1f7e73b (issue 1786) |
| C-0258 | fixed 5896dd25c (part 10) |
| C-0696 | fixed 44eb82f19 (issue 1853) |
| C-0698 | fixed e15f01228 (part 05) |
| C-0699 | not a defect: `launch-level-guard.sh:863`, a `gh` word that is not the program of its command part passes by the accepted, tested design |
| C-0700 | fixed a419ac2aa (part 03) |
| C-0701 | fixed in part a419ac2aa (part 03); the forms still not seen are known notes in pull request 1941 |
| C-0702 | fixed 44eb82f19 (issue 1853) |
| C-0703 | fixed ccba5a81e (part 07) |
| C-0709 | fixed ccba5a81e (part 07) |
| C-0747 | fixed 6f1f7e73b (issue 1786) |
| C-0748 | fixed ccba5a81e (part 07) |
| C-0749 | fixed 3f15de4b5 (part 06) |
| C-0750 | fixed e15f01228 (part 05) |
| C-0751 | fixed e15f01228 (part 05) |
| C-0752 | fixed e15f01228 (part 05) |
| C-0753 | fixed in part 71565a9fd (part 08); known note: a session with pipe input, or with a launch record, still starts Python |
| C-0754 | fixed c01e799b6 (part 04) |
| C-0775 | fixed 1e5a36018 (part 11) |
| C-0776 | fixed 1e5a36018 (part 11) |
| C-0849 | fixed 6f1f7e73b (issue 1786) |
| C-0867 | fixed 44eb82f19 (issue 1853) and 2e8e3d343 (parts 01 and 02) |
| C-0868 | known note, guarded by a4953a948 (part 09): the scanner copy stays; a test fails when the copies drift |
| C-0869 | fixed e15f01228 (part 05) |
| C-1052 | not a defect: `tests/hooks/test_launch_level_observations.py:453`, the seven skips record checks that need a real governed session |
| C-1053 | fixed a4953a948 (part 09) |
| C-1054 | fixed a4953a948 (part 09) |
| C-1096 | fixed a4953a948 (part 09) |
| C-1150 | fixed 5896dd25c (part 10) |
| C-1237 | fixed 1e5a36018 (part 11) |
| C-1292 | fixed 6f1f7e73b (issue 1786) |
| C-1375 | fixed 6f1f7e73b (issue 1786) |
| C-1376 | fixed 3f15de4b5 (part 06) |
| C-1402 | known note, guarded by a4953a948 (part 09): as C-0868 |
| C-1403 | fixed in part 12 (example list holds comments only) |
| C-1536 | fixed in part 12 (fixture deleted) |

Also open from part 13, not one of the 39: a failed input read before the launch record is read still allows the command (stated in pull request 2025).

## Acceptance checks

- The new test fails before the change and passes after.
- The reference search for `run_create_stdout` shows no line outside `.dev/`.
- The finding list in the pull request text holds each of the 39 ids of the issue exactly once, and every commit named in it is on `integration`.
- No guard, hook script or check changes. `make sync-dev`, `make verify-sync` (on a fresh copy), `make lint`, the format check and the named tests pass.
