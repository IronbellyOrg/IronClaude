# Merge log

<!-- Provenance: This document was produced by /sc:adversarial -->
Merge date: 2026-12-01. Base: variant-1-original.md. Plan: refactor-plan.md (auto-approved). Output: merged-output.md.

## Planned changes

| change | status | before / after | provenance tag |
|---|---|---|---|
| R-1 | applied | Before: variant 2 F1 and variant 1 F4 as two findings; after: one Blocking row M-B1 with repair conditions (a) to (d) | variant 2 F1 + variant 1 F4 + INV-003, INV-004, INV-005 |
| R-2 | applied | Before: variant 1 F1 graded Blocking; after: M-M1 graded Medium, with INV-002 non-vacuity condition added | variant 1 F1 (downgraded) + INV-002 |
| R-3 | applied | Before: variant 1 F2 Medium with split advocate grades; after: M-M2 Medium per judge decision, with INV-001 `serve`-exempt repair | variant 1 F2 + INV-001 |
| R-4 | applied | Before: variant 1 F3 Medium; after: M-M3 Medium, unchanged grade | variant 1 F3 |
| R-5 | applied | Before: no finding; after: new Medium M-M4 for `_check_result` row parser and `LIVE_RUNTIME_ID` rejection | INV-006 + INV-008 |
| R-6 | applied | Before: variant 2 F2 as a Medium plan finding; after: M-M5 with grade `Medium: review-quality warning, no plan text changes` | variant 2 F2 |
| R-7 | applied | Before: variant 1 F5 to F10, C-04, N8 and N9 items as listed; after: Notes N1 to N9 | variant 1 F5 to F10 (N1 to N6), variant 1 C-04 (N7), plan-level judge decision (N8), variant 2 observation (N9), INV-007 into N3 |

"Changes NOT Being Made" was honoured: no Blocking grade for F1, no claim that "Observation" contains "serve", F5 and F6 not Medium, variant 2 F2 not a plan finding, F2 not Blocking, exclusions gap not Medium.

Plan changes not applied: none.

Tag notes (for the orchestrator): N2 keeps [INFERRED] as variant 1 F6 has it. N7 has no tag in the source card (C-04 is a claim line), so it is tagged Grounded on the cited source.md:29 text. N8 and N9 are Grounded as instructed. N4 and N5 are [INFERRED]. No file:line citation was added beyond those in the cards, the probe entries and the plan text; the M-M2 and M-M3 mentions of source.md:71 come from refactor-plan.md R-3 and R-4.

## Post-merge validation

### (a) Structural integrity
merged-output.md headings: `#` title, then `## Findings`, `## Refined claims of the Tier 1 card`, `## Invariant probe resolution`, `## Follow-up candidates`, `## Counts` in the order required; no level skips. The header carries verdict, base, incorporated lines and the provenance comments. Each `##` section has a `<!-- Source: ... -->` comment. PASS.

### (b) Internal references
Resolved in the document: M-B1, M-M1, M-M2, M-M3, M-M4, M-M5, N1 to N9; INV-001 to INV-009 (all appear in the Invariant probe resolution section); C-01 to C-10 (all in the claims section). References inside rows (M-B1 from M-M5 and C-05; M-M4 from N7; N3 from C-01 and INV-007) point to existing ids. PASS.

### (c) Contradictions
Grades agree with refactor-plan.md: M-B1 Blocking (Missing), M-M1 to M-M4 Medium, M-M5 Medium review-quality warning, N1 to N9 Notes. N8 follows the judge decision (Note). Header verdict FAIL matches Counts (blocking 1). C-02 text (Medium) matches M-M1. INV-002 and INV-003 resolutions match the repair conditions in M-M1 and M-B1. No contradiction found. PASS.

## Counts
Finding rows written: 15 (1 Blocking, 5 Medium, 9 Notes). Claim lines: 10. Probe lines: 9.
