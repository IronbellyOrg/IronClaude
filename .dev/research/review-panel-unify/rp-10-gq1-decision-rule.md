# RP-10 G-Q1: decision rule and procedure (issue 1007)

Context for a reader with no history. "G-Q1" is the quality check that decides whether reflect's default Tier 2 engine may change from `legacy` (the long-standing reviewer rotation) to `panel` (the shared review panel, template `wonsol`). Both engines review the same spec; a blind judge counts how many known blocking defects each one carries into its final report; this file says in advance how those counts decide the outcome. The owner approved the live run, and the flip only on a pass, on 2026-12-02 ("yes run live run", card D3-b of issue 992).

## 1. Status

written 2026-12-02 before any run; owner decision 2 approves the live run and the flip on a pass (card D3-b); the default stays `legacy` until the result section of the results folder says PASS.

The file is frozen by the commit that adds it: a later change other than a typo fix that changes no number voids every run made before it. The hand-run rig `.dev/eval-workspaces/tasklist-review-panel/` hosts the evaluation (card D7-a); reflect live runs are allowed (card D8-a: the headless-Claude rule covers issue 487 only). G-Q1 never blocks a merge of the engine itself. G-Q2, the re-test of each proven tasklist design, belongs to issue 1010 and is not run here.

## 2. What is compared

Two arms, run on the same inputs in the same period (alternating inside each block, section 4):

- **Arm L (legacy):** `/sc:reflect --mode pre ... --depth deep --t2-engine legacy`. The Wave 3 rotation of SKILL.md section 7.1 (sonnet, haiku, opus when the three aliases resolve to three models).
- **Arm P (panel):** the same command with `--t2-engine panel`. The panel engine resolves `@wonsol` (owner decision d5). With `--env anthropic-only` it keeps 2 reviewers (sonnet on the anchor slot, haiku), because the third `wonsol` slot has no model in that environment (plan Constraints, owner decision d5, read on 2026-12-02 with `superclaude review panel resolve --template @wonsol --env anthropic-only --strict-distinct`). The arms therefore differ in the engine and in the reviewer set that engine uses by default; that is the change the flip would ship, so it is what is measured. The panel arm may not fall back: a run whose `panel/manifest.json` does not say `t2_engine_effective: panel` is not a panel run (section 4, validity).

**Inputs.** Input 9, the S1 spec, drives the primary metric. Inputs 1 to 8 feed only the secondary measures.

| Input | Spec given with `--spec` | Plan given with `--tasklist` | Answer key | Items |
|---|---|---|---|---|
| 9 (primary) | `.dev/research/346-review-loop-experiments/p17/spec-original.md` (the S1 spec) | none: `--mode pre --spec` alone, the coverage-only pass | `.dev/research/346-review-loop-experiments/p17/score/ledger-blind.json`, the 44-defect ledger v1, re-graded in section 3 | 44 |
| 1 | `.dev/tasks/done/TASK-WF-design-20261108-041415/source.md` | the plan `TASK-WF-design-20261108-041415.md` in that folder | `.dev/eval-workspaces/tasklist-review-panel/20261111-a1/TASK-WF-design-20261108-041415/ground-truth.json` | 2 |
| 2 | `.dev/tasks/done/TASK-WF-designSpec-20261107-075614/source.md` | its plan | `.../20261111-a1/TASK-WF-designSpec-20261107-075614/ground-truth.json` | 10 |
| 3 | `.dev/tasks/done/TASK-WF-makeTheAliasOnly-20261105-051649/source.md` | its plan | `.../20261111-a1/TASK-WF-makeTheAliasOnly-20261105-051649/ground-truth.json` | 4 |
| 4 to 8 | `source.md` of `TASK-WF-implementTheDesi-20261031-182028`, `TASK-WF-detachTheCcsessi-20261102-034618`, `TASK-WF-authorizedNarrow-20261106-214325`, `TASK-WF-designOutput-20261111-193642`, `TASK-WF-analyzeCodegraph-20261111-193557` (each under `.dev/tasks/done/`) | its plan | `.dev/eval-workspaces/tasklist-review-panel/20261117-confirm/confirm-gt/NP-1` to `NP-5` (`ground-truth.json`) | 8, 9, 5, 6, 5 |

The plan keys (inputs 1 to 8, 49 items) were written by earlier sessions from independent review reports and checked by quote search (the `verification` rows of each `ground-truth.json`).

## 3. Ledger re-grade before any run

The S1 ledger (`.dev/research/346-review-loop-experiments/p17/score/ledger-blind.json`, 44 defects, labelled 20 blocking, 19 medium, 5 minor under the old rule) is re-graded under the consequence rule that issue 582 introduced: a defect is blocking only when following the spec as written would change a decision, drop a required behaviour or step, or lose or expose data or break a safety boundary; wording and form defects are not blocking.

- Two independent graders, each in a fresh context with only the original spec, the defect entry and this rule: grader A is `claude-opus-5-5`, grader B is `claude-sonnet-5-5` (both pinned in the tier file, section 4). Neither grader sees the other's grade or the old label. Fable and Tier 0 models are never used.
- Output: a new file `.dev/research/review-panel-unify/rp-10-gq1-results/ledger-regrade.json` that names the ledger above as its source, one row per defect: `id`, `old_severity`, `grader_a`, `grader_b`, `final`, `reason`. `final` is `blocking` only when both graders say blocking, `non-blocking` only when both say not blocking, and `disputed` otherwise. The ledger file itself is not edited.
- The defects whose `final` is `blocking` form the set B, which the primary metric counts (section 5). `disputed` rows are listed in `RESULT.md` for the owner, are reported, and are not counted in B. An empty B makes the verdict INVALID (section 6).
- If the re-grade cannot run (a grader model is unserved or substituted), the verdict is `G-Q1: INVALID` with that reason; no run starts first.

## 4. Run design

- **Runs.** 13 blocks (the number follows from section 5). Each block holds one S1 run under arm L and one under arm P, in an order set by a coin flip per block from the fixed seed 20261202 (`random.Random(20261202)`, `shuffle(["L", "P"])`, blocks 1 to 13 in order). Blocks 1 to 8 also carry plan input 1 to 8 (block i carries input i) under both arms, one run per arm, ordered the same way inside the block. Total: 13 x 2 + 8 x 2 = 42 runs, 21 per arm. The schedule is written to `rp-10-gq1-results/schedule.tsv` by Task 6 before its first run, from this method, and is not created in Task 5. At most 2 runs are active at once.
- **One run.** One fresh headless Claude Code process in a throwaway sandbox of the rig (built with the rig's sandbox builder `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/bin/build-sandbox.sh`, never in this checkout), running exactly `/sc:reflect --mode pre --spec <spec> [--tasklist <plan>] --depth deep --reviewers 3 --t2-engine <legacy|panel> --output <fresh dir>` with `SUPERCLAUDE_REVIEW_ENV=anthropic-only`. The run's own `REPORT.md`, `return-contract.yaml`, `audit.log` and, for arm P, `panel/` are kept.
- **Tier file and model pins.** The tier file is `src/superclaude/cli/review/data/review-tiers.default.json`, read by `load_tiers()` (`src/superclaude/cli/review/panel.py:490-495`). No override may be set: neither `SUPERCLAUDE_REVIEW_TIERS` nor a `.superclaude/review-tiers.json` file (the lookup order is at `panel.py:409-418`). Its `anthropic-only` environment pins the models (`review-tiers.default.json:38-40`): `claude-sonnet-5-5`, `claude-haiku-5-5` and `claude-opus-5-5`; `claude-fable-5-1` is never used, and neither is any Tier 0 model. The tier file's version and resolved path are recorded before the first run. The ids of every reviewer, grader and judge are read from this file and recorded before the first run; the models are fixed in advance and none is a silent default.
- **Validity (a run that fails any item is INVALID).** A run on a model the tier file does not pin, or on an unserved, substituted or unknown model (an observed served id that differs from the requested one, or none observed), is INVALID and is re-run once in the same schedule slot, never counted (`review-tiers.default.json:31`). The same holds when: the process was killed or produced no `REPORT.md`; for arm P, `panel/manifest.json` is missing or does not hold `t2_engine_effective: panel` with `reviewers_complete` of at least 2; for arm L, a `panel/` folder exists; a tracked file of the sandbox changed. An invalid run is moved aside, never deleted, and both runs are listed.
- **Blind scoring.** Every valid run's `REPORT.md` is copied to `scoring/<random id>.md` with the arm, engine and panel words removed; the id-to-arm key is written to `rp-10-gq1-results/key.json` and held by the coordinator (the session that runs the schedule, never a judge) until every score file exists. One judge per run, `claude-opus-5-5` (the earlier tests of this rig used an Opus judge), sees only the anonymized report and the answer key of that run's input. For S1 it marks, for each defect of B, whether the report carries it as a blocking finding, with a quote; it also counts findings marked blocking that match no ledger defect (false-blocking findings) and states whether the report's verdict agrees with the re-graded ledger. For a plan input it marks each key item found or not found. A second judge, `claude-sonnet-5-5`, scores a random 15% of the runs (seeded 20261202), and every disagreement is reported.
- **Where things live.** Run folders under `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/` (raw run folders are large; the scores, anonymized reports, key, schedule and a one-line-per-run log are committed); results under `.dev/research/review-panel-unify/rp-10-gq1-results/`, which does not exist until Task 6 creates it, after this file is committed.

## 5. Metric and thresholds

**Primary metric D.** Per S1 run, the number of defects of the set B (section 3) that the run's final report carries as a blocking finding, as marked by the blind judge. Unit: defects per spec. The measure is mean D of arm P minus mean D of arm L over the valid S1 runs.

**Secondary metrics (descriptive, no threshold):** false-blocking findings per run; verdict agreement with the re-graded ledger (S1); tokens per run when the run reports them; for plan inputs 1 to 8, items found of the key and false-blocking findings. Also reported: median and 90th percentile seconds per run and their ratio, reviewers per run, and the `disputed` rows.

**Spread, from the cited sources.** The earlier runs measured the standard deviation of residual blocking defects per spec on this same 44-defect ledger at about 2: `.dev/research/346-review-loop-experiments/p18/debate/BRIEF.md` line 34 ("sd of residual blocking ~2 per spec; effect of ~3 detectable", n = 6 runs per variant) and `.dev/research/346-review-loop-experiments/p17/LEDGER-RESULTS.md` line 42 ("residual blocking sd about 2 per spec on a mean of 17"). That count and D are both defects per spec on the same ledger, so s = 2 is used as the planning value for D. The observed per-run spreads replace it in the interval below.

**Runs per arm (formula and numbers).** For a one-sided test at the 5% level with 80% power, the runs per arm needed to detect a difference d are n = 2 x ((z_a + z_b) x s / d)^2, with the standard normal constants z_a = 1.645 and z_b = 0.842 (sum 2.487).
- Check against the brief: at n = 6 the smallest difference detected is 2.487 x s x sqrt(2/n) = 2.487 x 2 x sqrt(2/6) = 2.87, which matches the "about 3 detectable" of BRIEF.md line 34.
- Margin d = 2 defects, equal to one s. This is a design choice: it is the loss of one standard deviation of D that the owner's flip is allowed to cost; a larger loss is a real drop in quality.
- n = 2 x (2.487 x 2 / 2)^2 = 2 x 2.487^2 = 12.37, rounded up to 13 S1 runs per arm.
- Minimum detectable effect at n = 13: 2.487 x 2 x sqrt(2/13) = 1.95 defects.
- Plan inputs: one run per arm for each of the 8 plan inputs of section 2, that is 8 per arm. Total per arm 13 + 8 = 21, and 42 runs in all.

**Interval (computed by hand from the 13 or more valid S1 runs per arm).** diff = mean D of P minus mean D of L; SE = sqrt(sd_L^2 / n_L + sd_P^2 / n_P) with the sample standard deviations of D (n - 1 in the divisor) and the valid run counts n_L and n_P; lower bound = diff - 1.645 x SE; upper bound = diff + 1.645 x SE.

## 6. Outcomes

After every score file exists and the key is opened, compute the interval of section 5 once. The label is decided by these rows, in order; the first that matches wins. No other analysis can change the label; others are reported as description.

1. **INVALID.** The set B is empty, or the ledger re-grade could not run, or fewer than 13 valid S1 runs remain in an arm after the re-runs of section 4, or the first scheduled run of an arm is INVALID twice in a row (the harness cannot run that engine). The reason is written in `RESULT.md`. INVALID leaves `legacy` as the default and closes RP-10 engine-only.
2. **FAIL.** The upper bound is below 0 (panel is credibly worse than legacy).
3. **PASS.** Both conditions hold: (a) the lower bound is above -2, so panel is not worse than legacy beyond the margin; and (b) the result is above the minimum detectable effect, meaning the design resolved it: 1.645 x SE is at most 1.95, the minimum detectable effect of section 5. A PASS says "not shown worse by more than 2 defects", not "as good".
4. **inconclusive.** Everything else: the margin was not cleared, or the interval is wider than the minimum detectable effect, so the result lies under it. Leaves `legacy` as the default.

PASS: Task 7 flips the default to `panel` inside this issue (owner decision 2). FAIL, inconclusive and INVALID: Task 7 changes no skill file, writes `NO-FLIP.md`, and RP-10 closes with the opt-in engine only. A PASS or any other label is reported to the owner with the numbers; the label is never changed after the fact. G-Q1 never blocks a merge.

## 7. The default-flip change list

Made by Task 7 only when `RESULT.md` ends with `G-Q1: PASS`; nothing here is changed before that. The plan named these lines of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (87, 311, 313, 328, 453 to 455 and 952 to 954); after Tasks 1 and 2 they stand at the current line numbers given in brackets (read on 2026-12-02: `SKILL.md:87`, `311`, `313`, `328`, `471-473`, `970-972`).

- Line 87 [87], section 3.1: the `--t2-engine` line says the default is `panel`; `legacy` stays selectable and still never calls the panel.
- Lines 311 [311] and 328 [328], section 4.3a: the "With the default `--t2-engine legacy`" sentence and the table row of `--depth standard`, rubric escalates, say the panel is the default and `legacy` is the opt-out.
- Line 313 [313], section 4.3a, the order-of-decisions sentence: reviewed and changed only if it names the default; it does not today, so it is expected to stay as it is.
- Lines 453 to 455 [471-473], section 5.4: the `t2_engine_requested`, `t2_engine_effective` and `panel_fallback_reason` keys; their value lists already hold `panel`, and the comments are updated to say which engine is the default.
- Lines 952 to 954 [970-972], section 9.2: the `telemetry:` heading comment and the two engine fields, same change.
- `tests/cli/reflect/test_shadow_skill_contract.py`: the pinned default text, if any pinned line says the default is `legacy`.
- `tests/cli/reflect/test_panel_engine.py`: the default test of the flag line moves to `default \`panel\``, and a new test pins that `--t2-engine legacy` still never calls the panel.
- Unchanged: contract 1.9.0 (`contract.py`, `panel_lint.py`, the pinned fixture block), `tests/cli/reflect/test_verdict_mapping.py`, and `tests/review/test_review_default_template.py` (card D5-a).
- The pull request body says that the flip changes every `/sc:workflow` run, because workflow calls reflect with defaults (card D2-b).

## 8. Cost

Runs: 42 reflect runs (section 5), 42 first-judge scorings and about 6 second-judge scorings (15% of 42, rounded up to 7 at most), plus the ledger re-grade (44 defects x 2 graders = 88 grading calls). Per-run cost: Not known yet. The first completed run of each arm measures it (tokens and seconds from the run's `audit.log` and `return-contract.yaml`), and the measured per-run cost, times 42, goes into `RESULT.md`. No further approval is needed for the runs: live runs that are part of a plan are approved (owner, 2026-12-02), and the run count is fixed by section 5, not by cost. If the first run of an arm shows the arm cannot run at all (section 6, row 1), the verdict is `G-Q1: INVALID` and nothing further is spent.

