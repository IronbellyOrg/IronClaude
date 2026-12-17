# Task 6: after-state of the transcript read cost and of one read-only sweep, next to the before-state

Branch `ironbelly/issue-1142-bscan`, changed code (backward chunked read, chunk 1 MiB, cap 32 MiB, whole read up to 4 MiB; Tasks 3 to 5 done). Before-state: `./t1-before.md` (unchanged code at `68b0ad5cf`). One sweep and three loop rounds per state; nothing here is an average over many runs.

## 1. Read-only sweep, side by side

| Item | Before (`./t1-before.md`) | After |
|---|---|---|
| Command | `uv run superclaude sweep run --output <checkout>/.dev/sweeps/probe-backward-before` | the same, with `.../probe-backward-after` (metadata in `./t6-sweep-meta.txt`) |
| Start (UTC) | 2026-12-11T17:02:48Z | 2026-12-11T17:27:58Z |
| Wall time (`date +%s%N` around the command) | 81.8 s | 80.24 s (exit code 0; report window 17:27:58Z to 17:29:17Z) |
| `ask_coverage.complete` | false | **true** |
| `unknown_rows` | 11 | 0 |
| `excluded_rows` (stale rule, issue 1285) | 8 | 0 |
| `unscanned_sources` (ask sources) | 0 | 0 |
| Time-budget `unscanned` rows | 0 | 0 |
| `scan cap` rows | not applicable | 0 |
| Load average at start / end | 7.60 7.90 7.29 / 11.22 8.72 7.62 | 6.79 6.49 6.97 / 8.63 7.28 7.22 |
| `summary.counts` | waiting on a person 13, finished 1, could not determine 1295 | waiting on a person 10, finished 1, could not determine 1300 (all other classes 0 in both) |

The sweep stayed under 90 s with no time-budget `unscanned` row. Earlier runs on this host ranged from 52 s to 89 s with the same window, so 80 s is inside that range and leaves about 10 s of headroom, not a wide margin.

### The change in `summary.counts`, described

Waiting on a person fell by 3 (13 to 10) and could not determine rose by 5 (1295 to 1300). Row by row (`orca:` rows are Orca terminals, `transcript:` rows are sessions seen only through their transcript):

- Four rows went from waiting on a person (open dispatch ask, "the worker moved on") to could not determine: `orca:ctx_21af52abf9d4` (ask of 2026-11-08), `orca:ctx_6c922cf310da` (2026-11-17), `orca:ctx_ca1933dec970` (2026-11-05) and `transcript:aeed9574-5824-4173-83b1-f4c5a27a1fd1` (2026-11-04).
- One row went the other way: `transcript:a690e3fd-fcbb-48e6-84c2-82975e501eb4` went from could not determine to waiting on a person, with an open marker ask dated 2026-12-11T17:18:57Z, which is activity after the before-sweep started.
- Two rows exist only in the after-sweep (`transcript:0a779430-0cd9-4d19-b0af-d68d8b07e97e`, `transcript:e02c6971-d867-44d1-bee4-af113ce660a5`, both could not determine): sessions that appeared in the 25 minutes between the two runs.
- Net: waiting 13 - 4 + 1 = 10; could not determine 1295 + 4 - 1 + 2 = 1300. The two sweeps ran 25 minutes apart on a live host, so a difference in a live session's row is not by itself caused by the code change.

Cause of the four rows that stopped waiting, checked in the transcripts (`/tmp` script reading the files read-only): in each of the four sessions a person's reply lies after the ask and inside the last 1 MiB of the file (for example the session of `ctx_21af52abf9d4` is 50,574,070 bytes and its last person's reply starts at byte 50,381,956, about 192 KB from the end; the other three are 11.2 MB, 20.2 MB and 11.5 MB with the last reply 33 KB, 208 KB and 558 KB from the end). The new read stops at the chunk that holds that reply, so the old ask, which was in the old 4 MiB tail but is not in the new data, must lie before that chunk (the position of each ask itself was not printed). The old 4 MiB tail still held it, and `detect_asks` settles a dispatch or selection ask only by its own tool result (`src/superclaude/cli/sweep/asks.py` `_dispatch_asks`, `_selection_asks`), not by a later person's reply, so the old code reported it as open. This is a real behaviour change, not noise: an unanswered dispatch ask that lies before the last person's reply of a long transcript is no longer reported. The ask rules were not changed (plan constraint); the effect follows from reading less far back. All four asks are weeks old and the worker moved on in each. The plan's own premise (`has_human_reply` docstring: a person's reply "settles every ask before it") holds for marker asks but not for dispatch and selection asks, so this is a decision for the owner, not something this task changes.

## 2. Byte-counting read loop, same file (`./measure-loop.py`), side by side

Command: `PYTHONDONTWRITEBYTECODE=1 uv run python -I <package>/artifacts/measure-loop.py 3` (output in `./t6-loop.txt`). Load average at the loop's start / end: before 10.73 8.66 7.60 / 10.87 10.25 8.37; after 11.43 8.19 7.52 / 7.48 7.76 7.44.

| Set | Round | Files (before / after) | Bytes read (before / after) | Seconds (before / after) | `ask_coverage_unknown` True (before / after) | Cut reads (before / after) |
|---|---|---|---|---|---|---|
| all | 1 | 1855 / 1857 | 3754444294 / 2826990320 | 38.7 / 30.59 | 23 / 0 | 351 / 330 |
| all | 2 | 1855 / 1857 | 3754444294 / 2826990320 | 37.24 / 31.0 | 23 / 0 | 351 / 330 |
| all | 3 | 1855 / 1857 | 3754491674 / 2826990320 | 37.45 / 29.06 | 23 / 0 | 351 / 330 |
| recent | 1 | 34 / 36 | 110427025 / 49216746 | 1.26 / 0.63 | 0 / 0 | 20 / 20 |
| recent | 2 | 34 / 36 | 110427025 / 49216746 | 1.21 / 0.64 | 0 / 0 | 20 / 20 |
| recent | 3 | 34 / 36 | 110427025 / 49216746 | 1.23 / 0.64 | 0 / 0 | 20 / 20 |

The file counts differ by 2 (all) and 2 (recent) because new transcripts appeared in the 25 minutes between the measurements. The change reads fewer bytes in total (about 25 % fewer for "all"), because a file whose last chunk holds a person's reply is read in 1 MiB instead of 4 MiB, and about 20 % less time (30 s against 37.5 s for "all", measured under a different host load, so the time ratio is indicative only).

## 3. How the transcripts above 4 MiB are read now (`./t6-classify.py`, output `./t6-classify.txt`)

| Item | Value |
|---|---|
| Transcripts in the "all" set / above 4 MiB | 1857 / 351 |
| Read back to byte 0 (`tail_complete` True) | 21 |
| Stopped at a chunk holding a person's reply | 330 |
| Hit the 32 MiB cap (the case that gets a `claude project ... scan cap` row) | 0 |
| Largest transcript | 160.1 MiB |
| Seconds for the 351 files | 9.35 |

Before the change, 23 reads of the "all" set were `ask_coverage_unknown` True (the loop above), all of them among the 351 cut reads. Now none is. Per-file results of the before-state were not saved, so which of the 23 became which of the 21 byte-0 reads cannot be matched one to one; the totals are what the two runs show (the sets also differ by 2 new files).

## 4. Remaining unknown rows and unscanned sources, with cause

- Unknown rows: 0 (before: 11). Nothing to explain. Excluded rows went from 8 to 0 as well: the stale rule of issue 1285 leaves a row out of ask coverage (`report._ask_coverage` docstring), and with no row left unknown none is left to exclude (inferred from that docstring and the counts, not checked row by row).
- `claude project ` unscanned sources: 0 (no cap hit). Transcript `unscanned` rows: 0 (no budget skip, no conflict).
- Other unscanned sources left in the sweep are `contract ...` rows (worktree removed, contract gone; outside root); they are not ask sources and are unchanged between the two sweeps.

## 5. Time budget

No file was skipped by the time budget in the after-sweep (0 time-budget rows), so there is no list of skipped files and no session modified in the last 6 hours was skipped. No read-newest-first recommendation is needed. Because the sweep was not over 90 s and showed no time-budget row, no JSON-parse count of a capped file was needed and `TRANSCRIPT_SCAN_CAP` stays at 32 MiB (no file hit it).

## 6. What these numbers do not show

- One sweep per state, 25 minutes apart, on a live host whose other load changed (the load averages are listed above). A single run is not a distribution; earlier runs on this host spread over 52 s to 89 s.
- `ask_coverage.complete` is true here because this host, in this run, has no unknown row and no unscanned ask source. The plan does not promise it stays true: a transcript over 32 MiB without a person's reply, or a slower run that hits the 90 s budget, makes it false again by the named rows of Task 4.
- The four rows of section 1 changed class because of the shorter read (decision for the owner, see section 1).

Owner decision (chat, 2026-12-11): "yes" to keeping the current behaviour, so a dispatch ask that lies before the last person's reply of a long transcript is not reported; no change made for the four rows of section 1.

Cache recommendation: not recommended, because the sweep stayed under 90 s with no time-budget row and the transcript read now costs fewer bytes than before; revisit only if a future run misses the 90 s budget.
