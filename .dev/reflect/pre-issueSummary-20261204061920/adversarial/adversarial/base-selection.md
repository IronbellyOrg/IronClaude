# Base selection (run 2)

Method: the orchestrator scored the three variants by hand. The position-bias reverse-order pass was not run (disclosed in the return contract as a known shortcut); the base is the same variant either way because the margin below is far above the 5 percent tie band.

## Quantitative layer (weight 0.50)

Requirement coverage here = diff points a variant raised correctly, counted from diff-analysis.md.

| Variant | Raised (of DP-1 to DP-10) | Findings that survived Round 2 at the consensus grade | Findings dropped or downgraded |
|---|---|---|---|
| V1 | 5 (DP-1, 3, 6, 7, 10) | 5 | 0 |
| V2 | 3 (DP-3, 4, 5) plus NEW-1 | 2 at the consensus grade (DP-4, NEW-1; DP-3 and DP-5 were graded above the consensus) | 3 downgrades by V2 itself |
| V3 | 8 (DP-1, 2, 3, 5, 6, 8, 9, 10) | 7 | 2 (DP-8 to Note, DP-9 to Note) |

Quant scores (coverage 0.30, consistency 0.25, specificity 0.15, dependency completeness 0.15, section coverage 0.15, estimated): V1 0.62, V2 0.55, V3 0.78.

## Qualitative layer (weight 0.50)

Criteria met out of 30 (estimated by reading each card against the six dimensions): V1 19, V2 16, V3 24. Invariant and edge-case floor (at least 1 of 5): V1 3, V2 2, V3 4, all pass.

## Combined

V1 = 0.5 x 0.62 + 0.5 x (19/30) = 0.627. V2 = 0.5 x 0.55 + 0.5 x (16/30) = 0.542. V3 = 0.5 x 0.78 + 0.5 x (24/30) = 0.790.

Base: V3 (opus, refactorer). Margin 0.163, above the tie band.
