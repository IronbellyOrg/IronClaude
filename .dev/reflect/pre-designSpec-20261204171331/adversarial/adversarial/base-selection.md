# Base selection (Step 3)

Variants: Variant 1 = reviewer 1 card (analyzer, haiku class); Variant 2 = reviewer 2 card (qa, opus class). Judge/orchestrator class: sonnet (different from both debaters). Scoring passes: two independent sonnet evaluators, one in order A,B (`scoring-pass-1.md`) and one in order B,A (`scoring-pass-2.md`).

## Quantitative scoring (50% weight)

Computed by `/tmp/ic1168_reflect/quant.py` from the card text. Limits: the six content diff points of `diff-analysis.md` stand in for "source requirements" (no formal requirement ids exist for a card), and the topic match is a keyword match, so RC is approximate.

| Metric | Weight | Variant 1 | Variant 2 |
|---|---|---|---|
| Requirement coverage (RC): content diff points C-001..C-006 whose topic the card contains | 0.30 | 0.667 | 0.833 |
| Internal consistency (IC): 1 - contradictions / scorable claims (1 contradiction each: V1 grade Blocking vs label MEDIUM on F1; V2 "Nothing named rests on it", shown wrong in Round 2) | 0.25 | 0.889 (1 of 9) | 0.962 (1 of 26) |
| Specificity ratio (SR): concrete over concrete plus vague indicators | 0.15 | 1.000 | 1.000 |
| Dependency completeness (DC): internal references (F1, F2, ...) that resolve | 0.15 | 1.000 | 1.000 |
| Section coverage (SC): H2 sections over the maximum | 0.15 | 1.000 (5) | 1.000 (5) |
| **quant_score** | | **0.872** | **0.941** |

## Qualitative scoring (50% weight): 30-criterion binary rubric, dual pass

| Variant | Pass 1 (A,B) | Pass 2 (B,A) | Final |
|---|---|---|---|
| Variant 1 (A) | 26/30 (Completeness 3, Correctness 5, Structure 5, Clarity 5, Risk 3, Invariant 5) | 26/30 (Completeness 3, Correctness 5, Structure 5, Clarity 4, Risk 4, Invariant 5) | 26/30 = 0.867 |
| Variant 2 (B) | 26/30 (5, 4, 5, 4, 4, 4) | 26/30 (5, 4, 5, 4, 4, 4) | 26/30 = 0.867 |

Position-bias log: the passes disagree only on Variant 1's Clarity (5 vs 4) and Risk (3 vs 4) subtotals, and the two differences cancel, so both totals are the same in both passes. No criterion-level re-evaluation was run because no total changes. Edge-case floor: Variant 1 5/5, Variant 2 4/5; both pass the 1/5 floor.

## Combined scoring

| Variant | 0.5 x quant | 0.5 x qual | Combined |
|---|---|---|---|
| Variant 1 | 0.436 | 0.433 | 0.870 |
| Variant 2 | 0.471 | 0.433 | 0.904 |

Margin 3.4 percent, inside the 5 percent band, so the tiebreaker applies. Level 1 (debate performance, points won at Round 2 final positions): Variant 2 won S-001, S-002, C-003, C-004, C-005, C-006 (6); Variant 1 won C-001, C-002, X-001, X-002 (4). Variant 2 wins at level 1.

## Selected base: Variant 2 (reviewer 2, qa, opus class)

Rationale: broader verified coverage (18 of 18 unmapped rows adjudicated, a list of verified anchors, the packed-fixture and notes-and-output findings). Its verdict and one grade were wrong and are corrected in the merge.

Strengths to preserve: the full coverage adjudication, the verified-anchor list, F2 (packed skip clause), F3, F4.
Strengths to incorporate from Variant 1: the Task 7 grade (Blocking, Decision) and the overall FAIL; the Task 5 length error (F1), at the Medium grade both advocates reached.
Additions from the debate (Round 2.5 invariant probe, `invariant-probe.md`): the exact wording of the Task 7 repair and its control test (INV-001); the extension of the Task 5 error (INV-005); the skip clause for the Task 3 fixture (INV-010); the pre-existing symlink-to-binary gap as a follow-up (INV-013); the remaining LOW items as Notes.

Convergence: 14 of 14 points agreed after Round 2 (100 percent, threshold 0.80); all three taxonomy levels covered; the invariant probe has one HIGH UNADDRESSED item (INV-013), which is a pre-existing defect outside the plan's scope and is recorded as accepted risk in `unaddressed_invariants` rather than resolved in a further round (the convergence gate's "address or acknowledge as accepted risk" path).
