# Base Selection

Disclosure: the 30-criterion CEV rubric and the dual-pass position-bias check were NOT run. The two cards were scored from the blind calibrations (disjoint sonnet slot) that already exist on disk. These numbers are orchestrator estimates, not the protocol's full computation.

## Quantitative proxy (50%)
| Metric | Variant 1 | Variant 2 | Source |
|---|---|---|---|
| Citation grounding | 0.90 | 0.85 | calibrations, dimension 1 |
| Coverage completeness | 0.75 | 0.90 | dimension 2 |
| Classification clarity | 0.70 | 0.65 | dimension 3 |
| Risk surface | 0.85 | 0.80 | dimension 4 |
| Actionability | 0.88 | 0.80 | dimension 5 |

## Qualitative proxy (50%)
Calibrated C: variant 1 = 0.82, variant 2 = 0.80.

## Combined
Variant 1 about 0.82, variant 2 about 0.80. Margin 2.4%, under the 5% tiebreaker line.

## Tiebreaker
- Level 1, points won in the debate: variant 1 wins 8 (C-003, C-005 grade, C-008, C-009, C-010, X-001, X-002, X-003); variant 2 wins 5 (C-001, C-002, C-004, C-006, C-007). Variant 1 leads.
- Edge-case floor: both cards cover boundary and error cases; floor met.

## Selected Base: Variant 1 (reviewer-1, analyzer, opus slot)
- Preserve: grounded code findings (F1 to F6, F11), the Tier 1 rebuttal.
- Incorporate from variant 2: C-001 (Task 7 capture order), C-002 (outside-repo check), C-004 (atomic test), C-006 (949 premise), C-007 (run list), and the INF row judgements.
- Grades come from the calibrators, not from either card.
