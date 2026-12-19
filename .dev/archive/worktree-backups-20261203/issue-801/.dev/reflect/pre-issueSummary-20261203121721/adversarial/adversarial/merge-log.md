# Merge Log

- Base: variant-3-original.md
- Plan: refactor-plan.md (4 planned changes)
- Output: merged-verdict.md
- Merge date: 2026-12-03

## Applied changes

### Change #1 (grade) - F1 kept Blocking, debate result added
- Source: Variant 3 F1, C-002
- Before: F1 Blocking, card text only.
- After: same text and citations plus a "Debate:" sentence (three advocates confirm the defect; Variant 1's Medium argument and why base-selection.md rejects it). Added a short ## Verdict body stating FAIL.
- Status: applied, validated.

### Change #2 (grade) - F2 kept Medium, concessions added
- Source: Variant 3 F2, C-007
- Before: F2 Medium with :300 and :417 and plan:59 cited.
- After: same text (the :300, :367, :417 lines were already in the base) plus the debate sentence (unanimous; Variant 1 and Variant 2 advocate concessions; Variant 3's "narrower, not weaker" note).
- Status: applied, validated.

### Change #3 (grade) - order-test span merged into one Note
- Source: Variant 1 F1, Variant 3 F6, C-005
- Before: F6 Note on span and whole-word match.
- After: F6 now names the slice (the sentence that begins with the question-order phrase) and carries Variant 2's [INFERRED] swap prediction, tagged as unrun. Graded Note per the debate (Variant 1's Medium not adopted). Citation: none new (all file:line values in F6 come from the base card).
- Status: applied, validated.

### Change #4 (add) - WC-21 / WC-16 cap sentence Note
- Source: Variant 1 F5, A-002
- Before: not present.
- After: new finding F8 (Note) with the test_worker_contract.py citations from Variant 1 F5 only, plus the A-002 qualification. The id F8 is new because Variant 3's card ends at F7.
- Status: applied, validated.

## Plan items not applied (per "Changes NOT Being Made")
- Variant 1 F2 (peer placement as Medium): not added; folded into F4 as a Note (debate text only).
- Variant 1 F3 / Variant 3 F5 (hold clause): kept as Note F5, with no Medium finding added.
- Variant 3 F3 as Medium: the plan records it as downgraded to a Note by Variant 3 (C-008). The base card still labelled it Medium while saying "not a conflict". Regraded to Note to match the plan; correction text (name WC-16 in WC-21's opening sentence) unchanged.

## Unplanned edits
- Added a ## Verdict section body and the base's header lines kept as is (verdict FAIL, self_confidence 0.72 unchanged from the base card). The plan names ## Verdict as a heading to keep.
- F7 and F4/F5 kept from base unchanged except Source tags and debate annotations.

## Validation
- Headings: header lines, ## Verdict, ## Findings, ## Coverage, in that order; no level skips.
- Citations: every file:line in the merged document appears in a variant card (V1 F5 and F4, V3 F1-F7, V2 for none added).
- References: F1 to F8 referenced in text (F2 mentioned in F5) all exist; no dangling ids.
- Contradictions: F3 grade now matches its "not a conflict" text; no other conflicts found. Final verdict FAIL is consistent with one Blocking finding.
- Provenance: header comment block present; a Source comment precedes each of F1-F8.
- Not run: no tests; this document is review text only.
