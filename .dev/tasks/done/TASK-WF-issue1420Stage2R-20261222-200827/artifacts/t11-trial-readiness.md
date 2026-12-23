# Task 11: trial manifests S-01 and S-02 are complete

The remainder sets were chosen from the timing record `tests/ci_support/timings.json` (hosted run 51151346015, commit `7959bdb7a`; those seconds are from the hosted run, not from this machine). The ranking is the files of the record by seconds, descending, kept only when `scripts/ci_selection.py inventory` lists them in this checkout (1,027 of 1,029 record files), minus the guard file `tests/hooks/test_launch_level_guard.py`, every file under `tests/swarm/`, every file named in `S-03.txt` to `S-10.txt` (`tests/hooks/test_launch_level_pre_push.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/skills/test_release_protocol.py`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py`, `tests/cli/reflect/test_shadow_exit_script.py`, `tests/unit/test_ccsession_tiers.py`) and the two batch files `tests/skills/test_closeout_protocol.py` and `tests/unit/test_ccsession_tag.py`. 898 files remain in the ranking. S-01 takes the odd positions 1 to 15, S-02 the even positions 2 to 16. The serial-only file `tests/cli/test_verify_sync_hooks.py` is in no manifest.

## S-01 (batch file, then the remainder set)

| Position | Seconds | File |
|---|---|---|
| batch | | tests/skills/test_closeout_protocol.py |
| 1 | 54.1 | tests/engine/test_quiet_tick.py |
| 3 | 40.2 | tests/issue_watch/test_cycle.py |
| 5 | 38.4 | tests/engine/test_worker.py |
| 7 | 33.4 | tests/skills/test_release_testing_promote.py |
| 9 | 31.7 | tests/skills/test_release_testing_e2e_install.py |
| 11 | 29.2 | tests/hooks/test_launch_job_identity.py |
| 13 | 22.5 | tests/vcs/test_crash_points.py |
| 15 | 19.9 | tests/vcs/test_submodules.py |

## S-02 (batch file, then the remainder set)

| Position | Seconds | File |
|---|---|---|
| batch | | tests/unit/test_ccsession_tag.py |
| 2 | 49.7 | tests/hooks/test_estimate_agent_guard.py |
| 4 | 39.2 | tests/skills/test_release_testing_build_template.py |
| 6 | 33.6 | tests/pr_submit/test_merge_guard_scenarios.py |
| 8 | 32.7 | tests/pr_submit/test_conflict_scripts.py |
| 10 | 30.6 | tests/worktree_cleanup/test_archive.py |
| 12 | 27.2 | tests/lifecycle/test_launch_paths.py |
| 14 | 20.3 | tests/review/decide/eval/test_freeze.py |
| 16 | 19.5 | tests/identity/test_staging_parity.py |

## `uv run python scripts/ci_selection.py trials`

```
trials: 10 manifest(s) in /home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/ci_support/trials
  S-01: 9 entries
  S-02: 9 entries
  S-03: 4 entries
  S-04: 4405 entries
  S-05: 1 entries
  S-06: 1 entries
  S-07: 1 entries
  S-08: 3 entries
  S-09: 1 entries
  S-10: 1 entries
trials: ok
```

No manifest is marked incomplete and no overlap of selected tests was reported.

## `uv run python scripts/ci_selection.py trials --verify` (run alone in the background, bounded by `timeout 1500`; summary lines only)

```
verified: every id of S-01 collects
verified: every id of S-02 collects
verified: every id of S-03 collects
verified: every id of S-04 collects
verified: every id of S-05 collects
verified: every id of S-06 collects
verified: every id of S-07 collects
verified: every id of S-08 collects
verified: every id of S-09 collects
verified: every id of S-10 collects
trials: ok
```

Exit code 0.

## Notes

- The S-04 ids built from loop indexes are renamed by the later identity-only change, so `trials --verify` must be run again before each trial (the S-04 header says so).
- This branch is six commits behind the record's commit; two ranked files of the record are not in this checkout or have no timing (see `t2-timing-summary.md`). They are not among the 16 chosen.
