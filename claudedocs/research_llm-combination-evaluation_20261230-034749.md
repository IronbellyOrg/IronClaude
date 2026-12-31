# Research: evaluating model combinations against a single-model baseline

Date: 2026-12-30. Depth: deep (web search and page extraction through Tavily).

## Executive summary

Outside evidence does not support assuming that a mix of cheaper models beats one stronger model. Some studies find gains from aggregating several runs; others find that models share the same mistakes, or that the gain comes from repeating the best model rather than from mixing. The answer depends on the task and on how outputs are combined, so it has to be measured per task, with paired runs on the same cases, an uncertainty interval, and cost shown beside quality.

Confidence: high on the statistical method (standard and consistent across sources); medium on "when do ensembles help" (results conflict and come from other tasks and older models).

## Findings

### 1. Do combinations beat one good model? Mixed.

| Study | Setting | Result |
|---|---|---|
| Mixture-of-Agents [S1] | chat benchmarks | layered mix of open models scored 65.1% against 57.5% for GPT-4 Omni |
| Self-MoA [S2] | same family of benchmarks | several samples from the single best model beat the mixed-model version (6.6% better on AlpacaEval 2.0) |
| Multi-Review, SWR-Bench [S3] | code review | aggregating several review reports raised F1 by up to 43.67%, for both different models and repeat runs of one model |
| Code-review model comparison [S4] | code review | reports that two-model combinations lowered F1 (unreliable, see below) |
| Judge panels [S5] | grading (language inference) | 9 judges from 7 families gave about 2 independent votes; the panel never meaningfully beat the best single judge |

S4 calls its combination a union of findings, but its table shows precision rising and recall falling, which a union cannot produce for recall. No conclusion here rests on S4.

Inference from S2, S3 and S5: a "repeat the best single model and merge" arm is a necessary control. Without it, a gain from a mixed panel cannot be told apart from a gain from simply running more calls.

### 2. How to compare with few runs

- Run every arm on the same cases and analyse per-case differences (paired), not two separate totals [S6, S7].
- Cases that come from the same source document are related: use clustered standard errors [S6].
- Pass/fail outcomes: exact McNemar test. Scores and rates: paired bootstrap interval or permutation test [S7, S8].
- Do a power analysis first: state the smallest gap the case set can detect; a gap below it is "not resolved", not "equal" [S6, S7].
- Testing many arms needs a multiple-comparison correction (Bonferroni or Benjamini-Hochberg) for family-level claims [S7].
- Repeats help: one study found two runs removed 83% of single-run ranking flips, in its own benchmark [S9].

### 3. Reporting cost and quality

Report quality, tokens, money and wall time together and mark the Pareto set (arms that no other arm beats on every measure), not one blended score [S10, S11]. Count the merge or aggregator call in the cost of a panel.

## What this means for the evaluation list

- Label each listed combination with an evidence grade based on: paired or not, repeats, number of cases, whether the pass bar was fixed before the run, and whether the answer key was checked.
- A screen of many arms with one winner is a lead, not a result, until a separate confirming run on new cases.
- Show "not recorded" for a missing measure rather than estimating it silently.
- A later run should include: the single Sonnet baseline, repeats of that same baseline merged, and the mixed panel, all on the same cases.

## Limits

No study found tests the models used in this project on its own review tasks. S4, S5, S9 and S11 were read from search extracts or short passages, not end to end. Sources are a mix of peer-reviewed work, preprints and vendor or personal pages; no claim above rests only on a vendor page except where S10 is paired with S11.

## Sources

- S1: <https://arxiv.org/abs/2406.04692>
- S2: <https://arxiv.org/abs/2502.00674>
- S3: <https://arxiv.org/html/2509.01494v1>
- S4: <https://arxiv.org/html/2606.15689v1>
- S5: <https://arxiv.org/abs/2605.29800>
- S6: <https://arxiv.org/abs/2411.00640>
- S7: <https://arxiv.org/html/2605.30315v1>
- S8: <https://www.aievals.co/learn/statistics/bootstrap-and-paired-tests>
- S9: <https://arxiv.org/html/2509.24086v1>
- S10: <https://iclr-blogposts.github.io/2026/blog/2026/why-ai-evaluations-need-error-bars>
- S11: <https://aclanthology.org/2026.acl-srw.82.pdf>
