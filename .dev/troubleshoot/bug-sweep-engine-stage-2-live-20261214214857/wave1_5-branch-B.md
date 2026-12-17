# Wave 1.5 Branch B: architectural docs (returned by troubleshoot-analyst, currency finalized by parent)

Parent currency check (2026-12-14T21:52Z): file mtimes all 2026-12-14T20:47:31Z (the fast-forward of this checkout), so mtime says nothing; last commit dates used instead (`git log -1 --format=%cI`). Code under test (sweep, coord_watch, engine) last changed by PR 1358 merged 2026-12-14T20:14Z.

| doc_path | last commit | currency_verdict | reason |
|---|---|---|---|
| docs/developer-guide/sweep-engine.md | 2026-12-14T17:04:08Z | current | changed in the PR 1358 branch; describes stage 2 as built, not switched on |
| docs/developer-guide/sweep-engine-runbook.md | 2026-12-14T15:48:05Z | current | stage 2 runbook; results table all "not run" at that commit |
| docs/designs/orchestrator-mode.md | 2026-12-14T15:48:05Z | stale (ledger point) | header "Status: design for review, issue #339 Phase 1, written 2026-11-08"; its "no fallback" rule (line 61) is superseded by the Run ledger |
| docs/user-guide/run-ledger.md | 2026-12-13T05:01:48Z | current | ledger keep rules |
| docs/user-guide/orchestrator-mode.md | 2026-12-12T17:01:12Z | current | sweep user guide |
| docs/user-guide/observer.md | 2026-12-09T00:35:49Z | unknown | only line 151 read |

## Lines that bear on the three problems (as returned)

- Time budget: orchestrator-mode.md:369 `total_s: float = 90.0`; :380 `unscanned: time budget reached (90 s)`; :351 budget-cut rows keep identity and print could-not-determine; :815 NFR-007 `Budget` 90 s. sweep-engine.md:47 sweep module `cadence_s 300 | timeout_s 100`; :51 timeouts plus 30 s fit in 240 s; :55 degraded means `ask_coverage.complete` is not true; :150 FU-9 (engine-owned read budget, every external call capped by the module deadline) NOT done.
- Fingerprint: sweep-engine-runbook.md:24 `LC3 | six quiet ticks give six equal fingerprints | not run`; :90 records LC3. No doc defines the fingerprint fields.
- Which Run: sweep-engine.md:27 and runbook :68 an identity-less tick takes the Run ledger; run-ledger.md:15 "No age cutoff exists"; run-ledger.md:3 "reading all 62 Runs took 48.6 s"; orchestrator-mode user guide :57 a ledger Run with no worker rows is not listed; sweep-engine.md:53 lists `run_mismatch` without defining it; runbook :34 a coordinator binds only Runs whose objective starts with `COORD-<RepoName>`. No doc says how the watcher picks one Run from a many-Run ledger.

Branch summary (as returned): the docs designed the 90 s limit and an incomplete result when it runs out; they require LC3 equal fingerprints; and the documented cutover path (identity-less cron tick reading the ledger) itself produces the many-Run case, so problem 3 is a gap in the design.
