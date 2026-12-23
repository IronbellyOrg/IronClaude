# Timing evidence for stage 3 (measured 2026-12-23 from hosted runs, read-only)

Sources: `gh run view <id> --repo IronbellyOrg/IronClaude --json jobs` and `--job <job> --log` for runs 51233989560 (integration 93bc85e32, all green), 51228745749 (integration 3e5c11811, all green), 51236940240 (integration 28d5ec0c9, red) and 51236604745 (integration 6f3e01766, red). Log times are from GitHub's line stamps; setup is the job start to the pytest command, collect is the pytest command to the first result, tests is the first result to the pytest summary. No file of these runs was downloaded as an artifact.

## Job times of the green runs (seconds)

| Run | Plan | Shards (7) | Gate | Test Summary | Total wait (first job start to summary end) |
|---|---|---|---|---|---|
| 51233989560 | 49 | 192 to 303 | 40 | 36 | about 580, with queue gaps of 53 s before the gate and 93 s before the summary |
| 51228745749 | 38 | 221 to 282 | 39 | 37 | about 418 |

The first pull-request run of the split graph (51189004819) had a longest shard of 328 s (job "Test shard 0 of 7").

## Inside a shard: one worker runs alone at the end

| Shard (run) | setup | collect | tests | worker finish times after the first result | worker-seconds | largest file |
|---|---|---|---|---|---|---|
| 0 (51228745749) | 36 | 13 | 220 | 50, 220, 63, 50 | 383 | test_launch_level_guard.py 337 |
| 1 (51228745749) | 41 | 14 | 242 | 14, 242, 15, 112 | 382 | test_launch_level_pre_push.py 350 |
| 0 (51233989560) | 31 | 12 | 216 | 216, 47, 47, 61 | 371 | test_launch_level_guard.py 324 |
| 1 (51233989560) | 29 | 12 | 237 | 35, 237, 22, 89 | 383 | test_launch_level_pre_push.py 355 |
| 2 to 6 (both runs) | 25 to 51 | 17 to 34 | 145 to 206 | mostly even | 506 to 710 | |

With xdist's default `--dist load`, one worker receives the long run of consecutive items of a slow file and the other three finish early. `--dist worksteal` (pytest-xdist 3.2 or later; the hosted install has 3.9.0) lets an idle worker take pending items from a busy one. It is strategy S-01's flag.

The longest single items are 45, 44 and 32 s (`test_speed_large_commands` of test_launch_level_guard.py) and 31, 30 and 20 s (test_launch_level_pre_push.py). No file split can make a shard shorter than its longest item.

## Predictions (not results)

Total test work of one green run is about 3,760 worker-seconds (sum of the seven shards). Assuming even spread over 4 workers per shard after worksteal: shard tests about 134 s at K=7, 94 s at K=10, 78 s at K=12, 67 s at K=14. A shard job adds about 36 s setup, 23 s collection and 3 s upload. At K=12 the longest shard is predicted near 150 s (unverified: uneven files, the longest item and queue delays are ignored).

The total wait adds the planner (38 to 54 s today, most of it checkout and setup), the gate (about 40 s today), and Test Summary (about 37 s), which today runs after the gate. Under 223 s needs the longest shard near 150 s or less AND a shorter chain around it. The step "Checkout code" takes 23 to 36 s in both the planner and Test Summary (step times of the four runs above); a sparse checkout in both, predicted near 20 s per job, gives about 20 + 150 + 20 s plus two normal job gaps of about 7 s, near 205 s. One queue gap like the 53 s above would push that over 223 s.

Queue delays appear when other pull requests run at the same time (53 s and 93 s gaps above). The concurrent-job limit of this repository is not verified.

## Integration is red today, not because of the split

- Run 51236940240 (28d5ec0c9): "Test shard 6 of 7" failed on `tests/cli/eval/test_panel_slots.py` (3 failures, then `--maxfail=3` stopped it). The same file fails 7 tests on this checkout when run alone (`uv run pytest tests/cli/eval/test_panel_slots.py`), so it is a broken test on integration (the commits since 6f3e01766 changed the review tier data, for example `src/superclaude/cli/review/data/review-tiers.default.json`; which pull request broke it is not verified). "Test shard 4 of 7" failed on the known unstable `tests/skills/test_api_error_recovery_run.py`.
- Run 51236604745 (6f3e01766): one failure each in `tests/worktree_cleanup/test_save_limit.py`, `tests/cli/test_coordinator_standing_owned.py` and `tests/engine/test_cli.py`; those three files pass together on this checkout (146 passed), so they look unstable or load-sensitive (not proven).
- A measured run with a red job is not usable (`report` refuses it), so instability directly delays the measurement.
