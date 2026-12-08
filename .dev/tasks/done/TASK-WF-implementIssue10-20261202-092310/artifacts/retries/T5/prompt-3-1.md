35f9db540f9e60ab84e27e28df2719183caae63f
Review one task for spec compliance.

Task brief: ## Task 5: Write `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`

Depends on: Task 2

Create `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` (next to `rp-1-baseline-and-evidence-accounting.md`) from a header stub, then fill it section by section. It is the rule and procedure only, written and committed before any ledger re-grade or run starts (Task 6 reads it and may not change it afterwards), and it holds no result, score or model output. Sections: (1) Status line: "written 2026-12-02 before any run; owner decision 2 approves the live run and the flip on a pass (card D3-b); the default stays `legacy` until the result section of the results folder says PASS". (2) What is compared: reflect UC-1 Tier 2 under `--t2-engine legacy` against `--t2-engine panel` on the same inputs (the S1 spec and its 44-defect ledger v1 under `.dev/research/346-review-loop-experiments/p17/score/`, plus the plan inputs the hand-run rig `.dev/eval-workspaces/tasklist-review-panel/` already holds), run concurrently in alternating blocks. (3) Ledger re-grade before any run: each of the 44 defects is re-graded under the post-#582 consequence rule (blocking only for Decision, Missing or Safety consequence, as in the stop rules of `/sc:spec-panel-stoprule`), by two independent graders, disagreements listed for the owner, the result stored beside the ledger as a new file and the old ledger left untouched. (4) Run design: runs per arm and block order shuffled by a recorded seed; model pins taken from the tier file; a run on an unserved, substituted or unknown model is INVALID and re-run, never counted; reviewer and scorer models fixed in advance; Fable and Tier 0 never; blind scoring (arm labels removed, scorer sees only the report and the ledger, the key file is held by the coordinator until scoring ends), on the hand-run rig (card D7-a), reflect live runs allowed (card D8-a). (5) Metric and thresholds: the primary metric is ledger defects caught and carried to the final report as blocking under the re-graded rule; the secondary metrics are false-blocking findings, verdict agreement with the re-graded ledger, and tokens. The section states the formula for runs per arm from the standard deviation the earlier runs measured (about 2 defects per spec, `.dev/research/346-review-loop-experiments/p18/debate/BRIEF.md`), the non-inferiority margin, the minimum detectable effect that the chosen run count gives, and the three outcomes. (6) Outcomes: PASS means panel is not worse than legacy beyond the margin and the result is above the minimum detectable effect, and Task 7 then flips the default inside this issue (owner decision 2); FAIL, inconclusive (under the minimum detectable effect) and INVALID all leave `legacy` as the default, Task 7 changes nothing, and RP-10 closes engine-only. G-Q1 never blocks a merge of the engine. (7) The default-flip change list that Task 7 carries out on a PASS: SKILL.md lines 87, 311, 313, 328, 453 to 455 and 952 to 954, the pinned expectations in `tests/cli/reflect/test_shadow_skill_contract.py`, and the new `legacy`-is-selectable test. (8) Cost: run count from section 5 times the per-run cost, written as "Not known yet" until the first run of Task 6 measures it; no further go is needed for the runs (owner, 2026-12-02), and the measured cost goes into the results file.

Acceptance criteria:
- `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` exists, has the eight sections above in that order, and contains the strings `INVALID`, `inconclusive`, `Not known yet`, `D7-a` and `wonsol`.
- Every number in section 5 is derived in the file from a figure that the file cites by path (the BRIEF.md standard deviation, the chosen run count), and no result, score or model call from a G-Q1 run appears anywhere in it.
- The file is committed before any file of Task 6 exists (`git log --diff-filter=A --format=%H -- <the rule file>` is an ancestor of the first commit under `.dev/research/review-panel-unify/rp-10-gq1-results/`).
Global constraints: - The engine is skill prose, not Python: `src/superclaude/cli/reflect/` holds no `t2-engine` code and imports nothing from `src/superclaude/cli/review/`, and the rejection of `panel` is the sentence at `src/superclaude/skills/sc-reflect-protocol/SKILL.md` line 87. Do not edit `src/superclaude/cli/reflect/runner.py`, `commands.py` or `config.py`; the issue's file list names them but the accuracy check found no engine concept in them.
- Edit `src/superclaude/`, never `.claude/`; run `make sync-dev` to refresh the dev copies. Nothing under `.claude/` or `.dev/issues/` is staged.
- SKILL.md may change only under sections 3.1 (lines that contain `--t2-engine`), 4.3a, 5.4, 9.1, 9.2 and 17.6, because `tests/cli/reflect/test_shadow_skill_contract.py` (`test_skill_changes_are_confined_to_the_allowed_sections`) fails a diff anywhere else. Contract 1.9.0 stays byte-identical: the block pinned by `tests/cli/reflect/fixtures/stable_contract_1_9_0_block.yaml.txt`, `src/superclaude/cli/reflect/contract.py` and `src/superclaude/cli/reflect/panel_lint.py` are not changed. Every panel field goes under `telemetry:`.
- `tests/cli/reflect/test_verdict_mapping.py` is not edited and keeps its 38 tests.
- Plan decision P1, to be written into section 4.3a and shown to the owner in the pull request body (the issue leaves it open): under `panel` the authoritative parts are reviewer selection (the `superclaude review panel resolve` output, cut to N_eff reviewers, anchor first) and findings capture (a findings-v2 block in every reviewer card, parsed, one re-ask). The verdict stays the legacy Wave 4 debate through `sc-adversarial-protocol`, with legacy calibration, evidence gate and contract builder, so `merge_method` keeps its two legal values and no stable field moves. Clustering and the citation pre-check stay flag-only: flagged citations join the evidence-validator re-read set and nothing else.
- Owner decision 2, "yes run live run" (owner, 2026-12-02, relayed by the coordinator): the owner approves running G-Q1 live and flipping the reflect default to `panel` only if G-Q1 passes (card D3-b). This replaces the earlier coordinator limit (no live run, no flip), which is removed. G-Q1 is part of this plan, with its decision rule written first (Task 5); the flip happens only on a pass, inside this issue (Task 7). Live model runs that are part of a plan need no further go (owner, 2026-12-02); cards D7-a (the hand-run rig `.dev/eval-workspaces/tasklist-review-panel/` hosts the evals) and D8-a (the headless-Claude rule covers issue 487 only) already allow them. G-Q2 belongs to issue 1010 (RP-13) and is not run here. G-Q1 never blocks a merge of the engine itself.
- Owner decision d5, "wonsol" (owner, 2026-12-02, relayed by the coordinator): the panel template that reflect's panel engine and spec-panel both resolve is `wonsol` (`src/superclaude/cli/review/data/review-panel.wonsol.json`, slots t5a fixed, t5b random, t5c random). The reflect shadow engine keeps its own `@reflect-pre` template (slots t1b, t4, t1a) and the panel engine does not use it. Read on 2026-12-02 with `superclaude review panel resolve --env anthropic-only --strict-distinct`: `@wonsol` resolves 2 reviewers (claude-sonnet-5-5 on t5a, claude-haiku-5-5 on t5b; t5c has no anthropic-only model) and `@reflect-pre` resolves 3, so the panel engine meets the N=2 floor of reflect section 7.1 but runs 2 reviewers where shadow runs 3 in that environment. `wonsol` is not a `reflect-` template, so the checks of `validate_reflect_profile` in `src/superclaude/cli/review/panel.py` (no Fable model, no Tier 0, at most 3 reviewers) do not run on it and Task 2 states them for the panel engine.
- Plan decision P1 confirmed by the coordinator under the owner's chain rule (2026-12-02): the issue's goal G2 keeps contract 1.9.0 and the legacy verdict unchanged, and a panel-owned verdict would force a contract version change that the issue forbids.
- Earlier owner answers this plan rests on (issue 992, 2026-12-02): D3-b ("D3-B": flip in RP-10 only after G-Q1 passes), D7-a ("D7-A"), D8-a ("D8-A"), D5-a ("D5-A": `wonsol` stays the default panel template and stays provisional; the test `tests/review/test_review_default_template.py` is not edited here).
- Files outside the issue's own list that this plan touches, to be named in the pull request body: `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`, `tests/cli/reflect/test_shadow_skill_contract.py` (only if the flip happens, to move its pinned default text), `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` and the G-Q1 results folder `.dev/research/review-panel-unify/rp-10-gq1-results/`.
- Cap: `_REFLECT_MAX_REVIEWERS = 3` at `src/superclaude/cli/review/panel.py` line 73 stays; a panel wider than 3 cannot run in reflect. Keep the diff under 900 changed lines. Post nothing on any issue and delete no worktree or branch.
Start sha: 35f9db540f9e60ab84e27e28df2719183caae63f
Diff against the start snapshot: diff --git a/.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md b/.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md
new file mode 100644
index 000000000..99a21041e
--- /dev/null
+++ b/.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md
@@ -0,0 +1,93 @@
+# RP-10 G-Q1: decision rule and procedure (issue 1007)
+
+Context for a reader with no history. "G-Q1" is the quality check that decides whether reflect's default Tier 2 engine may change from `legacy` (the long-standing reviewer rotation) to `panel` (the shared review panel, template `wonsol`). Both engines review the same spec; a blind judge counts how many known blocking defects each one carries into its final report; this file says in advance how those counts decide the outcome. The owner approved the live run, and the flip only on a pass, on 2026-12-02 ("yes run live run", card D3-b of issue 992).
+
+## 1. Status
+
+written 2026-12-02 before any run; owner decision 2 approves the live run and the flip on a pass (card D3-b); the default stays `legacy` until the result section of the results folder says PASS.
+
+The file is frozen by the commit that adds it: a later change other than a typo fix that changes no number voids every run made before it. The hand-run rig `.dev/eval-workspaces/tasklist-review-panel/` hosts the evaluation (card D7-a); reflect live runs are allowed (card D8-a: the headless-Claude rule covers issue 487 only). G-Q1 never blocks a merge of the engine itself. G-Q2, the re-test of each proven tasklist design, belongs to issue 1010 and is not run here.
+
+## 2. What is compared
+
+Two arms, run on the same inputs in the same period (alternating inside each block, section 4):
+
+- **Arm L (legacy):** `/sc:reflect --mode pre ... --depth deep --t2-engine legacy`. The Wave 3 rotation of SKILL.md section 7.1 (sonnet, haiku, opus when the three aliases resolve to three models).
+- **Arm P (panel):** the same command with `--t2-engine panel`. The panel engine resolves `@wonsol` (owner decision d5). With `--env anthropic-only` it keeps 2 reviewers (sonnet on the anchor slot, haiku), because the third `wonsol` slot has no model in that environment (plan Constraints, owner decision d5, read on 2026-12-02 with `superclaude review panel resolve --template @wonsol --env anthropic-only --strict-distinct`). The arms therefore differ in the engine and in the reviewer set that engine uses by default; that is the change the flip would ship, so it is what is measured. The panel arm may not fall back: a run whose `panel/manifest.json` does not say `t2_engine_effective: panel` is not a panel run (section 4, validity).
+
+**Inputs.** Input 9, the S1 spec, drives the primary metric. Inputs 1 to 8 feed only the secondary measures.
+
+| Input | Spec given with `--spec` | Plan given with `--tasklist` | Answer key | Items |
+|---|---|---|---|---|
+| 9 (primary) | `.dev/research/346-review-loop-experiments/p17/spec-original.md` (the S1 spec) | none: `--mode pre --spec` alone, the coverage-only pass | `.dev/research/346-review-loop-experiments/p17/score/ledger-blind.json`, the 44-defect ledger v1, re-graded in section 3 | 44 |
+| 1 | `.dev/tasks/done/TASK-WF-design-20261108-041415/source.md` | the plan `TASK-WF-design-20261108-041415.md` in that folder | `.dev/eval-workspaces/tasklist-review-panel/20261111-a1/TASK-WF-design-20261108-041415/ground-truth.json` | 2 |
+| 2 | `.dev/tasks/done/TASK-WF-designSpec-20261107-075614/source.md` | its plan | `.../20261111-a1/TASK-WF-designSpec-20261107-075614/ground-truth.json` | 10 |
+| 3 | `.dev/tasks/done/TASK-WF-makeTheAliasOnly-20261105-051649/source.md` | its plan | `.../20261111-a1/TASK-WF-makeTheAliasOnly-20261105-051649/ground-truth.json` | 4 |
+| 4 to 8 | `source.md` of `TASK-WF-implementTheDesi-20261031-182028`, `TASK-WF-detachTheCcsessi-20261102-034618`, `TASK-WF-authorizedNarrow-20261106-214325`, `TASK-WF-designOutput-20261111-193642`, `TASK-WF-analyzeCodegraph-20261111-193557` (each under `.dev/tasks/done/`) | its plan | `.dev/eval-workspaces/tasklist-review-panel/20261117-confirm/confirm-gt/NP-1` to `NP-5` (`ground-truth.json`) | 8, 9, 5, 6, 5 |
+
+The plan keys (inputs 1 to 8, 49 items) were written by earlier sessions from independent review reports and checked by quote search (the `verification` rows of each `ground-truth.json`).
+
+## 3. Ledger re-grade before any run
+
+The S1 ledger (`.dev/research/346-review-loop-experiments/p17/score/ledger-blind.json`, 44 defects, labelled 20 blocking, 19 medium, 5 minor under the old rule) is re-graded under the consequence rule that issue 582 introduced: a defect is blocking only when following the spec as written would change a decision, drop a required behaviour or step, or lose or expose data or break a safety boundary; wording and form defects are not blocking.
+
+- Two independent graders, each in a fresh context with only the original spec, the defect entry and this rule: grader A is `claude-opus-5-5`, grader B is `claude-sonnet-5-5` (both pinned in the tier file, section 4). Neither grader sees the other's grade or the old label. Fable and Tier 0 models are never used.
+- Output: a new file `.dev/research/review-panel-unify/rp-10-gq1-results/ledger-regrade.json` that names the ledger above as its source, one row per defect: `id`, `old_severity`, `grader_a`, `grader_b`, `final`, `reason`. `final` is `blocking` only when both graders say blocking, `non-blocking` only when both say not blocking, and `disputed` otherwise. The ledger file itself is not edited.
+- The defects whose `final` is `blocking` form the set B, which the primary metric counts (section 5). `disputed` rows are listed in `RESULT.md` for the owner, are reported, and are not counted in B. An empty B makes the verdict INVALID (section 6).
+- If the re-grade cannot run (a grader model is unserved or substituted), the verdict is `G-Q1: INVALID` with that reason; no run starts first.
+
+## 4. Run design
+
+- **Runs.** 13 blocks (the number follows from section 5). Each block holds one S1 run under arm L and one under arm P, in an order set by a coin flip per block from the fixed seed 20261202 (`random.Random(20261202)`, `shuffle(["L", "P"])`, blocks 1 to 13 in order). Blocks 1 to 8 also carry plan input 1 to 8 (block i carries input i) under both arms, one run per arm, ordered the same way inside the block. Total: 13 x 2 + 8 x 2 = 42 runs, 21 per arm. The schedule is written to `rp-10-gq1-results/schedule.tsv` by Task 6 before its first run, from this method, and is not created in Task 5. At most 2 runs are active at once.
+- **One run.** One fresh headless Claude Code process in a throwaway sandbox of the rig (built with the rig's sandbox builder `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/bin/build-sandbox.sh`, never in this checkout), running exactly `/sc:reflect --mode pre --spec <spec> [--tasklist <plan>] --depth deep --reviewers 3 --t2-engine <legacy|panel> --output <fresh dir>` with `SUPERCLAUDE_REVIEW_ENV=anthropic-only`. The run's own `REPORT.md`, `return-contract.yaml`, `audit.log` and, for arm P, `panel/` are kept.
+- **Tier file and model pins.** The tier file is `src/superclaude/cli/review/data/review-tiers.default.json`, read by `load_tiers()` (`src/superclaude/cli/review/panel.py:490-495`). No override may be set: neither `SUPERCLAUDE_REVIEW_TIERS` nor a `.superclaude/review-tiers.json` file (the lookup order is at `panel.py:409-418`). Its `anthropic-only` environment pins the models (`review-tiers.default.json:38-40`): `claude-sonnet-5-5`, `claude-haiku-5-5` and `claude-opus-5-5`; `claude-fable-5-1` is never used, and neither is any Tier 0 model. The tier file's version and resolved path are recorded before the first run. The ids of every reviewer, grader and judge are read from this file and recorded before the first run; the models are fixed in advance and none is a silent default.
+- **Validity (a run that fails any item is INVALID).** A run on a model the tier file does not pin, or on an unserved, substituted or unknown model (an observed served id that differs from the requested one, or none observed), is INVALID and is re-run once in the same schedule slot, never counted (`review-tiers.default.json:31`). The same holds when: the process was killed or produced no `REPORT.md`; for arm P, `panel/manifest.json` is missing or does not hold `t2_engine_effective: panel` with `reviewers_complete` of at least 2; for arm L, a `panel/` folder exists; a tracked file of the sandbox changed. An invalid run is moved aside, never deleted, and both runs are listed.
+- **Blind scoring.** Every valid run's `REPORT.md` is copied to `scoring/<random id>.md` with the arm, engine and panel words removed; the id-to-arm key is written to `rp-10-gq1-results/key.json` and held by the coordinator (the session that runs the schedule, never a judge) until every score file exists. One judge per run, `claude-opus-5-5` (the earlier tests of this rig used an Opus judge), sees only the anonymized report and the answer key of that run's input. For S1 it marks, for each defect of B, whether the report carries it as a blocking finding, with a quote; it also counts findings marked blocking that match no ledger defect (false-blocking findings) and states whether the report's verdict agrees with the re-graded ledger. For a plan input it marks each key item found or not found. A second judge, `claude-sonnet-5-5`, scores a random 15% of the runs (seeded 20261202), and every disagreement is reported.
+- **Where things live.** Run folders under `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/` (raw run folders are large; the scores, anonymized reports, key, schedule and a one-line-per-run log are committed); results under `.dev/research/review-panel-unify/rp-10-gq1-results/`, which does not exist until Task 6 creates it, after this file is committed.
+
+## 5. Metric and thresholds
+
+**Primary metric D.** Per S1 run, the number of defects of the set B (section 3) that the run's final report carries as a blocking finding, as marked by the blind judge. Unit: defects per spec. The measure is mean D of arm P minus mean D of arm L over the valid S1 runs.
+
+**Secondary metrics (descriptive, no threshold):** false-blocking findings per run; verdict agreement with the re-graded ledger (S1); tokens per run when the run reports them; for plan inputs 1 to 8, items found of the key and false-blocking findings. Also reported: median and 90th percentile seconds per run and their ratio, reviewers per run, and the `disputed` rows.
+
+**Spread, from the cited sources.** The earlier runs measured the standard deviation of residual blocking defects per spec on this same 44-defect ledger at about 2: `.dev/research/346-review-loop-experiments/p18/debate/BRIEF.md` line 34 ("sd of residual blocking ~2 per spec; effect of ~3 detectable", n = 6 runs per variant) and `.dev/research/346-review-loop-experiments/p17/LEDGER-RESULTS.md` line 42 ("residual blocking sd about 2 per spec on a mean of 17"). That count and D are both defects per spec on the same ledger, so s = 2 is used as the planning value for D. The observed per-run spreads replace it in the interval below.
+
+**Runs per arm (formula and numbers).** For a one-sided test at the 5% level with 80% power, the runs per arm needed to detect a difference d are n = 2 x ((z_a + z_b) x s / d)^2, with the standard normal constants z_a = 1.645 and z_b = 0.842 (sum 2.487).
+- Check against the brief: at n = 6 the smallest difference detected is 2.487 x s x sqrt(2/n) = 2.487 x 2 x sqrt(2/6) = 2.87, which matches the "about 3 detectable" of BRIEF.md line 34.
+- Margin d = 2 defects, equal to one s. This is a design choice: it is the loss of one standard deviation of D that the owner's flip is allowed to cost; a larger loss is a real drop in quality.
+- n = 2 x (2.487 x 2 / 2)^2 = 2 x 2.487^2 = 12.37, rounded up to 13 S1 runs per arm.
+- Minimum detectable effect at n = 13: 2.487 x 2 x sqrt(2/13) = 1.95 defects.
+- Plan inputs: one run per arm for each of the 8 plan inputs of section 2, that is 8 per arm. Total per arm 13 + 8 = 21, and 42 runs in all.
+
+**Interval (computed by hand from the 13 or more valid S1 runs per arm).** diff = mean D of P minus mean D of L; SE = sqrt(sd_L^2 / n_L + sd_P^2 / n_P) with the sample standard deviations of D (n - 1 in the divisor) and the valid run counts n_L and n_P; lower bound = diff - 1.645 x SE; upper bound = diff + 1.645 x SE.
+
+## 6. Outcomes
+
+After every score file exists and the key is opened, compute the interval of section 5 once. The label is decided by these rows, in order; the first that matches wins. No other analysis can change the label; others are reported as description.
+
+1. **INVALID.** The set B is empty, or the ledger re-grade could not run, or fewer than 13 valid S1 runs remain in an arm after the re-runs of section 4, or the first scheduled run of an arm is INVALID twice in a row (the harness cannot run that engine). The reason is written in `RESULT.md`. INVALID leaves `legacy` as the default and closes RP-10 engine-only.
+2. **FAIL.** The upper bound is below 0 (panel is credibly worse than legacy).
+3. **PASS.** Both conditions hold: (a) the lower bound is above -2, so panel is not worse than legacy beyond the margin; and (b) the result is above the minimum detectable effect, meaning the design resolved it: 1.645 x SE is at most 1.95, the minimum detectable effect of section 5. A PASS says "not shown worse by more than 2 defects", not "as good".
+4. **inconclusive.** Everything else: the margin was not cleared, or the interval is wider than the minimum detectable effect, so the result lies under it. Leaves `legacy` as the default.
+
+PASS: Task 7 flips the default to `panel` inside this issue (owner decision 2). FAIL, inconclusive and INVALID: Task 7 changes no skill file, writes `NO-FLIP.md`, and RP-10 closes with the opt-in engine only. A PASS or any other label is reported to the owner with the numbers; the label is never changed after the fact. G-Q1 never blocks a merge.
+
+## 7. The default-flip change list
+
+Made by Task 7 only when `RESULT.md` ends with `G-Q1: PASS`; nothing here is changed before that. The plan named these lines of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (87, 311, 313, 328, 453 to 455 and 952 to 954); after Tasks 1 and 2 they stand at the current line numbers given in brackets (read on 2026-12-02: `SKILL.md:87`, `311`, `313`, `328`, `471-473`, `970-972`).
+
+- Line 87 [87], section 3.1: the `--t2-engine` line says the default is `panel`; `legacy` stays selectable and still never calls the panel.
+- Lines 311 [311] and 328 [328], section 4.3a: the "With the default `--t2-engine legacy`" sentence and the table row of `--depth standard`, rubric escalates, say the panel is the default and `legacy` is the opt-out.
+- Line 313 [313], section 4.3a, the order-of-decisions sentence: reviewed and changed only if it names the default; it does not today, so it is expected to stay as it is.
+- Lines 453 to 455 [471-473], section 5.4: the `t2_engine_requested`, `t2_engine_effective` and `panel_fallback_reason` keys; their value lists already hold `panel`, and the comments are updated to say which engine is the default.
+- Lines 952 to 954 [970-972], section 9.2: the `telemetry:` heading comment and the two engine fields, same change.
+- `tests/cli/reflect/test_shadow_skill_contract.py`: the pinned default text, if any pinned line says the default is `legacy`.
+- `tests/cli/reflect/test_panel_engine.py`: the default test of the flag line moves to `default \`panel\``, and a new test pins that `--t2-engine legacy` still never calls the panel.
+- Unchanged: contract 1.9.0 (`contract.py`, `panel_lint.py`, the pinned fixture block), `tests/cli/reflect/test_verdict_mapping.py`, and `tests/review/test_review_default_template.py` (card D5-a).
+- The pull request body says that the flip changes every `/sc:workflow` run, because workflow calls reflect with defaults (card D2-b).
+
+## 8. Cost
+
+Runs: 42 reflect runs (section 5), 42 first-judge scorings and about 6 second-judge scorings (15% of 42, rounded up to 7 at most), plus the ledger re-grade (44 defects x 2 graders = 88 grading calls). Per-run cost: Not known yet. The first completed run of each arm measures it (tokens and seconds from the run's `audit.log` and `return-contract.yaml`), and the measured per-run cost, times 42, goes into `RESULT.md`. No further approval is needed for the runs: live runs that are part of a plan are approved (owner, 2026-12-02), and the run count is fixed by section 5, not by cost. If the first run of an arm shows the arm cannot run at all (section 6, row 1), the verdict is `G-Q1: INVALID` and nothing further is spent.
+


Codegraph context
index_state: fresh
checked_at: 2026-12-02T13:14Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1007
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1007
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed text is Markdown prose and tests; no code symbol changed signature, so no dependents list applies.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/research/review-panel-unify/rp-10-gq1-analyze.py b/.dev/research/review-panel-unify/rp-10-gq1-analyze.py
deleted file mode 100644
index 2679cd119..000000000
--- a/.dev/research/review-panel-unify/rp-10-gq1-analyze.py
+++ /dev/null
@@ -1,253 +0,0 @@
-"""G-Q1 analysis script of issue 1007 (frozen with rp-10-gq1-decision-rule.md; read that file first).
-
-Subcommands:
-  schedule  --out DIR            write DIR/schedule.tsv (3 blocks x 9 inputs x 2 arms, shuffled inside each block, seed 20261202)
-  anonymize --runs DIR --out DIR copy each valid run's REPORT.md to OUT/scoring/<random id>.md without arm words; write OUT/key.json
-  analyze   --csv FILE           results.csv -> the label of section 6 and the numbers of section 5, printed as JSON
-  selftest                       synthetic checks of the label rules and the bootstrap
-
-results.csv columns: run_id,input,arm,valid,found,possible,wrong_blockers   (arm: L legacy, P panel; valid: 1 or 0)
-"""
-
-from __future__ import annotations
-
-import argparse
-import csv
-import json
-import random
-import re
-import sys
-from pathlib import Path
-
-SEED = 20261202
-DRAWS = 2000
-BLOCKS = 3
-INPUTS = list(range(1, 10))
-ARMS = ("L", "P")
-MARGIN = 0.10
-MDE = 0.176  # minimum detectable effect of section 5 of the rule file (27 runs per arm)
-MIN_VALID = 22  # at least 80% of 27 per arm
-
-
-def schedule(out: Path) -> Path:
-    rng = random.Random(SEED)
-    rows = []
-    for block in range(1, BLOCKS + 1):
-        slots = [(i, a) for i in INPUTS for a in ARMS]
-        rng.shuffle(slots)
-        for n, (inp, arm) in enumerate(slots, 1):
-            rows.append((block, n, inp, arm, f"b{block}-i{inp}-{arm}"))
-    out.mkdir(parents=True, exist_ok=True)
-    path = out / "schedule.tsv"
-    path.write_text(
-        "block\tslot\tinput\tarm\trun_id\n"
-        + "\n".join("\t".join(map(str, r)) for r in rows)
-        + "\n"
-    )
-    return path
-
-
-_WORDS = re.compile(r"(?i)t2[_-]engine|panel|legacy|wonsol|shadow|reflect-pre")
-
-
-def anonymize(runs: Path, out: Path) -> dict:
-    rng = random.Random(SEED + 1)
-    (out / "scoring").mkdir(parents=True, exist_ok=True)
-    key = {}
-    for report in sorted(runs.glob("*/REPORT.md")):
-        run_id = report.parent.name
-        rid = "r" + "".join(rng.choice("0123456789abcdef") for _ in range(10))
-        kept = [ln for ln in report.read_text().splitlines() if not _WORDS.search(ln)]
-        (out / "scoring" / f"{rid}.md").write_text("\n".join(kept) + "\n")
-        key[rid] = run_id
-    (out / "key.json").write_text(json.dumps(key, indent=1, sort_keys=True))
-    return key
-
-
-def read_rows(path: Path) -> list[dict]:
-    with path.open(newline="") as fh:
-        rows = list(csv.DictReader(fh))
-    for r in rows:
-        r["input"] = int(r["input"])
-        r["valid"] = r["valid"] in ("1", "true", "True")
-        r["found"], r["possible"] = int(r["found"]), int(r["possible"])
-    return rows
-
-
-def _arm(rows, arm, inp=None):
-    return [
-        r
-        for r in rows
-        if r["valid"] and r["arm"] == arm and (inp is None or r["input"] == inp)
-    ]
-
-
-def _m1(by_input: dict) -> float:
-    per = [
-        sum(r["found"] / r["possible"] for r in runs) / len(runs)
-        for runs in by_input.values()
-        if runs
-    ]
-    return sum(per) / len(per)
-
-
-def _m2(by_input: dict) -> float:
-    runs = [r for rs in by_input.values() for r in rs]
-    return sum(r["found"] for r in runs) / sum(r["possible"] for r in runs)
-
-
-def measures(rows) -> dict:
-    out = {}
-    for arm in ARMS:
-        by = {i: _arm(rows, arm, i) for i in INPUTS}
-        out[arm] = {"M1": _m1(by), "M2": _m2(by)}
-    return {k: out["P"][k] - out["L"][k] for k in ("M1", "M2")} | {"arms": out}
-
-
-def bootstrap(rows) -> dict:
-    rng = random.Random(SEED)
-    pools = {(a, i): _arm(rows, a, i) for a in ARMS for i in INPUTS}
-    diffs = {"M1": [], "M2": []}
-    for _ in range(DRAWS):
-        chosen = [rng.choice(INPUTS) for _ in INPUTS]
-        by = {a: {} for a in ARMS}
-        for k, inp in enumerate(chosen):
-            for a in ARMS:
-                pool = pools[(a, inp)]
-                by[a][k] = [rng.choice(pool) for _ in pool] if pool else []
-        if any(not runs for a in ARMS for runs in by[a].values()):
-            continue
-        diffs["M1"].append(_m1(by["P"]) - _m1(by["L"]))
-        diffs["M2"].append(_m2(by["P"]) - _m2(by["L"]))
-    res = {}
-    for k, v in diffs.items():
-        v.sort()
-        res[k] = {
-            "lower": v[int(0.05 * len(v))],
-            "upper": v[int(0.95 * len(v)) - 1],
-            "draws": len(v),
-        }
-    return res
-
-
-def label(rows, regrade_ok: bool = True, first_runs_invalid: bool = False) -> dict:
-    valid = {a: len(_arm(rows, a)) for a in ARMS}
-    missing = [(a, i) for a in ARMS for i in INPUTS if not _arm(rows, a, i)]
-    reasons = []
-    if not regrade_ok:
-        reasons.append("ledger re-grade could not run")
-    if first_runs_invalid:
-        reasons.append("the first scheduled run of an arm was INVALID twice in a row")
-    if any(v < MIN_VALID for v in valid.values()):
-        reasons.append(f"fewer than {MIN_VALID} valid runs in an arm: {valid}")
-    if missing:
-        reasons.append(f"inputs with no valid run: {missing}")
-    if reasons:
-        return {"label": "INVALID", "reasons": reasons, "valid_runs": valid}
-    m, b = measures(rows), bootstrap(rows)
-    if any(b[k]["upper"] < 0 for k in ("M1", "M2")):
-        verdict = "FAIL"
-    elif all(
-        b[k]["lower"] > -MARGIN and m[k] - b[k]["lower"] <= MDE for k in ("M1", "M2")
-    ):  # (a) not worse than the margin, (b) the interval is no wider than the MDE
-        verdict = "PASS"
-    else:
-        verdict = "inconclusive"
-    return {
-        "label": verdict,
-        "valid_runs": valid,
-        "difference": {k: m[k] for k in ("M1", "M2")},
-        "arms": m["arms"],
-        "interval": b,
-    }
-
-
-def selftest() -> None:
-    rng = random.Random(1)
-
-    def make(pl, pp, n=3, valid=True):
-        rows = []
-        for inp in INPUTS:
-            for arm, p in (("L", pl), ("P", pp)):
-                for k in range(n):
-                    poss = 10
-                    found = sum(rng.random() < p for _ in range(poss))
-                    rows.append(
-                        {
-                            "run_id": f"{inp}{arm}{k}",
-                            "input": inp,
-                            "arm": arm,
-                            "valid": valid,
-                            "found": found,
-                            "possible": poss,
-                        }
-                    )
-        return rows
-
-    assert label(make(0.3, 0.3, valid=False))["label"] == "INVALID"
-    assert (
-        label(make(0.3, 0.3)[:-5])["label"] == "INVALID"
-    )  # drops runs below the minimum
-    assert label(make(0.3, 0.3), regrade_ok=False)["label"] == "INVALID"
-    assert label(make(0.6, 0.1))["label"] == "FAIL"
-    assert label(make(0.3, 0.6))["label"] == "PASS"
-    mid = label(make(0.35, 0.30))
-    assert mid["label"] in ("PASS", "inconclusive"), mid
-    # equal arms with all-or-nothing runs give an interval wider than the MDE: never a PASS
-    noisy = make(0.5, 0.5)
-    for r in noisy:
-        r["found"] = 10 * (hash(r["run_id"]) % 2)
-    wide = label(noisy)
-    assert wide["label"] != "PASS" or all(
-        wide["difference"][k] - wide["interval"][k]["lower"] <= MDE
-        for k in ("M1", "M2")
-    ), wide
-    # the schedule is stable and holds every input once per arm per block
-    import tempfile
-
-    with tempfile.TemporaryDirectory() as d:
-        a = schedule(Path(d)).read_text()
-        assert a == schedule(Path(d)).read_text()
-        lines = a.strip().splitlines()[1:]
-        assert len(lines) == 54 and len({ln.split("\t")[4] for ln in lines}) == 54
-    print("selftest ok")
-
-
-def main(argv=None) -> int:
-    ap = argparse.ArgumentParser(
-        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
-    )
-    sub = ap.add_subparsers(dest="cmd", required=True)
-    s = sub.add_parser("schedule")
-    s.add_argument("--out", type=Path, required=True)
-    n = sub.add_parser("anonymize")
-    n.add_argument("--runs", type=Path, required=True)
-    n.add_argument("--out", type=Path, required=True)
-    a = sub.add_parser("analyze")
-    a.add_argument("--csv", type=Path, required=True)
-    a.add_argument("--regrade-failed", action="store_true")
-    a.add_argument("--first-runs-invalid", action="store_true")
-    sub.add_parser("selftest")
-    args = ap.parse_args(argv)
-    if args.cmd == "schedule":
-        print(schedule(args.out))
-    elif args.cmd == "anonymize":
-        print(json.dumps({"runs": len(anonymize(args.runs, args.out))}))
-    elif args.cmd == "analyze":
-        print(
-            json.dumps(
-                label(
-                    read_rows(args.csv),
-                    not args.regrade_failed,
-                    args.first_runs_invalid,
-                ),
-                indent=1,
-            )
-        )
-    else:
-        selftest()
-    return 0
-
-
-if __name__ == "__main__":
-    sys.exit(main())
diff --git a/.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md b/.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md
deleted file mode 100644
index fe4271368..000000000
--- a/.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md
+++ /dev/null
@@ -1,84 +0,0 @@
-# RP-10 G-Q1: decision rule and procedure (issue 1007)
-
-Context for a reader with no history. "G-Q1" is the quality check that decides whether reflect's default Tier 2 engine may change from `legacy` (the long-standing reviewer rotation) to `panel` (the shared review panel, template `wonsol`). Both engines review the same plans and specs; a blind judge counts how many known defects each one found; this file says in advance how those counts decide the outcome. The owner approved the live run, and the flip only on a pass, on 2026-12-02 ("yes run live run", card D3-b of issue 992).
-
-## 1. Status
-
-Written 2026-12-02 before any ledger re-grade and before any run; owner decision 2 approves the live run and the flip on a pass (card D3-b); the default stays `legacy` until the result file of the results folder ends with `G-Q1: PASS`. The rule file and the analysis script `rp-10-gq1-analyze.py` next to it are frozen by the commit that adds them: a later change to either, other than a typo fix that changes no number, voids every run made before it. G-Q1 never blocks a merge of the engine itself. The hand-run rig `.dev/eval-workspaces/tasklist-review-panel/` hosts the evaluation (card D7-a); reflect live runs are allowed (card D8-a: the headless-Claude rule covers issue 487 only). G-Q2, the re-test of each proven tasklist design, belongs to issue 1010 and is not run here.
-
-## 2. What is compared
-
-Two arms, run on the same inputs in the same period (alternating inside each block, see section 4):
-
-- **Arm L (legacy):** `/sc:reflect --mode pre ... --depth deep --t2-engine legacy`. The Wave 3 rotation of SKILL.md section 7.1 (sonnet, haiku, opus when the three aliases resolve to three models).
-- **Arm P (panel):** the same command with `--t2-engine panel`. The panel engine resolves `@wonsol` (owner decision d5); with `--env anthropic-only` it keeps 2 reviewers (sonnet on the anchor slot, haiku) because the third `wonsol` slot has no model in that environment (read on 2026-12-02 with `superclaude review panel resolve --template @wonsol --env anthropic-only --strict-distinct`). The two arms therefore differ in the engine and in the reviewer set that engine uses by default; that is the change the flip would ship, so it is what is measured. The panel arm is not allowed to fall back: a run whose `panel/manifest.json` does not say `t2_engine_effective: panel` is not a panel run (section 4, validity).
-
-Inputs, 9 in all, each with its own answer key:
-
-| Input | Spec given with `--spec` | Plan given with `--tasklist` | Answer key | Items |
-|---|---|---|---|---|
-| 1 | `.dev/tasks/done/TASK-WF-design-20261108-041415/source.md` | the plan `TASK-WF-design-20261108-041415.md` in that folder | `.dev/eval-workspaces/tasklist-review-panel/20261111-a1/TASK-WF-design-20261108-041415/ground-truth.json` | 2 |
-| 2 | `.dev/tasks/done/TASK-WF-designSpec-20261107-075614/source.md` | its plan | `.../20261111-a1/TASK-WF-designSpec-20261107-075614/ground-truth.json` | 10 |
-| 3 | `.dev/tasks/done/TASK-WF-makeTheAliasOnly-20261105-051649/source.md` | its plan | `.../20261111-a1/TASK-WF-makeTheAliasOnly-20261105-051649/ground-truth.json` | 4 |
-| 4 to 8 | `source.md` of `TASK-WF-implementTheDesi-20261031-182028`, `TASK-WF-detachTheCcsessi-20261102-034618`, `TASK-WF-authorizedNarrow-20261106-214325`, `TASK-WF-designOutput-20261111-193642`, `TASK-WF-analyzeCodegraph-20261111-193557` (each under `.dev/tasks/done/`) | its plan | `.dev/eval-workspaces/tasklist-review-panel/20261117-confirm/confirm-gt/NP-1` to `NP-5` (`ground-truth.json`) | 8, 9, 5, 6, 5 |
-| 9 | `.dev/research/346-review-loop-experiments/p17/spec-original.md` (the S1 spec) | none: `--mode pre --spec` alone, the coverage-only pass | `.dev/research/346-review-loop-experiments/p17/ledger.json`, re-graded in section 3 | 44 |
-
-Possible items: 16 (inputs 1 to 3) + 33 (inputs 4 to 8) + 44 (input 9) = 93. The plan keys were written by earlier sessions from independent review reports and checked by quote search (`ground-truth.json` `verification` rows); the S1 ledger is the 44-defect ledger v1 of issue 346.
-
-## 3. Ledger re-grade before any run
-
-The S1 ledger (`p17/ledger.json`, 44 defects, labelled 20 blocking, 19 medium, 5 minor under the old rule) is re-graded under the consequence rule that issue 582 introduced: a defect is blocking only when following the spec as written would change a decision, drop a required behaviour or step, or lose or expose data or break a safety boundary; wording and form defects are not blocking.
-
-- Two independent graders, each in a fresh context with only the original spec, the defect entry and this rule: grader A is `claude-opus-5-5`, grader B is `claude-sonnet-5-5`. Neither grader sees the other's grade or the old label. Fable and Tier 0 models are never used.
-- Output: a new file `.dev/research/review-panel-unify/rp-10-gq1-results/ledger-regrade.json`, one row per defect: `id`, `old_severity`, `grader_a`, `grader_b`, `final`, `reason`. `final` is `blocking` only when both graders say blocking, `non-blocking` only when both say not blocking, and `disputed` otherwise. Every disputed row is listed in `RESULT.md` for the owner.
-- `p17/ledger.json` is not edited. The re-grade changes no count in section 5 (every defect counts once whatever its severity); it feeds the descriptive measure "blocking defects found" only.
-- If the re-grade cannot run (a grader model is unserved or substituted), the verdict is `G-Q1: INVALID` with that reason (section 6); no run starts first.
-
-## 4. Run design
-
-- **Runs.** 3 replicate blocks. Each block holds every input once per arm: 9 inputs x 2 arms = 18 runs per block, 54 runs in all, 27 per arm. The order inside a block is shuffled from the fixed seed 20261202 by `rp-10-gq1-analyze.py schedule`, which writes `rp-10-gq1-results/schedule.tsv` before the first run. Both arms of an input run in the same block, so model or tool drift hits both. At most 2 runs are active at once.
-- **One run.** One fresh headless Claude Code process in a throwaway sandbox of the rig (built with the rig's sandbox builder `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/bin/build-sandbox.sh`, never in this checkout), running exactly `/sc:reflect --mode pre --spec <spec> [--tasklist <plan>] --depth deep --reviewers 3 --t2-engine <legacy|panel> --output <fresh dir>` with `SUPERCLAUDE_REVIEW_ENV=anthropic-only`. The run's own `REPORT.md`, `return-contract.yaml`, `audit.log` and, for arm P, `panel/` are kept.
-- **Models.** The reviewers are the ones each engine resolves (section 2). Each run records the requested and the observed model id of every reviewer (the `model:` and `reviewer_model_self_report` lines of the cards). Fable and Tier 0 models never take part. No model is chosen as a silent default: the judge models below are named.
-- **Validity (a run that fails any item is INVALID).** It is moved aside, never deleted, and re-run once with the same schedule slot. Both are listed. The items: the process was killed or produced no `REPORT.md`; a reviewer's observed model differs from its requested model or is unknown (an unserved, substituted or unknown model); for arm P, `panel/manifest.json` is missing or does not hold `t2_engine_effective: panel` with `reviewers_complete` of at least 2; for arm L, a `panel/` folder exists; a tracked file of the sandbox changed.
-- **Blind scoring.** `rp-10-gq1-analyze.py anonymize` copies each valid run's `REPORT.md` to `scoring/<random id>.md`, removes the arm, engine and panel words, and writes the id-to-arm key to `rp-10-gq1-results/key.json`; the key is not opened until every score file exists. One judge per run, `claude-opus-5-5` (the earlier tests of this rig used an Opus judge), sees the anonymized report and the answer key of that run's input only, and marks each key item found or not found with a quote from the report; it also counts findings marked blocking that match no key item (wrong blockers). A second judge, `claude-sonnet-5-5`, scores a random 15% of the runs (seeded), and every disagreement on the set of found items is reported.
-- **Where things live.** Run folders under `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/` (raw run folders are large; the scores, anonymized reports, key, schedule and a one-line-per-run log are committed); results under `.dev/research/review-panel-unify/rp-10-gq1-results/`.
-
-## 5. Metric and thresholds
-
-**Measures** (both are panel minus legacy; `rp-10-gq1-analyze.py analyze` computes them from `results.csv`):
-
-- **M1:** the mean over runs of the per-run found fraction (items found / items of that input), each input counting equally.
-- **M2:** items found / items possible over all runs of the arm, each item counting equally (input 9, with 44 items, weighs most).
-- **Interval:** bootstrap, 2,000 draws, seed 20261202: resample the 9 inputs with replacement, then the runs of each chosen input within each arm; take the 5th percentile (lower bound) and the 95th percentile (upper bound) of the difference.
-
-**Derived numbers.** The one measured spread of per-run found fractions on this rig comes from `.dev/eval-workspaces/tasklist-review-panel/20261117-confirm/RESULTS.md`: 25 runs per arm, M1 difference +0.099, lower bound -0.004. The distance from the difference to its 5th percentile is 0.103; dividing by 1.645 gives a standard deviation of the difference of 0.0626; dividing that by sqrt(2/25) gives a per-run standard deviation s = 0.221. The earlier brief `.dev/research/346-review-loop-experiments/p18/debate/BRIEF.md` (line 34) gives a standard deviation of about 2 residual blocking defects per spec for n = 6 runs per variant; that measures a different quantity (defects left in a revised spec, not the fraction of known defects a reviewer finds) on a different design, so it is not used for s and the run count of 27 per arm is fixed by the derivation here. With the 27 runs per arm of section 4 (3 blocks x 9 inputs), the standard deviation of the difference is s x sqrt(2/27) = 0.0603, so the distance from the difference to its 5th percentile is 1.645 x 0.0603 = 0.099, and the minimum detectable effect (one-sided 5% level, 90% power) is (1.645 + 1.282) x 0.0603 = 0.176. A true difference smaller than 0.176 is therefore not reliably told from zero by this design, which is why the rule below is a non-inferiority rule and not an "is better" rule.
-
-**Margin.** 0.10 on both measures, the size the same rig used as its bar for a meaningful lead (`.../20261117-confirm/PREREG.md`, decision rule). "Panel is not worse" means: panel minus legacy is shown to be above -0.10.
-
-**Findings that are descriptive only (no part of the rule):** wrong blockers per run, defects covered by blocking findings per run (using the re-graded S1 labels), rows per run, median and 90th percentile seconds per run and their ratio, reviewers per run, defects found by no run, and tokens when the run reports them.
-
-## 6. Outcomes
-
-Run `rp-10-gq1-analyze.py analyze` once, after every score file exists and the key is opened. The label is decided by these rows, in order; the first that matches wins. No other analysis can change the label; others are reported as description.
-
-1. **INVALID.** Fewer than 22 valid runs in an arm (at least 80% of 27), or any input with no valid run in an arm, or the ledger re-grade could not run, or the first scheduled run of an arm is INVALID twice in a row (the harness cannot run that engine). The reason is written in `RESULT.md`. INVALID leaves `legacy` as the default and closes RP-10 engine-only.
-2. **FAIL.** For M1 or for M2, the upper bound is below 0 (panel is credibly worse than legacy).
-3. **PASS.** Both conditions hold for both M1 and M2: (a) the lower bound is above -0.10, so panel is not worse than legacy beyond the margin; and (b) the result is above the minimum detectable effect, meaning the design resolved it: the distance from the difference to its lower bound (difference minus 5th percentile) is at most 0.176, the minimum detectable effect of section 5. With this design (a) means each difference is about 0 or better; a PASS says "not shown worse by more than 0.10", not "as good".
-4. **inconclusive.** Everything else: the margin was not cleared, or the interval is wider than the minimum detectable effect, so the result lies under it. Leaves `legacy` as the default.
-
-PASS: Task 7 flips the default to `panel` inside this issue (owner decision 2). FAIL, inconclusive and INVALID: Task 7 changes no skill file, writes `NO-FLIP.md`, and RP-10 closes with the opt-in engine only. A PASS or any other label is reported to the owner with the numbers; the label is never changed after the fact. G-Q1 never blocks a merge.
-
-## 7. The default-flip change list
-
-Made by Task 7 only when `RESULT.md` ends with `G-Q1: PASS`; nothing here is changed before that.
-
-- `src/superclaude/skills/sc-reflect-protocol/SKILL.md`: section 3.1 line of `--t2-engine` (default `panel`; `legacy` still selectable and still never calling the panel); section 4.3a lines on the default (the "With the default `--t2-engine legacy`" sentence and the table row of `--depth standard`, rubric escalates); section 5.4 lines of `t2_engine_requested` and `t2_engine_effective`; section 9.2 lines of the same two telemetry fields.
-- `tests/cli/reflect/test_shadow_skill_contract.py`: the pinned default text, if any pinned line says the default is `legacy`.
-- `tests/cli/reflect/test_panel_engine.py`: the default test of the flag line moves to `default \`panel\``, and a new test pins that `--t2-engine legacy` still never calls the panel.
-- Unchanged: contract 1.9.0 (`contract.py`, `panel_lint.py`, the pinned fixture block), `tests/cli/reflect/test_verdict_mapping.py`, and `tests/review/test_review_default_template.py` (card D5-a).
-- The pull request body says that the flip changes every `/sc:workflow` run, because workflow calls reflect with defaults (card D2-b).
-
-## 8. Cost
-
-Runs: 54 reflect runs (section 4), 54 first-judge scorings and about 8 second-judge scorings, plus the ledger re-grade (44 defects x 2 graders). Per-run cost: Not known yet. The first completed run of each arm measures it (tokens and seconds from the run's `audit.log` and `return-contract.yaml`), and the measured per-run cost, times 54, goes into `RESULT.md`. No further approval is needed for the runs: live runs that are part of a plan are approved (owner, 2026-12-02), and the run count is fixed by section 5, not by cost. If the first run of an arm shows the arm cannot run at all (section 6, row 1), the verdict is `G-Q1: INVALID` and nothing further is spent.
-

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T5.AC2 at=.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md:46 anchor="the BRIEF.md standard deviation" chk=y,n,n,n family=sd-source fix=Cite .dev/research/346-review-loop-experiments/p18/debate/BRIEF.md (line 34) in section 5 and say why the per-run standard deviation comes from 20261117-confirm/RESULTS.md instead first=A1 origin=new: the section 5 derivation never mentions BRIEF.md
F1.2 sev=blocking trigger=B2 ac=scope at=.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md:40 anchor=.dev/eval-workspaces/tasklist-review-panel/bin/build-sandbox.sh chk=n,y,n,n family=cited-path fix=Name the real script path .dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/bin/build-sandbox.sh first=A1 origin=new: section 4 names the rig's bin/build-sandbox.sh but .dev/eval-workspaces/tasklist-review-panel/bin does not exist
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md:66 anchor="PASS means panel is not worse than legacy beyond the margin and the result is above the minimum detectable effect" chk=n,n,n,y family=pass-rule fix=Add the minimum-detectable-effect condition to the PASS row in section 6, or state why the non-inferiority rule replaces it, and make the inconclusive row match first=A1 origin=late: section 6 row 3 makes PASS only "lower bound above -0.10 on both measures"; the 0.176 minimum detectable effect is never part of the PASS test, and row 4 defines inconclusive as under the minimum detectable effect
F2.2 sev=blocking trigger=B1 ac=T5.AC2 at=.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md:54 anchor="Every number in section 5 is derived in the file from a figure that the file cites by path (the BRIEF.md standard deviation, the chosen run count)" chk=y,n,n,y family=run-count-derivation fix=State the formula n = 2((z_alpha + z_beta) x s / d)^2 with the target effect d, show how 27 follows from it with the cited s, or say plainly that 27 is a design choice and the minimum detectable effect is the derived number; use the BRIEF.md standard deviation in a stated conversion or explain why it is replaced first=A1 origin=late: section 5 gives no runs-per-arm formula, drops the BRIEF.md standard deviation and takes 27 as an input
F2.3 sev=blocking trigger=B4 ac=scope at=.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md:40 anchor="model pins taken from the tier file" chk=n,n,n,y family=model-pins fix=In section 4 name the tier file, say that reviewer and judge model ids are read from it and recorded before the first run, and that a model the tier file does not pin makes the run INVALID first=A1 origin=late: section 4 never mentions the tier file

Saved-probe re-check hit locations (may be empty): probe: grep -n -e "BRIEF"
54:**Spread, from the cited sources.** The earlier runs measured the standard deviation of
57:- Check against the brief: at n = 6 the smallest difference detected is 2.487 x s x sqr
probe: grep -n -e "bin/"
42:- **One run.** One fresh headless Claude Code process in a throwaway sandbox of the rig
probe: grep -n -e "minimum detectable"
71:3. **PASS.** Both conditions hold: (a) the lower bound is above -2, so panel is not wor
72:4. **inconclusive.** Everything else: the margin was not cleared, or the interval is wi


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
