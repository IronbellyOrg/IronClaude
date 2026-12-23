| # | INF id | Verdict (MATCH / DROP / LINE-OFF) | What you saw (one sentence) | Correct line if LINE-OFF |
|---|---|---|---|---|
| 1 | INF-001 | MATCH | Line 28 (D-4) has "The size budget is enforced inside `to_json` too, on the whole serialized document". | n/a |
| 2 | INF-002 | MATCH | Line 29 (D-5) has the quote word for word. | n/a |
| 3 | INF-003 | MATCH | Line 33 has the "Out of scope here" list, OD-1 to OD-5, as quoted. | n/a |
| 4 | INF-004 | MATCH | Line 70 has the "Coupling rule" sentence on `cli/observe`, `cli/sweep` and `contracts.progress`. | n/a |
| 5 | INF-005 | MATCH | Line 120 starts "No percent is stored. Unknown is JSON null plus a `reason` (a deliberate difference from the snapshot's string UNKNOWN)." | n/a |
| 6 | INF-006 | MATCH | Line 140 has "No write, no process, no git call is added (...`probes.py:1423`)". | n/a |
| 7 | INF-007 | MATCH | Line 163 has "Folder presence never binds; `PackageRecord.active` is not the activity rule". | n/a |
| 8 | INF-008 | MATCH | Line 180 has the nonconforming, truncated and `conflict` sentence as quoted. | n/a |
| 9 | INF-009 | MATCH | Line 192 has the `plan`/`implement`/`debug` sentence with `package-unbound`. | n/a |
| 10 | INF-010 | MATCH | Line 196 (step 1 of 4.5) has the quote word for word. | n/a |
| 11 | INF-011 | MATCH | Line 200 (step 5 of 4.5) has the `revision` definition as quoted. | n/a |
| 12 | INF-012 | MATCH | Line 201 has "Order for display: blocked rows first, then stage index, then `worktreeKey`; never by ratio." | n/a |
| 13 | INF-013 | MATCH | Line 205 has the (2) and (3) clauses, including "235-package lists" and "never truncate JSON text". | n/a |
| 14 | INF-014 | MATCH | Line 235 ends with the `View.progress` is None and T30 golden-file clause. | n/a |
| 15 | INF-015 | MATCH | Line 243 has "Budget 0: no band and nothing else changes. Budget 1: project row only." | n/a |
| 16 | INF-016 | MATCH | Line 244 has "No new focus mode and no new key in v1; hidden rows are reachable only through the snapshot export (recorded follow-up)." | n/a |
| 17 | INF-017 | MATCH | Line 248 has the `find_sweep_dir` order, the 4096-byte cap (INV-011) and "it runs no process and no git". | n/a |
| 18 | INF-018 | MATCH | Line 289 (T33) has the "both published files carry an identical `progress`..." clause. | n/a |
| 19 | INF-019 | MATCH | Line 292 (T36) has the same-layout-path, `min(MIN_LEDGER_ROWS, ...)` and one-line clauses. | n/a |
| 20 | INF-020 | MATCH | Line 293 (T37) has the memo bindings and 105-package fixture quote. | n/a |
| 21 | INF-021 | MATCH | Line 294 (T38) has "passes: schema version and bounds are defined once, in `contracts/progress.py`, and imported elsewhere". | n/a |
| 22 | INF-022 | MATCH | Line 295 (T39) has "finds the main checkout's `.dev/sweeps`; parity test against `scope.project_scope` on the same fixture". | n/a |
| 23 | INF-023 | MATCH | Line 305 (WP1 Scope cell) has the quote word for word. | n/a |
| 24 | INF-024 | MATCH | Line 306 (WP2 Scope cell) has the quote word for word. | n/a |
| 25 | INF-025 | MATCH | Line 306 (WP2 "Done when" cell) has "one measured sweep on this checkout stays inside the 90 s budget (measurement recorded, not assumed)". | n/a |
| 26 | INF-026 | MATCH | Line 307 (WP3 Scope cell) has the quote word for word. | n/a |
| 27 | INF-027 | MATCH | Line 308 (WP4 Scope cell) has the quote word for word. | n/a |
| 28 | INF-028 | MATCH | Line 309 (WP5 Scope cell) has the quote word for word. | n/a |
| 29 | INF-029 | MATCH | Line 311 (WP7 "Done when" cell) has the quote word for word. | n/a |
| 30 | INF-030 | MATCH | Line 312 (WP8 "Done when" cell) has the quote word for word. | n/a |
| 31 | INF-031 | MATCH | Line 347 has "It does depend on a host cron line that exists outside this repository (OD-4); the plan must state that dependency and must not install or edit it." | n/a |
| 32 | INF-032 | MATCH | Line 392 has "the plan must keep WP1 first, state the OD-4 dependency, and carry the acceptance block of the issue (`criteria.md` append) unchanged". | n/a |

Totals: match 32, drop 0, line-off 0

I found no drops. I checked each quote character by character against the live line, not just by topic. I did not check whether the quotes support the claims the rows attach to them.
