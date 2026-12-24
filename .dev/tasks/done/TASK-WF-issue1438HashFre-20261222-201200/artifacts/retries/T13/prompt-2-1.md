b490ea02a660361953d8a03d7f28da7daf158d3a
Review one task for spec compliance.

Task brief: ## Task 13: Score the study and write the comparison report

Depends on: Task 12

Run `uv run superclaude review grader-eval score`, which writes `tests/review/grader_eval/scores.json`. Write `tests/review/grader_eval/comparison.md` with sections: Method as run, Gold standard, First hypothesis (larger models), Second hypothesis (smaller-model panels with time and token cost against Opus), Feasibility, Quality, Reliability, Advantages, Limits (authored claims, offline panel composition, many arms compared, INVALID counts, the tie share), Fallback decision (which branch of the rule in the analysis plan applies, using the frozen best-passing order, with the numbers and the list of judge families without an evaluated passing grader), and Follow-ups outside the allowed files (the reflect, workflow, stop-rule and Decide skill text that would adopt the new command, and the grader model default of `finding-grader.md`). It quotes the freeze root hash and the committed results file.

Covers: REQ-1438001, REQ-1438003

Acceptance criteria:
T13.AC1: `tests/review/grader_eval/scores.json` exists and its numbers equal what the scorers compute from `results.jsonl` when run again.
T13.AC2: `tests/review/grader_eval/comparison.md` has every section above, answers the first hypothesis before the second, reports feasibility, quality, reliability, advantages, elapsed time and token cost, and names the fallback branch with the family-coverage list.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: b490ea02a660361953d8a03d7f28da7daf158d3a
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t9-t13-verify.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t9-t13-verify.log
new file mode 100644
index 000000000..ee2bc70f3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t9-t13-verify.log
@@ -0,0 +1,21 @@
+== verify
+verify ok root 8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2
+exit=0
+== verify --ci
+verify ok root 8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2
+exit=0
+== format check on the new mutable Python files
+11 files already formatted
+exit=0
+== git status of the decide modules (no line means unchanged)
+exit=0
+== score twice
+ff4052b46ef1635244a5133d3ba7afd9396ef703a1076f7ed9a5b54ba6f613a1  tests/review/grader_eval/studies/grader-eval-1438-2/scores.json
+exit=0
+ff4052b46ef1635244a5133d3ba7afd9396ef703a1076f7ed9a5b54ba6f613a1  tests/review/grader_eval/studies/grader-eval-1438-2/scores.json
+== rows by stage and first start
+600 {('gold', 'valid'): 30, ('h1', 'valid'): 89, ('h1', 'INVALID'): 1, ('h2', 'valid'): 462, ('h2', 'INVALID'): 18}
+frozen_at 2026-12-23T18:10:56Z first 2026-12-23T18:10:57Z
+valid rows missing requested/served/seconds/tokens 0
+invalid rows missing requested/status/rule 0
+rows with another freeze root 0
diff --git a/tests/review/grader_eval/comparison.md b/tests/review/grader_eval/comparison.md
new file mode 100644
index 000000000..aa48bdbf8
--- /dev/null
+++ b/tests/review/grader_eval/comparison.md
@@ -0,0 +1,130 @@
+# Grader setups compared with Opus (study `grader-eval-1438-2`)
+
+## In plain words
+
+Background: a grader is the model that marks each review claim as blocking or minor. This study asked which models repeat their mark as steadily as Claude Opus 5.6 does over five repeats. One larger model (gpt-6.1-sol), three single smaller models and one two-seat panel pass. Sonnet 5.6 misses by one item of 36.
+What each answer does (the one open choice: what grades a claim when the judge is a Muse model, since the shippable templates are all Muse):
+- Accept the refusal: the command says no grader is available for a Muse judge. Nothing else changes.
+- Add a way to seat qwen4-max: a second change to the tier file or template format, then a Qwen template.
+- Also ship gpt-6.1-sol: a GPT template beside the Muse ones. This goes beyond the rule frozen before the study.
+Risks: 36 items is a small set. One item decides pass or fail for several setups. The frozen token count is far too low for Claude models.
+
+## Method as run
+
+- Task: the stop-rule claim grader (blind marking of review claims under its frozen rubric). 36 claim items in 6 batches, each batch with two planted check claims ("canaries", one clearly blocking and one clearly minor).
+- Gold standard: claude-opus-5-6, 5 repeats. Larger models: claude-sonnet-5-6, gpt-6.1-sol, muse-wonder-full-1.0, 5 repeats. Smaller models: 8, 10 repeats, so that a two-seat panel of one model has two separate calls.
+- 12 models, 54 setups (50 of them smaller-model setups), all at effort `high`. Panels were composed afterwards from the single calls, not run live.
+- A setup passes when its consistent items are at least Opus's count minus 5 percent of 36. Consistent means the same verdict in all five repeats. Opus scored 33, so a setup needs 32. Only majority voting can pass.
+- Frozen before any scored call: cases, scoring code, setups. Freeze root `8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2`, frozen 2026-12-23T18:10:56Z. `superclaude review grader-eval verify` passes on it.
+- Results file: `tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl` (600 rows). The scores are in `scores.json` beside it, listed in `raw-records.md` and not committed.
+- The files of this study sit in `studies/grader-eval-1438-2/`, not at the top of `grader_eval/` as the plan first wrote, because study 1 keeps the top-level files.
+- Study 1 (13 models) had finished its Opus and larger-model stages when the owner said "remove glm 5.4 from all testing" (chat, 2026-12-23). It was stopped and no score file was written for it. Study 2 removed that model and every setup seating it. Cases, rubric, measures and pass threshold are unchanged. See `record-grader-eval-1438-1/departures.md`.
+- Before the freeze, four faults in how calls were made and checked were fixed after a failed preflight (the trial call to each model). See "Validity rules changed before the freeze" in `analysis-plan.md`. One fix accepts the served name `grok-4.7-build` as `grok-4.7`; that was the coordinator's decision.
+
+## Gold standard
+
+| Measure | claude-opus-5-6 |
+|---|---|
+| Consistent items | 33 of 36 (95% interval 0.78 to 0.97) |
+| Items with a usable reference verdict | 36 of 36 |
+| Planted checks answered correctly | 30 of 30 |
+| Replies passing the format check | 30 of 30 |
+| Median time per batch | 8.3 s |
+
+Opus itself changes its verdict on three items (R3-2, R3-5, R3-6). Its majority verdict matches the authored label on all 28 items that carry one.
+
+## First hypothesis (larger models)
+
+Question: does any single larger model reach Opus consistency? **Yes, one: gpt-6.1-sol.**
+
+| Model | Consistent items (needs 32) | Passes | Agrees with Opus majority | Median time | Median tokens (frozen count) |
+|---|---|---|---|---|---|
+| claude-sonnet-5-6 | 31 | no | 166 of 180 | 10.7 s | 1,512 (too low, see Limits) |
+| gpt-6.1-sol | 35 | yes | 154 of 180 | 14.6 s | 4,331 |
+| muse-wonder-full-1.0 | 29 | no | 157 of 180 | 19.2 s | 5,062 |
+
+gpt-6.1-sol is steadier than Opus but agrees with it less often than the other passing setups do.
+
+## Second hypothesis (smaller-model panels with time and token cost against Opus)
+
+Question: can a panel of one to three smaller models reach Opus consistency? **Yes, but a single model does it, and adding seats does not help.**
+
+| Passing setup | Seats | Consistent items | Agrees with Opus majority | Median time (Opus 8.3 s) | Median tokens, frozen count (Opus 935) | Median tokens with cached input counted (Opus about 6,700) |
+|---|---|---|---|---|---|---|
+| qwen4-max | 1 | 35 | 171 of 180 | 14.5 s | 4,707 | 5,193 |
+| muse-wonder-1.0 | 1 | 32 | 166 of 180 | 9.4 s | 5,528 | 5,528 |
+| muse-ember-1.1 | 1 | 32 | 164 of 180 | 10.0 s | 6,463 | 6,463 |
+| muse-wonder-1.0 twice | 2 | 32 | 163 of 180 | 9.9 s | 11,162 | 11,162 |
+
+- Both token columns use the same calls: the ones each setup is scored on.
+- Passing setups by size: 3 of 8 single models, 1 of 32 two-seat panels, 0 of 10 three-seat panels.
+- Why panels lose: with two seats a split vote gives no verdict, and no verdict counts as inconsistent. The qwen4-max and muse-wonder-1.0 pair split 21 times in 180 and kept 30 consistent items, below either seat alone.
+- Failing single models: gpt-6-luna 28, gpt-6.1-terra 27, muse-spark-1.3 27, grok-4.7 24, claude-haiku-5-5 21. The full table of all 50 smaller setups, in all three voting modes, is in the plan folder's `artifacts/h2-summary.md`.
+- glm-5.4: not tested, by the owner's order. In the stopped study 1 its speed was 338 s an attempt on average over the first 40 attempts, 8 of them at the 600 s limit (43 attempts, 355 s and 10 at the limit by the time it stopped).
+
+Speed per model, every scored call:
+
+| Model | Calls | INVALID | Median s | 90th percentile s | Longest s |
+|---|---|---|---|---|---|
+| claude-opus-5-6 | 30 | 0 | 8 | 10 | 11 |
+| claude-sonnet-5-6 | 30 | 0 | 11 | 16 | 19 |
+| gpt-6.1-sol | 30 | 0 | 15 | 24 | 29 |
+| muse-wonder-full-1.0 | 30 | 1 | 19 | 29 | 49 |
+| qwen4-max | 60 | 1 | 14 | 17 | 31 |
+| muse-wonder-1.0 | 60 | 0 | 9 | 13 | 20 |
+| muse-ember-1.1 | 60 | 0 | 10 | 14 | 18 |
+| claude-haiku-5-5 | 60 | 6 | 14 | 17 | 19 |
+| gpt-6.1-terra | 60 | 3 | 9 | 13 | 45 |
+| gpt-6-luna | 60 | 0 | 31 | 41 | 362 |
+| muse-spark-1.3 | 60 | 4 | 37 | 63 | 91 |
+| grok-4.7 | 60 | 4 | 140 | 237 | 444 |
+
+Elapsed time of the whole study: 18:10:57 to 20:03:18 UTC on 2026-12-23, about 1 hour 52 minutes for 600 calls (the calls themselves add up to about 5 hours 24 minutes). Tokens by the frozen count: 28,037 for Opus, 337,824 for the larger models, 3,310,014 for the smaller models. Money was not measured.
+
+## Feasibility
+
+Every model in the study could be served and could answer the grading prompt. All 600 calls ended with a recorded row. A single smaller model is enough to match Opus consistency, so no live panel machinery is needed to get that result. The engine gains `superclaude review panel grader` (picks a grader outside the judge's model family) and `superclaude review panel aggregate` (combines seat verdicts).
+
+## Quality
+
+Quality means agreement with the Opus majority plus the planted checks. Passing setups agree on 154 to 171 of 180 repeats (Opus agrees with its own majority on 176). Every passing setup answered every planted check correctly in the calls it is scored on. qwen4-max got one planted check wrong in a later call (batch B5, call 8) that its one-seat score does not use. qwen4-max ties gpt-6.1-sol on consistency (35 of 36) and agrees with Opus more often than any other passing setup. gpt-6.1-sol is consistent but agrees least: a steady grader can still differ from Opus on particular claims.
+
+## Reliability
+
+- 19 of 600 calls are INVALID: 12 wrong planted check on batch B4 (grok-4.7 4, muse-spark-1.3 4, gpt-6.1-terra 3, muse-wonder-full-1.0 1), 6 missing or too long reason (claude-haiku-5-5), 1 wrong planted check on batch B5 (qwen4-max).
+- One grok-4.7 attempt hit the 600 s limit and was retried with the same inputs.
+- The result is close. Three of the four passing smaller setups have exactly 32 consistent items, and Sonnet 5.6 has 31. The 95% range of the difference to Opus includes zero for every passing setup and also for Sonnet 5.6, so Sonnet is not shown to be worse than Opus. The study did not plan a direct comparison of Sonnet with the passing setups. An unplanned one with the same method puts Sonnet below qwen4-max (range -0.22 to -0.03), at the edge against gpt-6.1-sol (-0.25 to 0.00), and not apart from the two Muse models.
+
+## Advantages
+
+- The passing Muse models take about the same time as Opus (9 to 10 s against 8 s); qwen4-max takes 14.5 s. With cached input counted, a passing single smaller model uses fewer tokens than Opus (5,193 to 6,463 against about 6,700).
+- A Muse, Qwen or GPT grader is never the same family as a Claude judge, which is the point of the family rule.
+- One seat is enough, so the simplest setup is also the best one.
+
+## Limits
+
+- 28 of the 36 claims were written for this study. 8 are real review claims (from `tests/skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl`) with no expected label. The three claims on which Opus changes its own verdict are among those real ones.
+- Panels were composed from separate single calls. No panel ran live.
+- 54 setups were compared on 36 items, so some passes and failures will be chance. All are listed; none was picked by hand.
+- 19 of 600 calls are INVALID, and an INVALID call counts against consistency. So does a split vote: two-seat panels split on 4 to 38 of their repeats (7 of 180 for the passing pair). Three-seat panels cannot split.
+- The frozen token count reads input and output tokens only. For Claude models almost the whole prompt is recorded as cache writing or cache reading, so their input counts as 2. The "cached input counted" column is an extra reading of the raw call files (not committed, not part of the rules). Scores and rules were not changed.
+- The scoring code marks qwen4-max as shippable, but no panel template can seat it: a template names tiers and takes the first model of a tier, and no tier lists qwen4-max first (the one tier where it is second has glm-5.4 first). The frozen scores therefore list no uncovered judge family; in practice the Muse family is uncovered.
+- One grading task, one effort level, one day. The Claude Code version used (2.1.357) is in the run notes, not in the freeze.
+
+## Fallback decision
+
+The **pass branch** applies: a smaller-model setup that a template can express passed.
+
+- Best passing order, as frozen (most consistent, then fewest seats, fewer tokens, less time), with consistent items: gpt-6.1-sol (35), qwen4-max (35), muse-wonder-1.0 (32), muse-ember-1.1 (32), muse-wonder-1.0 twice (32).
+- Templates that can be built from passing smaller setups: muse-wonder-1.0 (tier5a, one seat), muse-ember-1.1 (tier5c, one seat), muse-wonder-1.0 twice (tier5a, two seats).
+- Judge families with no evaluated passing grader: **muse**. A Muse judge gets the named family refusal, which the frozen rule allows. The eight other families (opus, sonnet, haiku, fable, gpt, glm, grok, qwen) are covered.
+- gpt-6.1-sol passed but is not shipped under this branch: the branch ships smaller-model setups.
+
+## Follow-ups outside the allowed files
+
+None of these is done in this change.
+
+- `src/superclaude/agents/finding-grader.md` sets the grader to `model: sonnet`. Sonnet 5.6 missed the rule by one item. Changing the default is a separate decision.
+- The reflect, workflow, stop-rule and Decide skill text do not call the new grader commands yet.
+- Seating qwen4-max in a template needs a change to the tier file or to the template format.
+- A future study should count cache tokens in the frozen token measure.
diff --git a/tests/review/grader_eval/studies/grader-eval-1438-2/raw-records.md b/tests/review/grader_eval/studies/grader-eval-1438-2/raw-records.md
new file mode 100644
index 000000000..b497a9a46
--- /dev/null
+++ b/tests/review/grader_eval/studies/grader-eval-1438-2/raw-records.md
@@ -0,0 +1,11 @@
+# Generated records kept out of git
+
+Owner rule of 2026-12-23: generated logs and evidence files over 1000 lines stay out of git.
+
+| File | Lines | sha256 | Where it is |
+|---|---|---|---|
+| `scores.json` | 4532 | `ff4052b46ef1635244a5133d3ba7afd9396ef703a1076f7ed9a5b54ba6f613a1` | this folder, in the `issue-1438` worktree |
+
+It is computed from the committed `results.jsonl` (sha256 `98c6080e6e683b542a60d1b8d144e0a779759cde5a36be965fc04d847674972e`) and can be made again with `uv run superclaude review grader-eval score`, which gave the same bytes when run twice.
+
+The raw call files are under `.dev/evals/grader-eval-1438/grader-eval-1438-2/` in the same worktree and are not committed. Archive the worktree and check the archive before removing it.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/review/grader_eval/comparison.md b/tests/review/grader_eval/comparison.md
index 324a958f6..aa48bdbf8 100644
--- a/tests/review/grader_eval/comparison.md
+++ b/tests/review/grader_eval/comparison.md
@@ -51,11 +51,12 @@ Question: can a panel of one to three smaller models reach Opus consistency? **Y
 
 | Passing setup | Seats | Consistent items | Agrees with Opus majority | Median time (Opus 8.3 s) | Median tokens, frozen count (Opus 935) | Median tokens with cached input counted (Opus about 6,700) |
 |---|---|---|---|---|---|---|
-| qwen4-max | 1 | 35 | 171 of 180 | 14.5 s | 4,707 | about 5,200 |
-| muse-wonder-1.0 | 1 | 32 | 166 of 180 | 9.4 s | 5,528 | about 5,500 |
-| muse-ember-1.1 | 1 | 32 | 164 of 180 | 10.0 s | 6,463 | about 6,400 |
-| muse-wonder-1.0 twice | 2 | 32 | 163 of 180 | 9.9 s | 11,162 | about 10,900 (two calls of the single model) |
+| qwen4-max | 1 | 35 | 171 of 180 | 14.5 s | 4,707 | 5,193 |
+| muse-wonder-1.0 | 1 | 32 | 166 of 180 | 9.4 s | 5,528 | 5,528 |
+| muse-ember-1.1 | 1 | 32 | 164 of 180 | 10.0 s | 6,463 | 6,463 |
+| muse-wonder-1.0 twice | 2 | 32 | 163 of 180 | 9.9 s | 11,162 | 11,162 |
 
+- Both token columns use the same calls: the ones each setup is scored on.
 - Passing setups by size: 3 of 8 single models, 1 of 32 two-seat panels, 0 of 10 three-seat panels.
 - Why panels lose: with two seats a split vote gives no verdict, and no verdict counts as inconsistent. The qwen4-max and muse-wonder-1.0 pair split 21 times in 180 and kept 30 consistent items, below either seat alone.
 - Failing single models: gpt-6-luna 28, gpt-6.1-terra 27, muse-spark-1.3 27, grok-4.7 24, claude-haiku-5-5 21. The full table of all 50 smaller setups, in all three voting modes, is in the plan folder's `artifacts/h2-summary.md`.
@@ -86,26 +87,26 @@ Every model in the study could be served and could answer the grading prompt. Al
 
 ## Quality
 
-Quality means agreement with the Opus majority plus the planted checks. Passing setups agree on 154 to 171 of 180 repeats (Opus agrees with its own majority on 176). Every passing setup answered every planted check correctly. qwen4-max is the best of them on both consistency and agreement. gpt-6.1-sol is consistent but agrees least: a steady grader can still differ from Opus on particular claims.
+Quality means agreement with the Opus majority plus the planted checks. Passing setups agree on 154 to 171 of 180 repeats (Opus agrees with its own majority on 176). Every passing setup answered every planted check correctly in the calls it is scored on. qwen4-max got one planted check wrong in a later call (batch B5, call 8) that its one-seat score does not use. qwen4-max ties gpt-6.1-sol on consistency (35 of 36) and agrees with Opus more often than any other passing setup. gpt-6.1-sol is consistent but agrees least: a steady grader can still differ from Opus on particular claims.
 
 ## Reliability
 
 - 19 of 600 calls are INVALID: 12 wrong planted check on batch B4 (grok-4.7 4, muse-spark-1.3 4, gpt-6.1-terra 3, muse-wonder-full-1.0 1), 6 missing or too long reason (claude-haiku-5-5), 1 wrong planted check on batch B5 (qwen4-max).
 - One grok-4.7 attempt hit the 600 s limit and was retried with the same inputs.
-- The result is close. Three of the four passing smaller setups have exactly 32 consistent items, and Sonnet 5.6 has 31. The 95% range of the difference to Opus includes zero for every passing setup and also for Sonnet 5.6, so the study does not show that Sonnet is really worse than the setups that pass.
+- The result is close. Three of the four passing smaller setups have exactly 32 consistent items, and Sonnet 5.6 has 31. The 95% range of the difference to Opus includes zero for every passing setup and also for Sonnet 5.6, so Sonnet is not shown to be worse than Opus. The study did not plan a direct comparison of Sonnet with the passing setups. An unplanned one with the same method puts Sonnet below qwen4-max (range -0.22 to -0.03), at the edge against gpt-6.1-sol (-0.25 to 0.00), and not apart from the two Muse models.
 
 ## Advantages
 
-- A passing smaller model takes about the same time as Opus (9 to 15 s against 8 s) and, with cached input counted, about the same number of tokens or fewer.
+- The passing Muse models take about the same time as Opus (9 to 10 s against 8 s); qwen4-max takes 14.5 s. With cached input counted, a passing single smaller model uses fewer tokens than Opus (5,193 to 6,463 against about 6,700).
 - A Muse, Qwen or GPT grader is never the same family as a Claude judge, which is the point of the family rule.
 - One seat is enough, so the simplest setup is also the best one.
 
 ## Limits
 
-- The claims were written for this study, not taken from real reviews.
+- 28 of the 36 claims were written for this study. 8 are real review claims (from `tests/skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl`) with no expected label. The three claims on which Opus changes its own verdict are among those real ones.
 - Panels were composed from separate single calls. No panel ran live.
 - 54 setups were compared on 36 items, so some passes and failures will be chance. All are listed; none was picked by hand.
-- INVALID calls count against consistency. A split vote does too (the tie share is in the full table).
+- 19 of 600 calls are INVALID, and an INVALID call counts against consistency. So does a split vote: two-seat panels split on 4 to 38 of their repeats (7 of 180 for the passing pair). Three-seat panels cannot split.
 - The frozen token count reads input and output tokens only. For Claude models almost the whole prompt is recorded as cache writing or cache reading, so their input counts as 2. The "cached input counted" column is an extra reading of the raw call files (not committed, not part of the rules). Scores and rules were not changed.
 - The scoring code marks qwen4-max as shippable, but no panel template can seat it: a template names tiers and takes the first model of a tier, and no tier lists qwen4-max first (the one tier where it is second has glm-5.4 first). The frozen scores therefore list no uncovered judge family; in practice the Muse family is uncovered.
 - One grading task, one effort level, one day. The Claude Code version used (2.1.357) is in the run notes, not in the freeze.
@@ -114,7 +115,7 @@ Quality means agreement with the Opus majority plus the planted checks. Passing
 
 The **pass branch** applies: a smaller-model setup that a template can express passed.
 
-- Best passing order, as frozen (most consistent, then fewest seats, fewer tokens, less time): gpt-6.1-sol, qwen4-max, muse-wonder-1.0, muse-ember-1.1, muse-wonder-1.0 twice.
+- Best passing order, as frozen (most consistent, then fewest seats, fewer tokens, less time), with consistent items: gpt-6.1-sol (35), qwen4-max (35), muse-wonder-1.0 (32), muse-ember-1.1 (32), muse-wonder-1.0 twice (32).
 - Templates that can be built from passing smaller setups: muse-wonder-1.0 (tier5a, one seat), muse-ember-1.1 (tier5c, one seat), muse-wonder-1.0 twice (tier5a, two seats).
 - Judge families with no evaluated passing grader: **muse**. A Muse judge gets the named family refusal, which the frozen rule allows. The eight other families (opus, sonnet, haiku, fable, gpt, glm, grok, qwen) are covered.
 - gpt-6.1-sol passed but is not shipped under this branch: the branch ships smaller-model setups.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T13.AC2 at=tests/review/grader_eval/comparison.md:105 anchor=tests/review/grader_eval/cases.json:4 chk=y,y,n,n family=claims-provenance fix=say that 28 claims were written for this study and 8 are real review claims with no expected label covers="Limits (authored claims, ...)" first=start origin=new: The report says the claims were "not taken from real reviews"; 8 of the 36 are real.
F1.2 sev=blocking trigger=B2 ac=T13.AC2 at=tests/review/grader_eval/comparison.md:89 anchor=tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl:228 chk=n,y,n,n family=planted-check fix=say that qwen4-max got one planted check wrong (batch B5, call 8), in a call its one-seat score does not use first=start origin=new: The report says "Every passing setup answered every planted check correctly".
F1.3 sev=blocking trigger=B2 ac=T13.AC2 at=tests/review/grader_eval/comparison.md:95 anchor=src/superclaude/cli/review/grader_eval/scoring.py:142 chk=n,y,n,n family=sonnet-inference fix=limit the sentence to "not shown worse than Opus", or report the direct comparison first=start origin=new: The report says the study does not show Sonnet 5.6 is really worse than the setups that pass.
F1.4 sev=blocking trigger=B2 ac=T13.AC2 at=tests/review/grader_eval/comparison.md:56 anchor=tests/review/grader_eval/studies/grader-eval-1438-2/scores.json:3393 chk=n,y,n,n family=cached-token-column fix=compute the cached-input column on the same calls as the column beside it first=start origin=new: The cached-input column was taken over all 60 calls per model while the column beside it uses only the scored calls.
F1.5 sev=blocking trigger=B2 ac=T13.AC2 at=tests/review/grader_eval/comparison.md:89 anchor=tests/review/grader_eval/studies/grader-eval-1438-2/scores.json:673 chk=n,y,n,n family=best-claim fix=say qwen4-max ties gpt-6.1-sol on consistency and agrees with Opus most often first=start origin=new: The report calls qwen4-max the best of the passing setups on consistency; gpt-6.1-sol also has 35.

Saved-probe re-check hit locations (may be empty): tests/review/grader_eval/comparison.md:52
tests/review/grader_eval/comparison.md:54
tests/review/grader_eval/comparison.md:90
tests/review/grader_eval/comparison.md:96
tests/review/grader_eval/comparison.md:100
tests/review/grader_eval/comparison.md:106
tests/review/grader_eval/comparison.md:109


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
