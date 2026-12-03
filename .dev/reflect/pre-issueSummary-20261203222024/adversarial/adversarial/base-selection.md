# Base Selection Report

Scope note (honest limits): the orchestrator scored both variants in ONE pass. The position-bias dual pass (reverse-order second evaluation) was not run, and the 30 criteria are reported as dimension subtotals with one evidence line each, not as 60 separate CEV rows. `fallback_mode: true` is recorded in the return contract for this reason. The margin below (7.9 points) is larger than the 5-point tiebreaker band, so no tiebreaker was needed.

## Quantitative Scoring (50% weight)

"Source requirements" for a reviewer card are the four parts its brief required: Findings table, Verdict, Checked, Self-reported confidence.

| Metric | Weight | Variant A (reviewer-1, opus:analyzer) | Variant B (reviewer-2, haiku:qa) |
|--------|--------|---------------------------------------|----------------------------------|
| requirement_coverage | 0.30 | 0.75 (3 of 4: the confidence line did not arrive; the card carries a header note saying so) | 1.00 (4 of 4) |
| internal_consistency | 0.25 | 1.00 (no self-contradiction found) | 0.90 (its Blocking grade is contradicted by plan line 50, which its own Checked part says it read) |
| specificity_ratio | 0.15 | 0.95 (line-numbered pins, exact helper names) | 0.90 (fewer line numbers in Checked) |
| dependency_completeness | 0.15 | 1.00 (all cited lines resolve) | 1.00 |
| section_coverage | 0.15 | 1.00 (4 of 4 H2 sections) | 1.00 |
| **quant_score** | | **0.9175** | **0.9600** |

## Qualitative Scoring (50% weight)

| Dimension | Variant A | Evidence | Variant B | Evidence |
|-----------|-----------|----------|-----------|----------|
| Completeness (5) | 4/5 | Maps every source requirement to a task; seven pins checked; no stated "nothing executed" | 3/5 | Matrix audit present, nothing executed stated; misses F1/F2-type findings; thin Checked |
| Correctness (5) | 5/5 | F1 Medium and F2 Note survive both advocates and the fault-finder | 3/5 | QA-1 is real, but Blocking was withdrawn by its own advocate (round 2) |
| Structure (5) | 4/5 | Required parts in order; header note adds a non-required line | 5/5 | Exact required parts in order |
| Clarity (5) | 4/5 | Long F1 cell, otherwise clear | 5/5 | Short, direct |
| Risk Coverage (5) | 3/5 | F1 names the post-merge interaction; misses the exit-1 overlap (INV-003) and "once" (INV-001) | 1/5 | One finding, no risk from the new sentence |
| Invariant & Edge Case Coverage (5) | 4/5 | Checks each pin against the new text; scratch-copy mechanism | 1/5 | One scope conflict only |
| **qual_score** | **24/30 = 0.800** | | **18/30 = 0.600** | |

Edge Case Floor Check: both variants score at least 1/5 on Invariant & Edge Case Coverage, so both are eligible as base.

## Position-Bias Mitigation

Not run (see scope note). Disagreements re-evaluated: 0. Final verdicts changed: 0.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| A (opus:analyzer, reviewer-1) | 0.4588 | 0.4000 | **0.8588** | not needed |
| B (haiku:qa, reviewer-2) | 0.4800 | 0.3000 | **0.7800** | not needed |

**Margin**: 7.9 percentage points (above the 5-point threshold)
**Tiebreaker applied**: No (for information: diff points won, A 6, B 3, 2 unresolved, 2 shared-assumption points qualified)

## Selected Base: Variant A (opus:analyzer, reviewer-1)

### Selection Rationale
A scores higher on the qualitative layer (24/30 against 18/30), driven by correctness (its two findings survived both rounds and the fault-finder; B's only finding lost its Blocking grade) and by risk and edge-case coverage. B scores higher on the quantitative layer (0.96 against 0.9175) because its card is complete, while A's card lost its confidence line to truncation. The combined score favours A.

### Strengths to Preserve from Base
1. F1 (new stop vs post-merge finish hand-back, `WORKER-CONTRACT.md:449`), graded Medium after both rounds.
2. F2 (how to run the scratch-copy check, `_patched_copy` at `test_worker_contract.py:4391`), graded Note.
3. The seven individually checked pin tests, each with a line range.

### Strengths to Incorporate from Non-Base Variants
1. From Variant B: QA-1, the Constraints line 20 versus Task 2 conflict, re-graded Medium as both advocates agreed. It is a real defect that A missed.
2. From Variant B: the explicit coverage-matrix audit (C-005) and the "nothing executed" limit (C-007).
3. From the fault-finder (not a variant, but a debate output): INV-001 (undefined "once"), INV-002 (post-merge closed issue; MEDIUM), INV-003 (exit 1 for both a refused read and not ok), INV-004 (assignee other also covers unassigned).
