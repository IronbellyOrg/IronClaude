# Fallback decision

## Branch

**Pass branch.** `tests/review/grader_eval/comparison.md`, section "Fallback decision": "The **pass branch** applies: a smaller-model setup that a template can express passed."

## Numbers it rests on

From `tests/review/grader_eval/studies/grader-eval-1438-2/scores.json` (`fallback.branch` = `pass`; freeze root `8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2`). Opus kept 33 of 36 items consistent; a setup needs 32.

| Setup | Consistent items | Seats | Median tokens (frozen count) | Median s | Tier that seats it |
|---|---|---|---|---|---|
| gpt-6.1-sol (larger) | 35 | 1 | 4,331 | 14.6 | tier2, tier5b |
| qwen4-max | 35 | 1 | 4,707 | 14.5 | tier3, only when glm-5.4 is excluded (a GLM judge) |
| muse-wonder-1.0 | 32 | 1 | 5,528 | 9.4 | tier5a |
| muse-ember-1.1 | 32 | 1 | 6,463 | 10.0 | tier5c |
| muse-wonder-1.0 twice | 32 | 2 | 11,162 | 9.9 | tier5a |

## Best passing order applied

Highest consistency, then fewest seats, then lower median tokens, then lower median seconds, then setup id. It gives the order of the table above.

## What is shipped

- `review-panel.grader-a.json`: muse-wonder-1.0, the first smaller setup in the order that a template can seat.
- `review-panel.grader-b.json`: muse-ember-1.1.
- No template for the two-seat muse-wonder-1.0 setup. It costs twice the tokens, is no steadier, and the default choice could never reach it: it is refused for exactly the judges that refuse grader-a.
- No template for qwen4-max: no one-seat template returns it from a plain `panel resolve`.
- No template for gpt-6.1-sol: this branch ships smaller-model setups.
- `review-grader-evaluated.json` lists all five passing setups, gpt-6.1-sol and qwen4-max included, so a caller's own template that resolves to one of them is accepted. qwen4-max is reached only through a tier3 seat for a GLM judge; no shipped template uses it.

## Judge families without an evaluated passing grader

The frozen scores say none (`fallback.uncovered_families` is empty), because they count qwen4-max as shippable. With the shipped templates, **muse** is uncovered: a Muse judge gets the family-collision refusal. The frozen rule allows a named refusal. opus, sonnet, haiku, fable, gpt, glm, grok and qwen are covered.
