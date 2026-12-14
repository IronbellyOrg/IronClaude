# Task 3: sweep cost with the 4 MiB transcript window (issue 1142)

Host: this Coder workspace, load average 8 to 14 during all runs (other sessions are busy). Command of every run: `superclaude sweep run --output <this checkout>/.dev/sweeps/<folder>` (read-only; the folders are ignored by git). All values come from the report JSON of that run unless a line says otherwise.

## 1. Before the change (quoted in the source, and the probe kept on disk)

| Item | Value |
|---|---|
| Command, time | `superclaude sweep run --output .dev/sweeps/probe-1142-c1c3`, started 2026-12-08T17:41:24Z |
| Wall time | 86 s (source); the report's own `collected` window is 17:41:24Z to 17:42:48Z = 84 s |
| `ask_coverage.complete` | false |
| `unknown_rows` | 73 (of 151 transcript rows) |
| `unscanned_sources` | 0 |
| `summary.counts` | waiting on a person 1, finished 1, could not determine 674, total 676 |

## 2. After the change (TRANSCRIPT_TAIL = 4 MiB): the command the plan names, two runs

| Item | First run (`.dev/sweeps/probe-1142-c1c3-after`) | Re-timed run, the final run (`.dev/sweeps/probe-1142-c1c3-retime`) |
|---|---|---|
| Started, ended | 2026-12-08T18:21:20Z, 18:22:50Z | 2026-12-08T18:33:59Z, 18:35:15Z |
| Wall time | not timed exactly: `collected` 18:21:21Z to 18:22:49Z = 88 s; the two `date` stamps (one-second resolution, include the `uv run` start-up) give about 90 s | 75.96 s, timed with `date +%s%N` around the whole command |
| `ask_coverage.complete` | false | false |
| `unknown_rows` | 2 | 2 |
| `unscanned_sources` | 0; no source has an unscanned reason that names a budget or time | 0; none names a budget or time |
| `summary.counts` | waiting on a person 1, finished 1, could not determine 673, total 675 | waiting on a person 1, finished 1, could not determine 673, total 675 |

The first run was close to 90 s and its exact wall time is not known, so the command was timed again exactly. The final run is the 75.96 s one, under the 90 s budget of `probes.Budget`, with no time-budget unscanned row. Both are reported; neither is dropped.

## 3. Back-to-back runs on the same host, old window against new (in-process timer, order old, new, new, old)

Run in one process each with `probes.TRANSCRIPT_TAIL` set to the value, output folders `.dev/sweeps/probe-1142-c1c3-ab-<label>`; the run lines are kept in `/tmp/ironclaude-t16-a2/ab.out`.

| Run | Window | Elapsed | `complete` | `unknown_rows` | `unscanned_sources` | total rows | counts (waiting / finished / could not determine) |
|---|---|---|---|---|---|---|---|
| old1 | 256 KiB | 77.4 s | false | 74 | 0 | 676 | 1 / 1 / 674 |
| new1 | 4 MiB | 77.1 s | false | 2 | 0 | 675 | 1 / 1 / 673 |
| new2 | 4 MiB | 88.7 s | false | 2 | 0 | 675 | 1 / 1 / 673 |
| old2 | 256 KiB | 52.5 s | false | 74 | 0 | 676 | 1 / 1 / 674 |

## 4. What the window costs to read and parse (no Orca calls)

Measured in `./artifacts/t3-window-read-bench.log`, with the loop `read_transcript_tail` over files, three rounds each.

- 31 transcripts modified in the last 6 hours: the old window reads 8.1 MB in 0.08 s; the 4 MiB window reads 101.6 MB in 1.15 to 1.30 s.
- All 1,578 transcripts of the project folders with IronClaude in the name (8.0 GB): the old window reads 411 MB in about 3.1 to 3.5 s; the 4 MiB window reads 3.44 GB in 35 to 39 s. The sweep does not read all of them.
- The 150 transcript rows of the re-timed sweep (found by their ids): 38.1 MB read with the old window, 357.6 MB with 4 MiB (44 files over 4 MiB), 249.0 MB with 2 MiB. At the rate of the second measurement (about 93 MB per second) that is about 0.4 s, 3.8 s and 2.7 s: the 4 MiB window adds about 3.4 s to this sweep, and 2 MiB would save about 1.2 s of that.
- The transcript loop in `_read_transcripts` has no time check, so a project folder with many large transcripts can spend much more than this (all 1,578 files: about 32 to 36 s more than the old window). This sweep is not that case; it is the reason the plan measures instead of assuming.

## 5. Which differences come from the host and which from the window

- From the window (the report JSONs show it in every new-window run and in no old-window run): `unknown_rows` 73 or 74 to 2. One transcript row, `transcript:8d2262e1-19ff-43f9-ac0d-0baec318d6d7` (2,323,644 bytes, last written Nov 9, outside the 6 h window), is in the old-window reports and absent from the new-window ones. With the whole file read, `_join_path_b` (`src/superclaude/cli/sweep/classify.py`) sees its first record time and joins it by pane to the Orca row `orca:ctx_c550255a3f0f` (its note "joined by pane" appears once after the change and never before; rows noted "transcript tail only" or "not observable" go from 8 to 6). That merge takes the total from 676 to 675 and the transcript rows from 151 to 150, and `could not determine` from 674 to 673.
- No row changed class from the join: waiting on a person 1 and finished 1 in all runs, and the Orca row stays `could not determine`.
- From the host: the elapsed time (52 to 89 s with the same window), and which sessions exist at the moment of the run. The total went 676, 675, 675, 676 in the order old, new, new, old, so it follows the window, not the clock.
- Not claimed: that the window changes the total time of a sweep by more than the 3 to 4 s of section 4 (an estimate from byte counts and a measured read rate, not a timed sweep).

## 6. The two rows that stay unknown with 4 MiB

`transcript:13857fc3-5361-469e-ac84-7b1752b69f87` (37,572,452 bytes) and `transcript:300123bf-3b92-4dd3-b2db-83e7eb103c73` (4,659,528 bytes): long-lived Coordinator sessions larger than the window with no person's reply in their last 4 MiB. So `complete` is still false on this host; it is not the paid environment, whose transcripts are 1.28 to 1.44 MB (source section 1) and fit under the window.

## 7. Decision under the Task 3 rule

The final run took 75.96 s, under 90 s, and no row went unscanned for time that the before run did not have, so `TRANSCRIPT_TAIL` stays `4 * 1024 * 1024`. The owner's condition (the measured sweep stays inside its time budget) is met on these runs: 88 s (collected), 75.96 s, 77.1 s and 88.7 s, with a thin margin on both windows that host load sets (the old window took 52.5 to 77.4 s). Lowering to 2 MiB would save about 1.2 s by section 4 and would leave the 2 to 4 MiB sessions cut, so it is not done. If a later run reaches 90 s, the plan's ladder applies: 2 MiB is the lowest value, and below 2 MiB the paid transcripts (up to 1.44 MB) would be cut again.
