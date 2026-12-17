# Convergence tracking after Round 1

Rule: a point is agreed when at least 2 of 3 advocates name the same winner or the same approach (a tie "V1/V2" counts for both). Denominator = S (4) + C (11) + X (5) + promoted A (4) = 24.

| Point | Level | A1 | A2 | A3 | Agreed | Winner / outcome |
|---|---|---|---|---|---|---|
| S-001 | L1 | V2 | V2 | V3 | yes | V2 (cost table first) |
| S-002 | L2 | V1 | V1 | V1 | yes | V1 module split |
| S-003 | L2 | V1 | V1 | V1 | yes | V1 three-part contract edit |
| S-004 | L2 | V1 | V1 | V1 | yes | V1 test layout |
| C-001 | L2 | V2 | V2 | V2 | yes | state under `.dev/sweeps/watch/` |
| C-002 | L1 | V1 | V1=V2 | V3 | yes | `coord-watch` |
| C-003 | L2 | tie | tie | tie | yes | Orca mailbox `status` to `run:<id>` |
| C-004 | L1 | V1 | V1 | V3 | yes | fixed `[coord-watch]` subject prefix |
| C-005 | L3 | V3 | V2 | V2/V3 | yes | drop dirty flags from the fingerprint |
| C-006 | L3 | V2 | V2 | V3 | yes | add contract fields (path, worker_status, content fields) from `SweepResult` |
| C-007 | L3 | V1 | V1 | V1 | yes | forget a decision key after 2 ticks away |
| C-008 | L3 | V1 | V2 | V3 | **no** | split: advance-after-send (V1, V2) vs durable pending event with report (V3) |
| C-009 | L3 | V2 | V2 | V2 | yes | age and Run-mismatch fallback |
| C-010 | L3 | V1 | V2 | V1/V3 | yes | keep 300000 ms wait; longer idle wait is a separate, later extension |
| C-011 | L3 | V1 | V1 | V2 | yes | Run id re-read each tick (run file), with mismatch check; writer of the file undecided |
| X-001 | L2 | V2 | V2 | V2 | yes | `.dev/sweeps/` is ignored |
| X-002 | L3 | V2/V3 | V2/V3 | V2/V3 | yes | exclude dirtiness |
| X-003 | L2 | V1/V2 | V1/V2 | V3 | yes | the watcher publishes no report |
| X-004 | L3 | V1 | V2 | V1 | yes | no report path or "complete" in the body, and the rule sits before the S9 clause |
| X-005 | L2 | V1/V3 | V2 | V1/V3 | yes | do not change the wait in this issue |
| A-001 | L3 | QUALIFY | QUALIFY | QUALIFY | yes | live acceptance test first |
| A-002 | L3 | QUALIFY | REJECT | REJECT | yes | install through the managed path |
| A-003 | L3 | QUALIFY | QUALIFY | QUALIFY | yes | use the shim path the issue watcher already uses unless a cron test shows `orca-ide` works |
| A-004 | L3 | REJECT | REJECT | REJECT | yes | Run id is not stable |

Agreed 23 of 24 = 0.958. Threshold 0.75.

Taxonomy coverage: L1 (S-001, C-002, C-004), L2 (S-002 to S-004, C-001, C-003, X-001, X-003, X-005), L3 (the rest). All three levels covered.

Open for Round 2: C-008; the writer of the run file (C-011); whether a heartbeat-only wake runs `/sc:sweep` (V1's own concession); whether the wake guard is "a pass started after observed_at" (V2) or an event id in run notes (V3); the exact wording that makes the `[coord-watch]` rule come before the S9 clause.
