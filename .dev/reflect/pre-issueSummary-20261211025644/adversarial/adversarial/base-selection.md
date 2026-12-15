# Base Selection

Scoring note: the full 30-criterion dual-pass rubric of the adversarial protocol was not run. The two variants are finding lists on one plan, not competing documents, so the quantitative layer is computed on findings and the qualitative layer is the debate outcome. This is a recorded deviation; the base is not close.

## Quantitative Scoring (50% weight; deterministic counts)

| Metric | Weight | Variant 1 | Variant 2 |
|---|---|---|---|
| Requirement coverage (diff points C-001..C-012 raised) | 0.30 | 2/12 = 0.17 | 11/12 = 0.92 |
| Internal consistency (1 - contradictions/claims) | 0.25 | 1.00 | 1.00 |
| Specificity ratio (findings with file:line evidence / findings) | 0.15 | 2/2 = 1.00 | 11/11 = 1.00 |
| Dependency completeness (resolved internal refs) | 0.15 | 1.00 | 1.00 |
| Section coverage (relative to max) | 0.15 | 0.18 | 1.00 |

quant: V1 = 0.051 + 0.25 + 0.15 + 0.15 + 0.027 = 0.628; V2 = 0.276 + 0.25 + 0.15 + 0.15 + 0.15 = 0.976.

## Qualitative Scoring (50% weight; debate outcome)

Findings that survived the debate at the graded level: V1 1 of 2 as raised (F2 identical to V2 F1; F1 stands but needs INV-001 to be complete); V2 8 of 11 at or near the graded level (F1, F2, F4, F6 stand; F3, F5, F7, F8, F9, F10 regraded down; F11 dropped). Qualitative proxy = surviving findings / total surviving merged findings: V1 = 2/16, V2 = 14/16 (merged set 16 including the fault-finder's 8 items counted once).
qual: V1 = 0.13, V2 = 0.88.

Edge-case floor: both variants raise boundary cases (V1 F2 empty-vs-multiple matches, V2 F6 docstring, F1 count); floor met.

## Position-bias note

Single pass in input order; the cards are not alternatives, and advocate 1 independently accepted variant 2's gradings, so a reverse pass would not change the base.

## Combined Scoring

| Variant | quant | qual | score |
|---|---|---|---|
| 1 | 0.628 | 0.13 | 0.38 |
| 2 | 0.976 | 0.88 | 0.93 |

Margin 55 points; no tiebreaker.

## Selected Base: Variant 2 (reviewer 2, opus, refactorer lens)

- Rationale: 11 evidence-backed findings, four of them blocking, each re-verified by an advocate against the files.
- Strengths to preserve: graded findings with confidence; line-level evidence.
- Strengths to incorporate from variant 1: F1 (#984 and #985 omitted) as a blocking Missing finding; absolute-path habit not needed.
- Strengths to incorporate from the fault-finder: INV-001 (13 numbers only in the end section), INV-002 to INV-005, A-002 `stateReason` defect.
