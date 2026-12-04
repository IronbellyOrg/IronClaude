# Base Selection

## Quantitative Scoring (50% weight)

Hand-computed; counts are estimates, not tool output. Requirement set for RC = the five plan tasks.

| Metric | Weight | Variant 1 | Variant 2 |
|--------|--------|-----------|-----------|
| Requirement coverage (RC) | 0.30 | 1.00 (Adherence summary covers REQ-001..REQ-011 and Tasks 1 to 5) | 1.00 (all Tasks 1 to 5 examined) |
| Internal consistency (IC) | 0.25 | 0.67 (grade Blocking against Severity MEDIUM on two of three findings) | 0.92 (its sound section claims the removal searches pass, which Variant 2's own advocate withdrew; 1 contradiction over about 12 claims) |
| Specificity ratio (SR) | 0.15 | 0.97 (estimate) | 0.97 (estimate) |
| Dependency completeness (DC) | 0.15 | 1.00 | 0.95 (R2-03 cites a coverage matrix that is not in the plan) |
| Section coverage (SC) | 0.15 | 1.00 | 1.00 |
| **quant_score** | | **0.912** | **0.967** |

## Qualitative Scoring (50% weight): additive binary rubric

Two independent passes (sonnet class, different from both advocates' classes), CEV evidence. Pass 1 order V1, V2; pass 2 order V2, V1.

| Dimension | V1 pass 1 | V1 pass 2 | V2 pass 1 | V2 pass 2 | V1 final | V2 final |
|-----------|-----------|-----------|-----------|-----------|----------|----------|
| Completeness (5) | 5 | 5 | 5 | 5 | 5 | 5 |
| Correctness (5) | 4 | 5 | 5 | 4 | 4 | 4 |
| Structure (5) | 5 | 5 | 5 | 5 | 5 | 5 |
| Clarity (5) | 4 | 4 | 4 | 4 | 4 | 4 |
| Risk coverage (5) | 2 | 2 | 4 | 2 | 2 | 3 |
| Invariant and edge-case (5) | 4 | 4 | 5 | 5 | 4 | 5 |
| **Total (30)** | **24** | **25** | **28** | **25** | **24** | **26** |

### Edge Case Floor Check
Both variants score at least 1 of 5 on invariant and edge-case coverage (4 and 5). Both eligible.

## Position-Bias Mitigation

| Item | Result |
|------|--------|
| Disagreements found | Variant 1 K4 (internal contradictions: pass 1 NOT MET, pass 2 MET); Variant 2 K1, R1, R4 (pass 1 MET, pass 2 NOT MET) |
| Resolution (orchestrator, against the debate) | V1 K4 NOT MET (the grade and severity columns clash, conceded in Round 2 as X-003). V2 K1 NOT MET (its sound section's claim that the searches pass was withdrawn). V2 R1 NOT MET (neither card states probabilities). V2 R4 MET (R2-02 concerns merge-order dependence between pull requests) |
| Verdicts changed | 4 (V1 K4 to 0; V2 K1 to 0, R1 to 0, R4 stays 1) |
| Final totals | Variant 1 = 24, Variant 2 = 26 (pass 1 total 28, minus K1 and R1) |

The final columns are the resolved scores: Variant 1 keeps its pass-1 subtotals (K4 not met); Variant 2 is its pass-1 result minus K1 and R1 (Correctness 4, Risk coverage 3), which is 26.

qual_score: Variant 1 = 24/30 = 0.800; Variant 2 = 26/30 = 0.867.

## Combined Scoring

| Variant | 0.50 x quant | 0.50 x qual | Final |
|---------|--------------|-------------|-------|
| Variant 1 | 0.456 | 0.400 | 0.856 |
| Variant 2 | 0.484 | 0.433 | 0.917 |

Margin 6.1 percentage points; above the 5% tiebreaker band, no tiebreaker applied.

## Selected Base: Variant 2 (reviewer-2-card.md, qa persona, opus class)

**Rationale.** Higher on quant and qual; checks every first-review finding; adds four valid lower findings. Variant 1 supplied the two wording findings that Variant 2 had missed (template scope, retire-data guard).

**Strengths to incorporate from Variant 1.** R1-02 and R1-03 as findings (graded Medium after the debate), the deviation-class label, the corrected structure of one table.

**Final grades decided in the debate.** R1-01 and R2-01 Blocking (Missing); R1-02 Medium (Variant 1 dissents); R1-03 Medium (widened by the probe to the analysis and modularization templates); R2-02, R2-03 Note; R2-04 Medium; R2-05, R2-06, R2-07 Note; X-003 Note (not a plan finding).
