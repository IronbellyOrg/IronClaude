# The sweep's 50-worker limit: options, measurements and recommendation (issue #757)

Measured 2026-11-24, 13:30 to 13:50, against the coordinator's real Run `run_3c5063203944` (read-only; nothing published). Raw data: `raw/s1.jsonl`, `raw/s2.jsonl`, `raw/s2b.json`, `raw/s3.jsonl`. Scripts: `scripts/s1_s2_sweep_limit.py`, `s2b_equality.py`, `s3_root_test.py`.

## What the limit is, exactly

- `Budget(shows=50, total_s=90.0, per_call_s=10.0)` (`src/superclaude/cli/sweep/probes.py:124-134`). The sweep makes one `worker-show` call per worker and stops after 50. The rest are recorded as "unscanned" (`show cap reached (50)`) and their rows become "could not determine".
- A second, harder limit sits before it: `worker-list` returns one page of at most 100 workers (`WORKER_LIST_PAGE = 100`, `probes.py:89`). The sweep notes `hasMore` but does not follow the cursor (`probes.py:1157-1161`). `worker-list --help` shows the paging flags (`--limit 1-100`, `--cursor`).
- The Run is already past both limits. `worker-list` now says 101 workers: 12 active, 3 reclaimable, 2 retained, 84 released. An hour earlier a collection saw 70 rows; at 13:40 it saw 98 to 100. The Run grows by tens of workers in half an hour because issue reviews are dispatched in groups of 20.

## Measurements

**S1: one sweep, different show caps** (3 runs each, `total_s` raised to 240; the Run held 98 to 100 workers):

| Cap | Time (3 runs) | Workers read | Workers cut | Orca calls |
|---|---|---|---|---|
| 50 (today) | 20.6, 15.8, 16.1 s | 50 | 48, 49, 50 | 54 |
| 100 | 26.0, 26.2, 26.0 s | 99, 100, 100 | 0 | 103 to 104 |
| 200 | 28.9, 27.2, 28.2 s | 99, 100, 100 | 0 | 103 to 104 |

Going from 50 to 100 adds about 10 s. A sequential show costs 0.22 s, so one sequential sweep could read about 330 workers inside the existing 90 s budget and about 1,000 inside 240 s.

**S2: the shows run in parallel** (60 `worker-show` calls, 3 runs per setting, no failures in 540 calls):

| Threads | Time (3 runs) | Per call | Speed-up |
|---|---|---|---|
| 1 | 12.9, 13.7, 13.4 s | 0.22 s | 1x |
| 5 | 2.7, 2.8, 2.9 s | 0.047 s | 4.6x |
| 10 | 1.8, 1.6, 1.6 s | 0.028 s | 8x |

**S2b: are the answers the same?** For 40 workers, two sequential passes and one 10-thread pass: both comparisons differ in the same 22 fields (live timestamps, terminal preview, worker state changes while the passes ran). Parallel reading added no field that sequential reading did not already show.

**S3: a finding that matters more than the limit.** Even with every worker read, 99 of 100 Orca rows are classified "could not determine" and 1 is "finished" (`raw/s1.jsonl`, `raw/s3.jsonl`). Reasons seen: 26 contract files are "outside root" (the workers live in other worktrees than the checkout the sweep runs in; another root made no difference: the parent folder is refused as a root and the main checkout gave the same result), and the rules need evidence the sweep cannot get for released or finished workers ("no rule 1 to 8 matched (liveness unverifiable, outcome succeeded, status completed)"). This is how the sweep currently behaves when run from the Coordinator checkout against this Run. It is UNVERIFIED whether `/sc:sweep` gives the same result for the coordinator, but it uses the same code path. It is related to issue 706 (sweep source and scale tests), and it limits what a "class changed" wake can ever catch here.

## The options you named, compared

| Option | What it is | For | Against | Verdict |
|---|---|---|---|---|
| A. Raise the cap to 100 | One number | One-line change; 26 s | Past 100 workers the list itself is cut and 101 already exist; the Run grew 40% in an hour; only fixes today | Stopgap only |
| B. Back-to-back sweeps of 50 | Sweep 1 reads workers 1 to 50, sweep 2 reads 51 to 100 | Keeps every sweep under 50 shows | Each sweep repeats all the shared reads (lists, tasks, 25 git statuses, transcripts); classification needs the whole set at once (waiting lists, shared packages, counts), so results must be merged; workers change between sweeps, which makes the fingerprint flap | Not recommended |
| C. Five parallel whole sweeps | Count the workers, give each sweep a fifth | Faster wall time | Same merge problem as B, plus five times the shared reads and Orca load, and five copies of the git reads | Not recommended |
| D. One sweep, sized by a count, with parallel shows | Read the worker list (all pages), set the show cap to the number of workers, read them with 5 to 8 threads | Gets the parallel speed you asked for at the right layer; 4.6x at 5 threads, answers unchanged; scales to hundreds | A new thread pool and a pagination loop in the collector | **Recommended** |
| E. Skip released workers | Only show workers whose terminal is not `released` (17 of 101 today) | 17 shows (about 4 s), bounded by live work not by all-time history; never outgrown | Changes what the sweep probes, which the issue puts out of scope; historical counts change | Worth doing in the watchman only, as an option |

**Your idea, restated:** "detect how many workers there are, then run five parallel sweeps" is right about detecting the count and splitting the work five ways. The measured way to do it is five parallel reads inside one sweep, not five sweeps: 5 threads gave 4.6 times the speed with identical answers.

## Recommendation

1. One sweep per tick. After the worker list is read, set `shows` to the number of workers found, up to a safety cap of 400, and read them with 5 threads.
2. Follow the `worker-list` cursor until `hasMore` is false.
3. Give the watchman a time budget of 120 s (the tick must still fit the 25-minute interval and the outer timeout).
4. Leave the interactive `/sc:sweep` limit as it is unless it is changed too, so the sweep's read model stays as is (issue's Out of Scope).
5. Add tests: a Run with 101, 250 and 400 fake workers (list paging, show count, time), and a parallel-versus-sequential equality test on a fake Orca.
6. Treat option E as a later optimization, and file the "outside root / could not determine" behavior as its own issue rather than fixing it inside #757.

## UNVERIFIED

- Paging with `--cursor` was read in the help text, not exercised; no Run with more than 100 workers was tested end to end (this one has 101 and was not paged).
- Running 10 threads for a long time was not tested (540 calls in three bursts); Orca's server load under many watchmen was not measured.
- Whether the sweep's classification is equally poor for `/sc:sweep` run by the coordinator (see S3).
