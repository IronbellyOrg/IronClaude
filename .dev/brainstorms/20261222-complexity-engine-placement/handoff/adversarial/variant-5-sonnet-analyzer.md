# Variant 5: adversarial challenge, then a specified adjudication

## In plain words

Background: Three readers judge each judgment factor independently. Only disputed factors get one bounded, evidence-only challenge. A named final step then decides or withholds. The test asks whether the challenge adds accuracy beyond a blind tiebreaker. It does not rank models.
What each answer does: No answer needed. This is a design for debate. No model was run.
Risks: Readers can share one error (section 3). A challenge can persuade toward a wrong answer. Agreement is not accuracy: the earlier cross-family check agreed on 11 of 12 bands but matched the provisional labels on 7 and 6 of 12 (`docs/reference/complexity-rescore-evidence.md`, Totals). No gold standard follows from those labels.

## 1. Mechanism and decision rule (R-001)

1. Code counts what can be counted (linked issues, changed files, criteria, named areas) once. Readers receive the counts as facts and never re-judge them.
2. Only factors a count cannot settle go to readers. Factor definitions and the map from factor scores to Simple, Medium or Complex are identical in every study arm.
3. Round 1: Haiku, Ember and Luna judge each such factor independently and concurrently. Each gives a score and a quote from the eligible evidence. Answers are sealed and never edited.
4. Code marks a factor disputed when two scores differ or a quote fails the check that it appears in the named source. Undisputed, quote-valid factors close.
5. Round 2, one only: each reader on a disputed factor sees the other answers (anonymous, random order, with quotes) and the same evidence. It may hold or revise, citing a quote from that evidence. No new evidence. A revision is a new row beside the original.
6. Adjudication: a fourth, stronger reader sees the evidence and both rounds. It must pick one cited position or answer "neither". Code verifies its quote.
7. "Neither", a failed quote or an abstention leaves the factor unsettled. Any unsettled factor means no level. Otherwise code applies the fixed mapping.

Difference from design 3 (adaptive): a blind tiebreaker sees only the evidence, so it cannot be anchored and cannot test anyone's claim. The adjudicator sees the arguments, can reject a false quote, and can be anchored. That trade is what section 5 measures. Difference from design 2 (parallel): answers are checked against quotes, not counted.

Counterexample (illustration, not data): reader A scores Breadth 3 and Unknowns 1; reader B scores Breadth 1 and Unknowns 3. Both sum to 4, so a vote on the final level shows agreement and hides two disputes. Per-factor handling opens both.

## 2. Evidence boundaries (R-002)

At filing, every reader gets the same eligible evidence: one independently verified filing record and one current revision. At claim, only factors whose evidence changed enter round 1; the rest carry over. Excluded from every reader: old ratings, routes, hours, planning size, future evidence and other raters' labels. If a comment fails after the issue is created, preserve that failure as unresolved and mark the assessment incomplete; never discard it (placement paper, "Filing"). The engine returns ratings and gaps only. It does not launch, approve, size or move package authority.

## 3. Boundary cases and withholding (R-003)

Checks, each by code:
- Coverage: exactly one row per reader per assigned factor. Duplicates are detected before collapsing.
- Evidence support: the quote is located in the stated source and not negated ("do not publish"). The 12-200 character limit of `src/superclaude/cli/review/findings.py` must be disclosed if adapted.
- Factor conflicts: Size low with Breadth high goes to a human, never averaged.
- Shared errors: unanimity skips no check. Three matching answers with one failed quote are withheld.
- Duplicate or unavailable models: `environments.anthropic-only.stand_ins` in `src/superclaude/cli/review/data/review-tiers.default.json` maps tier4 to Haiku alone, so three readers there would be one model. Withhold any independence claim.
- Severe underestimate: a final score a full level below a quote-valid first answer, unrebutted, is withheld.

Withhold the level on a missing or duplicate row, an invalid decisive quote, "neither", abstention, an unresolved tie, fewer than three distinct served models or unknown identity. The prior policy withholds on any disagreement. Letting a verified challenge close a dispute changes that policy and is experimental only.

## 4. Costs and proof of what ran (R-004)

| | Calls | Sequential waits |
|---|---|---|
| Best (no dispute) | 3 | 1 |
| Worst | 3 + 3 + 1 = 7 | 3 |

Time to a usable result is one wait at best and three at worst. Round 2 sends quotes and disputed factors only (hypothesis); the adjudicator reads once. Cost is one extra record format for challenge and adjudication, but no new model class.

Selecting a model through `src/superclaude/cli/review/panel.py` is not proof of delivery. The gateway note in the tiers file says named requests are not pins and silent failover is accepted. It also says eval scoring stops as INVALID for unserved, substituted or unknown identity. Each call therefore records requested and observed served identity, with per-call evidence as in `src/superclaude/cli/review/decide/eval/evidence.py`. Whether that file covers this route is an assumption.

Controls: random order and anonymous positions (bias); private answers outside readers' reach, with a planted-file denial test not yet demonstrated (secrecy); no cross-visibility in round 1 and model family recorded per call (independence).

## 5. Comparison test (R-005)

Paired, same cases, on development cases only, repeated. Arms: script-only; a strong single control; Haiku, Ember and Luna singles; parallel; adaptive from each pair; specialists; adversarial; and a blind-tiebreaker arm on identical disputes. Measure exact accuracy, corrections versus regressions, severe misses, repeat stability, missing ratings, latency, calls and tokens.

Separate the effects: adding readers is one model read three times against three models; changing who reads is a model swap at equal count; combining is replaying recorded round-1 answers through each combiner with no new calls. The challenge effect is adversarial against the blind tiebreaker on the same disputes, plus the anchoring rate (correct answers flipped to wrong).

This design loses if it does not beat the strong single control at comparable cost, regressions match or exceed corrections, anchoring beats the blind tiebreaker's error, severe misses do not fall, or too many results are withheld to use.

## 6. Reference ratings and confirmation (R-006)

Two independent blind human raters rate verified completed work, separately per scope (filing, claim), with no leakage of any model answer. Freeze rules, scorers, cases and group split (related issues together) before scored calls. Choose one candidate on development evidence only. One untouched confirmation needs at least 80% exact, separately at filing and at claim, never pooled. Totals are fixed; missing or withheld predictions are misses; no automatic reruns; safeguards stay. No evidence, no claim of success.
