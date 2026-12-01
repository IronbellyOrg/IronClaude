# Base Selection

Scoring note (honest limits): the quantitative metrics below were estimated by the orchestrator from reading the three variants, not computed by a script, and the 30-criterion rubric was applied once (not twice in reverse order). The position-bias dual pass was replaced by the fact that all three advocates scored each other's variants in both rounds, and the debate scoring matrix (see `debate-transcript.md`) agrees with the totals here.

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 | V2 | V3 |
|---|---|---|---|---|
| Requirement coverage (4 seed success criteria) | 0.30 | 1.00 | 1.00 | 1.00 |
| Internal consistency | 0.25 | 0.95 (R-2 vs E-1 precedence, conceded) | 0.97 | 0.97 |
| Specificity ratio | 0.15 | 0.92 | 0.88 | 0.90 |
| Dependency completeness | 0.15 | 0.95 | 0.93 | 0.93 |
| Section coverage | 0.15 | 1.00 | 1.00 | 0.92 |
| **quant_score** | | **0.968** | **0.964** | **0.955** |

## Qualitative Scoring (50% weight)

Criteria met out of 30, with the main evidence:

| Dimension (5 each) | V1 | V2 | V3 | Note |
|---|---|---|---|---|
| Completeness | 5 | 4 | 4 | V1 fixes R13, R18, FU-6 twin; V2 omitted them (conceded) |
| Correctness | 4 | 4 | 4 | V1 precedence bug; V2 retry count 13; V3 first-test-claim reading right |
| Structure | 4 | 4 | 4 | |
| Clarity | 4 | 4 | 4 | |
| Risk coverage | 5 | 4 | 5 | V3 per-session rows; V1 R19 |
| Invariant and edge-case coverage | 4 | 3 | 4 | Floor (at least 1 of 5) met by all |
| **qual_score** | **26/30 = 0.867** | **23/30 = 0.767** | **25/30 = 0.833** | |

## Position-Bias Mitigation

Not run as two reversed passes. Substitute: three independent advocates each judged all three variants (Round 1 and Round 2); no advocate's own variant won every point (V1 conceded M3 and R-11; V2 conceded record fields; V3 conceded the warning).

## Combined Scoring

| Variant | 0.5 x quant | 0.5 x qual | Final |
|---|---|---|---|
| V1 (opus architect) | 0.484 | 0.434 | **0.918** |
| V3 (haiku qa) | 0.478 | 0.417 | 0.894 |
| V2 (sonnet refactorer) | 0.482 | 0.384 | 0.866 |

Margin V1 over V3: 2.4%, under 5%, so the tiebreaker applies. Level 1 (diff points won in the debate): V1 won C-001 (shared), C-003 frame, C-005, C-008, X-003; V3 won C-004, X-001, X-002; V2 won S-002. V1 wins. Tiebreaker applied: yes (level 1).

## Selected Base: Variant 1 (opus:architect)

- Rationale: most complete requirement set and the only variant that found every dependent runbook claim.
- Strengths to preserve: verified-facts table, option table for block/flag/drop, requirements R-5 to R-10 (runbook text, R19, FU-6 twin, R13/R18), extension seams S-1 to S-3.
- Strengths to incorporate from non-base variants: V3 record fields and per-session rows, T-12 to T-15 manual checks, the rule that absence never proves `default`, the hand-launch-is-not-a-poll label; V2 delivery default (#823 fold), acceptance home `issue-pipeline-fu1.md`, retry argv 14, line-627 reading.
- To remove from the base: R-11 gate (withdrawn), M3 environment read and R-4 (withdrawn), the old `unknown` verdict (replaced by `conflict` and `unobserved`).
