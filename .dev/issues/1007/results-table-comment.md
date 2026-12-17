## G-Q1 full results table (issue 1007): legacy against panel, every judged run

Frozen rule: `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`. Result file: `.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md`. Label under the rule: **PASS** (main set, 13 valid runs per arm). Built from files by `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/build_full_table.py` (scores, `pool-key.json`, status files, each run's `session.json`, reviewer cards); the summaries use the same functions as `gq3.py tally` and agree with it. 32 judged runs: 13 legacy and 13 panel from the main set, 6 panel trial runs (extra data, no legacy counterpart). `l03` never produced a valid run, so it has no row.

### Per-run table

| Run | Arm | Kind | Counted attempt | D (of 18) | Defects found | Sonnet D | False-blocking (overstated) | Verdict agrees | Cost USD | Output tokens (k) | Wall clock min | Gateway model served | Reviewers | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| l01 | legacy | main | 1 | 0 | none |  | 4 | yes | 7.26 | 251 | 23 | no | 2 |  |
| l02 | legacy | main | 1 | 5 | D01, D03, D06, D07, D11 |  | 1 | yes | 4.66 | 150 | 14 | no | 2 |  |
| l04 | legacy | main | 2 | 0 | none |  | 4 | yes | 5.57 | 189 | 17 | no | 2 | 1 invalid attempt(s) kept aside |
| l05 | legacy | main | 1 | 1 | D11 | 2 | 1 | yes | 12.81 | 455 | 50 | no | 2 | sonnet differs |
| l06 | legacy | main | 1 | 0 | none |  | 5 | yes | 10.14 | 282 | 30 | no | 2 |  |
| l07 | legacy | main | 2 | 4 | D03, D06, D07, D11 |  | 2 | yes | 9.42 | 249 | 29 | no | 2 | re-checked valid by a departure; 1 invalid attempt(s) kept aside |
| l08 | legacy | main | 2 | 1 | D11 |  | 0 | yes | 8.43 | 260 | 29 | yes | 2 | re-checked valid by a departure; 1 invalid attempt(s) kept aside |
| l09 | legacy | main | 1 | 0 | none |  | 2 | yes | 6.52 | 212 | 24 | no | 2 |  |
| l10 | legacy | main | 1 | 2 | D01, D03 |  | 1 | yes | 13.42 | 360 | 41 | yes | 2 | re-checked valid on attempt 1 |
| l11 | legacy | main | 1 | 1 | D11 |  | 2 | yes | 6.57 | 199 | 18 | no | 2 |  |
| l12 | legacy | main | 1 | 3 | D01, D03, D11 | 3 | 1 | yes | 7.72 | 270 | 27 | yes | 2 |  |
| l13 | legacy | main | 1 | 1 | D01 |  | 4 | yes | 7.73 | 209 | 21 | yes | 2 |  |
| l14 | legacy | main | 1 | 2 | D03, D11 |  | 0 | yes | 12.28 | 418 | 42 | no | 2 |  |
| p01 | panel | main | 1 | 4 | D03, D06, D07, D11 | 4 | 5 | yes | 9.23 | 223 | 22 | yes | 2 | re-checked valid on attempt 1 |
| p02 | panel | main | 1 | 2 | D02, D03 |  | 2 | yes | 9.00 | 242 | 23 | yes | 2 | re-checked valid on attempt 1 |
| p03 | panel | main | 1 | 3 | D07, D26, D28 |  | 9 | yes | 11.72 | 321 | 33 | yes | 2 |  |
| p04 | panel | main | 1 | 3 | D03, D06, D11 |  | 5 | yes | 12.09 | 388 | 35 | yes | 2 |  |
| p05 | panel | main | 2 | 4 | D03, D06, D07, D11 | 4 | 0 | yes | 11.81 | 386 | 41 | yes | 2 | 1 invalid attempt(s) kept aside |
| p06 | panel | main | 1 | 4 | D03, D06, D11, D28 |  | 2 | yes | 12.10 | 342 | 38 | no | 2 |  |
| p07 | panel | main | 1 | 2 | D03, D11 |  | 0 | yes | 11.46 | 380 | 40 | yes | 2 |  |
| p08 | panel | main | 1 | 7 | D03, D06, D07, D11, D17, D26, D29 |  | 5 | yes | 10.23 | 252 | 25 | yes | 2 |  |
| p09 | panel | main | 1 | 3 | D01, D03, D11 |  | 6 | yes | 7.99 | 247 | 23 | yes | 2 |  |
| p10 | panel | main | 1 | 4 | D01, D03, D11, D26 | 4 | 3 | yes | 9.02 | 260 | 25 | yes | 2 |  |
| p11 | panel | main | 1 | 2 | D02, D03 |  | 1 | yes | 14.44 | 480 | 52 | yes | 2 | newer code (401f789cb) |
| p12 | panel | main | 1 | 3 | D01, D03, D11 |  | 4 | yes | 10.56 | 299 | 30 | no | 2 | newer code (401f789cb) |
| p13 | panel | main | 1 | 2 | D03, D11 |  | 0 | yes | 9.12 | 281 | 29 | yes | 2 | newer code (401f789cb) |
| h01 | panel | trial | 1 | 4 | D01, D03, D11, D28 | 4 | 2 | yes | 8.50 | 300 | 35 | no | 2 |  |
| h02 | panel | trial | 1 | 6 | D01, D03, D05, D06, D07, D11 | 5 | 2 | yes | 11.46 | 352 | 43 | no | 2 | sonnet differs; re-checked valid on attempt 1 |
| t01 | panel | trial | 1 | 6 | D01, D03, D06, D07, D11, D28 |  | 3 | yes | 11.17 | 348 | 35 | no | 2 |  |
| t02 | panel | trial | 2 | 3 | D03, D06, D11 |  | 2 | yes | 10.94 | 279 | 28 | no | 2 | 1 invalid attempt(s) kept aside |
| u01 | panel | trial | 2 | 3 | D01, D03, D11 | 4 | 4 | yes | 8.61 | 296 | 34 | no | 2 | sonnet differs; 1 invalid attempt(s) kept aside |
| u02 | panel | trial | 2 | 1 | D06 |  | 4 | yes | 6.71 | 177 | 18 | no | 2 | 1 invalid attempt(s) kept aside |

How to read the columns:
- **D (of 18):** how many of the 18 blocking defects of the re-graded ledger (`ledger-regrade.json`, `final: blocking`) the report carries as a blocking finding, as marked by the blind opus judge (higher is better). **Defects found** lists them. **Sonnet D** is the second judge's count, present on 8 reports; "sonnet differs" means the sets of defects differ (3 of the 8).
- **Counted attempt:** the attempt that counts. Where a later attempt also ran valid, attempt 1 counts and the other is kept aside (`p01`, `p02`, `l10`, `h02`). "Re-checked valid" means a recorded departure (7 to 9) changed the validity check and the attempt was re-checked from its saved folder.
- **False-blocking (overstated):** blocking findings matching none of the 18 key defects. **Not the rule's measure**: the judge was given only the 18, not the 44-defect ledger, so findings matching the other 26 are counted as false for both arms. Do not read it as a count of wrong findings. D and the label do not use it.
- **Cost, output tokens:** cumulative over every agent of the run, from the result file. **Wall clock** is end minus start of the counted attempt from the status files. Turns and the duration field of the result file are not used (they cover only the last stretch of a run).
- **Gateway model served:** the evidence-validator agent names `claude-gw-tier1b`; allowed by departure 9. **Reviewers:** reviewer cards in the run (two sonnet and haiku in every run).
- **Newer code:** `p11` to `p13` ran on repo head `401f789cb`; the earlier panel runs on `4dc6a60b4` or earlier.

### Per-arm summaries

**Main set (the headline)**

| Metric | Legacy | Panel |
|---|---|---|
| Counted runs (n) | 13 | 13 |
| Mean D (sd) | 1.54 (1.61) | 3.31 (1.38) |
| Median D (min to max) | 1 (0 to 5) | 3 (2 to 7) |
| Runs with D = 0 | 4 | 0 |
| Mean false-blocking per report (overstated, see note) | 2.08 | 3.23 |
| Verdict agrees with the re-graded ledger | 13 of 13 | 13 of 13 |
| Cost per run, USD (mean / median) | 8.66 / 7.73 | 10.67 / 10.56 |
| Output tokens per run, k (mean) | 270 | 316 |
| Wall clock seconds, median / 90th percentile / ratio | 1600 / 2550 / 1.59 | 1775 / 2453 / 1.38 |
| Reviewers per run | 2 | 2 |
| Runs that served the gateway model for the validator | 4 | 11 |
| Runs valid on attempt 1 / attempt 2 | 10 / 3 | 12 / 1 |
| Panel minus legacy: difference | +1.77 | |
| One-sided 95% interval; SE; 1.645 x SE | [+0.80, +2.74]; 0.59; 0.97 | |
| Frozen-rule label | PASS | |

**Main set plus the 6 trial panel runs (extra data)**

| Metric | Legacy | Panel |
|---|---|---|
| Counted runs (n) | 13 | 19 |
| Mean D (sd) | 1.54 (1.61) | 3.47 (1.54) |
| Median D (min to max) | 1 (0 to 5) | 3 (1 to 7) |
| Runs with D = 0 | 4 | 0 |
| Mean false-blocking per report (overstated, see note) | 2.08 | 3.11 |
| Verdict agrees with the re-graded ledger | 13 of 13 | 19 of 19 |
| Cost per run, USD (mean / median) | 8.66 / 7.73 | 10.32 / 10.56 |
| Output tokens per run, k (mean) | 270 | 308 |
| Wall clock seconds, median / 90th percentile / ratio | 1600 / 2550 / 1.59 | 1959 / 2559 / 1.31 |
| Reviewers per run | 2 | 2 |
| Runs that served the gateway model for the validator | 4 | 11 |
| Runs valid on attempt 1 / attempt 2 | 10 / 3 | 15 / 4 |
| Panel minus legacy: difference | +1.94 | |
| One-sided 95% interval; SE; 1.645 x SE | [+1.00, +2.87]; 0.57; 0.94 | |
| Frozen-rule label | PASS | |

Also reported (rule section 5): the 13 `disputed` rows of the ledger re-grade are D04, D08, D09, D10, D14, D15, D16, D20, D25, D33, D36, D40, D41; they are not counted in the 18. Reviewers per run: 2 in both arms (the owner's parity order; the rule's legacy arm used 3).

### What bounds the reading
- Nine accepted departures from the frozen rule (`departures.md`); the 42-run design was replaced by set A, S1 spec only, 13 valid runs per arm. The 8 plan inputs were not run.
- The arms did not run in the same period. Legacy runs `l01` to `l06` and the trial runs `t01` to `u02` ran before the stop guard and the wait ceiling (departure 6); every other counted run has them.
- The panel arm served the gateway model for the validator in 11 of 13 runs and legacy in 4 of 13; within legacy, mean D is 1.75 with it and 1.44 without; the panel sample without it is only 2 runs.
- One judge reading anonymised reports. Arm words, run ids and paths were removed, but a judge could guess the arm from style.
