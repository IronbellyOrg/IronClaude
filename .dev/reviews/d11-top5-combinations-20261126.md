# D11: top 5 reviewer-model combinations against today's default panel (wonsol)

Date: 2026-11-26. Read-only analysis for COORD-IronClaude. Nothing was changed or posted. `git fetch origin` was run first.

## Latest table and why

Short names: `E` = `origin/ironbelly/eval-tasklist-review-panel`, `S` = `origin/ironbelly/eval-severity-rule-test`. Every file is given as `branch:path`.

Tables that rank or score reviewer-model combinations (date = `git log -1 --format=%cs` for that branch and path):

| # | File (branch:path) | Last commit | What it measures |
|---|---|---|---|
| 1 | `origin/ironbelly/eval-tasklist-review-panel:.dev/eval-workspaces/tasklist-review-panel/20261111-a1/COMBO-REPORT.md` (same blob 9cee418477 on `origin/master` and `origin/integration`) | E 2026-11-13 (S copy 2026-11-17) | 3 pilot packages (designSpec 10 defects, makeTheAliasOnly 4, design 2 as control). Many tables in one file: master table of 15 combos (11-11, later rows added for batch 3), batches 4 to 9 (11-12), the FINAL table (11-13), then the batch 11 text (11-13) |
| 2 | `origin/ironbelly/eval-tasklist-review-panel:.dev/eval-workspaces/tasklist-review-panel/20261111-a1/analysis/final-table.md` | E 2026-11-13 | Same FINAL table as row 1 (AS SCORED and AUDIT-CLEAN). 32 panels, 71 valid-era rows, 213 row-packages. Columns: found /14, real blocking /8, judge-blocking, wrong blockers, control found /2, control wrong blockers, tokens, wall, found per 100k tokens |
| 3 | `origin/ironbelly/eval-tasklist-review-panel:.dev/eval-workspaces/tasklist-review-panel/20261111-a1/analysis/allsets/allsets-table.md` | E 2026-11-13 | Every set ever run: 62 sets, 106 runs, found per issue (16 issues), found /14. Includes batch 11 (set S06, sonnet + 2x luna, 6 runs). No tokens, wall time or wrong blockers |
| 4 | `origin/ironbelly/eval-tasklist-review-panel:.dev/eval-workspaces/tasklist-review-panel/20261111-a1/analysis/issue-table/issue-table-final.md` | E 2026-11-13 | The 10 best replicated panels (4+ runs) and which issue each found. No tokens or wall |
| 5 | `origin/ironbelly/eval-tasklist-review-panel:.dev/eval-workspaces/tasklist-review-panel/20261111-a1/analysis/b8-final.md` and `.../analysis/b9-final.md` | E 2026-11-13 | Batch 8 and 9 replicate tables. Folded into the FINAL table |
| 6 | `origin/ironbelly/eval-tasklist-review-panel:.dev/eval-workspaces/tasklist-review-panel/20261111-a1/analysis/combo-est-A.md` (also `combo-est-B.md`, `combo-est-self.md`) | E 2026-11-13 | Estimates for untried combos. Guesses, not results |
| 7 | `origin/ironbelly/eval-tasklist-review-panel:.dev/eval-workspaces/tasklist-review-panel/20261113-collab/counted-results.md` | E 2026-11-14 | Five collaboration designs on one panel. Compares designs, not model mixes |
| 8 | `origin/ironbelly/eval-severity-rule-test:.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/REPORT.md` (and `READING.md`) | S 2026-11-17 (not on E, master or integration) | 12 arms x 20 runs on 4 hold-out plans (36 defects, 10 blocking). Found fraction, blocking, wrong blockers, time. Holds wonsol and five other panels, plus the severity-rule and recipe arms |
| 9 | `origin/integration:.dev/eval-workspaces/shadow-model-combos/FINDINGS.md` | 2026-11-16 | 5 model combos x 3 runs of a reflect panel. Not scored against ground truth (it says so). Not a quality ranking |

**Latest and most complete for ranking combinations: row 2, the FINAL table dated 2026-11-13 (also inside row 1).**

Why:
- It is the newest table of combinations scored on the 3-package set. The file says it "supersedes every earlier table, ranking and recommendation in this file" (heading "FINAL RESULTS AND DECISION (2026-11-13)").
- It is the only one with every column asked for: tokens, wall time, any and blocking catches, wrong blockers, control result. It covers 32 panels from 71 valid rows after six audits. It drops the first-run batches, the quarantined luna data and the corrupted n2-sonnet-src score.
- Row 3 is broader (62 sets, 106 runs) but has no tokens, wall time or wrong-blocker columns.
- Batch 11 (2026-11-13, text after the FINAL table) is newer than the table. It re-ran sonnet + 2x luna 5 more times (n=6). The table row for that panel (`luna + luna + sonnet`, 1 run) was not regenerated. I carry the batch 11 numbers as a note.
- Row 8 (2026-11-17) is the newest data of all, but it is a different test with different plans and scoring. It is the only table that holds wonsol. I use it in "Fair comparison?".

Supersession inside the file: batch 11 supersedes the single 4/14 run of sonnet + 2x luna (the report calls it an upward outlier and says the 11-13 "standard panel" idea is NOT CONFIRMED). The 11-12 "n2-sonnet-src 8/14, 5/8" is retracted in the file. The FINAL table replaces all earlier ones.

I found no combination table dated after 2026-11-17 on `origin/master`, `origin/integration`, E or S. `git log --since=2026-11-17` on `.dev/eval-workspaces` shows only the merge of PR 873 and commit `f255fd221` on 2026-11-26 ("remove link to a private repository"). The COMBO-REPORT.md blob is the same on all four branches, so that commit did not change it.

## Top 5

Source for all numbers in this section: `origin/ironbelly/eval-tasklist-review-panel:.dev/eval-workspaces/tasklist-review-panel/20261111-a1/analysis/final-table.md`, section "AS SCORED" (identical to the FINAL table in `COMBO-REPORT.md`). Copied as printed.

**Ranking rule (one sentence).** The table does not state its rule; from its row order the rows are sorted by "Found /14" (defects found on the two defect-rich packages) from high to low, with "Real blocking /8" from high to low as the tie-break (inferred, UNVERIFIED as a written rule; I checked the order of all 32 rows and it holds).

Column notes: Found /14 = any severity on the 2 defect-rich packages (14 known defects). Real blocking /8 = blocking catches that are truly blocking defects (8 known). Judge-blocking = the judge's looser count. Wrong blockers = on the 2 defect-rich packages. Control = the third package (2 known defects). Tokens = reviewer output tokens summed over all 3 packages. Wall = summed reviewer seconds / elapsed seconds with reviewers in parallel.

### A. Top 5 by the table's literal order (every one is a single run, n=1)

| Rank | Models | Runs | Tokens | Wall s (summed / elapsed) | Found /14 | Real blocking /8 (judge-blocking) | Wrong blockers | Control found /2 | Control wrong blockers |
|---|---|---|---|---|---|---|---|---|---|
| 1 | grok + haiku + haiku + sonnet | 1 | 594,072 | 5,624 / 2,793 | 4.00 | 3.00 (4.00) | 2.00 | 2.00 | 1.00 |
| 2 | haiku + sonnet + wonder | 1 | 311,505 | 2,145 / 1,154 | 4.00 | 2.00 (2.00) | 1.00 | 1.00 | 1.00 |
| 3 | luna + luna + sonnet | 1 (n=6 after batch 11, see note) | 139,660 | 1,438 / 793 | 4.00 | 0.00 (0.00) | 3.00 | 2.00 | 0.00 |
| 4 | luna + terra + wonder | 1 | 68,221 | 832 / 410 | 3.00 | 2.00 (2.00) | 3.00 | 1.00 | 1.00 |
| 5 | haiku + terra + wonder | 1 | 233,549 | 1,417 / 845 | 3.00 | 1.00 (2.00) | 0.00 | 1.00 | 0.00 |

"wonder" = `muse-wonder-1.0`. The file itself says: "rows with 1/1/1 are single runs (anecdotes); only rows with 4+ runs per package support any ranking" and that the r2 family and haiku + sonnet + wonder were "never replicated" (the one repeat of the r2 family, with ember added, scored 2/14). So list A is the literal answer, but it is a list of single lucky or unlucky runs.

Note on rank 3: batch 11 (same file, after the FINAL table) re-ran luna + luna + sonnet 5 more times. With n=6 it scores found 2.33 (range 1 to 4), real blocking 0.33, wrong blockers 1.83, control found 1.33, control wrong blockers 0.50, tokens 139,113, elapsed 821 s. The file states the first run (4/14) "was an upward outlier". The table row was not regenerated.

### B. Top 5 among replicated panels (4 or more runs per package; the only rows the report says can support a ranking)

Same table, same order, rows with 4+ runs. Found /14 is the mean over runs.

| Rank (within replicated) | Models | Runs per package | Tokens | Wall s (summed / elapsed) | Found /14 | Real blocking /8 (judge-blocking) | Wrong blockers | Control found /2 | Control wrong blockers |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ember + sonnet | 4 | 142,967 | 910 / 766 | 2.50 | 0.25 (0.25) | 0.25 | 0.75 | 1.25 |
| 2 | ember + ember + haiku + luna + luna | 4 | 246,213 | 1,537 / 682 | 2.25 | 1.00 (1.75) | 3.00 | 1.00 | 1.75 |
| 3 | ember + luna | 4 | 52,398 | 432 / 300 | 2.25 | 0.50 (0.50) | 2.00 | 0.00 | 1.50 |
| 4 | ember + ember + luna + luna + sonnet | 4 | 189,325 | 1,636 / 738 | 2.25 | 0.25 (0.75) | 3.50 | 1.50 | 0.25 |
| 5 | haiku + luna + luna | 5 | 191,018 | 1,355 / 715 | 2.20 | 1.20 (1.40) | 3.00 | 0.80 | 1.60 |

Ties and notes: ember + luna + sonnet (5 runs) ties rank 5 on found (2.20) but has real blocking 0.20, so it sits 6th. With batch 11, luna + luna + sonnet (n=6, 2.33 found) would sit between rank 1 and rank 2. The spread inside each row is wide (for example 2 to 4 found in one row), and the report says to rank only differences larger than the shown ranges. The report's own permutation tests find no significant difference in found, real blocking, wrong blockers or control between the replicated panels.

`origin/ironbelly/eval-tasklist-review-panel:.dev/eval-workspaces/tasklist-review-panel/20261111-a1/analysis/issue-table/issue-table-final.md` lists the same top-10 replicated panels. Its order differs from list B only inside the ties: ember + luna is 2nd, ember + luna + sonnet 5th and haiku + luna + luna 6th (it breaks the 2.25 and 2.20 ties by another rule, not stated). So its top 5 has ember + luna + sonnet where list B has haiku + luna + luna. I use the FINAL table order for list B.

## Today's default

The default is `wonsol`: `muse-wonder-1.0` (anchor, falls back to `claude-sonnet-5-5`) + `gpt-6.1-sol` + `muse-ember-1.0`. Set provisionally by PR 623 (commit `7f93c0d9f`, 2026-11-17). Sources: `origin/integration:docs/reference/review-panel-live7.md` (last change 2026-11-18, commit `4d9879d3b`) and `origin/integration:src/superclaude/cli/review/data/review-panel.wonsol.json`.

**wonsol is not a row in the combination table.** The FINAL table has no row with wonder + sol + ember. `sol` appears only alone (1 run, found 1.00). So no number for wonsol can be copied from that table. The results below come from two other tests.

### Most reliable evidence: the confirming test (pre-registered, new plans)

Files: `ironbelly/eval-severity-rule-test:.dev/eval-workspaces/tasklist-review-panel/20261117-confirm/RESULTS.md`, `.../RESULTS-raw.txt` (commit `3f698dc63`, 2026-11-17) and `.../PREREG.md` (commit `90b5fec22`, frozen before any run). These commits are on the LOCAL branch `ironbelly/eval-severity-rule-test` only. `git for-each-ref --contains 3f698dc63` lists only `refs/heads/ironbelly/eval-severity-rule-test`. The `origin/` copy of that branch does not have the folder `20261117-confirm`. Whether it was pushed elsewhere: UNVERIFIED.

Design: 5 new plans (NP-1 to NP-5; 33 known defects, only 1 blocking), 2 arms x 5 plans x 5 replicates = 50 runs, interleaved, one panel at a time. Arm B (control) = ember + 2x luna. Arm W = wonsol. Blind Opus judge on all 50, second judge on 8 (8 of 8 identical).

Pre-registered bar: BOTH measures must show W minus B of at least +0.10 with a 5th-percentile lower bound above 0.

| Measure | B (ember + 2x luna) | W (wonsol) | Lead | Lower bound | Bar met |
|---|---|---|---|---|---|
| M1: mean of per-run found fractions | 0.183 | 0.282 | +0.099 | -0.004 | no |
| M2: found / possible, every defect equal | 0.182 | 0.291 | +0.109 | -0.006 | no (bound) |
| Wrong blockers per run (descriptive) | 0.52 | 0.20 | | | |
| Blocking findings matching a known defect per run (descriptive) | 0.44 | 0.72 | | | |
| Median panel seconds | 85 | 132 | 1.56 times | | |
| Distinct defects found at least once (of 33) | 17 | 18 | | | |

Verdict in the file: **NOT CONFIRMED**. `review-panel-live7.md` repeats this and says the owner ordered the default anyway ("Status: provisional"). Tokens for wonsol are not reported in this test (UNVERIFIED whether they are recorded in the run folders; the run folders are not committed).

Leave-one-plan-out (M1 lead, lower bound): without NP-1 +0.081 (-0.014); NP-2 +0.085 (-0.034); NP-3 +0.074 (-0.037); NP-4 +0.133 (+0.025); NP-5 +0.124 (+0.008).

### Earlier evidence: the stronger-panel test (4 hold-out plans)

File: `origin/ironbelly/eval-severity-rule-test:.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/REPORT.md`. 20 runs per arm, 4 plans, 36 known defects, 10 blocking.

| Arm | Found fraction | Blocking found | Wrong blockers per run | Blocking precision | Median s |
|---|---|---|---|---|---|
| wonsol | 0.432 | 0.458 | 0.90 | 0.379 (11/29) | 151.114 |
| B (ember control, same day) | 0.188 | 0.225 | 1.10 | 0.312 (10/32) | 85.368 |

Registered lever rule (difference of at least +0.10 and lower bound above 0, against the same-day arm B): wonsol +0.243, lower bound 0.025 in `REPORT.md` (`READING.md` prints +0.032 for the same figure; a small mismatch between the two files). Verdict "LEVER". The same files say the evidence is weak: one hit among six arms against one control, no multiplicity correction, and the lead falls to +0.091 (bound below 0) without the 2-defect plan HX-1. The ember control scored 0.188, 0.325 and 0.223 on three days.

### Summary of the default

On the pre-registered confirming test the lead over ember + 2x luna was about +0.10 found fraction, lower bound just below 0, so the bar was missed. It raised fewer wrong blockers (0.20 against 0.52 per run) and took 1.56 times as long.

## Fair comparison?

**No. A row-by-row comparison of the top 5 (lists A or B) against wonsol is not fair.** The two sets of tests differ in packages, scoring, harness and run count.

| Point | Combination table (FINAL, 2026-11-13) | wonsol tests (2026-11-16 and 11-17) |
|---|---|---|
| Plans | 3 pilot packages: designSpec (10 known defects, 5 blocking), makeTheAliasOnly (4, 3), design as control (2, 0). From `COMBO-REPORT.md` | Stronger-panel test: 4 hold-out plans, 36 defects, 10 blocking. Confirming test: 5 different new plans, 33 defects, 1 blocking. None shared with the pilot packages (PREREG says the new plans were not used in any earlier test) |
| Score | Count of defects found out of 14 on 2 packages, real blocking out of 8, control out of 2 | Mean per-run found fraction (each plan equal) and found / possible, wrong blockers per run, blocking precision |
| Harness | `tools/run-reviewer.sh` with `source.md`, merge with `superclaude review merge`, one reviewer run per model id | Recipe-ledger harness with "seat lenses and table caps" (the confirming PREREG: "exactly as in the stronger-panel test"). `review-panel-live7.md` says these lenses and caps do NOT ship; only the model mix ships |
| Runs per row | 1 run for the top 5 of list A; 4 to 6 for list B | 25 runs per arm (confirming) and 20 per arm (stronger-panel) |
| Control | Package "design" (2 defects) inside each row | An ember + 2x luna panel run in the same schedule (confirming) |
| Tokens | Reported (reviewer output tokens over 3 packages) | Not reported in the files I read |
| Time | Summed reviewer seconds and elapsed | Median panel seconds per run |
| Judge | Blind Opus, one per (row, package) | Blind Opus, second judge on a sample |

What cannot be compared: found out of 14 against found fraction, anything about tokens, any "control package" result, and absolute levels (a found fraction of 0.28 and "2.25 of 14" are different units on different plans). Only direction and shape can be compared.

**One bridge exists.** The panel `ember + 2x luna` is in both sets. In the combination table it is `ember + luna + luna` (6 runs per package): found 1.83 /14, real blocking 0.17, wrong blockers 1.83, control found 0.83 /2, 63,644 tokens, 761 / 348 s. In the confirming test it is the control B: found fraction 0.183 on new plans. That lets one say how each set sees the same control, but not put the two scales on one line.

**A fair row-by-row comparison does exist inside the stronger-panel test** (same plans, same scoring, same harness; levers `REPORT.md`, section "All arms (rerun substituted)", file `origin/ironbelly/eval-severity-rule-test:.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/REPORT.md`). Ranked by found fraction (my ordering; the file lists arms alphabetically):

| Rank | Arm | Found fraction | Blocking found | Wrong blockers per run | Blocking precision | Median s | Lever rule vs same-day control B |
|---|---|---|---|---|---|---|---|
| 1 | wonsol (the default) | 0.432 | 0.458 | 0.90 | 0.379 (11/29) | 151.114 | LEVER (+0.243, bound 0.025) |
| 2 | emsol2 | 0.321 | 0.317 | 0.70 | 0.300 (6/20) | 136.499 | no (+0.133, bound -0.025) |
| 3 | wonder1 | 0.314 | 0.425 | 1.65 | 0.267 (12/45) | 150.012 | no (+0.126, bound -0.008) |
| 4 | sonsol | 0.313 | 0.533 | 0.90 | 0.379 (11/29) | 264.188 | no (+0.125, bound -0.021) |
| 5 | sole2 | 0.281 | 0.342 | 0.95 | 0.269 (7/26) | 125.743 | no (+0.092, bound -0.032) |
| 6 | A | 0.238 | 0.408 | 1.10 | 0.290 (9/31) | 289.090 | no (+0.050, bound -0.154) |
| 7 | B (ember + 2x luna, control) | 0.188 | 0.225 | 1.10 | 0.312 (10/32) | 85.368 | control |

Only wonsol's own composition (wonder + sol + ember) and B's (ember + 2x luna) are stated in the files I read. The other arm names stand for panels defined in `.../20261116-stronger-panel/` and `.../20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json`, which are NOT in any branch I checked (UNVERIFIED). READING.md says only "A (Sonnet in seat S)" and "sonsol (Sonnet in seat S)". The load column differs between arms (sonsol, wonsol and emsol2 ran with other panels running), so the times are not comparable across all arms.

The five arms other than wonsol and B are not the top 5 of the combination table. They are the other panels of the stronger-panel test.

## Ember and Luna numbers

Proposed in the open decision: default = ember + 2x luna; high assurance = haiku + 2x luna.

**Are they in the top 5?**
- List A (literal order, n=1): neither. Luna appears in ranks 3 and 4 (`luna + luna + sonnet`, `luna + terra + wonder`). Ember appears in none.
- List B (replicated, 4+ runs): `haiku + luna + luna` (the high-assurance panel) is rank 5. `ember + luna` (1 luna) is rank 3 and two larger ember + luna mixes are ranks 2 and 4. Rank 1 is `ember + sonnet`. The proposed default, `ember + luna + luna`, is NOT in the top 5.
- Position of the two proposed panels in the whole AS SCORED table (32 rows, same order): `haiku + luna + luna` is row 14 (found 2.20). `ember + luna + luna` is row 26 (found 1.83), below `ember + luna` (row 12, 2.25).

**Where the numbers come from (all in `origin/ironbelly/eval-tasklist-review-panel:.dev/eval-workspaces/tasklist-review-panel/20261111-a1/COMBO-REPORT.md`, section "FINAL RESULTS AND DECISION (2026-11-13)", and the same rows in `.../analysis/final-table.md`):**

| Number in the decision | Panel | Found in the table | Note |
|---|---|---|---|
| 64k tokens | ember + luna + luna | Tokens column 63,644 (the file's Decision text writes "64k tokens, ~6 min elapsed") | Reviewer output tokens summed over all 3 packages (one full evaluation of the 3 packages), mean over 6 runs. It is not tokens per review |
| 191k tokens | haiku + luna + luna | Tokens column 191,018 (Decision text: "191k tokens, ~12 min elapsed") | Same definition, mean over 5 runs |
| best real blocking 1.2 of 8 | haiku + luna + luna | "Real blocking /8" column 1.20 | The Decision text says "1.2/8 real blocking (best of any replicated panel)". It is the best among panels with 4 or more runs. Single-run rows score higher (grok + haiku + haiku + sonnet 3.00, luna + terra + wonder and haiku + sonnet + wonder 2.00). Judge-blocking for the same panel is 1.40 |

Wording check: the Decision text calls ember + 2x luna the "Recommended default" and haiku + 2x luna the "High-assurance variant when blocking recall matters". That matches the open decision. The later batch 11 paragraph (same file) keeps both ("default = ember + 2x luna (replicated, cheapest, same measured quality); haiku + 2x luna remains the best measured real-blocking panel (1.2/8)") and adds sonnet + 2x luna as an optional quality tier.

Caveats the same file states for these two panels: ember + luna + luna has control found 0.83 /2 (only the second luna lifts it, p 0.004 Welch and 0.048 permutation, baseline all zeros) and real blocking only 0.17 /8. haiku + 2x luna has 3.0 wrong blockers and no 1x baseline for its doubling. The report also says no panel catches designSpec GT1, GT2, GT10 or alias GT4, so model choice "cannot lift the ceiling past ~2.5/14". The wonsol default is not mentioned in these numbers at all.

## Open items

1. **Which top 5 does the owner want shown?** List A is the table's literal top 5 but all single runs (the file calls them anecdotes). List B is the replicated top 5 and the only one the file says can be ranked. I recommend showing B, with A as a footnote. This is the owner's call.
2. **wonsol has no row on the combination scale.** To put wonsol next to the top 5 on the same plans and scoring, someone would have to run wonder + sol + ember on the 3 pilot packages with the same harness, or run the top 5 on the hold-out or new plans. That is new testing and needs the owner's order. I did not do or propose a run.
3. **The confirming test sits only on the local branch `ironbelly/eval-severity-rule-test`** (commits `3f698dc63`, `567cf8540`, `90b5fec22`). It is not in the `origin/` copy of that branch, on `origin/master` or on `origin/integration`. Whether it is pushed elsewhere: UNVERIFIED.
4. **Stronger-panel files are not in any branch I checked:** `.dev/eval-workspaces/tasklist-review-panel/20261116-stronger-panel/EXPERIMENT-REPORT.md` and `.../20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json`. Both are cited by `REPORT.md`, `READING.md` and `PREREG.md`. Arm compositions other than wonsol and B are therefore UNVERIFIED (read from names only).
5. **Batch 11 is not folded into the FINAL table.** The `luna + luna + sonnet` row still shows 1 run. The n=6 numbers exist only as text in `COMBO-REPORT.md` and in set S06 of `allsets-table.md`.
6. **Small mismatch:** the lower bound for wonsol in the stronger-panel test is 0.025 in `REPORT.md` and +0.032 in the `READING.md` table. I did not find which is right.
7. **Wonsol tokens are not reported** in `RESULTS.md` or `REPORT.md`, so the token column of the top 5 cannot be set against wonsol. UNVERIFIED whether the uncommitted run folders have them.
8. **Debate files treat the same recommendation as weak.** `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/open-decision-debates-20261126.json` (lines 74, 79, 87, 92) ends two debates with "The E2 'ember + 2x luna' recommendation does not count as evidence". I did not read the full debates, so I do not know how that wording relates to this decision. UNVERIFIED.
9. **Commit `f255fd221` (2026-11-26)** was not read line by line. I only checked that the COMBO-REPORT.md blob is the same on all four branches.
10. **Evidence limits that apply to every row:** n=3 packages for the combination table, ground truth written by model sessions, and the FINAL table's own audits flagged 69 of 213 row-packages with an EXCLUDE flag. The AUDIT-CLEAN table (same file) removes those and leaves most families with too few runs to rank.
