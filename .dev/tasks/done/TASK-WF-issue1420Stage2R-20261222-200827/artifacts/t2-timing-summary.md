# Task 2: the committed timing record

The seconds in `tests/ci_support/timings.json` come from the hosted run named in its `source_run`, not from this machine.

- Run: https://github.com/IronbellyOrg/IronClaude/actions/runs/51151346015 (workflow "Tests", branch `integration`, job "Test on Python 3.10", lane `big`, 4 workers).
- Commit of the record: `7959bdb7adda115c5ca85c070387ddb54ad5e8ff` (`commit` field of the file, read from the run's `record.json`).
- Built with: `uv run python scripts/ci_selection.py timings --from /tmp/impl/wf3/records/51151346015 --source-run <the run link>` (the four `timing-gw0.json` to `timing-gw3.json` files, 46,868 items). Output: "wrote tests/ci_support/timings.json: 1029 files, 602 slow items". `scripts/ci_selection.py` was not edited.
- Files in the record: 1,029. Files that `uv run python scripts/ci_selection.py inventory` lists in this checkout: 1,029. Timed files that are in the inventory: 1,028 (99.9 percent, the 95 percent criterion is met).
- Sum of all file seconds: 3,532.169 s (the sum of setup, call and teardown over all items; it is work time added over the 4 workers, not elapsed time).

## Two mismatches (both because this branch is behind the record's commit)

This branch holds `origin/integration` at `8f6e5411d`; the record is from `7959bdb7a`, six commits later (two of them merge commits).

- In the inventory but with no timing: `tests/vcs/test_precommit_spike.py`. It is also the file the record lists under `skipped_files`, so the hosted run did not time it. `file_seconds` gives it the mean of the recorded files.
- In the record but not in this checkout's inventory: `tests/skills/test_issue_template_consistency.py`. It exists at `7959bdb7a` and not at `8f6e5411d`. `file_seconds` ignores a timed file that is not in the inventory. The merge of `origin/integration` planned before the final commit brings it in.

## Ten heaviest files (seconds from the hosted run)

| Seconds | Items | File |
|---|---|---|
| 483.7 | 4,422 | tests/hooks/test_launch_level_guard.py |
| 483.0 | 379 | tests/hooks/test_launch_level_pre_push.py |
| 280.5 | 560 | tests/unit/test_ccsession_tag.py |
| 220.6 | 469 | tests/skills/test_closeout_protocol.py |
| 206.5 | 239 | tests/unit/test_ccsession_tiers.py |
| 181.2 | 433 | tests/skills/test_release_testing_record.py |
| 109.5 | 106 | tests/skills/test_release_testing_file_tests.py |
| 87.2 | 234 | tests/skills/test_release_protocol.py |
| 73.7 | 261 | tests/skills/test_issue_orca_worktree.py |
| 66.6 | 20 | tests/cli/reflect/test_shadow_exit_script.py |

## First partition after the record

`uv run python scripts/ci_selection.py partition --shards 8 --json` exits 0 and prints totals 483.667, 482.995, 428.151, 428.151, 428.15, 428.151, 428.151, 428.151 with files per shard 1, 1, 168, 169, 176, 171, 172, 171: the totals are not all equal, and the two heaviest files sit alone in shards 0 and 1. A whole file lands in one shard, so the heaviest file (483.7 s of work) sets a floor on the longest shard, whatever the shard count.

## Freeze

The record is not regenerated later in this plan. It stays as it is until the last final run of the hand-over (Task 13).

## Tests

`uv run pytest tests/ci_support -q`: the summary line is in `t2-test-summary.txt` (full output in `t2-test-output.txt`): 207 passed.
