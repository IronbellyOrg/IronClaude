
## Margin analysis and tiebreaker

| | reviewer-1-card | reviewer-2-card |
|---|---|---|
| quant_score (weight 0.50) | 0.9000 | 0.9500 |
| qual_score (weight 0.50), final MET count over 30 | 0.6667 (20) | 0.8000 (24) |
| combined variant_score | 0.7833 | 0.8750 |

- Margin 0.0917, above the 0.05 tiebreaker trigger: no tiebreaker is needed. (For the record, the points on which both advocates named the same winner label split 4 to 4.)
- The qualitative layer decides: reviewer-2-card scores 24 against 20 mainly on Correctness (3 against 0) and Completeness (5 against 4). The debate showed reviewer-2-card's findings true and over-graded in four places, while reviewer-1-card's fix menu contained an option the spec forbids and several claims it left unverified.

## Selected Base: Variant 2 (reviewer-2-card, qa)

### Selection rationale

- reviewer-2-card found the larger set of real defects (the Task 9 wording contradiction C-008, the Known denominator C-011, the export gap C-004, the reader-time tests C-006, the missing identity inputs C-003, the ordering of `PackageFacts` C-009) with plan and spec citations that both advocates re-read; reviewer-1-card found two defects the other missed (the clock rule placed where no clock exists, C-005; the Task 8 and Task 10 order, C-012).
- Both cards agree on the two defects that are unpassable on their face (C-001, C-002).
- The base is not complete or well graded: it marked nine findings blocking where the rule gives five, offered no repair for its first finding, and its header names a Claude model while the reviewer reported being another model (an identity mismatch kept in the contract). The refactor plan regrades by the rule and adds the missing items.
- The eligibility floor (at least 1 of 5 on the invariant dimension) is met by both (5 of 5 each); no suspension applies.

### Strengths to preserve (from the base)

- A finding per defect with a grade word at the head of its claim and a stated required change.
- Line citations into plan and spec for every finding, and the arithmetic of the size check.
- Explicit dispositions for the Tier 1 findings, including those it did not confirm and why.

### Strengths to incorporate (from the non-base variant)

- C-005: the 30 second clock rule sits in `parse_sweep`, which has no clock; the cache hazard (Medium).
- C-007: the `--sweep-max-age` help string (Note).
- C-012: the Task 8 and Task 10 order (Note).
- The suggestion that no verification-only task is needed (agrees with the debate on C-010).
- Regrade by the rule: five blocking findings from the cards (C-001, C-002, C-004, C-008, C-011), the rest Medium or Note, plus the two probe findings the orchestrator checked.
