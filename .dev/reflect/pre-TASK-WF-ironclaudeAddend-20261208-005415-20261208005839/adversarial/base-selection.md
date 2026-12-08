# Base selection (hybrid scoring)

Scoring was done by the orchestrator main session. Recorded deviation: both position-bias passes were run by the same evaluator in opposite orders (no separate agent); the debate's own agreement on grades is the independent check.

## Quantitative Scoring (50% weight)

Computed by `/tmp/ironclaude-reflect2-quant.py` on the two variant files (concrete versus vague indicator counts, INF id coverage, H2 count).

| Metric | Weight | V1 | V2 |
|---|---|---|---|
| Requirement coverage RC (INF ids present / 20) | 0.30 | 1.0000 | 1.0000 |
| Internal consistency IC (1 - contradictions / claims) | 0.25 | 1.0000 | 1.0000 |
| Specificity ratio SR (concrete 234 vs vague 0; concrete 152 vs vague 0) | 0.15 | 1.0000 | 1.0000 |
| Dependency completeness DC (internal references resolved) | 0.15 | 1.0000 | 1.0000 |
| Section coverage SC (H2 count 3 and 3) | 0.15 | 1.0000 | 1.0000 |
| quant_score | | 1.0000 | 1.0000 |

The quantitative layer does not separate the variants; the qualitative layer decides.

## Qualitative Scoring (50% weight) — Additive Binary Rubric (CEV)

| Dimension | Criteria met V1 | Criteria met V2 | Evidence (claim, evidence, verdict) |
|---|---|---|---|
| Completeness (5) | 5 | 4 | V2 has no dependency or ordering analysis (criterion 3 not met): V1 finding 2 names that Task 7 depends only on Task 3 while Task 2 breaks a pin; V2's findings contain no equivalent. All other criteria met by both (20 INF rows each; edge cases in the allow-list and scan findings; success criteria stated; out-of-scope stated). |
| Correctness (5) | 5 | 4 | V2 gives no feasible repair for its blockers (criterion 2 not met); V1 finding 1 names two (lengthen the entry at test_implement_severity_static.py:326 or reword the sentence). Both are consistent, cite live lines (confirmed by both calibrators), and support claims with evidence. |
| Structure (5) | 5 | 5 | Both follow the required table, coverage, verdict, confidence shape. |
| Clarity (5) | 4 | 3 | Neither defines S14, WC-3 or INF on first use (criterion 4 not met by either). V2 gives no actionable next step (criterion 5 not met); V1 does for findings 1, 4. |
| Risk Coverage (5) | 4 | 2 | V2 offers no mitigation per risk (2), no recovery path (3) and no detection mechanism (5). V1 has mitigations and recovery notes (finding 2 "recoverable") but not a monitoring mechanism for every risk (criterion 5 not met). |
| Invariant & Edge Case Coverage (5) | 5 | 4 | V2 misses the count divergence between Task 4's "one entry" and T4.AC3's "two entries" (criterion 4; the calibrator and V1 both caught it). Both cover collection boundaries (one-entry-per-line rule), state across components, guard gaps (scan negator) and interaction effects. |
| Total | 28/30 | 22/30 | |

qual_score: V1 0.9333, V2 0.7333.

Position-bias pass 2 (reverse order, V2 then V1): every criterion verdict was reproduced; no disagreement, so no re-evaluation was needed (disagreements found 0, verdicts changed 0).

Edge-case floor: V1 5/5, V2 4/5; both eligible (floor is 1/5).

## Combined Scoring

| Variant | 0.50 x quant | 0.50 x qual | Final |
|---|---|---|---|
| V1 | 0.5000 | 0.4667 | 0.9667 |
| V2 | 0.5000 | 0.3667 | 0.8667 |

Margin 10.0 percentage points, above the 5% tiebreaker threshold: no tiebreaker applied.

Debate performance as supporting evidence: after round 2 the advocates agreed on every grade except C-003 (17 of 18 diff points agreed, convergence 0.9444). Points won: V2's advocate conceded C-001 shared, C-004 and C-003's per-task part; V1's advocate conceded C-002, C-004 as found-by-V2 and the INF-020 finding.

## Selected Base: Variant 1 (opus class, analyzer reviewer card)

Selection rationale: higher qualitative score (28/30 against 22/30) with concrete repairs and verified line numbers; its seven findings were all confirmed by the calibrator and by the main session's own reads of the test files.

Strengths to preserve: the allow-list repair options, the Medium findings 2 to 5 (the pin gap, wording mismatch, S14 reach, two recorders), the checked-without-defect list.

Strengths to incorporate from Variant 2: C-002 (relay scan fails on Task 4's sentence, Blocking), C-003 (combined review scope missing from the plan, Blocking (Missing), narrowed), C-004 (final-state log ordering, Medium after the debate), the matrix-sampling Note, and the remark that the coverage "INF-018 partial".
