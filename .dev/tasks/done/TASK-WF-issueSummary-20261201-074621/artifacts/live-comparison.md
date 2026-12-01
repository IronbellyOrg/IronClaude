# Live before and after counts for issue 590

Outcome: a live read-only sweep ran (owner granted it in chat on 2026-12-01).

- Command: `uv run superclaude sweep run --run run_93bfa00cae2b`, run from `/home/coder/workspaces/worktrees/IronClaude/issue-590`, exit code 0, on 2026-12-01 (observed `2026-12-01T21:40:17Z`).
- Run used: `run_93bfa00cae2b`, the original Run of issue 590. It is the original, but the comparison is **not matched** (see "Why it is not matched").
- Sweep report: `/home/coder/workspaces/worktrees/IronClaude/issue-590/.dev/sweeps/20261201-214017-sweep.md` (the `.dev/sweeps/` folder is git-ignored).
- Worker list check: the JSON `sources` entries `orca worker-list run_93bfa00cae2b` and `orca worker-list run_93bfa00cae2b page 2` both have `coverage` equal to `read` (`./live-sweep-summary.json`, `sources_worker_list`).
- Baseline: `/home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md` (observed 2026-11-17T06:56:33Z). Its figures are the ones the issue summary measured (`./source.md`).

| Count | Baseline (2026-11-17) | New run (2026-12-01) |
|---|---|---|
| Sessions (rows) | 264 | 352 (162 Orca worker rows, 190 transcript rows) |
| waiting on a person | 1 | 0 |
| stalled (proved), fenced, working, finished, idle, person session (active) | 0 each | 0 each |
| could not determine | 263 | 352 |
| Worker detail reads skipped (show cap or time budget) | 50 | 0 (162 `orca worker-show` sources, all `read`) |
| Reasons for skipped reads | show cap of 50 | none; the one unscanned source is a contract: `worktree removed: contract gone` |
| Read workers with no contract | 45 | 162 (every Orca worker row carries the missing-contract note) |
| Size of "Settled workers with no contract read" group | not available (group did not exist) | 162, printed as `### Settled workers with no contract read (162)` at line 458 of the new report, inside `## Could not determine` |
| Working-rule matches overridden by tail-only uncertainty | 5 | not measured: the report and JSON carry no note for it, and no row is classed working |
| Transcript rows | 163 | 190 |
| Elapsed time (collected start to end) | 14 s | 19 s |
| Worktrees in scope | 18 | 30 |

## Why it is not matched

- Same Run id and the same 6-hour window, but a different checkout root and a later date: 30 worktrees were in scope instead of 18, so the transcript rows and the could-not-determine total are not comparable one for one.
- The baseline read 100 worker rows (first page only; "paging not yet captured") and skipped 50 detail reads. The new run read both worker-list pages and all 162 workers.
- The `total_is_lower_bound` flag is still true in the new JSON; the report's own cause is remote hosts not scanned.

## What the numbers show

- The show cap no longer hides workers: 0 skipped reads, every worker was shown.
- Every Orca worker still lands in could not determine, because none has a parsed contract. The new group lists all 162 of them in a table of their own, separate from the 190 transcript rows and other unknown rows. Why each worker has no contract was not investigated here (issue 954 and the 194 contracts accepted as lost on issue 766 are out of scope).
- No file outside this package and the sweep report folder was written by the run, and no worktree or terminal was closed.
