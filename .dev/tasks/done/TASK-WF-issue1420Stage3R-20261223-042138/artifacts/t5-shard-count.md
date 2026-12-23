# Shard count 12 (stage 3 of issue 1420)

Every number in this file is a prediction, unverified until hosted runs show it. `tests/ci_support/timings.json` was not regenerated.

## Totals of `partition --shards K --json` (seconds of the timing record)

| K | Heaviest group | Second | Third | The other groups | Files in the three heaviest |
|---|---|---|---|---|---|
| 10 | 484 | 483 | 328 | 328 each (7 groups) | 1, 1, 127 |
| 12 | 484 | 483 | 281 | 261 each (9 groups) | 1, 1, 1 |
| 14 | 484 | 483 | 281 | 221, then 213 each (10 groups) | 1, 1, 1 |

At K = 12 and 14 the heaviest groups are single files: `tests/hooks/test_launch_level_guard.py` (shard 0) and `tests/hooks/test_launch_level_pre_push.py` (shard 1). More shards cannot make those two shorter, so 14 buys nothing over 12 for the longest shard.

## Constants and their sources (all from `./timing-evidence.md`)

| Constant | Value | Source |
|---|---|---|
| Shard setup, job start to pytest | 36 s | hosted job logs of runs 51228745749 and 51233989560 |
| Collection, pytest to first result | 23 s | the same logs |
| Upload of the record | 3 s | the same logs |
| Test processes per shard | 4 | runner CPUs |
| Longest single test | 45 s (a floor) | `test_speed_large_commands` |
| Heaviest group, timing record | 484 worker-seconds | the table above |
| Heaviest file, hosted logs | 355 worker-seconds | `test_launch_level_pre_push.py`, run 51233989560 |
| Planner and summary job after the sparse checkout | 20 s each | predicted, not measured |
| Gap between jobs | 7 s; 53 s and 93 s when other runs queued | run 51228745749; run 51233989560 |

## Longest shard at K = 12

Setup + collection + upload + heaviest group divided by 4, never below the 45 s floor. It assumes `--dist worksteal` spreads that group evenly.

| Heaviest group taken as | Longest shard | Goal 223.2 s |
|---|---|---|
| 484 (timing record) | 36 + 23 + 3 + 121 = **183 s** | meets |
| 355 (hosted logs) | 36 + 23 + 3 + 89 = **151 s** | meets |

## Total wait until every required result is in

Planner + gap + longest shard + gap + summary. The gate now runs beside the summary. The lint job (159 s in run 51245837189, starting with the planner) ends before the predicted longest shard does.

| Longest shard from | Normal gaps (7 s, 7 s) | With queue gaps (53 s, 93 s) | Goal 233.1 s |
|---|---|---|---|
| 484 | 20 + 7 + 183 + 7 + 20 = **237 s** | 20 + 53 + 183 + 93 + 20 = **369 s** | **misses** |
| 355 | 20 + 7 + 151 + 7 + 20 = **205 s** | 20 + 53 + 151 + 93 + 20 = **337 s** | meets only without queuing |

**The total wait predicted from the timing record (484) misses the goal.** If the hosted runs miss, the next step is splitting the two heavy files, `tests/hooks/test_launch_level_guard.py` and `tests/hooks/test_launch_level_pre_push.py`, so that no shard is bound by one file. More shards do not remove queue delays and may add to them: each shard is one more job, so 12 shards ask for five more runners per run than 7, and the repository's limit on jobs running at once is not verified.
