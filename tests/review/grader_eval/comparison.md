# Grader setups compared with Opus (study `grader-eval-1438-2`)

## In plain words

Background: a grader is the model that marks each review claim as blocking or minor. This study asked which models repeat their mark as steadily as Claude Opus 5.6 does over five repeats. One larger model (gpt-6.1-sol), three single smaller models and one two-seat panel pass. A rule set after the study keeps that two-seat panel out of use. Sonnet 5.6 misses by one item of 36.
What each answer does (the one choice the study left: what grades a claim when the judge is a Muse model, since the shippable templates are all Muse; the coordinator chose the first answer on 2026-12-24):
- Accept the refusal: the command says no grader is available for a Muse judge. Nothing else changes.
- Add a way to seat qwen4-max: a second change to the tier file or template format, then a Qwen template.
- Also ship gpt-6.1-sol: a GPT template beside the Muse ones. This goes beyond the rule frozen before the study.
Risks: 36 items is a small set. One item decides pass or fail for several setups. The frozen token count is far too low for Claude models.

## Method as run

- Task: the stop-rule claim grader (blind marking of review claims under its frozen rubric). 36 claim items in 6 batches, each batch with two planted check claims ("canaries", one clearly blocking and one clearly minor).
- Gold standard: claude-opus-5-6, 5 repeats. Larger models: claude-sonnet-5-6, gpt-6.1-sol, muse-wonder-full-1.0, 5 repeats. Smaller models: 8, 10 repeats, so that a two-seat panel of one model has two separate calls.
- 12 models, 54 setups (50 of them smaller-model setups), all at effort `high`. Panels were composed afterwards from the single calls, not run live.
- A setup passes when its consistent items are at least Opus's count minus 5 percent of 36. Consistent means the same verdict in all five repeats. Opus scored 33, so a setup needs 32. Only majority voting can pass.
- Frozen before any scored call: cases, scoring code, setups. Freeze root `8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2`, frozen 2026-12-23T18:10:56Z. `superclaude review grader-eval verify` passed on it at the study's base commit 4b96cc382. After a later change to `src/superclaude/cli/review/decide/eval/calls.py` (it now reads `decide-models/1` rows too; the grader's rows are read as before), that full check reports that the file differs from the freeze. `verify --ci` still passes.
- Results file: `tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl` (600 rows). The scores are in `scores.json` beside it, listed in `raw-records.md` and not committed.
- The files of this study sit in `studies/grader-eval-1438-2/`, not at the top of `grader_eval/` as the plan first wrote, because study 1 keeps the top-level files.
- Study 1 (13 models) had finished its Opus and larger-model stages when the owner said "remove glm 5.4 from all testing" (chat, 2026-12-23). It was stopped and no score file was written for it. Study 2 removed that model and every setup seating it. Cases, rubric, measures and pass threshold are unchanged. See `record-grader-eval-1438-1/departures.md`.
- Before the freeze, four faults in how calls were made and checked were fixed after a failed preflight (the trial call to each model). See "Validity rules changed before the freeze" in `analysis-plan.md`. One fix accepts the served name `grok-4.7-build` as `grok-4.7`; that was the coordinator's decision.

## Gold standard

| Measure | claude-opus-5-6 |
|---|---|
| Consistent items | 33 of 36 (95% interval 0.78 to 0.97) |
| Items with a usable reference verdict | 36 of 36 |
| Planted checks answered correctly | 30 of 30 |
| Replies passing the format check | 30 of 30 |
| Median time per batch | 8.3 s |

Opus itself changes its verdict on three items (R3-2, R3-5, R3-6). Its majority verdict matches the authored label on all 28 items that carry one.

## First hypothesis (larger models)

Question: does any single larger model reach Opus consistency? **Yes, one: gpt-6.1-sol.**

| Model | Consistent items (needs 32) | Passes | Agrees with Opus majority | Median time | Median tokens (frozen count) |
|---|---|---|---|---|---|
| claude-sonnet-5-6 | 31 | no | 166 of 180 | 10.7 s | 1,512 (too low, see Limits) |
| gpt-6.1-sol | 35 | yes | 154 of 180 | 14.6 s | 4,331 |
| muse-wonder-full-1.0 | 29 | no | 157 of 180 | 19.2 s | 5,062 |

gpt-6.1-sol is steadier than Opus but agrees with it less often than the other passing setups do.

## Second hypothesis (smaller-model panels with time and token cost against Opus)

Question: can a panel of one to three smaller models reach Opus consistency? **Yes, but a single model does it, and adding seats does not help.**

| Passing setup | Seats | Consistent items | Agrees with Opus majority | Median time (Opus 8.3 s) | Median tokens, frozen count (Opus 935) | Median tokens with cached input counted (Opus about 6,700) |
|---|---|---|---|---|---|---|
| qwen4-max | 1 | 35 | 171 of 180 | 14.5 s | 4,707 | 5,193 |
| muse-wonder-1.0 | 1 | 32 | 166 of 180 | 9.4 s | 5,528 | 5,528 |
| muse-ember-1.1 | 1 | 32 | 164 of 180 | 10.0 s | 6,463 | 6,463 |
| muse-wonder-1.0 twice | 2 | 32 | 163 of 180 | 9.9 s | 11,162 | 11,162 |

- **A rule added after the study** (owner, 2026-12-24; see [seating models in tests and evals](../../../docs/reference/review-panel-live7.md#seating-models-in-tests-and-evals)) excludes the "muse-wonder-1.0 twice" setup. Its row stays here as history. That setup is not in the list of setups the grader may use.
- Both token columns use the same calls: the ones each setup is scored on.
- Passing setups by size: 3 of 8 single models, 1 of 32 two-seat panels, 0 of 10 three-seat panels.
- Why panels lose: with two seats a split vote gives no verdict, and no verdict counts as inconsistent. The qwen4-max and muse-wonder-1.0 pair split 21 times in 180 and kept 30 consistent items, below either seat alone.
- Failing single models: gpt-6-luna 28, gpt-6.1-terra 27, muse-spark-1.3 27, grok-4.7 24, claude-haiku-5-5 21. The full table of all 50 smaller setups, in all three voting modes, is in the plan folder's `artifacts/h2-summary.md`.
- glm-5.4: not tested, by the owner's order. In the stopped study 1 its speed was 338 s an attempt on average over the first 40 attempts, 8 of them at the 600 s limit (43 attempts, 355 s and 10 at the limit by the time it stopped).

Speed per model, every scored call:

| Model | Calls | INVALID | Median s | 90th percentile s | Longest s |
|---|---|---|---|---|---|
| claude-opus-5-6 | 30 | 0 | 8 | 10 | 11 |
| claude-sonnet-5-6 | 30 | 0 | 11 | 16 | 19 |
| gpt-6.1-sol | 30 | 0 | 15 | 24 | 29 |
| muse-wonder-full-1.0 | 30 | 1 | 19 | 29 | 49 |
| qwen4-max | 60 | 1 | 14 | 17 | 31 |
| muse-wonder-1.0 | 60 | 0 | 9 | 13 | 20 |
| muse-ember-1.1 | 60 | 0 | 10 | 14 | 18 |
| claude-haiku-5-5 | 60 | 6 | 14 | 17 | 19 |
| gpt-6.1-terra | 60 | 3 | 9 | 13 | 45 |
| gpt-6-luna | 60 | 0 | 31 | 41 | 362 |
| muse-spark-1.3 | 60 | 4 | 37 | 63 | 91 |
| grok-4.7 | 60 | 4 | 140 | 237 | 444 |

Elapsed time of the whole study: 18:10:57 to 20:03:18 UTC on 2026-12-23, about 1 hour 52 minutes for 600 calls (the calls themselves add up to about 5 hours 24 minutes). Tokens by the frozen count: 28,037 for Opus, 337,824 for the larger models, 3,310,014 for the smaller models. Money was not measured.

## Feasibility

Every model in the study could be served and could answer the grading prompt. All 600 calls ended with a recorded row. A single smaller model is enough to match Opus consistency, so no live panel machinery is needed to get that result. The engine gains `superclaude review panel grader` (picks a grader outside the judge's model family) and `superclaude review panel aggregate` (combines seat verdicts).

## Quality

Quality means agreement with the Opus majority plus the planted checks. Passing setups agree on 154 to 171 of 180 repeats (Opus agrees with its own majority on 176). Every passing setup answered every planted check correctly in the calls it is scored on. qwen4-max got one planted check wrong in a later call (batch B5, call 8) that its one-seat score does not use. qwen4-max ties gpt-6.1-sol on consistency (35 of 36) and agrees with Opus more often than any other passing setup. gpt-6.1-sol is consistent but agrees least: a steady grader can still differ from Opus on particular claims.

## Reliability

- 19 of 600 calls are INVALID: 12 wrong planted check on batch B4 (grok-4.7 4, muse-spark-1.3 4, gpt-6.1-terra 3, muse-wonder-full-1.0 1), 6 missing or too long reason (claude-haiku-5-5), 1 wrong planted check on batch B5 (qwen4-max).
- One grok-4.7 attempt hit the 600 s limit and was retried with the same inputs.
- The result is close. Three of the four passing smaller setups have exactly 32 consistent items, and Sonnet 5.6 has 31. The 95% range of the difference to Opus includes zero for every passing setup and also for Sonnet 5.6, so Sonnet is not shown to be worse than Opus. The study did not plan a direct comparison of Sonnet with the passing setups. An unplanned one with the same method puts Sonnet below qwen4-max (range -0.22 to -0.03), at the edge against gpt-6.1-sol (-0.25 to 0.00), and not apart from the two Muse models.

## Advantages

- The passing Muse models take about the same time as Opus (9 to 10 s against 8 s); qwen4-max takes 14.5 s. With cached input counted, a passing single smaller model uses fewer tokens than Opus (5,193 to 6,463 against about 6,700).
- A Muse, Qwen or GPT grader is never the same family as a Claude judge, which is the point of the family rule.
- One seat is enough, so the simplest setup is also the best one.

## Limits

- 28 of the 36 claims were written for this study. 8 are real review claims (from `tests/skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl`) with no expected label. The three claims on which Opus changes its own verdict are among those real ones.
- Panels were composed from separate single calls. No panel ran live.
- 54 setups were compared on 36 items, so some passes and failures will be chance. All are listed; none was picked by hand.
- 19 of 600 calls are INVALID, and an INVALID call counts against consistency. So does a split vote: two-seat panels split on 4 to 38 of their repeats (7 of 180 for the passing pair). Three-seat panels cannot split.
- The frozen token count reads input and output tokens only. For Claude models almost the whole prompt is recorded as cache writing or cache reading, so their input counts as 2. The "cached input counted" column is an extra reading of the raw call files (not committed, not part of the rules). Scores and rules were not changed.
- **The frozen scoring code marks "shippable" by seat count alone**, which is wider than the analysis plan (a setup is shippable only when a packaged template can express it). So `scores.json` also lists qwen4-max and the two-seat setup as shipped candidates, and no uncovered judge family. The corrected figures are in `shipping.json` beside it, written by `grader-eval score`: a setup counts only when an installed template returns it from a plain `panel resolve` (gateway, nothing excluded). That leaves muse-wonder-1.0 and muse-ember-1.1 as the shipped candidates and the **muse** judge family uncovered. No pass or fail verdict changes, and the frozen files were not edited. No installed one-seat template returns qwen4-max that way: a fixed seat takes the first model left in its tier, and no tier lists qwen4-max first. It can still be picked when the models listed before it are excluded (a tier3 seat returns it for a GLM judge).
- One grading task, one effort level, one day. The Claude Code version used (2.1.357) is in the run notes, not in the freeze.

## Fallback decision

The **pass branch** applies: a smaller-model setup that a template can express passed.

- Best passing order, as frozen (most consistent, then fewest seats, fewer tokens, less time), with consistent items: gpt-6.1-sol (35), qwen4-max (35), muse-wonder-1.0 (32), muse-ember-1.1 (32), muse-wonder-1.0 twice (32).
- Templates that can be built from passing smaller setups: muse-wonder-1.0 (tier5a, one seat), muse-ember-1.1 (tier5c, one seat), muse-wonder-1.0 twice (tier5a, two seats). The two-seat one is excluded by the rule that came after the study (above).
- Judge families with no evaluated passing grader: **muse**. A Muse judge gets the named family refusal, which the frozen rule allows. The eight other families (opus, sonnet, haiku, fable, gpt, glm, grok, qwen) are covered.
- gpt-6.1-sol passed but is not shipped under this branch: the branch ships smaller-model setups.

## Follow-ups outside the allowed files

None of these is done in this change.

- `src/superclaude/agents/finding-grader.md` sets the grader to `model: sonnet`. Sonnet 5.6 missed the rule by one item. Changing the default is a separate decision.
- The reflect, workflow, stop-rule and Decide skill text do not call the new grader commands yet.
- Shipping a qwen4-max template needs a change to the tier file or to the template format.
- A future study should count cache tokens in the frozen token measure.
