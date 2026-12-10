# Base selection (Step 3): identity file

Scored by the orchestrating session after the debate. Limits stated plainly: one scorer (this session), so the two position-bias passes (input order, then reverse order) were run by me twice on the quantitative layer only; the qualitative rubric was grouped into the six dimensions below with a one-line reason, not 30 separate evidence records. Treat the margin as indicative.

## Quantitative layer (weight 0.50)

| Metric (weight) | V1 architect | V2 analyzer | V3 backend | Basis |
|---|---|---|---|---|
| Requirement coverage (0.30): the 5 decisions plus left-out list plus open questions, 7 items | 1.00 | 1.00 | 1.00 | each has all 7 sections |
| Internal consistency (0.25) | 0.93 | 0.97 | 0.94 | V1 claims the two hooks read the file, which the code rules out (`launch-level-guard.sh:506-507`, `launch-level-pre-push.sh:12-13`); V3 says a default "brings typed names back" (K-2, wrong for the repo default) and uses 97 uncorrected rows; V2 corrects its own census |
| Specificity (0.15) | 0.90 | 0.88 | 0.92 | counts of file:line facts vs prose |
| Dependency completeness (0.15) | 0.95 | 0.95 | 0.95 | internal references resolve in all three |
| Section coverage (0.15), max 8 sections (V2 has the extra "what breaks") | 0.875 | 1.00 | 0.875 | |
| **quant** | **0.941** | **0.967** | **0.947** | |

Reverse-order pass (V3, V2, V1) gave the same numbers: these metrics do not depend on order.

## Qualitative layer (weight 0.50), /30 across six dimensions

| Dimension (5 each) | V1 | V2 | V3 | Reason |
|---|---|---|---|---|
| Completeness | 5 | 5 | 5 | |
| Correctness | 3 | 5 | 4 | V1 hook claim and 97 rows; V3 default claim; V2 correct (corrections verified: `issue_watch` GitHub fetch, six census rows) |
| Structure | 5 | 4 | 5 | |
| Clarity | 5 | 5 | 4 | V3 is long and carries a 10-case table |
| Risk coverage | 4 | 4 | 5 | V3 alone has rename rollout, version bump and sha re-pin |
| Invariant and edge cases | 4 | 3 | 5 | V3 floor tests and call-time resolution; V1 rename drill; V2 light shape test. All three clear the floor (at least 1 of 5) |
| **qual** | **25/30 = 0.833** | **26/30 = 0.867** | **28/30 = 0.933** | |

## Combined

V1 0.887, V2 0.917, **V3 0.940**. V3 leads V2 by 2.3 percent, inside the 5 percent tie band, so the tiebreak applies.

## Tiebreak

1. Debate performance, points won in the debate matrix: V2 8 (X-003, K-3, K-4, X-006 workflows, X-007, X-013, X-005 scope, X-002 shared), V3 8 (K-1, X-004 mechanism, S-3, X-008, X-009, X-013, X-007 shared, X-002 shared), V1 3. Tied.
2. Higher correctness count: V2 5 vs V3 4. **V2 wins.**

**Base variant: V2 (sonnet:analyzer, the analyzer lens).** Its Round 2 final positions are also the consensus skeleton. V3 contributes the most unique content to merge in (call-time resolution, version bump with sha re-pin, floor tests, rename rollout, five-case read contract). V1 contributes the stale-row check, the rename drill, and an early fix of `merge-gate.md:5`.

## Eligibility

No variant fell under the edge-case floor. `unaddressed_invariants`: none rated HIGH; the carried open items are in `debate-transcript.md`.
