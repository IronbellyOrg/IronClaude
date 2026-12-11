# Re-check against origin/integration (2026-12-10T21:43Z)

Owner choice "Recheck" after the first plan was reviewed: origin/integration (f4aa02101) now carries issue 1142's 4 MiB transcript window (commit 21f661224) and issue 1263's Run discovery (PR 1274), so the plan built on 199aa3860 was re-measured before running.

## Method (read-only)

- `git archive origin/integration src/superclaude` extracted to /tmp/integ-src (no git worktree).
- /tmp/recheck/measure.py: imported the integration code (asserted by path), ran `relay.discover_project_run()`, ran the integration `sweep run --run <found id>`, then replayed `relay.check()` logic on a COPY of the ask ledger (the real ledger and Run ledger were not written). Outputs in /tmp/recheck/out/ (result.json, sweep-stdout.json).
- /tmp/recheck/simulate.py: same payload with the two unknown rows moved to `excluded_rows` (the stale-row exclusion), replayed on another ledger copy.

## Results

| Item | Value |
|---|---|
| TRANSCRIPT_TAIL in integration | 4194304 (4 MiB) |
| Run discovery | found run_194a4f5c4a71 (single_run set) |
| Sweep | exit 0, 23.2 s |
| ask_coverage | complete false; unknown_rows: transcript:13857fc3-5361-469e-ac84-7b1752b69f87, transcript:300123bf-3b92-4dd3-b2db-83e7eb103c73; unscanned_sources: [] |
| Relay-job sessions among unknown rows | none |
| Pending ledger rows (after replayed observe) | ask1:5aea13b8-...:tu:toolu_01LmVLCNSfLJpeCu4L2oZDS8 (run_id None, delivery open, first seen 2026-12-10T00:17:16Z) |
| Simulated check exit (integration as is) | 0 |
| Simulated check exit with the two rows excluded | 1 (observe closed the 5aea13b8 row and an 85860f2c row as reply_observed; no new pending) |

The two rows that hold the gate are unjoined Coordinator-project transcripts, long idle:
- 13857fc3: 37,572,452 bytes, last record 2026-11-26T15:52Z (14 days idle).
- 300123bf: 4,659,528 bytes, last record 2026-12-03T18:16Z (7 days idle).

Both are past the 6 h sweep window, so the stale-unjoined exclusion alone would make the scan complete.

## Consequences for the plan

- Not needed on integration: the relay-job exclusion (`RELAY_SEND`, `is_relay_job`, net.py PROMPT, probes.py change). With a 4 MiB window the ~800 KB relay sessions are read whole, and none is in unknown_rows.
- Still needed: the stale-unjoined exclusion in classify_all (classify.py:1075, :1090, unchanged on integration), `ask_coverage.excluded_rows` in report.py, the `coverage_excluded` closing in store.observe (the guard against recording a reply nobody gave for an excluded session's unseen ask), the defensive read in relay._scan, the model fields, and the contract sentence (owner's go).
- Line numbers: classify.py, report.py, store.py and their tests are unchanged between 199aa3860 and integration; relay.py changed (_scan now at :308-323, check at :326-342); probes.py coverage expression now at :949.
- Limits: this is one snapshot of live state. A live session with no human reply in its last 4 MiB still holds the gate, by design. Integration code reaches the automation only after a release and a Coder template update (the installed `superclaude` is 6.1.0).
