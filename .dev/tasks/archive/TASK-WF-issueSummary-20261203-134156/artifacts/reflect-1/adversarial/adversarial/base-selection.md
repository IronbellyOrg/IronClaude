# Base Selection

## Deviation from the full protocol (recorded)

The adversarial protocol scores artifacts with five metrics and a 30-criterion rubric, evaluated in two passes. The artifacts here are three review cards (18 to 24 lines each), not documents, so most of those criteria (navigation aids, risk tables, section coverage) cannot apply. This run used a reduced rubric and no second pass, and says so here:

- coverage = diff points a card raised (of 16 content points)
- grade accuracy = the share of those points whose grade equals the final grade from the debate
- combined = 0.50 x coverage + 0.50 x grade accuracy (the 50/50 weighting of the protocol is kept)

## Scores

| Variant | Points raised | Coverage | Grade matches final | Grade accuracy | Combined |
|---------|---------------|----------|---------------------|----------------|----------|
| V1 (reviewer 1) | 9 (C-001 to C-007, C-014, C-015) | 0.5625 | 7 of 9 (misses C-003, C-004 graded Blocking) | 0.778 | 0.670 |
| V2 (reviewer 2) | 4 (C-002, C-004, C-010, C-016) | 0.250 | 2 of 4 (misses C-004, C-010 graded Blocking) | 0.500 | 0.375 |
| V3 (reviewer 3) | 10 (C-001, C-002, C-003, C-004, C-005, C-008, C-009, C-011, C-012, C-013) | 0.625 | 9 of 10 (misses C-002 graded Note) | 0.900 | 0.7625 |

Margin between the top two: 0.0925, above the 5% tiebreaker threshold, so no tiebreaker applied.

## Selected Base: Variant 3 (reviewer 3, refactorer lens, requested model class opus)

Rationale: widest coverage, best grade accuracy, and it holds the two highest-severity points that nobody else found (C-008 verified by three readers; C-009 verified as a textual conflict).

Strengths to preserve: the evidence-cited table, the "sound (checked)" list, the C-008, C-009 and C-011 findings.

Strengths to incorporate from the others:
- V1 and V2: C-002 graded Blocking (V3 graded Note; the debate overruled it, 2 of 3).
- V1: C-006 (the "live" wording) and C-007 (cause classes at :201), both Medium.
- V2: C-010 (the Constraints versus test-edit conflict), graded Medium by the debate, and C-016 (Note).
- V1: C-014 and C-015 (Notes).
- Shared-assumption qualifications A-001 and A-002.

Edge-case floor: not applicable to review cards (recorded, not applied).
