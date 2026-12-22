# Variant 3: Adaptive pair with a blind tiebreaker

## 1. Mechanism (R-001)
Design proposal, not a result. Code counts each countable fact once. Readers judge only what counting cannot settle. Factor definitions and the mapping to Simple, Medium or Complex stay fixed across treatments.

1. Readers A and B, from different model families, read the same cleaned packet concurrently. Each answers every judged factor with a score and a quotation from the packet.
2. Equal answers settle a factor. A split on a factor goes to reader C.
3. C is blind: it gets the packet and only the disputed questions. It never sees A's or B's answers, that a dispute exists, or which reader ran first.
4. Two of three equal settles the factor. Three different answers leave it unsettled.
5. The level comes from the fixed mapping applied to the settled factors. A vote on final levels is never used. Any unsettled factor withholds the level.

Three starting pairs are compared as arms: the pairings of Haiku, Ember and Luna (all in `tier4`, `src/superclaude/cli/review/data/review-tiers.default.json`, line 10), with the remaining model as C.

## 2. How this differs from a parallel vote
Hypothesis, by reasoning: for the same three models and packet, settled values equal a parallel per-factor two-of-three vote, because if A and B agree, C cannot change the majority. So this is not a separate accuracy hypothesis. It differs only in calls, waits and one loss: C's dissent is never recorded when A and B agree. The test verifies equal output first, then compares cost.

## 3. Worked counterexample (R-001)
Illustrative cutoffs, not a production formula: sum 8 or more is Complex, 6 to 7 Medium. Three factors, scores (X, Y, Z): A (3, 3, 0), B (3, 0, 3), C (0, 3, 3). Every reader sums to 6, so a final-level vote gives Medium. Per-factor majority gives (3, 3, 3), sum 9, Complex. The rules disagree on identical answers, so they are separate arms in section 6.

## 4. Evidence, failures and withholding (R-002, R-003)
**Evidence (R-002).** At filing, A and B read one verified filing record and one current revision, with old ratings, routes, hours and later evidence excluded. At claim, the pair re-reads only changed-evidence factors, C only their splits; the rest carry over. A comment failing after creation preserves the unresolved posting failure. No launch, approval, sizing or authority move.

**Checks and withholding (R-003).** Withhold the level when:
- an answer lacks a supporting quotation found in the packet (it counts as missing), or a required answer is missing, duplicated, abstained or from another attempt, and C cannot settle it;
- A and B resolve to the same served model, or a served model differs from the requested one (INVALID, never silently replaced);
- C is unavailable, or all three differ on a factor;
- a counted fact conflicts with a judged factor (twelve areas counted, low breadth judged). This also triggers C; unresolved means withhold. The same guard catches a severe underestimate when A and B agree on the lowest level against a higher counted threshold.

Shared error is undetectable when A and B agree wrongly. The prior policy withholds on any disagreement; calling C instead is an experimental change only.

## 5. Cost and identity (R-004)
| Design | Calls (best / worst) | Sequential waits (best / worst) |
|---|---|---|
| Single | 1 / 1 | 1 / 1 |
| Parallel | 3 / 3 | 1 / 1 |
| This design | 2 / 3 | 1 / 2 |

C is one call for all disputed factors; token work is two to three packet reads. Fact: in `docs/reference/complexity-rescore-evidence.md`, section "Totals for all 12 holdout items", two readers matched on 58 of 84 factor values but on 11 of 12 bands. Hypothesis: a trigger on any factor split fires on most items and removes the saving, while a trigger only when a split could change the level fires far less. Both triggers are test arms.

**Identity.** The panel resolver (`src/superclaude/cli/review/panel.py`, lines 686-701) records requested model, fallback depth and stand-in. That is selection, not proof of delivery. The tiers file says named requests are not pins and failover is silent, so record the served identity per call and reject a mismatch. In the Anthropic-only environment `tier4` resolves every seat to one model, a duplicate that fails the check. Controls: separate contexts, shuffled A/B order, C never told of the split.

## 6. Comparison test and loss conditions (R-005)
Paired, same development cases, repeated for stability. Arms: script-only counts, a strong single reader, each single reader, three adaptive pairs. Offline replay of stored answers separates the effects:
- adding readers: single versus pair plus C;
- changing who reads: the three pairs;
- combining answers: per-factor majority, final-level vote and the prior withhold-on-disagreement, on identical stored answers.

Measure exact accuracy, corrections versus regressions, severe misses, run-to-run stability, missing ratings, withheld share, latency and tokens.

**This design loses if:** C's corrections minus regressions are not above zero; the pair agreeing wrongly (shared error) accounts for most misses; the strong single reader matches it within noise; or the withheld share makes results unusable.

## 7. Reference ratings (R-006)
Two independent blind human raters score verified completed work per scope, with no answer leakage. Old labels are no gold standard: the earlier cross-family check matched them on only 6 and 7 of 12. Freeze rules, scorers, cases and the group split before any scored call. Choose one candidate on development evidence only. One untouched confirmation needs at least 80% exact, separately at filing and claim, against fixed totals. Missing predictions are misses; no automatic reruns; without this evidence, no claim of success.

## 8. Reversal conditions
Switch to a plain parallel vote if the any-split trigger fires on most items (cost then equals parallel and C's dissent is lost, section 2). Fall back to a single reader if section 6's loss conditions hold.
