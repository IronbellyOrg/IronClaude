# Base Selection

## Quantitative Scoring (50% weight)
Computed by `/tmp/adv_quant_949.py` (deterministic; output in `quant-scores.json`). Requirement coverage counts how many of the 18 content points C-001 to C-018 of `diff-analysis.md` the card raised. Internal consistency uses the intra-card contradictions found in the diff analysis (X-006 for V1 only). Specificity ratio, dependency completeness and section coverage come from counting the card text.

| Metric | Weight | V1 | V2 | V3 |
|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 0.5556 (10 of 18) | 0.4444 (8 of 18) | 0.7778 (14 of 18) |
| Internal consistency (IC) | 0.25 | 0.8750 (1 contradiction in 8 claims) | 1.0000 | 1.0000 |
| Specificity ratio (SR) | 0.15 | 1.0000 (115 concrete, 0 vague) | 1.0000 (131, 0) | 1.0000 (227, 0) |
| Dependency completeness (DC) | 0.15 | 1.0000 (10 of 10 refs) | 1.0000 (7 of 7) | 1.0000 (15 of 15) |
| Section coverage (SC) | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| **quant_score** | | **0.8354** | **0.8333** | **0.9333** |

## Qualitative Scoring (50% weight): additive binary rubric
Two independent judge passes (sonnet class): pass 1 evaluated V1, V2, V3; pass 2 evaluated V3, V2, V1. Evidence rule: MET only with a cited quote or checked line, else NOT_MET. Final verdicts (1 = MET) after the disagreement resolution below:

| Criterion | V1 | V2 | V3 | | Criterion | V1 | V2 | V3 |
|---|---|---|---|---|---|---|---|---|
| CO1 requirements covered | 1 | 1 | 1 | | CL1 unambiguous | 1 | 1 | 1 |
| CO2 edge and failure cases | 1 | 1 | 1 | | CL2 concrete | 1 | 1 | 1 |
| CO3 dependencies | 1 | 1 | 1 | | CL3 clear section purpose | 1 | 1 | 1 |
| CO4 completion criteria | 1 | 1 | 1 | | CL4 terms defined | 0 | 0 | 0 |
| CO5 out of scope stated | 1 | 1 | 0 | | CL5 actionable steps | 1 | 1 | 1 |
| CR1 no factual errors | 0 | 1 | 1 | | RK1 3 risks with likelihood and impact | 0 | 0 | 0 |
| CR2 feasible fixes | 1 | 1 | 1 | | RK2 mitigation each | 0 | 1 | 1 |
| CR3 consistent terms | 1 | 1 | 1 | | RK3 failure and recovery | 1 | 1 | 1 |
| CR4 no contradictions | 0 | 1 | 1 | | RK4 external dependency failure | 0 | 1 | 0 |
| CR5 claims supported | 1 | 1 | 1 | | RK5 validation mechanism | 0 | 1 | 1 |
| ST1 to ST5 (five criteria) | 5 | 5 | 5 | | IE1 collection boundaries | 0 | 0 | 0 |
| | | | | | IE2 state across boundaries | 1 | 1 | 1 |
| | | | | | IE3 guard gaps | 1 | 1 | 1 |
| | | | | | IE4 count divergence | 0 | 1 | 0 |
| | | | | | IE5 interaction effects | 1 | 1 | 1 |

| Dimension (5 criteria each) | V1 | V2 | V3 |
|---|---|---|---|
| Completeness | 5 | 5 | 4 |
| Correctness | 3 | 5 | 5 |
| Structure | 5 | 5 | 5 |
| Clarity | 4 | 4 | 4 |
| Risk coverage | 1 | 4 | 3 |
| Invariant and edge-case coverage | 3 | 4 | 3 |
| **Total of 30** | **21** | **27** | **24** |
| **qual_score** | **0.7000** | **0.9000** | **0.8000** |

Key evidence for the Correctness column: V1 fails CR1 because its code line numbers are stale (`approval_record.py:113-117` is lock code, the existing-row refusal is at 240-253; `brief.py:213-215` does not exist, the file has 81 lines; its tasklist line numbers for Task 2 and Task 3 do not match) and fails CR4 because its summary says one Blocking defect while its table grades two (R1-F1, R1-F2). V2 and V3 citations held on a spot check (plan lines 44-49, 58, 63, 71, 205; `cli.py:41-46`).

### Edge case floor check
Invariant and edge-case coverage: V1 3 of 5, V2 4 of 5, V3 3 of 5. All variants meet the 1 of 5 floor; all are eligible as base.

## Position-Bias Mitigation
Pairs where the two passes disagreed, with the final verdict. The re-evaluation was done by the orchestrator reading both passes' evidence, not by a third independent call (limitation recorded).

| Criterion | Variant | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|---|
| CR4 | V1 | 1 | 0 | 0 | V1's summary says "one defect I would grade Blocking" while its table has two Blocking rows (diff X-006) |
| RK1 | V1 | 0 | 1 | 0 | R1 states impact but no likelihood; the criterion needs both for 3 risks |
| RK1 | V3 | 0 | 1 | 0 | only R3-F1 states certainty; fewer than 3 risks with a likelihood |
| RK5 | V2 | 0 | 1 | 1 | V2's recommendation 3 adds a final task for the three repository gates and the observations-test rerun |
| IE1 | V2 | 0 | 1 | 0 | foreign-agent versus plain-tab counting is a count issue, not an empty, single or maximum collection case |

Disagreements found: 5 of 90 pairs. Verdicts changed from at least one pass: 5.

## Combined Scoring
variant_score = 0.50 x quant + 0.50 x qual

| Variant | quant | qual | combined |
|---|---|---|---|
| V1 (analyzer) | 0.8354 | 0.7000 | 0.7677 |
| V2 (qa) | 0.8333 | 0.9000 | 0.8667 |
| V3 (refactorer) | 0.9333 | 0.8000 | 0.8667 |

Top two (V2, V3) are tied at 0.8667, margin 0.0 percent (within the 5 percent tiebreaker band).

### Tiebreaker
- Level 1, debate performance: points won, counted as the card's original grade class matching the settled grade class on the points the card raised. V3 won 11 (C-003, C-004, C-005, C-007, C-010, C-012, C-013, C-014, C-015, C-016, C-018) of the 14 it raised; V2 won 6 (C-001, C-003, C-005, C-006, C-008, C-009) of 8; V1 won 4 (C-001, C-004, C-010, C-017) of 10. V3 has more points won than V2, so Level 1 decides. Tiebreaker applied: yes (level 1).

## Selected Base: Variant 3 (reviewer-3, refactorer card; sonnet-class advocate)
- **Rationale:** broadest correct coverage (14 of 18 points, the highest requirement coverage), correct citations, and 11 points whose grade matched the settled outcome; it ties V2 on combined score.
- **Strengths to preserve:** the full finding set with Medium and Note findings (C-004, C-010, C-012 to C-016), the coverage corrections with INF ids, the concrete recommendations each with a verification step.
- **Strengths to incorporate from non-base cards:** V2: the Task 2 `already`/`blocked` contradiction (C-006), the missing coordinator lifecycle tests (C-008), the missing closing gates (C-009, now confirmed by source.md:278), the validation-vs-instruction distinction for H2/H3. V1: the H2 hash recheck as a Blocking-Missing item (C-001), the fail-safe orphan nonce note (C-011), the test-gap honesty. Probe items: INV-001, INV-002, INV-003, INV-005, INV-006 as Medium, INV-008 widening C-007, INV-012 widening C-008.
