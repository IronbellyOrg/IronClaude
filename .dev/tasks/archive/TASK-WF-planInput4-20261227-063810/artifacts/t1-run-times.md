# Task 1: recorded run times of the asks job and the watcher job

Outcome: **the task ended blocked. The sender does not fit in the 240 s tick. No file under `src/` changed.**

Measured 2026-12-27 about 00:55 UTC, read-only, before any code.

## Where the numbers come from

- The engine prints one JSON line per tick; cron (every minute) appends it to
  `/home/coder/.aidev/logs/engine-tick-ironclaude.log` (1,430 lines, 2026-12-26 01:00 UTC to 2026-12-27 00:50 UTC)
  and the rotated `/home/coder/.aidev/logs/engine-tick-ironclaude.log.1` (6,100 lines, ends 2026-12-26 01:00 UTC).
- The lines carry no time stamp. Each job's `duration_s` is in whole seconds (`src/superclaude/cli/engine/worker.py`, `_summary`).
- A run cut off at its limit is recorded as status `failed` with reason `deadline_exceeded` (`src/superclaude/cli/engine/worker.py` lines 174 to 176).
- All 7,530 lines parsed as JSON. Tick results: 2,125 `ran`, 4,065 `nothing_due`, 1,340 `skipped_overlap`.

## Numbers

| | asks job | watcher job (`coord_watch`) |
|---|---|---|
| Recorded runs (ticks that ran the job) | 2,125 (1,553 + 572) | 2,125 (1,553 + 572) |
| At least 200 recorded | yes | yes |
| Period | cron fires every minute; the job ran in 2,125 of 7,530 ticks (in the current file 572 of 1,430, about one run per 2.5 minutes) | same |
| Present limit | 45 s (`src/superclaude/cli/asks/module.py` line 441) | 60 s (`src/superclaude/cli/coord_watch/module.py` line 150) |
| Runs cut off at the limit (`deadline_exceeded`) | 0 | 0 |
| Runs with status `failed` for any reason | 0 | 0 |
| Longest finished run | 16 s (one run, degraded, reason `send_deferred`) | 3 s (three runs, degraded, reason `stuck_partial`) |
| Next longest | 12 s (2 runs), 9 s (1), 6 s (4) | 2 s (40 runs) |
| Twice the longest run | 32 s | 6 s |
| 30 s plus the longest run (the logs hold nothing finer than the whole run) | 46 s | 33 s |
| Lowest limit the Task 6 rule allows (the larger of the two) | 46 s, which is above the present 45 s, so the limit cannot be lowered and stays 45 s | 33 s |

Status of the runs (for the record; the engine reports these jobs unhealthy now):
asks: 712 success, 1,202 `coverage_unknown`, 175 `run_mismatch`, 35 `cursor_behind`, 1 `send_deferred`.
Watcher: 296 success, 1,654 `stuck_partial`, 175 `run_mismatch`.
Not asked but seen: the sweep's printed duration was above its 100 s limit in 6 runs (102 s three times, 103 s once, 104 s twice), all degraded `coverage_incomplete`, none `failed`.

## The sums

Budget 240 s. Overhead 30 s, sweep 100 s (neither may change).

| Sender | asks | watcher | Sum | Fits in 240 |
|---|---|---|---|---|
| 46 s (plan count) | 46 s (the rule's lowest, read literally) | 33 s | 30 + 100 + 46 + 33 + 46 = 255 | no, 15 s over |
| 46 s | 45 s (limit kept as it is) | 33 s | 30 + 100 + 45 + 33 + 46 = 254 | no, 14 s over |
| 36 s (finding RF-1) | 46 s | 33 s | 30 + 100 + 46 + 33 + 36 = 245 | no, 5 s over |
| 36 s | 45 s | 33 s | 30 + 100 + 45 + 33 + 36 = 244 | no, 4 s over |

After overhead, sweep, asks at 45 s and the watcher at 33 s, 32 s are left for the sender.

## What blocks

The second half of the Task 6 rule: each lowered limit must leave 30 s at the start of the job's last Orca call. The tick log holds only whole-run times, so the rule's floor is 30 s plus the longest run: 46 s and 33 s. Under the first half alone (twice the longest run: 32 s and 6 s) the sum with the 46 s sender would be 30 + 100 + 32 + 6 + 46 = 214 s. That is stated for the owner only; it is not what the plan allows.

## Limits of this measurement

- Whole seconds only; no time stamps, so no per-day view.
- The rotated file is from before the reinstall of 2026-12-26 23:55 UTC; both files are counted together.
- Nothing finer than the whole-run time was looked for outside the tick log.
