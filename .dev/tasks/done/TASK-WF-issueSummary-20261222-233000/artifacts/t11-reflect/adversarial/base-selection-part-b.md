
## Position-Bias Mitigation

Pass 1 evaluated variant-1-original then variant-2-original; Pass 2 evaluated variant-2-original then variant-1-original. Both passes carried all 30 stable ids for both candidates (checked by the validator). Pass files: `scoring-pass-1.json`, `scoring-pass-2.json`.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final (orchestrator re-evaluation) |
|-----------|---------|--------|--------|-----------|------------------------------------|
| CORR-1 | variant-1-original | NOT MET | MET | DISAGREE | NOT MET: F3 "falls under neither REQ-1 nor REQ-2" is false because "  " is non-empty (spec.md:7); the 13 and 18 line counts are not an error |
| CORR-2 | variant-1-original | MET | NOT MET | DISAGREE | NOT MET: no approach or fix is proposed, same standard as the other card |
| COMP-1 | variant-2-original | NOT MET | MET | DISAGREE | MET: "Both greeting examples have matching tasks and acceptance checks" states a result for REQ-1 and REQ-2 together, plus F1 on spec.md:12 |
| COMP-4 | variant-2-original | NOT MET | MET | DISAGREE | MET: same standard both passes applied to variant-1-original (what was read plus the reason for FAIL) |
| CORR-5 | variant-2-original | MET | NOT MET | DISAGREE | NOT MET: two review-level claims ("coverage matrix", "matching tasks and acceptance checks") have no support inside the card |

Disagreements re-evaluated: 5 (variant-1-original 2, variant-2-original 3). Final verdict equals Pass 1 in 1 case (CORR-1 of variant-1-original) and Pass 2 in 4 cases, so neither pass order dominated. Verdict changes against the Pass 1 total: variant-1-original 1 lower (CORR-2), variant-2-original 1 higher (net of COMP-1 up, COMP-4 up, CORR-5 down).

Orchestrator observations on the evaluators (recorded, not applied, because the protocol takes agreed verdicts as final and the validator rejects overwriting an agreed id):
- variant-2-original CORR-1: both passes said NOT MET because "the coverage matrix captures every requirement-bearing span" matches no matrix in tasklist.md. The matrix does exist in the Tier 1 card (t1-card.md:7-24, which lists REQ-1, REQ-2 and INF-001), so the claim is true, and this NOT MET looks too strict. Sensitivity: flipping it gives variant-2-original one more MET (17 of 30).
- variant-1-original INV-5 (interaction effects) and RISK-4 are generous: the evidence is the third-party-import scenario, which is not two components combining. Sensitivity: removing INV-5 gives variant-1-original 20 of 30.
- Neither change moves the ranking (see Margin).

## Combined Scoring

The combined scores are in the validated block above (do not copy them from here). Combined score = 0.50 x quant_score + 0.50 x qual_score.

**Margin**: about 18.3 points of the 0-1 score (variant-1-original ahead), far above the 5% threshold. With both sensitivity changes above applied against variant-1-original (variant-2-original +1 MET, variant-1-original -1 MET) the margin is still about 15 points.
**Tiebreaker applied**: No. For the record, the debate points won were variant-1-original 6, variant-2-original 5, TIE 4 (debate-transcript.md, Scoring Matrix).
**Edge Case Floor**: both candidates meet the 1/5 floor (see the Edge Case Floor Check in the validated block); the floor was not suspended.

## Selected Base: Variant 1 (variant-1-original, reviewer-1 card, analyzer persona, sonnet class)

### Selection Rationale
- It leads on both layers: the requirement coverage counts (all three of REQ-1, REQ-2 and INF-001 are addressed explicitly, against only INF-001 for the other card) and the qualitative rubric (more Correctness, Clarity and Invariant criteria met; Completeness, Structure and Risk Coverage are level).
- It carries the two findings the debate kept as real extras: F2 (no verifier or test file named, calibration 0.80) and a corrected F4 note (0.60). The other card has only F1.
- The debate confirmed that its weak points (F3 false as worded, F4 overstated, narrow F1 citation, undefined "T1-F1") are fixable by rewording, not by replacing the base.
- Both cards agree on the one blocking finding F1 (calibration 0.85 each), so the base choice does not change the verdict.

### Strengths to Preserve from Base
1. F1 separates what the plan does (Task 1 names `greeting.py`, tasklist.md:7) from what it omits (the package ban), with line cites for REQ-1 and REQ-2 coverage (tasklist.md:10, :17) (C-001, C-002).
2. F2 (no verifier command or test file) as a non-blocking note (C-003, calibration 0.80).
3. The sweep statement "no contradictions between the two files, no unsafe or data-loss steps" (C-006).
4. Correct grade structure: one blocking finding, the rest MINOR with `blocking:false`.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 2, F1 citations: the whole spec.md:12 sentence as the quote and the plan span tasklist.md:5-17 for a claim about both tasks (S-002, won 80%).
2. From Variant 2, provenance disclosure: keep an observed-model line next to the declared model (X-003, U-005).
3. From the debate (not from a variant): the six invariant resolutions INV-001, INV-002, INV-003, INV-005, INV-006, INV-007 (`invariant-probe.md`, Round 2.6): F1 covers both halves of spec.md:12, F1 and F2 cross-reference each other, the grade is stated as a judgment with the Missing prong named, and the reviewers are not counted as independent.

### Weaknesses of the Base to Fix (feeds Step 4)
- F3 is false as worded (X-001, C-004).
- F4 "numbering only" contradicts tasklist.md:14 (X-002).
- F1 plan span covers only Task 1 (S-002).
- F1 "half covered" over-credits the plan (INV-005).
- "Agrees with T1-F1" uses an id the card does not define (INV-001).
