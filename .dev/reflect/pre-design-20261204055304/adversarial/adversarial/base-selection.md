# Base Selection

Method note: the quantitative metrics below were computed by the orchestrator from the text of the two cards (no requirement IDs exist, so requirement coverage uses section-level topic matching). The qualitative rubric was scored by the orchestrator in two passes, forward then reverse order, inside one session. The reverse pass is not an independent agent; it is recorded as a limit, and it found no disagreement with the forward pass.

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 | Variant 2 |
|---|---|---|---|
| Requirement coverage (topics: 7 source items, acceptance checks, test pins, ordering, comment accuracy, test strength, risks) | 0.30 | 0.43 (3 of 7) | 0.86 (6 of 7) |
| Internal consistency | 0.25 | 1.00 | 1.00 |
| Specificity ratio (about 12 concrete and 3 vague, against about 45 and 2) | 0.15 | 0.80 | 0.96 |
| Dependency completeness (internal references resolved) | 0.15 | 1.00 | 1.00 |
| Section coverage (H2 sections: 3 and 2) | 0.15 | 1.00 | 0.67 |
| **quant_score** | | **0.799** | **0.903** |

## Qualitative Scoring (50% weight): additive binary rubric

Each cell is MET (1) or NOT MET (0). Evidence for every MET is a line of the variant (variant-1-original.md or variant-2-original.md).

| Dimension | Criterion | V1 | V2 |
|---|---|---|---|
| Completeness | 1 covers all explicit source items | 1 (:23-27) | 1 (:7) |
| | 2 edge cases and failure scenarios | 0 | 1 (F3, F9) |
| | 3 dependencies and prerequisites | 0 | 1 (F3) |
| | 4 success and completion criteria | 0 | 1 (FAIL rationale, grades) |
| | 5 out of scope stated | 1 (:36) | 1 (read-only, last line) |
| Correctness | 1 no factual error | 0 ("independently checked ... guarantee checks", :33; PASS) | 1 |
| | 2 feasible technical approach | 1 | 1 |
| | 3 terminology consistent | 1 | 1 |
| | 4 no internal contradiction | 1 | 1 |
| | 5 claims supported by evidence | 0 (Notes :33-35 uncited) | 1 (file:line on every finding) |
| Structure | 1 logical order | 1 | 1 |
| | 2 consistent hierarchy | 1 | 1 |
| | 3 separation of concerns | 1 | 1 |
| | 4 navigation aids | 0 | 1 (finding ids F1 to F9) |
| | 5 artifact-type conventions | 1 | 1 |
| Clarity | 1 unambiguous | 1 | 1 |
| | 2 concrete | 0 | 1 |
| | 3 section purpose | 1 | 1 |
| | 4 terms defined | 1 | 1 |
| | 5 actionable next steps | 0 | 1 (Fix lines) |
| Risk coverage | 1 at least 3 risks with impact | 0 | 1 (F1, F3, F9) |
| | 2 mitigation for each | 0 | 1 |
| | 3 failure modes and recovery | 0 | 0 |
| | 4 external dependencies | 0 | 1 (F8) |
| | 5 monitoring or validation | 0 | 0 |
| Invariant and edge cases | 1 collection boundaries | 0 | 0 |
| | 2 state interactions across components | 0 | 1 (F9) |
| | 3 guard-condition gaps | 1 (:34) | 1 (F2) |
| | 4 count divergence | 0 | 1 (F1: `replace(..., 1)`) |
| | 5 interaction effects | 0 | 1 (F8) |
| **Subtotals** | | 2, 3, 4, 3, 0, 1 = **13** | 5, 5, 5, 5, 3, 4 = **27** |
| **qual_score** | | **0.433** | **0.900** |

## Position-Bias Mitigation

Pass 1 (V1, V2) and pass 2 (V2, V1) gave the same verdict on all 60 criterion-variant pairs; disagreements found: 0; verdicts changed: 0. Limit: both passes are the orchestrator's own, so this check does not remove a bias the orchestrator itself carries.

## Edge Case Floor Check

Variant 1: 1 of 5 (meets the floor, eligible). Variant 2: 4 of 5 (eligible).

## Combined Scoring

| Variant | 0.50 x quant | 0.50 x qual | variant_score |
|---|---|---|---|
| Variant 1 | 0.400 | 0.217 | 0.616 |
| Variant 2 | 0.452 | 0.450 | 0.901 |

Margin: 0.285 (28.5%), far above the 5% tiebreaker window; no tiebreaker applied. Debate points won (Step 2): Variant 2 on S-001, C-001, C-002, C-003, C-005, C-006, X-001 and X-002; Variant 1 on C-004.

## Selected Base: Variant 2 (qa card, opus class)

- Selection rationale: it is the only card that found a defect the plan's acceptance checks rest on (F1), it cites file:line for every finding, and both advocates conceded F1.
- Strengths to preserve: graded findings table with fixes (F1 to F3), the found-sound list, citations.
- Strengths to incorporate from Variant 1: the seven-item adherence mapping (variant-1-original.md:23-27), the static-review scope statement (:36), the check that the invalid `--repo` value fails `_REPO` (:34).
- Changes from the debate that neither variant held: N1 (Blocking), N2 (Medium) from the Round 2 Variant 2 advocate, and INV-001 to INV-003 from the invariant probe.
