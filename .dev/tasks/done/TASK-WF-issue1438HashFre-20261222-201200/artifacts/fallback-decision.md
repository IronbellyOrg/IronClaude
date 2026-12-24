# Fallback decision

## Branch

**Pass branch.** `tests/review/grader_eval/comparison.md`, section "Fallback decision": "The **pass branch** applies: a smaller-model setup that a template can express passed."

## Numbers it rests on

From `tests/review/grader_eval/studies/grader-eval-1438-2/scores.json` (`fallback.branch` = `pass`; freeze root `8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2`). Opus kept 33 of 36 items consistent; a setup needs 32.

| Setup | Consistent items | Seats | Median tokens (frozen count) | Median s | Tiers whose single fixed seat returns it from a plain `panel resolve` (gateway, packaged tier file, nothing excluded) |
|---|---|---|---|---|---|
| gpt-6.1-sol (larger) | 35 | 1 | 4,331 | 14.6 | tier2, tier5b |
| qwen4-max | 35 | 1 | 4,707 | 14.5 | none |
| muse-wonder-1.0 | 32 | 1 | 5,528 | 9.4 | tier5a |
| muse-ember-1.1 | 32 | 1 | 6,463 | 10.0 | tier5c |
| muse-wonder-1.0 twice | 32 | 2 | 11,162 | 9.9 | tier5a with count 2 |

## Best passing order applied

Highest consistency, then fewest seats, then lower median tokens, then lower median seconds, then setup id. It gives the order of the table above.

## What is shipped

- `review-panel.grader-a.json`: muse-wonder-1.0, the first smaller setup in the order that a plain `panel resolve` returns.
- `review-panel.grader-b.json`: muse-ember-1.1.
- No template for the two-seat muse-wonder-1.0 setup. It costs about twice the tokens and has no more consistent items.
- No template for qwen4-max: no one-seat template returns it from a plain `panel resolve`.
- No template for gpt-6.1-sol: this branch ships smaller-model setups.
- `review-grader-evaluated.json` listed all five passing setups when this was decided (four now, see the next section). `panel grader` accepts a caller's template when the resolution it computes there equals one of them and has no stand-in seat. It computes that resolution with the judges' families excluded, and when the template has `distinct_across_slots` true it also never picks one model twice, so a two-seat same-model template must set it to false. `tiers` in that file is the first tier that lists the model, copied from the frozen arms file, not the seat a shipped template uses.

## Change after this decision (2026-12-24)

The owner ruled, in chat: "never double up large models in tests, only smaller Flash models or Ember Luna or haiku". The two-seat muse-wonder-1.0 setup was removed from `review-grader-evaluated.json`, so that file now lists four passing setups, not five. Its score stays in the table above as history.

## Seats when judges are given

In the `gateway` environment: under `panel grader`, the first copy of a fixed seat returns the first model in its tier's list whose family is not a judge's family. The families of all judges given are excluded together, so a tier can return a different setup when judges are given. A second copy returns another model when the template has `distinct_across_slots` true. Examples for qwen4-max with one seat: tier3 with a GLM judge; tier2b with GPT and GLM judges; tier2 with GPT, GLM and Grok judges.

## Judge families without an evaluated passing grader

The frozen scores say none (`fallback.uncovered_families` is empty), because the frozen scorer marks setups shippable by seat count alone. `shipping.json` beside the scores (added 2026-12-24) counts only setups an installed template resolves: shipped candidates muse-wonder-1.0 and muse-ember-1.1, uncovered family muse. With the shipped templates, **muse** is uncovered: any judge set that includes a Muse model gets the family-collision refusal. The frozen rule allows a named refusal. The other eight families (opus, sonnet, haiku, fable, gpt, glm, grok, qwen) are covered.
