# Scoring debate prompt: what to test before choosing complexity reviewers

## In plain words

Background: Should issue complexity use one reader, a parallel vote, conditional escalation, specialists or adversarial review? Decide what deserves measurement, not whose model is best. Hold the previous hybrid placement proposal constant; assume the review engine can accept input text. Reopen placement only for a concrete unmet need.
What each answer does: No answer needed. This is design debate, not a scoring experiment, implementation or publication.
Risks: Independent readers can all be wrong for the same reason. A proposal vote is not accuracy. The old cross-family check agreed on 11 of 12 ratings but matched only 6 and 7 of 12 provisional labels, respectively. No gold standard follows from those labels.

## Five competing designs

1. Single: one reader assesses every judgment factor. Compare individual Haiku, Ember and Luna, plus a stronger single-reader control.
2. Parallel: all three read the same evidence independently and concurrently. Test two-of-three per factor against the prior proposal to withhold on disagreement. Distinguish a majority of factors from a vote on the final level.
3. Adaptive: two independent readers run together, then a blind third only on disagreement. Compare all three starting pairs. State how this differs from a parallel three-way vote, if at all.
4. Specialists: split the work by factor with explicit ownership and a check for interacting factors. Separate role benefit from model choice.
5. Adversarial: independent first judgments, bounded evidence-based challenge on disputes, then a specified final judgment. Preserve original answers. Distinguish this from a blind tiebreaker.

## Shared requirements and evaluation

R-001 Define an executable decision rule in words. Count facts once; model judgment only where needed. Hold factor definitions and mapping to Simple, Medium or Complex fixed across treatments. Include a brief worked counterexample, not a chosen production formula.
R-002 Same eligible evidence at filing and only changed-evidence factors at claim. One verified filing record and one current revision. Exclude old ratings, routes, hours and future evidence. Preserve the unresolved failure if a comment fails after creation. No launch, approval, sizing or move of package authority.
R-003 Check answer coverage, evidence support, conflicts between factors, shared errors, missing inputs, unavailable or duplicate models, abstention, unresolved ties and severe underestimates. State the conditions for withholding a result. Identify changes to the prior no-majority policy as experimental only.
R-004 Show best and worst call counts and sequential waits, time to a usable result, token work and maintainability. Distinguish the panel selecting models from checking their actual identity and delivery. Name controls for bias, secrecy and reviewer independence. Cite specific local support or label assumptions.
R-005 Fair paired comparison: same cases, script-only and strong single controls, repeat on development cases, measure accuracy, corrections versus regressions, severe misses, stability, missing ratings, latency and resource use. Separate effects of adding readers, changing who reads, and combining answers. Say what would make your approach lose.
R-006 Reference ratings: two independent blind human raters. Independent, verified completed work per scope, no answer leakage. Freeze rules, scorers, cases and group split before scored calls. Choose one candidate on development evidence only. One untouched confirmation requires at least 80% exact separately at filing and claim. Fixed totals; missing predictions miss. Preserve safeguards and no automatic reruns. No evidence, no claim of success.

## Inputs and output

Use [the architecture proposal](architecture.md) for constraints and [the earlier rescore](https://github.com/IronbellyOrg/IronClaude/blob/9c9f8ebc69eb9dffc1ffa3231d1542e3c3313fd9/docs/reference/complexity-rescore-evidence.md#L203-L221) for context. This public brief omits private source references and rater names. Use the original scoring report for document scores; do not rescore from this edited brief.

Each variant: a concise Markdown design under a clear title. Include mechanism, boundary cases, comparison test, costs and reversal conditions. Tie the six requirement IDs to substance. Cite sources by section/line; distinguish facts, hypotheses and examples. The final synthesis should lead with a minimal test plan, dissent, unresolved safety constraints and what evidence would change the recommendation. Keep evaluation candidates separate from deployment decisions.
