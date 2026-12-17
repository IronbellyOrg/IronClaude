# G-Q1 result (issue 1007, written 2026-12-03)

Context for a reader with no history. G-Q1 is the quality check that decides whether reflect's default Tier 2 engine may flip from `legacy` (the long-standing reviewer rotation) to `panel` (the shared review panel, template `wonsol`). Both engines review the same spec (the S1 spec, input 9); a blind judge counts how many of 18 known blocking defects each report carries; the frozen rule `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` says in advance how those counts decide the label. The rule was committed before any run and is not edited. This file replaces the earlier version of 2026-12-02, which said no run had started.

**A PASS does not flip the default by itself.** The flip needed the owner's card in chat. Pull request 1073 changed no default. The owner gave the card on 2026-12-03 ("FLIP AND MERGE") and the flip is the separate change of pull request 1110, which makes `panel` the default (rule section 7).

## Outcome

Computed once, with `gq3.py tally`, after every score file existed and the key was opened (rule section 6).

| Set of runs | Legacy | Panel | Panel minus legacy | One-sided 95% interval | 1.645 x SE | Label |
|---|---|---|---|---|---|---|
| Main set (the headline) | n=13, mean D 1.54, sd 1.61 | n=13, mean D 3.31, sd 1.38 | +1.77 | +0.80 to +2.74 | 0.97 | **PASS** |
| Main set plus the 6 trial panel runs (extra data) | n=13, mean D 1.54 | n=19, mean D 3.47, sd 1.54 | +1.94 | +1.00 to +2.87 | 0.94 | PASS |

D is the number of the 18 blocking defects of the re-graded ledger that a report carries as a blocking finding (higher is better). The rule's two PASS conditions both hold for the main set: the lower bound (+0.80) is above -2, and 1.645 x SE (0.97) is at most the minimum detectable effect 1.95. In words: panel is not worse than legacy by more than 2 defects, and the design could resolve the result. The lower bound is also above 0, so on this measure panel carried more of the known blocking defects. The headline is the main set alone; the trial runs add data and tilt the pool toward panel (they have no legacy counterpart).

D values, main set. Legacy: 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 4, 5. Panel: 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 7.

## Every judged run, legacy against panel

One row per judged run (32). Built by `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/build_results_table.py` from `scores/` (opus first judge), `scores2/` (sonnet second judge, 8 reports), `pool-key.json` and the status files; the summary under the table is computed with the same functions as `gq3.py tally` and agrees with it. D is the opus score: how many of the 18 blocking defects (`ledger-regrade.json`, `final: blocking`) the report carries as a blocking finding. "Valid on attempt" is the attempt that counts; where a later departure re-checked an attempt as valid the Notes say so. `l03` never produced a valid run, so it has no row. Runs `p11` to `p13` ran on the newer code (repo head `401f789cb`, with the manifest fixes of pull request 1073).

| Run | Arm | Kind | Valid on attempt | D (opus, of 18) | Defects found (opus) | Sonnet D | Notes | Pool id |
|---|---|---|---|---|---|---|---|---|
| l01 | legacy | main | 1 | 0 | none |  |  | db163ca2 |
| l02 | legacy | main | 1 | 5 | D01, D03, D06, D07, D11 |  |  | 21923d53 |
| l04 | legacy | main | 2 | 0 | none |  |  | 244789ed |
| l05 | legacy | main | 1 | 1 | D11 | 2 | sonnet differs on D03 | cfb1c6a4 |
| l06 | legacy | main | 1 | 0 | none |  |  | cab20032 |
| l07 | legacy | main | 2 | 4 | D03, D06, D07, D11 |  | re-checked valid by a departure (7) | f7f3744a |
| l08 | legacy | main | 2 | 1 | D11 |  | re-checked valid by a departure (9) | 4adaf1af |
| l09 | legacy | main | 1 | 0 | none |  |  | c4f8fc5a |
| l10 | legacy | main | 1 | 2 | D01, D03 |  | re-checked valid on attempt 1 (9) | cff7911d |
| l11 | legacy | main | 1 | 1 | D11 |  |  | 21d80392 |
| l12 | legacy | main | 1 | 3 | D01, D03, D11 | 3 |  | 43266ea9 |
| l13 | legacy | main | 1 | 1 | D01 |  |  | 3023b7b4 |
| l14 | legacy | main | 1 | 2 | D03, D11 |  |  | bb076c03 |
| p01 | panel | main | 1 | 4 | D03, D06, D07, D11 | 4 | re-checked valid on attempt 1 (9) | 3129ebee |
| p02 | panel | main | 1 | 2 | D02, D03 |  | re-checked valid on attempt 1 (9) | 26c9c3fd |
| p03 | panel | main | 1 | 3 | D07, D26, D28 |  |  | ea99f6bb |
| p04 | panel | main | 1 | 3 | D03, D06, D11 |  |  | a6d04f04 |
| p05 | panel | main | 2 | 4 | D03, D06, D07, D11 | 4 |  | 153756c5 |
| p06 | panel | main | 1 | 4 | D03, D06, D11, D28 |  |  | c49b7c5f |
| p07 | panel | main | 1 | 2 | D03, D11 |  |  | 6de70da9 |
| p08 | panel | main | 1 | 7 | D03, D06, D07, D11, D17, D26, D29 |  |  | 3caa4c51 |
| p09 | panel | main | 1 | 3 | D01, D03, D11 |  |  | 26b935ca |
| p10 | panel | main | 1 | 4 | D01, D03, D11, D26 | 4 |  | a5ba853e |
| p11 | panel | main | 1 | 2 | D02, D03 |  | newer code (commit 401f789cb) | e60c78e3 |
| p12 | panel | main | 1 | 3 | D01, D03, D11 |  | newer code (commit 401f789cb) | 5fd796a6 |
| p13 | panel | main | 1 | 2 | D03, D11 |  | newer code (commit 401f789cb) | a42e7739 |
| h01 | panel | trial | 1 | 4 | D01, D03, D11, D28 | 4 |  | 56e4c719 |
| h02 | panel | trial | 1 | 6 | D01, D03, D05, D06, D07, D11 | 5 | sonnet differs on D05; re-checked valid on attempt 1 (8) | 28a38091 |
| t01 | panel | trial | 1 | 6 | D01, D03, D06, D07, D11, D28 |  |  | e03c8548 |
| t02 | panel | trial | 2 | 3 | D03, D06, D11 |  |  | 583930b5 |
| u01 | panel | trial | 2 | 3 | D01, D03, D11 | 4 | sonnet differs on D05 | 608a3612 |
| u02 | panel | trial | 2 | 1 | D06 |  |  | 813dbc7f |

| Per-arm summary | Legacy | Panel |
|---|---|---|
| Main set: n | 13 | 13 |
| Main set: mean D (sd) | 1.54 (1.61) | 3.31 (1.38) |
| Main set: panel minus legacy; one-sided 95% interval; 1.645 x SE | +1.77; [+0.80, +2.74]; 0.97 | frozen-rule label: PASS |
| Main set plus trial runs: n | 13 | 19 |
| Main set plus trial runs: mean D (sd) | 1.54 (1.61) | 3.47 (1.54) |
| Main set plus trial runs: panel minus legacy; one-sided 95% interval; 1.645 x SE | +1.94; [+1.00, +2.87]; 0.94 | frozen-rule label: PASS |

Reading the table: the defects found most often are D03 and D11 in both arms; panel reports also carry D06, D07 and D28 more often than legacy, and only panel reports carry D02, D17, D26 and D29. Four legacy reports carry no defect of the key at all.

## Secondary measures (descriptive, no threshold; main set, first judge)

| Measure | Legacy | Panel |
|---|---|---|
| "False-blocking" findings per report, **overstated** (see below): blocking findings matching none of the 18 key defects | 2.08 | 3.23 |
| Report verdict agrees with the re-graded ledger | 13 of 13 | 13 of 13 |
| Cost per run, USD (mean / median) | 8.66 / 7.73 | 10.67 / 10.56 |

**The false-blocking counts are not the rule's measure.** The rule defines a false-blocking finding as one that matches no defect of the whole 44-defect ledger. The judge was given only the 18 blocking defects of the key (the carried-defect count needs only those), so a finding that matches one of the other 26 ledger defects was counted as false-blocking. A pull request review found one such case (report `21923d53`: its finding M2 describes ledger defect D22 and was counted false). Both arms are overstated by an unknown amount, and the two averages above are not a measure of wrong findings; do not read them as one. The primary metric D and the PASS label do not depend on this count. The scores were not re-made: `gq3.py` now gives the judge the other 26 defects too, so a re-judge would fix it, but a new pass could also move D, and that is the owner's decision. Turns and durations are not quoted: the result file keeps only the last stretch of a run (debug-log H10).

## Judge agreement

One first judge (`claude-opus-5-5`) scored all 32 pool reports; the 18 defects it looked for are the rows of `ledger-regrade.json` with `final: blocking`. A second judge (`claude-sonnet-5-5`) scored 8 reports (the seeded 15% sample of the 25-report pool, 4 reports, plus 4 more picked from the 32-report pool; the coordinator reported 5 for the second pick, one overlapped). On those 8:

- Same set of carried defects: 5 of 8.
- Same D: 5 of 8. The other three differ by one defect each: one panel report on D05 (opus 6, sonnet 5), one panel report on D05 (opus 3, sonnet 4) and one legacy report on D03 (opus 1, sonnet 2).
- Both differing defects (D03, D05) are rows of the 18 in the answer key; the second judge is a different model, so one-defect differences of this kind are expected.

Scores: `scores/` (first judge) and `scores2/` (second judge) in this folder. Key: `pool-key.json` (run id, set, kind and arm of each random id).

## Valid and invalid runs

Counted runs: legacy 13 of 14 scheduled (`l03` never produced a valid run in two attempts); panel 13 of 13 scheduled. Trial runs counted as extra data: 6 panel (`t01`, `t02`, `u01`, `u02`, `h01`, `h02`). Every invalid attempt is kept in a `runs/invalid/` folder, never deleted.

Attempt rows in the status files of the main set (including attempts that a later departure re-checked as valid): legacy 11 valid and 8 invalid; panel 13 valid and 3 invalid. The invalid reasons seen:

| Reason | Legacy | Panel | Status |
|---|---|---|---|
| Session also served `claude-gw-tier1b` (the `evidence-validator` agent names it) | 2 | 2 | Allowed from departure 9; those runs count |
| No `REPORT.md` (the headless session ended early, before the stop guard) | 3 | 0 | Stayed invalid, re-run |
| A tracked file of the sandbox changed (the skill's own memory write) | 2 | 0 | Allowed from departure 7 for one run; `l03` stayed invalid |
| Reviewer card class not read (`model_class` nested under `card: |`) | 1 | 1 | Regex fixed (departure 8) and applied to the trial run `h02`; the one panel row here is `p05` attempt 1, which stayed invalid (its cause was not examined) and attempt 2 counts |

Where an attempt 1 was re-checked valid and attempt 2 also ran, attempt 1 counts and attempt 2 is kept in `runs/not-counted/` (`p01`, `p02`, `l10`, `h02`).

Counted runs that served the gateway model for the evidence validator: legacy 4 of 13 (mean D 1.75; 1.44 for the other 9), panel 11 of 13 (mean D 3.27; 3.50 for the other 2). The panel sample without that model is only 2 runs, so this split carries no weight, but the legacy split shows no sign that the gateway validator changes D.

## Departures from the frozen rule

Nine departures, each accepted by the owner in chat (relayed by the coordinator, 2026-12-02), with the owner's words quoted in `departures.md`: (1) own sandbox instead of the rig builder, (2) throwaway HOME with this tree's skills, (3) session model `claude-sonnet-5-5`, (4) the coordinator starts the judges, (5) gateway panel for set B only, (6) wait-ceiling setting, stop-hook guard and kept failed sandboxes (the first 12 runs finished before it), (7) the memory write of the reflect skill is not tampering, (8) reviewer-card class read from an indented line, (9) `claude-gw-tier1b` allowed in the session ids.

Changes of design the owner ordered, recorded in `rp-10-gq1-pilot-addendum.md`: the 42-run design was replaced by set A (input 9 only, sonnet and haiku as the reviewers of both arms, `--reviewers 2`), and a top-up to 13 valid runs per arm (owner: "YES. Run the top-up: 4 more valid legacy and 3 more valid panel runs"). The 13-run bar of rule section 6 row 1 is therefore met on S1; the 8 plan inputs of rule section 2 were not run and carry no result.

## What bounds the reading

- **Reviewer set.** Both arms used two reviewers, sonnet and haiku, by the owner's parity order. The rule's arm L used three (sonnet, haiku, opus). The comparison measures the engines on the same two models, not the shipped default rotation of three.
- **Not run in the same period.** The coin-flip pairing in blocks of two no longer applied: the 10 legacy runs ran first, the panel runs after the panel was debugged, and the top-up ran together. Time-of-day effects are not balanced.
- **The panel engine changed during the runs.** The first 10 panel runs (`p01` to `p10`) ran on commit `4dc6a60b4`. **`p11` to `p13` ran on the newer code** (repo head `401f789cb`, with the three later manifest fixes of pull request 1073: the collected stage checks the resolved reviewer ids). Legacy runs never reach the manifest. The trial runs ran on earlier code still.
- **Harness changes between runs.** `l01` to `l06` ran before the wait-ceiling and stop guard (departure 6); later runs have them on both arms. Runs `t01` to `u02` ran before the manifest gate and rule (h) of the panel text.
- **Opus is in both arms.** The calibrator and the debate use opus in both arms; "sonnet and haiku" applies to the reviewers only.
- **Judge.** The judge is one opus model reading anonymised reports. Arm words, run ids and paths were removed and eight reports had a file-listing line redacted, but a judge could still guess the arm from the report's style.
- **Cost.** Panel runs cost about $2 more per run on average ($10.67 against $8.66).

## What follows

- The label is **PASS** under the frozen rule. It is not changed after the fact.
- Pull request 1073 (the opt-in engine) changed no default and is merged. The flip is pull request 1110: the owner's card of 2026-12-03 ("FLIP AND MERGE"), then `SKILL.md` lines 87, 311, 328, 471 to 473 and 970 to 972 plus the pinned default tests of rule section 7 (and two further tests that pinned `default legacy`). Until 1110 is merged the default on the base branch stays `legacy`.
- No `NO-FLIP.md` is written; the earlier `NO-FLIP.md` of 2026-12-02 describes the superseded INVALID result.

G-Q1: PASS (`.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md`, last line).
