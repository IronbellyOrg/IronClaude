# Merge Execution Log

## Metadata
- Base: Variant 1 (reviewer 1 card, analyzer, opus class)
- Executor: merge-executor agent
- Changes applied: 11 of 11 planned
- Status: success
- Timestamp: 2026-12-04T17:45:00Z
- Output: merged-output.md (this folder)

## Changes Applied

### Change 1: Restructure into the unified verdict form (base modified)
- **Status**: Applied
- **Source**: Base, all sections
- **Target**: merged-output.md, sections 1-9
- **Before**: Reviewer card with Verdict (three blockers), Findings B1-B3, M1-M3, N1-N4, Coverage assessment, What I checked.
- **After**: Provenance header; title; path key and ID key; Verdict FAIL naming four blockers (F1-F4); quoted grading rule; merged findings F1-F21 in Blocking, Medium (with probe sub-group) and Note tables, each row carrying source IDs, grade, claim, citations and resolution; Disagreement resolutions; Blocking changes; Coverage; What was checked and not checked.
- **Provenance tag**: `<!-- Source: Base (original, modified) — Verdict rewritten per Change 1 to name four blockers (adds QA-3 per Change 2) -->`, plus a Source tag on every section and table.
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 2: Add QA-3 as a Blocking (Missing) finding
- **Status**: Applied
- **Source**: Variant 2, Findings QA-3
- **Target**: Merged findings, Blocking table (F4); Blocking changes section (F4)
- **Before**: Not in the base; base verdict named three blockers.
- **After**: F4, Blocking (Missing), low end, with SPEC:350, :352, :366, :323 and PLAN:68, :96, :100, :112, :124; resolution notes C-004 (Variant 2, 90%) and the draft-without-O9 reason.
- **Provenance tag**: `<!-- Source: Variant 2 QA-3 — added per Change 2 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 3: Add QA-1 as Medium (regraded)
- **Status**: Applied
- **Source**: Variant 2, QA-1 (card graded Blocking)
- **Target**: Merged findings, Medium table (F8)
- **Before**: Not in the base.
- **After**: F8, Medium, citing SPEC:17, :330-342, :335, :337, :342 and PLAN:86, :88-90; resolution "card graded Blocking, regraded Medium by debate (C-003)"; row B and revised totals missing; row D uses the dropped `asked`.
- **Provenance tag**: `<!-- Source: Variant 2 QA-1 — added per Change 3, regraded Medium -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 4: Fold QA-4 into B2
- **Status**: Applied
- **Source**: Variant 2, QA-4
- **Target**: Merged finding F2
- **Before**: B2 cited PLAN:35, :96 and SPEC:195, :325, with no note on inheritance or the passing draft check.
- **After**: F2 (B2, QA-4), Blocking (Decision). Adds: inherited from SPEC:325; SPEC:195 also carries `waiting-on-person` while SPEC:353 reports the check passing (unwritten narrower rule); `waiting-on-person` is the only extra token (INV-010); A-001 QUALIFY.
- **Provenance tag**: `<!-- Source: Base B2 + Variant 2 QA-4 — folded per Change 4 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 5: Fold QA-2 into B3
- **Status**: Applied
- **Source**: Variant 2, QA-2
- **Target**: Merged finding F3
- **Before**: B3 cited SPEC:13, :26, :328 and PLAN:96, :111.
- **After**: F3 (B3, QA-2), Blocking (Missing), low end. Adds: Task 7's hand check (PLAN:111) is not a lasting pin; the F12 test (TESTS:4666-4679) checks only line 3 and the F12 row; SPEC:13 supersedes only the consent tests; A-002 QUALIFY.
- **Provenance tag**: `<!-- Source: Base B3 + Variant 2 QA-2 — folded per Change 5 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 6: Correct the base coverage overstatement (X-001)
- **Status**: Applied
- **Source**: Variant 2, Coverage assessment
- **Target**: Merged Coverage section
- **Before**: "Every section 0 rule is covered."
- **After**: Section 0 covered except the paper run (F8) and the regression step (F4); reviewer 2's slice INF-008 to INF-013 merged; INF-011 marked incomplete.
- **Provenance tag**: `<!-- Source: Base Coverage assessment (original, modified) — corrected per Change 6 to resolve X-001, with Variant 2 Coverage assessment merged -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 7: Add QA-5 as a Note (regraded)
- **Status**: Applied
- **Source**: Variant 2, QA-5 (card graded Medium)
- **Target**: Merged findings, Note table (F17)
- **Before**: Not in the base.
- **After**: F17, Note (out of plan scope); resolution "QA-5 card Medium, regraded Note: pipeline artifact" (C-009).
- **Provenance tag**: `<!-- Source: Variant 2 QA-5 — added per Change 7, regraded Note -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 8: Extend B1's required change with INV-001 and INV-002
- **Status**: Applied
- **Source**: invariant-probe.md INV-001, INV-002
- **Target**: F1 row and the F1 Blocking change
- **Before**: B1 "If corrected" asked only for an O9 row and the message change.
- **After**: F1's change also requires a key phrase and limits found in no O1-O8 bullet (not "without asking", CONTRACT:309, TESTS:4489); the `- 2026-12-04 (O9):` prefix (TESTS:4588); placement after CONTRACT:316 and before the closing sentence at CONTRACT:318 (TESTS:4592-4594); the message change at TESTS:4584. INV-001 and INV-002 are not separate rows. The executor re-read TESTS:4578-4619 and CONTRACT:305-318 and found these citations correct.
- **Provenance tag**: `<!-- Source: Base B1 (original, modified) — required change extended per Change 8 with INV-001 and INV-002 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 9: Add INV-005 to INV-008 as Medium findings
- **Status**: Applied
- **Source**: invariant-probe.md INV-005, INV-006, INV-007, INV-008
- **Target**: Medium sub-group "Found by the Round 2.5 invariant probe (not in either card)"
- **Before**: Not in either card.
- **After**: F9 (INV-005), F10 (INV-006), F11 (INV-007, fails safe), F12 (INV-008, Blocking (Safety) only if Orca can show `reclaimable` with an S14 ask open, unverified). All Medium.
- **Provenance tag**: `<!-- Source: invariant-probe.md INV-005 to INV-008 — added per Change 9 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 10: Add the calibrator Notes and the low probe items
- **Status**: Applied
- **Source**: artifacts/reviewer-calibrations.md; invariant-probe.md INV-003, INV-012
- **Target**: Note table
- **Before**: Not in either card.
- **After**: F18 (PLAN:96 "sixth test" label vs SPEC:327), F19 (Task 5 missing `old` texts, PLAN:86, :89), F20 (INV-003, PLAN:44 vs PLAN:52-55), F21 (INV-012, CONTRACT:451, PLAN:50). Addressed probe items INV-004, INV-009, INV-011 and INV-013 are cited on the matching base rows (F13, F5, F7, F14), not added as rows.
- **Provenance tag**: `<!-- Source: artifacts/reviewer-calibrations.md and invariant-probe.md INV-003, INV-012 — added per Change 10 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 11: Add the "Blocking findings and the exact change each needs" section
- **Status**: Applied
- **Source**: refactor-plan.md Change 11 (debate consensus plus Change 8)
- **Target**: New section 7 of merged-output.md
- **Before**: Section did not exist.
- **After**: Four sub-sections F1, F2, F3, F4 carrying the plan's exact changes in substance. The F4 change keeps "listed by path" as a requirement on the plan; the executor did not invent the 15 paths.
- **Provenance tag**: `<!-- Source: refactor-plan.md Change 11 (debate consensus plus Change 8) — added per Change 11 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: PASS. One H1 (title); H2 for Verdict, Grading rule, Merged findings, Disagreement resolutions, Blocking changes, Coverage, What was checked; H3 for the Blocking, Medium and Note groups and the four F-change sub-sections; one H4 (probe sub-group) under the Medium H3. No level skipped.
- Section ordering: PASS. Matches the plan's required order: provenance header, title, verdict, grading rule, merged findings, disagreement resolutions, Blocking changes, coverage, checked and not checked. The path and ID keys sit between the title and the Verdict, as the caller asked for "a key at the top".
- Document flow: PASS. Every section and table has a `<!-- Source: ... -->` tag.

### Internal References
- Total distinct references checked: 21 merged IDs (F1-F21); 15 card IDs (B1-B3, M1-M3, N1-N4, QA-1 to QA-5); 13 probe IDs (INV-001 to INV-013); 7 debate IDs (X-001, X-002, C-003, C-004, C-005 to C-009 as cited, A-001, A-002).
- Resolved: all. Every F-ID cited in text (F1-F4, F8, F9, F12, F17) is defined in a findings table. Every card finding appears in exactly one merged row. Every INV-ID cited is in invariant-probe.md. INV-001 and INV-002 appear only inside F1, as the plan requires.
- Broken: 0.
- Ambiguity fixed during validation: "F12" (the DESIGN row and its test) and the Tier 1 card's "F2" and "F4" could be read as merged IDs. The ID key states what each means.

### Contradiction Re-Scan
- New contradictions introduced: 0.
- Checked: the Verdict names four blockers and the Blocking table has exactly four rows (F1-F4); the Coverage section's gaps (F8, F4) match X-001's resolution; the F2 fix's "eight codes" agrees with F5 (eight codes in total, six allowed on retained marks); every regraded finding (QA-1 Medium, QA-5 Note, M2 Medium) has one grade everywhere it appears; F12 is Medium with a stated conditional, not Blocking.

## Summary
- Total changes planned: 11
- Successfully applied: 11
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
