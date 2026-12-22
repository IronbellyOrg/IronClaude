# Task 3: predicted shard count

This is a prediction from the timing record, not a measurement. It states no speed-up as a result. The hosted run of Task 13 replaces it.

## Formula and constants

`L_pred(K) = max(totals) / W + S + C / K`, the predicted time of the longest shard job, with:

| Constant | Value | Source | Status |
|---|---|---|---|
| `W` (workers in one shard job) | 4 | `./artifacts/baseline/runner-facts.md` (`workers` of the hosted record of run 51151346015) | UNVERIFIED for a shard job: it is the count of the one unchanged job; a shard job on a hosted runner is only assumed to use the same count |
| `S` (setup seconds per shard job) | 39 | `.dev/issues/1420/analysis/analyze-test.yml.md`, finding F5 (log-arrival estimate) | UNVERIFIED. Side check, one sample: the log of job 157972379622 (run 51151346015) shows 38.3 s from "Set up job" to the end of "Sync src/superclaude/ to .claude/ mirrors" (checkout 24.2, uv and Python 7.7, install 1.9, sync 3.6, set-up 0.9). A shard job may differ (a planner output to read, another record upload) |
| `C` (collection seconds of the whole suite) | 90 | same analysis, same caveat | UNVERIFIED. Side check: the record of run 51151346015 has `collection_to_first_result` 73.628 s for the whole suite on 4 workers; the prediction keeps the plan's 90 |

`max(totals)` is the largest per-shard total of file seconds read from `uv run python scripts/ci_selection.py partition --shards K --json` (explicit `--shards`, which uses the timing record `tests/ci_support/timings.json`, run 51151346015). Those seconds are the work time summed over the 4 workers, so dividing by `W` gives elapsed time if the work spreads evenly over the workers.

Target: one fifth of the baseline median in `./artifacts/baseline/report.txt` (1,116 s) = 223.2 s. With the 20 percent margin the rule asks `L_pred(K)` at most 0.8 x 223.2 = 178.56 s.

## Table

| K | max(totals), s | max(totals) / W, s | files per shard | L_pred(K), s | at most 178.56 s |
|---|---|---|---|---|---|
| 4 | 883.892 | 221.0 | 255 to 263 | 282.5 | no |
| 5 | 707.114 | 176.8 | 202 to 212 | 233.8 | no |
| 6 | 589.262 | 147.3 | 165 to 174 | 201.3 | no |
| 7 | 505.081 | 126.3 | 124 to 161 | 178.1 | yes |
| 8 | 483.667 | 120.9 | 1 to 176 | 171.2 | yes |
| 9 | 483.667 | 120.9 | 1 to 154 | 169.9 | yes |
| 10 | 483.667 | 120.9 | 1 to 137 | 168.9 | yes |
| 11 | 483.667 | 120.9 | 1 to 126 | 168.1 | yes |
| 12 | 483.667 | 120.9 | 1 to 121 | 167.4 | yes |
| 13 | 483.667 | 120.9 | 1 to 110 | 166.8 | yes |
| 14 | 483.667 | 120.9 | 1 to 116 | 166.3 | yes |
| 15 | 483.667 | 120.9 | 1 to 112 | 165.9 | yes |
| 16 | 483.667 | 120.9 | 1 to 109 | 165.5 | yes |

## Chosen K

Rule: the smallest K from 4 to 16 whose `L_pred(K)` is at most 0.8 times the target. Chosen K = 7 (`L_pred(7)` = 178.13 s against the limit of 178.56 s). It is at most 16 and at most the number of files in the inventory (1,029).

The margin at K = 7 is 0.4 s, which is far inside the error of the three unverified constants. K = 8 predicts 171.2 s, which leaves 7 s. Task 4 onward use K = 7 because the rule says so; if the owner prefers headroom, changing `shards` in `tests/ci_support/lanes.yaml` is the only edit, and no test or workflow file types the count.

## Limits of the prediction

- It ignores the planner, gate and summary jobs and the queue time before a job starts.
- The heaviest single file sets a floor: a whole file lands in one shard. From K = 8 up `max(totals)` stays at 483.667 s (two files of about 483 s each, `tests/hooks/test_launch_level_guard.py` and `tests/hooks/test_launch_level_pre_push.py`, sit alone), so a larger K only lowers the `C / K` term and the files per shard.
- It assumes the file seconds divide evenly over the workers of one job; a worker that gets a long item late makes the real time longer.
- The timing record is from run 51151346015 on commit `7959bdb7a`; this branch is six commits behind it (two of them merge commits) (see `./artifacts/t2-timing-summary.md`).
- The measurement of the hosted run of Task 13 replaces this prediction.
