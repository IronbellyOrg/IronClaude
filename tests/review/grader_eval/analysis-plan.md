# Grader evaluation: analysis plan (issue 1438)

This file is frozen with the cases and the arms. The scorers, the arms and the cases are judged against it. The numbers below were confirmed by the owner on 2026-12-23 (Task 8 of the plan), except that the gold model changes from Opus 5.5 to Opus 5.6 (see "Models" below). A change after the first scored call means a rerun of the study under a new study id, never a rescore.

threshold margin: 0.05 (confirmed by the owner on 2026-12-23)

## Models

The owner confirmed Opus 5.6 (`claude-opus-5-6`) as the gold model and the Opus arm on 2026-12-23. He named only Opus, and the coordinator told him that Sonnet moves to 5.6 too, because pull request 1654 (issue 1643, merged as commit 28d5ec0c9) replaced both 5.5 models in the tier file `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.5.0) and Sonnet 5.5 is no longer listed. `arms.json` was regenerated from that tier file, so the model list is changed in one place only: the gold model is `claude-opus-5-6` and the larger models are `claude-sonnet-5-6`, `gpt-6.1-sol` and `muse-wonder-full-1.0`. Haiku stays `claude-haiku-5-5`. The model names written elsewhere in this file follow the arms file.

## Excluded model (2026-12-23)

The owner said in chat on 2026-12-23: "remove glm 5.4 from all testing." `glm-5.4` is therefore in no arm, no stage and no preflight (`EXCLUDED_MODELS` in `src/superclaude/cli/review/grader_eval/arms.py`). It stays in the tier file, which this work does not edit. The three-seat arms follow the same rule over the remaining families; none was chosen by hand. Cases, gold, thresholds and repeat counts are unchanged.

The final report lists `glm-5.4` only as **not tested, by the owner's order**, with the speed seen in the stopped study `grader-eval-1438-1`: 338 s an attempt on average over the first 40 attempts, 8 of them over the 600 s limit (at the stop: 43 attempts, 355 s on average, 10 over the limit). It gives no verdict numbers for `glm-5.4`.

## Study id and storage

- Study id: `grader-eval-1438-<n>`. The current study is `grader-eval-1438-2`; its files (`freeze.json`, `results.jsonl`, `scores.json`) are in `tests/review/grader_eval/studies/grader-eval-1438-2/`. Every result row and the freeze file carry the study id.
- The first study, `grader-eval-1438-1`, was stopped on 2026-12-23 and is kept as a record: `tests/review/grader_eval/freeze.json` and `results.jsonl`, with the files it froze that changed afterwards in `tests/review/grader_eval/record-grader-eval-1438-1/`. None of its rows counts in the current study.
- A rerun starts a new study id (`grader-eval-1438-2`, and so on) with new storage and keeps the files of the old study. A scored row of a study makes `freeze` of that study refuse.
- Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed.
- Bootstrap seed: `1438` (every seeded difference to Opus uses `bootstrap(cases, fn, seed=1438)` of `src/superclaude/cli/review/decide/eval/stats.py`, 10000 resamples).

## What is graded

- The grading task is the stop-rule claim grader: blind grading of review claims as blocking or minor under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`.
- The unit is one rendered batch: the rubric, up to 6 claims and two canaries (one blocking, one minor), rendered by `render_batch` of `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`. The reply is one JSON line per claim, checked by `evaluate_reply`.
- An item is one real (non-canary) claim. Canaries are outside every item denominator.
- Labels authored in the case file are used only to balance and validate the cases, never as the quality reference. The quality reference is the Opus majority verdict.

## Repeat counts

- Gold standard: claude-opus-5-6, 5 calls per batch.
- Larger single models (claude-sonnet-5-6, gpt-6.1-sol, muse-wonder-full-1.0): 5 calls per batch each.
- Smaller models: 10 calls per batch each, so that a same-model two-seat panel has two separate calls per seat and repeat.
- Minimum case count: 36 items in at least 6 batches (see `cases.json`).
- Call counts per stage, with B batches: gold 5 x B; h1 3 x 5 x B; h2 (number of served smaller models) x 10 x B. The runner derives these counts from the confirmed configuration and never from a constant.

## Measures

All rates are over the n real items of the study. Each rate is reported with its 95 percent Wilson interval (`wilson(k, n)`).

1. **Repeat verdict.** For item i and repeat r an arm gives one of: `blocking`, `minor`, `INVALID`, `undecided`.
   - A call is INVALID when its served model differs from the requested model or is unknown (status not `served` in the evidence capture of `src/superclaude/cli/review/decide/eval/evidence.py`, with the two corrections under "Validity rules changed before the freeze"), when the call fails after the supervisor's retries, or when the reply fails `evaluate_reply` (not JSON lines, wrong keys, unknown or repeated claim id, a missing claim, `why` over 25 words, a wrong canary answer). An INVALID reply is never repaired and never rescored.
   - A panel repeat with any INVALID seat is itself INVALID and is never aggregated from the remaining seats.
   - A panel aggregate with no majority (an exact tie) is `undecided`.
2. **Consistency rate (primary measure).** k_arm = the number of real items whose repeat verdict is identical in every one of the R repeats (R = 5) with no INVALID and no undecided repeat. Consistency = k_arm / n. An INVALID or undecided repeat counts against consistency, so an undecided verdict is never consistent for the pass test.
3. **Agreement with the Opus majority.** The reference verdict of item i is the majority of the valid Opus repeats (see the usable-reference rule). For items with a reference, agreement = (repeats whose verdict equals the reference) / (R x number of items with a reference); INVALID and undecided repeats count as disagreement. Repeats are not independent, so the interval is indicative.
4. **Canary accuracy and valid-reply rate.** Valid-reply rate = replies that pass `evaluate_reply` / call attempts that ended terminal. Canary accuracy = replies that parse and answer both canaries as the canary file says / replies that parse.
5. **Tie share.** For a panel arm: undecided repeat-items / valid panel repeat-items. Solo arms have tie share 0.
6. **Time.** Median wall seconds per batch: for a panel repeat the slowest seat (seats run side by side); the `seconds` field of the call rows.
7. **Tokens.** Median tokens per batch: for a panel repeat the sum over all seats of `tokens_in` plus `tokens_out`. A missing cost value sorts last in every order below.
8. **Difference to Opus.** A seeded bootstrap interval (seed 1438) of the consistency difference arm minus Opus over cases (the items are resampled).
9. **Quality** means agreement with the Opus majority plus canary accuracy. **Reliability** means consistency plus valid-reply rate.

## Validity rules changed before the freeze (2026-12-23)

The first preflight (13 unscored calls, 2026-12-23, nothing frozen) marked every call INVALID because of four faults in the runner. No scored call had been made, so the rules change before the freeze and no result is rescored. The changes, made on the coordinator's direction, live in `src/superclaude/cli/review/grader_eval/validity.py` and `runner.py`; the Decide evidence capture is not edited.

1. A model that is not from Claude is asked through its `claude-gw-` name, so its proxy log holds one `REQUEST alias=<launched> -> real=<requested>` line per request. Matching lines are accepted, also more than one, because the client sends a request again after a brief server error. A line naming any other pair stays INVALID, and there must still be exactly one served line.
2. A Claude model is launched under its own name (`claude-opus-5-6`, not a `claude-gw-` name). An alias line for a Claude model stays INVALID.
3. The server reports `grok-4.7` under the name `grok-4.7-build`. Exactly that pair is accepted, in this study only; the rows keep the raw served name. Any other served name stays a substitution.
4. When the fixed proxy port of a slot already has a listener (other programs on the machine use the same ports), the proxy is started once more on a free port. This changes no validity rule.

The preflight also makes new calls on every run, so a rerun after a fix is not answered from an earlier result.

## Usable gold reference

- An item has a usable Opus reference when at least 3 of its 5 Opus repeats are valid and the valid repeats have a strict majority verdict. An item with no majority gets no reference verdict.
- When usable items x 100 is below 80 x n (fewer than 80 percent of the real items), the study result is "reference unavailable": the study stops, no arm is classified as passing and the coordinator is asked.

## Pass rule (integers only)

With n real items, k_arm consistent items for the arm, k_opus for Opus, and a margin written as N over D (confirmed 5 over 100): the arm passes when

k_arm x D >= k_opus x D - N x n

No floating point is used in the comparison. At 40 items with margin 5 over 100 an arm with 2 fewer consistent items than Opus passes exactly on the tie (3800 >= 3800); with 3 fewer it does not.

Only the majority aggregation mode can make an arm pass. The unanimous and average modes are reported and never trigger a branch.

## Arms

- One Opus arm: claude-opus-5-6, solo.
- Larger single-model arms: claude-sonnet-5-6, gpt-6.1-sol and muse-wonder-full-1.0 (tiers 1a and 1b), solo.
- Smaller-model arms, from the smaller models of tiers 2, 2b, 3, 4 and 5 without the excluded model (grok-4.7, qwen4-max, muse-wonder-1.0, muse-spark-1.3, gpt-6.1-terra, gpt-6-luna, muse-ember-1.1, claude-haiku-5-5):
  - every solo arm (8);
  - every same-model two-seat arm (8);
  - every two-seat arm of two different families, unordered (24: 28 pairs minus 3 muse pairs minus 1 gpt pair);
  - every three-seat arm of three different families built from the first model of each family in tier order: grok-4.7, qwen4-max, muse-wonder-1.0, gpt-6.1-terra, claude-haiku-5-5 (10 arms).
  - Smaller-model arms total 50; the whole study lists 54 arms. `arms.json` holds them.
- Family of a model is its entry in the `classes` map of `src/superclaude/cli/review/data/review-tiers.default.json`.
- Effort rule: each model carries one accepted effort in `arms.json`, frozen with the arms. Some gateway models refuse some effort values, so every effort is verified by the Task 9 preflight before the freeze. An effort refusal is reported separately from an unservable model. A retry at another effort is allowed before the freeze and only with a verified value.
- Removing a model (Task 9 pruning) removes every arm that seats it. The first-model arms are never re-derived.
- Each arm is marked shippable only when a packaged panel template can express its models, its seat count and its aggregation mode.

## Offline panel composition

Seats are independent calls, so panel arms are composed offline from the per-model run pools (no extra live call):

- Solo arms use calls 1 to 5 of the model for repeats 1 to 5.
- Distinct-model seats use call r of each model for repeat r.
- A same-model two-seat pair uses calls 2r - 1 and 2r for repeat r: calls 1 and 2, 3 and 4, 5 and 6, 7 and 8, 9 and 10, so ten calls give exactly five composed repeats and the two seats are two distinct calls.

Aggregation modes (module `src/superclaude/cli/review/grader.py`, the shared `aggregate`):

- `majority`: blocking when more than half of the seats say blocking, minor when more than half say minor, `undecided` on an exact tie (only possible with two seats).
- `unanimous`: blocking when every seat says blocking, minor when every seat says minor, `undecided` otherwise.
- `average`: the score is the share of seats saying blocking; blocking when the score is above 0.5, minor when below, `undecided` at exactly 0.5. With boolean seat verdicts this equals `majority`; it is kept because the score is reported and a later seat may give a graded answer.

## Hypotheses and order

Both hypotheses are always answered, in the owner's order:

1. First: does any single larger model pass the pass rule against Opus.
2. Second: does any one-to-three-seat panel of smaller models pass in the majority mode, and at what median time and token cost against Opus.

Quality, feasibility, reliability, advantages and limits are reported beside them. Many arms are compared, so results are reported with intervals and none is chosen by cherry-picking.

## Best passing setup (total order)

Highest consistency, then fewest seats, then lower median tokens, then lower median seconds, then arm id. A missing cost value sorts last.

## Fallback and family coverage

- A passing smaller-model setup (Qwen included) takes the pass branch and its shippable arms are shipped.
- The fallback branch applies only when no shippable smaller-model setup passes. It then ships 2 to 3 templates on different families among Sonnet, Sol and Wonder, each equal to a larger-model arm that passed the first hypothesis.
- Family coverage: for each judge model in the family map, the shipped set gives an evaluated passing grader of a different family, or a named family-collision refusal. When fewer than two allowed larger families have passing shippable arms, the count is recorded, shipping is blocked and the owner is asked. A model is never duplicated and a failed arm is never shipped to make the count.

## Numbers the owner may change (Task 8)

- the threshold margin (confirmed 5 over 100);
- the repeat counts (5 for gold and larger models, 10 for smaller models);
- the minimum case count (36 items, 6 batches);
- the usable-reference share (80 percent) and the 3-of-5 valid-repeat rule;
- the model list and the frozen choices above (arm rules, effort per model, aggregation modes, best-passing order, fallback rule).

A change after Task 8 and before the freeze edits this file and `arms.json` and every count that derives from them. A change after the first scored call is a rerun under a new study id.

## Files the freeze hashes

Gated groups (their root hash decides whether a run may start):

- cases: `tests/review/grader_eval/cases.json` and each rendered batch prompt;
- scorers: every `src/superclaude/cli/review/grader_eval/*.py`, `src/superclaude/cli/review/grader.py`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, `refs/rubric.md`, `refs/canaries.json` of that skill, this file, and the decide modules `stats.py`, `calls.py`, `evidence.py` and `runner_supervisor.py`;
- arms: `tests/review/grader_eval/arms.json` and `src/superclaude/cli/review/data/review-tiers.default.json`.

Recorded and reported, never gating: the git head, the Python version, the `uv.lock` digest and the digests of `process.py`, `runner_env.py` and `runner_judge.py`.
