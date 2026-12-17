# Base Selection

## Quantitative Scoring (50% weight)

Computed by hand from the two cards; counts are estimates, not tool output. Requirement set for RC = the seven plan tasks.

| Metric | Weight | Variant 1 | Variant 2 |
|--------|--------|-----------|-----------|
| Requirement coverage (RC): tasks examined / 7 | 0.30 | 1.00 (all 7 named in Adherence summary; 4 as clean) | 1.00 (findings or notes touch Tasks 1 to 7) |
| Internal consistency (IC): 1 - contradictions / claims | 0.25 | 0.67 (grade Blocking vs severity MEDIUM on all findings counted as 1 contradiction over 3 claims; clean summary for Tasks 1 and 7 contradicted by Variant 2 and later retracted) | 1.00 (0 contradictions over 14 claims) |
| Specificity ratio (SR) | 0.15 | 0.97 (estimate) | 0.98 (estimate) |
| Dependency completeness (DC) | 0.15 | 1.00 | 0.95 (R2-12 cites coverage-matrix ids that are not in the plan or spec) |
| Section coverage (SC) | 0.15 | 1.00 (3 H2 sections) | 1.00 (3 H2 sections) |
| **quant_score** | | **0.912** | **0.990** |

## Qualitative Scoring (50% weight): additive binary rubric

Two independent passes (sonnet class, different from both advocates' classes) evaluated the 30 criteria with Claim-Evidence-Verdict. Pass 1 order V1, V2; pass 2 order V2, V1. The passes ran on the first, condensed copy of Variant 1 (see the correction note in `debate-transcript.md`).

| Dimension | Variant 1 | Variant 2 |
|-----------|-----------|-----------|
| Completeness (5) | 3 | 4 |
| Correctness (5) | 5 | 5 |
| Structure (5) | 5 | 5 |
| Clarity (5) | 4 | 4 |
| Risk coverage (5) | 1 | 2 |
| Invariant and edge-case coverage (5) | 4 | 5 |
| **Total (30)** | **22** | **25** |

### Edge Case Floor Check
Both variants score at least 1 of 5 on invariant and edge-case coverage (4 and 5). Both eligible as base.

## Position-Bias Mitigation

| Item | Result |
|------|--------|
| Pass 1 totals | V1 22, V2 26 |
| Pass 2 totals | V1 22, V2 25 |
| Disagreements found | 1 (criterion R1, risks with probability and impact, for Variant 2: MET in pass 1, NOT MET in pass 2) |
| Resolution | Re-read by the orchestrator: the criterion asks for probability and impact; Variant 2 gives only a grade and a tag, so NOT MET. Final Variant 2 = 25 |
| Verdicts changed | 1 |
| Sensitivity to the restored Variant 1 | The restored card has an Adherence summary naming all seven tasks, so criterion C1 (all tasks examined) would likely flip to MET: Variant 1 = 23. The ranking does not change. |

qual_score: Variant 1 = 22/30 = 0.733; Variant 2 = 25/30 = 0.833.

## Combined Scoring

| Variant | 0.50 x quant | 0.50 x qual | Final |
|---------|--------------|-------------|-------|
| Variant 1 | 0.456 | 0.367 | 0.822 |
| Variant 2 | 0.495 | 0.417 | 0.911 |

Margin 8.9 percentage points; above the 5% tiebreaker band, so no tiebreaker applied (for the record, debate points favour Variant 2 as well).

## Selected Base: Variant 2 (reviewer-2-card.md, qa persona, opus class)

**Selection rationale.** Higher on every combined measure; covers all seven tasks; finds the most consequential defects that Variant 1 missed (retire-data timing, Task 1's unachievable check); Variant 1's advocate conceded the coverage gap in both rounds.

**Strengths to preserve.** Table of graded findings with citations and tags; the confirmed-holds and not-checked sections.

**Strengths to incorporate from Variant 1.** (a) Deviation-class label on each finding; (b) per-finding location line; (c) the corrected adherence summary; (d) the additional citation `src/superclaude/agents/rf-team-lead.md:44-78` for the task-order finding.

**Grade changes decided in the debate (both advocates agree).** R2-01 Blocking to Medium; R2-05 stays Blocking (Missing); R2-06 Blocking to Medium; R2-07 Blocking (Decision) to Blocking (Missing); R2-08 Blocking to Medium; R2-09 to R2-12 Medium and Note to Note; R2-10 Medium to Note.

**Findings added after the debate.** NEW-1 and NEW-2 (Round 2, Medium), INV-006 and INV-011 (probe, HIGH, now Blocking (Decision)), INV-012 (folded into the task-order finding).
