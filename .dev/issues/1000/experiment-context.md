# Experiment context for issue 1000 (what each experiment was, and why none gained)

Written 2026-12-02 for a reader with no history. Read only; nothing was re-run. Paths starting `TRP/` mean `.dev/eval-workspaces/tasklist-review-panel/`. The inventory is `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md` (on origin/integration, merged by PR 1064). Every claim below cites the file it comes from.

## Shared background

- The tasklist review panel is a group of cheap AI reviewer models that read an implementation plan and report defects. A blind judge (Opus) scores each run against a hidden list of known defects (the answer key). Source: `TRP/20261116-severity-test/RESULTS.md`, first paragraph.
- The standing problem: on three study packages the cheap panel found about 1 of 14 known defects, and none of the ten "missed issues" were reached in 30 historical cheap runs. Source: `TRP/20261113-collab/RESULTS-20261114.md` ("All baselines in this session sit near 1 of 14") and `.dev/brainstorms/20261113-163248-panel-collaboration/merged-requirements.md` section 4 ("The historical cheap rate is 0 of 30 runs").
- Noise: the same ember control scored 0.188, 0.223 and 0.325 on the same plans in three batches, so any lever must beat about 0.14. Source: `TRP/20261116-levers-report/READING.md`, point 4.

## Were the experiments re-run? Short answer

No experiment was re-run as the same test. The inventory says RP-3 re-ran nothing (`rp-3-tasklist-experiment-inventory.md`, header: "nothing was re-run or re-measured"). The experiments themselves are a chain of new designs and variations, with two confirming tests that re-tested an earlier lead on new plans:

| # | Experiment | Kind |
|---|---|---|
| 1 | Move Radar | new design |
| 2 | Idle-Shift Sweeper | new design |
| 3 | Axis-Flip Challenge | new design |
| 4 | Flag-and-Adjudicate | new design (its own 12 runs include a replicate extension of the same design) |
| 5 | Coverage Deflection | new design |
| 6 | Recipe Ledger | new design; its frozen hold-out is a confirming test of its own earlier exploratory lead, on new plans |
| 7 | Sweep Sheet | new design (never reached a live run) |
| 8 | Narrowed severity rule | variation: a one-sentence change to the control brief, on the same four plans as row 6 |
| 9 | Stronger reviewer panels | variation: six different model mixes against the ember control, same four plans |
| 10 | Wonsol confirming test | re-test (not a re-run) of the wonsol arm of row 9, on five new plans, with frozen rules |

A re-run means the same plans and the same arm run again. A confirming test means the same arm on new plans. Row 10 is the second kind: `TRP/20261117-confirm/RESULTS.md` says "This test repeats the comparison on five plans nobody had used". Row 6's hold-out is also the second kind: `TRP/20261116-holdout/RESULTS-HOLDOUT-20261116.md` says the exploratory lead "did not reproduce on new documents".

## 1 to 5. The five collaboration designs

Common question. Can reviewers on the panel help each other while the review runs, so a cheap panel finds defects it misses alone? Source: `.dev/brainstorms/20261113-163248-panel-collaboration/merged-requirements.md`, title and section 2.

Common set-up. Each design ran on three panels (ember = muse-ember-1.0 plus two gpt-6-luna reviewers; haiku; sonnet) against an isolated baseline in the same harness, three packages per row, judged blind by Opus. Owner order: the +35% time rule could be exceeded. Source: `TRP/20261113-collab/RESULTS-20261114.md`, opening paragraph.

Common hope. Reach target defects the cheap panel had never reached (0 of 30 runs) and gain over the baseline on found defects out of 14, within about 1.35 times baseline time. Source: merged-requirements.md section 4 and its header. I did not find a pass or fail line per design in the results file; it states the conclusion "No design shows a reliable gain" and recommends stopping the line.

Common reason none gained. The baseline was too noisy for the gaps seen: "The same-panel baseline scored 0, 2, 3, 1 and 1 across the five designs on ember, which is wider than any gap above" (`RESULTS-20261114.md`).

### 1. Move Radar
- What it was: a harness watches each reviewer's tool calls and, from that telemetry, nudges it toward kinds of search or read it has not done. Reviewers write no messages. Source: merged-requirements.md, "Redesign 1: Move Radar ... Content-free coverage steering: coverage gaps from tool-call telemetry; reviewers author no messages".
- Hoped: more of the missed defects reached by steering, with the lowest peer-influence risk.
- Happened: first counted row +1, +1, +2 found on the three panels; the 6-run replicate on ember gave 0.83 against 1.00 baseline, gap -0.17 (100% chance by luck). Source: `RESULTS-20261114.md`, tables.
- Why no gain: the early positive rows did not hold when replicated; the baseline moves more than the gaps.
- Kind: new design.

### 2. Idle-Shift Sweeper
- What it was: the strong reviewer's idle time becomes a search service; a helper session finds repository facts and relays them to the two luna reviewers. Source: merged-requirements.md, "Redesign 2: Idle-Shift Sweeper ... Searcher-to-reader fact relay".
- Hoped: cheap readers get the repository evidence they were not finding alone.
- Happened: found -2, 0, -1 against baseline on ember, haiku, sonnet; tokens +5% to +46%. Its own audit raised false alarms (a 12-character overlap in the brief) that were fixed and the rows rebuilt. Source: `RESULTS-20261114.md`.
- Why no gain: no row beat baseline; extra cost with no found-defect benefit.
- Kind: new design.

### 3. Axis-Flip Challenge
- What it was: after a first pass, each reviewer's anchors (the place a finding points at, never the claim) go to peers with a move asking them to check that place along a different axis. Source: merged-requirements.md, "Redesign 3: Axis-Flip Challenge ... Between-phase cross-examination".
- Hoped: reviewers who anchored the right place but checked one axis would check the other.
- Happened: found -2, +1, 0; tokens +62% to +127%, time +31% to +43%. Source: `RESULTS-20261114.md`.
- Why no gain: no reliable gain and the highest cost of the five.
- Kind: new design.

### 4. Flag-and-Adjudicate
- What it was: one model flags checkable sentences in the plan and a different model must settle each one. Source: merged-requirements.md, "Redesign 4 ... Directed challenge".
- Hoped: forced, directed checks would reach defects free-form review skips.
- Happened: it looked best. +1, +1, -1 in the first rows; gap +1.17 at 6 runs (10% chance by luck), then +0.50 at 12 runs (27% by luck). "Rows 7 to 12 ... averaged 1.00 (collaboration) against 1.17 (baseline). The early gap was luck." Source: `RESULTS-20261114.md`, replicates table.
- Why no gain: the early lead was chance and faded when 6 more runs were added.
- Kind: new design. The 12-run extension is more runs of the same design inside the same experiment, not a separate re-run.

### 5. Coverage Deflection
- What it was: reviewers that finish first (scouts) steer the still-running strong reviewer toward plan Tasks nobody reported on, with a small card naming uncovered Task ids. Designed for a sonnet panel. Source: `TRP/20261113-collab/r5-coverage-deflection/DESIGN.md`, section 0.1.
- Hoped: the strong model spends its time where the scouts found nothing.
- Happened: found 0 and 0 on ember and haiku; the sonnet panel was not run (owner order); tokens +32% to +40%, time +39% to +41%. Source: `RESULTS-20261114.md`.
- Why no gain: no found-defect gain at higher cost; the panel it was designed for was never run, so it was not tested there.
- Kind: new design.

Outcome of the line. "Recommendation: stop the collaboration line." Source: `RESULTS-20261114.md`, Conclusion. The same file says an earlier replicated ember score of 1.83 most likely came from a shared checkout that already contained the finished work, so the older good baseline was probably inflated (Notes and limits).

## 6. Recipe Ledger
- What it was: each reviewer first runs eight written recipes and writes a ledger of one row per step, then its findings. Source: `TRP/20261116-holdout/RESULTS-HOLDOUT-20261116.md`, context paragraph.
- Hoped: forced step-by-step enumeration would find more defects than the plain panel (Z0) or a plain-words checklist (K). Seven frozen gates D1 to D7; D6 (non-regression) is the blocking gate. Source: same file, Gates table.
- Happened, step 1 (exploratory, never frozen): on the three study packages RL scored 2.00 defects per replicate against 0.67 (Z0) and 0.56 (K), p about 0.012, chosen after seeing the data. Source: `TRP/20261114-recipe-ledger/results/derivation-3x/SUMMARY-9reps.md`, "Status: exploratory".
- Happened, step 2 (frozen hold-out on 4 new plans, 60 runs): failed D1 time (median ratios up to 1.82 against a 1.35 limit), D2 effect (+0.036, bound -0.090 against +0.12 needed), D3 consistency (6 against 5) and D6. Passed D4 (precision) and D7. Source: `RESULTS-HOLDOUT-20261116.md`, Gates table.
- Why it did not gain: the lead came from the three study packages whose defects the recipes were derived from, with p-values computed after seeing the data. "On fresh plans the gap is +0.036 of the items. Likely reason (not tested): the recipes fit the study packages' defect classes." Regression to the mean is also possible. Its one steady benefit was fewer wrong blockers (0.50 against 0.95), which did not justify about 40% more time. Source: same file, "What this means".
- Kind: new design. The hold-out re-tested the earlier exploratory lead, but on new plans, not by repeating the old runs. Not adopted.

## 7. Sweep Sheet
- What it was: a script pre-pass (no model) pulls up to 12 typed items from the plan (for example an "every X" sentence whose list leaves one out) and hands each to a cheap reviewer as a narrow question. Source: `TRP/20261114-sweep-sheet/OPEN-ITEMS.md`, "What the Sweep Sheet is".
- Hoped: a missed defect becomes a pointed question, so more known defects are found than by Z0 or K, within +35% time. Same section.
- Happened: never ran live. The owner stopped it on 2026-11-16 after its freeze gate failed twice. Details in the Sweep Sheet section below.
- Why no gain: it never reached the test. The script that locates places in a plan did not find independently written defects.
- Kind: new design; sibling of Recipe Ledger ("Redesign 1: Sweep Sheet" and "Redesign 2: Recipe Ledger" in `.dev/brainstorms/20261113-223124-panel-process-redesign/merged-requirements.md`).

## 8. Narrowed severity rule (arm S against control Z0)
- What it was: one change to the reviewer brief. The "contradiction" blocking clause now requires that the contradiction would, with high probability, change what ships. Source: `TRP/20261116-severity-test/PREREG.md`, Arms.
- Hoped: keep Recipe Ledger's one real benefit (fewer wrong blockers) without recipes or extra time. Gates: G1 wrong blockers at most 0.70 x Z0; G2 real blockers kept; G3 found fraction at least Z0 minus 0.02; G4 time at most 1.10 x Z0. Source: PREREG.md, Gates.
- Happened: passed G1 (1.00 against 1.50), G2 (6 against 4) and G4 (0.92); failed G3 (0.249 against 0.325). Source: `TRP/20261116-severity-test/RESULTS.md`, Gates table.
- Why no gain: it lost recall. The whole gap comes from HX-1, a plan with 2 known defects, where the control found both in all five runs and S in three of five. The control also moved (0.325 against 0.223 earlier that day), so differences of 0.05 to 0.1 are unreliable. Source: RESULTS.md, "What this means". One reviewer was killed by the time limit in 2 of 5 HO-3 runs.
- Kind: variation (one sentence changed), on the same four plans as row 6. Corrected-recall caveat (issue 890) is in inventory section 4.

## 9. Stronger reviewer panels (six arms against the ember control)
- What it was: swap the reviewer models. Six panels (Sonnet panel A, sole2, wonder1, sonsol, emsol2, wonsol) against the plain ember control on the same four plans. Source: `TRP/20261116-levers-report/READING.md`, points 1 and 3. Run by another session; its own report `20261116-stronger-panel/EXPERIMENT-REPORT.md` is lost (inventory section 3).
- Hoped: a different set of models is a stronger lever than a process or brief change. Registered rule: lead of at least +0.10 with a 5th-percentile bound above 0. Source: READING.md, point 1.
- Happened: one arm, wonsol (muse-wonder-1.0 + gpt-6.1-sol + muse-ember-1.0), met the rule: 0.432 against 0.188, +0.243, bound +0.025. The other five did not (+0.05 to +0.13, bounds below 0). Source: READING.md.
- Why it does not count as a gain: "one hit among six arms compared with one control: weak evidence", no multiplicity correction; the lead leans on the 2-defect plan HX-1 (without it +0.091, below the +0.10 rule); the control scored 0.188, 0.223 and 0.325 in three batches; wonsol took about 1.8 times the control's time. Source: READING.md, points 2 to 5. The winner also changes with the weighting (arms A and sonsol lead without HX-1).
- Kind: variation (model mixes), not a re-run. Sent on to a confirming test (row 10).

## 10. Wonsol confirming test
- What it was: the wonsol panel against the ember control B, interleaved, on five new plans (33 known defects, 1 blocking), 50 runs, rules frozen before any run. Source: `TRP/20261117-confirm/RESULTS.md` and `TRP/20261117-confirm/PREREG.md`.
- Hoped: reproduce row 9's lead on plans nobody had used: lead at least +0.10 with a 5th-percentile bound above 0, on two measures (M1 each plan equal, M2 each defect equal).
- Happened: "Not confirmed." M1 lead +0.099, bound -0.004; M2 lead +0.109, bound -0.006. Direction held (more found on 3 of 5 plans), wrong blockers 0.20 against 0.52, time 1.56 times the control. Source: RESULTS.md, Result table and descriptive measures.
- Why it did not gain: the lead shrank from +0.243 to about +0.10 and its lower bound sat just below zero. Reach did not widen (17 against 18 of 33 defects found at least once), so the gain is steadier finding of the same defects. Power is low: five small plans of 5 to 9 defects each. "A 'not confirmed' result does not show that wonsol is no better: it shows it did not clear this bar on these plans." Source: RESULTS.md, Limits.
- Kind: confirming test of row 9's wonsol arm on new plans. Not a re-run of the old wonsol runs; their inputs are lost anyway (inventory section 4).

## Sweep Sheet: why it failed its freeze gate twice, and a retry

### What the gate checked
- The design relies on seven script "extractors" E1 to E7. Each finds places in a plan where one kind of defect (classes C1 to C8) can hide. The freeze gate (REQ-21, `tests/test_recall.py`, marker `freeze`) required recall of at least 0.8 for E1, E2, E3, E4 and E7 on plans where a second author had seeded defects. Source: `TRP/20261114-sweep-sheet/results/freeze-check-20261115.md`, first paragraph; `TRP/20261114-sweep-sheet/tests/test_recall.py` (RECALL_FLOOR 0.8, GATED E1 E2 E3 E4 E7).
- A seed is one defect planted on purpose in a copy of a real plan: a class (C1 to C8) plus an exact quote of the seeded text, kept in `seeds.json`. Source: `test_recall.py` docstring. A seed counts as found when an extractor candidate (before any reviewer sees it) has the same class and an anchor that holds the quote or is held in it. Same docstring.
- The seeds were written by a fresh Sonnet session that had not read the extractors or any answer key, on four real plans that are not the study packages. Source: `TRP/20261114-sweep-sheet/fixtures/recall/AUTHORS.md`.

### Why it failed twice
- First check: 37 seeds on 4 plans, no repository snapshot, one C8 seed. Recall E1 2/11, E2 3/6, E3 0/1, E4 1/5, E7 0/7. Source: `results/freeze-check-20261115.md`, Result table.
- The fixtures were then repaired (snapshots added, C8 seeds raised from 1 to 5, 41 seeds in all) and no extractor was changed. Second check: E1 2/11, E2 3/6, E3 1/5, E4 1/5, E7 0/7. Pooled over the gated classes: 7 of 34 seeds, 21%. Source: `results/freeze-check-20261115-rerun.md`.
- The snapshot changed only E3. "So the low recall of E1, E2, E4 and E7 is not a fixture gap." Same file, "Correction of my earlier reading".
- Precision was also very low: E1 2 of 60 candidates hit a seed, E2 52 of 220, E3 3 of 50, E4 1 of 47, E7 0 of 6. Same file.
- What the notes say is not known: whether the seeds are typical of real defects, whether a few more phrasing shapes would lift recall, and how recall moves on a plan not used to adjust the extractors. Same file, "What it means". Seeds can fit two classes (`fixtures/recall/AUTHORS.md`, `second-author-report/REPORT.md`), and matching is strict (class equal and quote overlap), so some misses may be label mismatches. How many is UNVERIFIED.

### Who stopped it, and why
- The owner, 2026-11-16: "stop sweep sheet". Reason recorded: the freeze gate failed twice, before and after the fixture repair. No extractor was tuned; no tag, hash list or freeze exists; no live panel or control run was ever done. Source: `OPEN-ITEMS.md`, status box. The Recipe Ledger went on (it needs no extractor) and the format-forgiveness plan was not built (same box).
- The options the check offered were: iterate extractors on three plans with a fresh plan as the test; stop; or lower the gate ("not recommended: it would be set after seeing the result"). Source: `freeze-check-20261115-rerun.md`, Options for the owner. The owner chose stop.

### Is it the method or the gate?
- The evidence points to the method, with one open doubt about the gate. Recall of E1, E2, E4 and E7 did not move when the fixtures were fixed, and precision is 0 to 3% for most extractors. The extractors were written from the design's description of defect shapes and first met independently written defects at this gate (`freeze-check-20261115.md`, "How to read it"). That is a method gap: the shapes do not match how another author words defects.
- The gate is strict but was set before the result, and the design says a new shape is one new extractor and a re-freeze (rerun file, "What it means"). Whether the gate asks for more than the panel needs (locating a place is not the same as helping a reviewer find the defect) is UNVERIFIED; no file measures it, because no live run happened.
- Retrying by tuning extractors to the four recall plans risks the pattern that sank Recipe Ledger's exploratory lead (tuned to the study packages, failed on new plans). The check note itself warns "would risk overfitting four plans".

### Remediation path to try again (my evaluation)

| Step | What changes | Cost | Risk |
|---|---|---|---|
| 1. Diagnose the 27 misses by hand | Read-only. Label each missed seed: phrasing no extractor shape covers; wrong class label; not locatable by a script at all. This answers "method or gate". | A few hours of one session; no panel runs, no live cost. | Low. The labels are judgement; use a reader who did not write the extractors. |
| 2. Fix the locating method, only if step 1 says shapes are the gap | Add shapes to E1, E2, E4, E7 using three plans; keep the fourth as test; have a new author seed one or two more unseen plans as the true test, with at least 5 seeds per gated class (all C8 seeds sit in one plan today, `AUTHORS.md`). | Days: extractor code and tests (the build was 33 plan tasks and 749 tests, `OPEN-ITEMS.md`) plus a seeding session. | Overfitting four plans. With precision of 0 to 3% the sheet fills with noise items, which costs reviewer time (unmeasured). |
| 3. Keep or change the bar | Keep 0.8 recall. If the owner wants another bar, set it before any new run and judge the design on the hold-out found fraction, not on locating alone. | Owner decision. | Lowering it after seeing 21% is the move the check note calls not recommended. |
| 4. Only then live runs | Freeze and tag, hold-out author, parity test with Recipe Ledger, slot-lock wrapping of every `claude -p`, owner decisions (DD-13 ablation, live spikes, commit order), Stage 1 and Stage 2. | Recipe Ledger's hold-out was 60 panel runs plus judging; Sweep Sheet needs the same order plus 96 more if the model-stage ablation runs (`OPEN-ITEMS.md`). Dollar cost UNVERIFIED (no cost figure read). | The best lever so far (a different panel) gained about +0.10 and did not clear its bar on new plans; a Sweep Sheet gain of that size sits inside the 0.14 noise level. |

Recommendation. Do not restart the Sweep Sheet as designed. If the owner wants a decision, do step 1 only: it is cheap, read-only, and settles whether this is a method gap or a gate gap. Go on to step 2 only if more than half of the 27 misses are plain phrasing gaps that a handful of shapes would cover, and only with a new seeding author and the 0.8 bar unchanged. If most misses are label mismatches or defects no script can locate, the idea of a script that locates defects is not supported, and the stop stands. Whether a retry is worth more than confirming the wonsol panel on more plans is a priority call for the owner; the files do not decide it (UNVERIFIED). The "more than half" threshold is my suggestion, not a figure from any file.
