# Task 6: the guard test set on version 8, and the other checks

## The guard test set, before and after

| Run | Tree | Passed | Failed | Record |
|---|---|---|---|---|
| Before (Task 1) | HEAD 71565a9fd, nothing changed | 5455 | 0 | `./artifacts/t1-before.md`, `./artifacts/t1-before-run.md` line 8 |
| After (this task) | all changes of Tasks 1 to 6 | 5528 | 0 | `./artifacts/t6-test-run.md` line 8 |

- Command, both runs: `uv run pytest <the eight files of the guard test set> -q -p no:cacheprovider` (the after run with `-rf --tb=line`).
- The 73 added tests: 20 of Task 1, 52 of Task 2 and 1 of Task 3 (the row `wrong-version-line-seven`). The Task 3 pins pass. The speed tests passed in both runs.

## Changes of this task

- `src/superclaude/hooks/scripts/launch-level-guard.sh` line 10 reads `# launch-level-guard-version: 8`; the plugin copy is byte equal (`cmp` status 0).
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` line 1022: `GUARD_VERSION_LINE = "# launch-level-guard-version: 8"`. Nothing else in the file changed.
- `tests/skills/test_issue_orca_worktree.py`: the guard text that `launch_scene` writes is version 8.
- The pre-push stamp is unchanged: `src/superclaude/hooks/scripts/launch-level-pre-push.sh` line 2 reads `# launch-level-pre-push-version: 6`, `orca_worktree.py` line 1023 reads `L2_VERSION_LINE = "# launch-level-pre-push-version: 6"`, and no test line that names the pre-push stamp is in the diff.

## Old against new

- Summary: `./artifacts/t6-old-new.md`. 1079 distinct inputs, 28 of them replayed with no launch record, 4232 replays. Refused results: old script 2601, new script 2637. Differences: 36, all "allowed before, refused now", all of them the nine new commands of Tasks 1 and 2 at the four levels. No result turned from refused to allowed. The control input `gh pr merge 5` gets the merge message from both scripts at all four levels.
- Tools, outside git: `.dev/eval-runs/issue-1775/plan03/record_plugin.py` (the pytest plugin), `replay.py`, `inputs.b64` (4922 recorded inputs), `results.jsonl` (every replay result), `guard-old.sh` (the guard of commit 71565a9fd, checked byte equal against that commit) and `guard-new.sh` (the changed guard). The recording run of the two test files with the plugin: 4854 passed.

## Other checks

- `make sync-dev`: status 0 (`./artifacts/t6-make-sync-dev.md`).
- `make verify-sync`: status 0 (`./artifacts/t6-make-verify-sync.md`).
- `make lint`: status 0 (`./artifacts/t6-make-lint.md`).
- Start state: `orca_worktree.py` line 1170 still compares the lines of the installed guard with the constant and reads no runtime id.
