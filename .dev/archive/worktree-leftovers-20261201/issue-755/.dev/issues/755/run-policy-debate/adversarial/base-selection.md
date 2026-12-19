# Base Selection

Scoring was done by the orchestrator in one context (not by independent judges). The reverse-order pass was a second read of the variants in order V2, V1 by the same reader, so it is not independent and the position-bias check is weak. Scores are estimates grounded in the two papers and the Round 2 files; treat differences under 5 points as noise (the tiebreaker rule below handles that).

## Convergence state (before scoring)

- Diff points: 18 (S 2, C 7, X 3, A 6). Agreed after Round 2: 15 of 18 = 83% (threshold 80%). Split: S-002, C-005, X-002.
- Taxonomy coverage: L1 (S-001, S-002), L2 (C-001 to C-007), L3 (X-001 to X-003, A-001 to A-006) all covered.
- Invariant probe gate: BLOCKED. 6 HIGH-severity UNADDRESSED items: INV-001, INV-003, INV-007, INV-008, INV-022, INV-030. Status: BLOCKED_BY_INVARIANTS. `--depth standard` has no Round 3, so these go forward as required amendments and as `unaddressed_invariants` in the return contract.

## Quantitative scoring (50% weight)

| Metric | Weight | V1 (one Run) | V2 (many Runs, gated) | Basis |
|---|---|---|---|---|
| Requirement coverage | 0.30 | 0.875 | 0.75 | 8 comparison items required by the issue (gains and costs of one Run, gains and losses of many, a mitigation per risk, when a second Run is allowed, naming convention): V1 covers 7, V2 covers 6 |
| Internal consistency | 0.25 | 0.90 | 0.95 | V1 forbids a second Run yet defines a rollover that needs one (V1 lines 5 and 24); V2 has an undefined cap, not a contradiction |
| Specificity ratio | 0.15 | 0.85 | 0.85 | Both cite file:line and mark UNVERIFIED claims |
| Dependency completeness | 0.15 | 1.00 | 1.00 | Internal references resolve in both |
| Section coverage | 0.15 | 1.00 | 1.00 | Same five sections |
| **quant_score** | | **0.915** | **0.890** | |

## Qualitative scoring (50% weight), 30 criteria

| Dimension (5 each) | V1 | V2 | Notes |
|---|---|---|---|
| Completeness | 3 | 3 | Neither states success criteria or out of scope |
| Correctness | 3 | 3 | V1 overstates "removes the class of failure" and has the rollover tension; V2's central mitigation needs an untested second binding |
| Structure | 4 | 4 | No navigation aids in either |
| Clarity | 5 | 4 | V2's "small fixed number" is not testable |
| Risk coverage | 3 | 4 | Neither gives probabilities; V2 has a monitoring mechanism (stray-Run detector) |
| Invariant and edge case | 3 | 4 | V2 names a cap, guards and preconditions; neither covers empty collections |
| **Total** | **21 / 30** | **22 / 30** | |

qual_score: V1 0.700, V2 0.733. Edge case floor (at least 1 of 5): both pass.

## Combined

- V1 = 0.5 x 0.915 + 0.5 x 0.700 = 0.8075
- V2 = 0.5 x 0.890 + 0.5 x 0.733 = 0.8115
- Margin 0.4%, inside the 5% tiebreaker band.

## Tiebreaker

Level 1, debate performance (diff points won after Round 2): V1 wins C-001, C-002, C-004, C-006, X-001 (5); V2 wins C-007 (1); ties on S-001, C-003, X-003. Split, no winner: S-002, C-005, X-002. V1 wins level 1.

## Selected base: Variant 1 (sonnet:architect), one Run per project

Selection rationale: both advocates ended on the same default (one Run), and V2's own abandon rule makes its cap one unless an untested binding exists. V1 wins the points that decide the safe default (C-001, C-002, C-004, C-006, X-001).

Strengths to preserve from V1: the contract-rule-plus-test approach, the `run-current` first rule, restart by `run-use` never by `run-create`, abandon triggers.

Strengths to incorporate from V2: stray-Run detector with a defined baseline, written preconditions for any second Run, an explicit cap number, the point that closeout and the observer are single-Run today.
