# Base selection (engine vs skill)

Inputs: `scoring-pass1.md` (order V1, V2; quantitative and qualitative) and `scoring-pass2.md` (order V2, V1; qualitative), by two sonnet-alias scorers that did not see each other. V1 = paper arguing Decide inside the engine (`variant-1-sonnet-architect.md`); V2 = paper arguing a skill that integrates the engine (`variant-2-sonnet-backend.md`).

## Quantitative (pass 1)
| | V1 | V2 |
|---|---|---|
| quant | 0.955 | 0.983 |

## Qualitative, reconciled
Pass 1: V1 24, V2 24. Pass 2: V1 23, V2 24. One disagreement (V1, clarity criterion 4, terms defined on first use): pass 2 NOT MET (no terms paragraph; "Decide", "lens", D11 used before explained), pass 1 MET while its own notes record the same undefined-terms gap. Reconciled by the evidence: NOT MET. Final: V1 23/30 = 0.767, V2 24/30 = 0.800. Invariants floor: both 4 of 5, both eligible. Shared misses: no out-of-scope statement; no likelihood and impact on risks; no 0, 1, 40 decision boundary; both about 2,950 words against the 2,500 cap; both state the reuse counts as 14 while summing to 15 (the source file caused this: 2 + 5 + 1 + 7, with the identity record counted twice; the audit's true split is 2 + 4 + 1 + 7 = 14); both wrongly say a CLI cannot launch agents; V1 wrongly says spec review runs on the engine; V2 wrongly says skill scripts need a matching package version.

## Combined (0.5 quant + 0.5 qual)
V2 0.892, V1 0.861. Gap 0.031, inside the 5% tiebreak band.

## Tiebreaker
Level 1, debate performance (votes won across the 36 voted rows in Round 1): V2 17, V1 6 (the rest went to a synthesis, 49 votes). V2 wins. Level 2 (correctness criteria met): tie.

## Selected base: V2 (skill that integrates the engine)
Honest limits: the margin is small and the debate itself ended in a synthesis (convergence 1.00 on 36 voted rows, 16 of 16 assumptions); the merged recommendation takes V2's first slice and V1's end state. Strengths to preserve from V2: the contract-first interface, the register of copied engine shapes, the adapter and version guard, the sub-agent and Bash analysis. Strengths to incorporate from V1: the end-state argument (module in the engine, one place for checks), the `decide` subcommand set and exit-code contract, ownership of engine edits under issue 549, the cost-of-divergence argument. Weaknesses of both to repair: terms paragraph, out-of-scope statement, risks with likelihood and impact, 0/1/40 boundaries, the verified false claims.
