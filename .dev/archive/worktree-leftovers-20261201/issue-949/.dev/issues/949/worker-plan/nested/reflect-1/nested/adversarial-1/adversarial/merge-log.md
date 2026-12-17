# Merge Log

## Metadata
- Base: Variant 3 (`variant-3-original.md`, reviewer-3 refactorer card)
- Executor: merge-executor
- Changes applied: 8 of 8 (Change #1 to #8)
- Status: complete
- Timestamp: 2026-11-30T20:41:00Z

## Changes Applied

### Change #1 (P1): regrade the H2 recheck
- Status: applied
- What changed: base R3-F9 (Medium) became M-F1, graded Blocking (Missing); V3's `stale_prompt` evidence kept.
- Provenance: `<!-- Source: Base (original, modified) -->`

### Change #2 (P2): add V2's Task 2 contradiction
- Status: applied
- What changed: new Blocking (Decision) row M-F4 (`already` versus `blocked`).
- Provenance: `<!-- Source: Variant 2, R2-F1 -->`

### Change #3 (P3): add V2's lifecycle-test gap and the closing gates
- Status: applied
- What changed: new Blocking (Missing) rows M-F6 (extended with INV-012) and M-F7 (V3 R3-F10 evidence merged in).
- Provenance: `<!-- Source: Variant 2, R2-F4 and R2-F5 -->`

### Change #4 (P4): regrade the ordering findings
- Status: applied
- What changed: base R3-F2 and R3-F3 became M-F2 and M-F3, Blocking (Decision); V1 R1-F3 and R1-F4 folded in (cited in the reason column of both rows via V2 R2-F2).
- Provenance: `<!-- Source: Base (original, modified) -->`

### Change #5 (P5): widen R3-F1 with the probe
- Status: applied
- What changed: base R3-F1 became M-F5, with the Blocking claim narrowed to the `cleanup.*` precondition and INV-008 added.
- Provenance: `<!-- Source: Base (original, modified) -->`

### Change #6 (P6): add the probe's Medium findings
- Status: applied
- What changed: rows M-F10 (merges base R3-F5), M-F12, M-F13, M-F14, M-F15 inserted with the judge adjudication as grade. The card's verdict summary and confidence line record that these rest on judge-only adjudication. Probe Note rows INV-007, 009, 010, 011 were grouped as M-F20 as the plan's table states.
- Provenance: `<!-- Source: Base (original, modified) -->` for M-F10; `<!-- Source: Variant 3, probe section ... -->` for the others

### Change #7 (P7): downgrade or merge base findings per the settled grades
- Status: applied
- What changed: R3-F6 became the not-a-defect row; R3-F7 stayed Medium (M-F11); R3-F4 stayed Medium (M-F8); R3-F8 became M-F9; R3-F12 became M-F17; R3-F11 and R3-F13 became M-F18 (Note); V1 R1-F5 became Note M-F16; M-F19 and M-F20 added as Notes per the plan table.
- Provenance: `<!-- Source: Base (original) -->`, `<!-- Source: Base (original, modified) -->`, `<!-- Source: Variant 1, R1-F5 -->`

### Change #8 (P8): rebuild the verdict summary and coverage assessment
- Status: applied
- What changed: verdict summary (7 Blocking, 8 Medium, 5 Note, one not-a-defect), coverage assessment (C-001, C-008, C-009 real gaps; M-F19 unverified), recommendations (base list plus V2's and V1's), confidence line (0.8 with two limits).
- Provenance: `<!-- Source: Base (original, modified) -->` and `<!-- Source: Variant 2 and Variant 1 recommendations -->`

## Post-Merge Validation
- M-F ids M-F1 to M-F20: each appears once in the findings table (20 rows); plus one not-a-defect row; 21 rows total.
- Grades: all match the plan's authoritative table (7 Blocking, 8 Medium, 5 Note, 1 Not-a-defect). No grade changed by the merge.
- Heading hierarchy: one H1, five H2 sections in the base order (Verdict summary, Findings, Coverage assessment, Recommendations, Self-reported confidence); no gaps.
- Contradictions: none introduced. The plan's M-F5 grade text and the narrowing of its Blocking claim were copied verbatim. Notes: HTML comments sit between table row groups as the protocol asks, which some Markdown renderers may break into separate tables.
- Counts: Blocking 7, Medium 8, Note 5, Not-a-defect 1, rows 21.

## Summary
- Planned: 8 changes
- Applied: 8
- Failed: 0
- Skipped: 0
