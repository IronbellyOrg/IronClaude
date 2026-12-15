# Base Selection

Two independent scorers evaluated the cards: pass 1 in input order (Variant 1, then Variant 2), pass 2 in reverse order. Their full tables are `rounds/scoring-pass-1.md` and `rounds/scoring-pass-2.md`. This file reconciles them.

## Quantitative Scoring (50% weight)

| Metric (weight) | V1 pass 1 | V1 pass 2 | V1 final | V2 pass 1 | V2 pass 2 | V2 final |
|---|---|---|---|---|---|---|
| RC requirement coverage (0.30) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| IC internal consistency (0.25) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| SR specificity (0.15) | 0.96 | 0.96 | 0.96 | 0.93 | 0.95 | 0.94 (mean) |
| DC dependency completeness (0.15) | 1.00 (4/4) | 0.33 (2/6) | 0.33 | 1.00 | 1.00 | 1.00 |
| SC section coverage (0.15) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| quant | 0.9925 | 0.8935 | 0.894 | 0.9895 | 0.9925 | 0.991 |

Reconciliation of the two metric disagreements. DC (V1): the card cites `T1-F1`, `T1-F2`, `T1-F4`, `T1-F5` and never defines them inside the card; they resolve only in the brief's Tier 1 excerpt. By the definition ("references that resolve inside the card"), pass 2 is right: 2 of 6, 0.33. SR (V2): the two passes counted 3 or 2 vague phrases; the mean 0.94 is used. The metric spread (0.9925 against 0.8935 for V1) shows the DC definition is the weak point of the quantitative layer, not the cards; the qualitative layer ties on correctness, so the DC gap is the only quantitative separation.

## Qualitative Scoring (50% weight): additive binary rubric

Both scorers used the 30-criterion rubric with a claim, evidence and verdict per criterion. They disagreed on two criterion-variant pairs; each was re-evaluated with both passes' evidence side by side (final verdicts below).

| Pair | Pass 1 | Pass 2 | Re-evaluation | Final |
|---|---|---|---|---|
| V1 Clarity 1 (unambiguous language) | NOT MET: "Tier 1 F1-F5" collides with the card's own F1-F7 | MET | The sentence "I confirmed Tier 1 findings F1, F2, F3, F4 and F5" uses the same ids as the card's own findings, so a reader can mix them up | NOT MET |
| V2 Invariant/edge 1 (collection boundaries) | MET: F5 (the comma after the last element when an element is deleted) | NOT MET: no empty, single or maximum case | F5 is a last-element boundary of a list; that is a collection-boundary case | MET |

| Dimension | V1 | V2 |
|---|---|---|
| Completeness | 3/5 | 4/5 |
| Correctness | 5/5 | 5/5 |
| Structure | 5/5 | 5/5 |
| Clarity | 3/5 | 4/5 |
| Risk coverage | 3/5 | 3/5 |
| Invariant and edge cases | 5/5 | 5/5 |
| qual | 24/30 = 0.800 | 26/30 = 0.867 |

Edge-case floor (at least 1 of 5 on the last dimension): V1 5/5 eligible; V2 5/5 eligible.

## Position-Bias Mitigation

Both passes ranked Variant 2 above Variant 1 (pass 1: 0.928 against 0.896; pass 2: 0.913 against 0.864) although the evaluation order was reversed. Disagreements found: 2 criterion-variant pairs; verdicts changed by re-evaluation: 2 (one in each direction: V1 Clarity 1 went to NOT MET, V2 Edge 1 stayed MET). Metric disagreements: 2 (DC for V1, SR for V2), reconciled above.

## Combined Scoring

| Variant | quant x 0.50 | qual x 0.50 | combined |
|---|---|---|---|
| V1 (reviewer 1, analyzer) | 0.447 | 0.400 | 0.847 |
| V2 (reviewer 2, qa) | 0.496 | 0.433 | 0.929 |

Margin: 0.082 (8.2 points), above the 5% tiebreaker band, so no tiebreaker applies. For the record, debate performance (points won in round 2, final positions): V2 leads on C-005, C-006, C-010, C-011, C-013 and S-001; V1 leads on S-002, C-008, C-009 and A-002; the rest are equal or split (C-007).

## Selected Base: Variant 2 (reviewer 2, qa persona)

Selection rationale: higher combined score in both passes and after reconciliation; it carries the two acceptance-check findings (Task 14 cannot detect a skipped routing-row edit, Task 18's last text search has no pass rule) that the debate agreed are real and that Variant 1 missed.

Strengths to preserve from the base: one finding per fact; the two MAJOR non-blocking acceptance gaps (F2, F3); F5, F9, F11 (Task 5 and Task 9 details); the coverage-matrix audit (F13, after its label is corrected); the Checks run list.

Strengths to incorporate from Variant 1: the accurate `.claude/` fact (no skill mirror there, so nothing to remove); the planted-hit test for each sweep pattern (C-009); the dependency detail that Task 13 also needs Task 12's tests and that `/sc:implement` works in document order (so the gap is harmless); the exact location of the pinned Output and Exit lines; the longer, line-cited checks (U-010); the branch and ref equality check as the "today" half of the `git diff` point.
