# Merge Execution Log

## Metadata
- Base: Variant 2 (haiku:qa)
- Executor: merge-executor agent
- Changes applied: 13 of 13
- Status: success
- Timestamp: 2026-12-25T03:25:11Z
- Output: `../merged-reflection-card.md`
- Source ids: reviewer-1 = Variant 1 (sonnet:analyzer), reviewer-2 = Variant 2 (haiku:qa)

## Departures from the plan text (ordered by the caller's task)
1. The probe section is headed "Open design inputs from the invariant probe", not "Open design inputs for the rewritten plan".
2. The A-001 qualification (Change 3) is in its own section, "Shared assumption A-001", quoted unchanged. The F2 bullet points to it instead of repeating it.

## Changes Applied

Every change below was validated together in the post-merge checks.

### Change 1: Header, verdict sentence and definition of "Direction"
- **Status**: Applied
- **Source**: Variant 1, Assessment opening; plan's final finding list
- **Target**: Base, header lines and first two paragraphs
- **Before**: persona and model lines; "Five blocking findings"
- **After**: merged-card header without model lines (both closing self-report lines also dropped); 15 findings, 7 blocking, 5 medium, 3 notes; "Direction" defined
- **Provenance tag**: `<!-- Source: Base (original, modified) ... Change #1 -->`

### Change 2: Coverage findings merged into F1
- **Status**: Applied
- **Source**: Variant 1, F7
- **Target**: Base, F1 prose and row
- **Before**: coverage claim without a caller
- **After**: adds no test and no Coder handoff for new workspaces; citations include plan line 58

### Change 3: "Build now" findings merged into F2, with A-001
- **Status**: Applied
- **Source**: Variant 1, F1; debate point A-001
- **Target**: Base, F2 prose and row
- **Before**: Task 5 halts before building
- **After**: adds that holding Task 6 agrees with the direction, both requirement refs, a pointer to the qualification; the row notes INV-009 and names direction line 5

### Change 4: F3 remedy rewritten
- **Status**: Applied
- **Source**: Variant 1, F6; debate Round 2
- **Target**: Base, F3 prose and row
- **Before**: check executed Git arguments
- **After**: name the search pattern; medium kept; row claim as given in the plan

### Change 5: Refused-update findings merged into F4
- **Status**: Applied
- **Source**: Variant 1, F5
- **Target**: Base, F4 prose and row
- **Before**: no defined blocked report
- **After**: adds exit 3 with no report, INV-001 and INV-008

### Change 6: Empty-filter findings merged into F5
- **Status**: Applied
- **Source**: Variant 1, F12
- **Target**: Base, F5
- **Before**: medium, one reviewer
- **After**: medium, both reviewers; citations merged

### Change 7: F6 lowered to medium
- **Status**: Applied
- **Source**: Debate Round 2
- **Target**: Base, F6 prose and row
- **Before**: blocking
- **After**: medium, `blocking` false, plan's replacement sentence and row claim

### Changes 8 to 11: F9 to F15 and the check lists
- **Status**: Applied (all four)
- **Source**: Variant 1, F2, F3, F4, F8, F9, F10, F11 and "Checked and correct"
- **Target**: Base, after F8, and the closing paragraph
- **Before**: findings did not exist
- **After**:
  - Change 8: F9 blocking, with the narrowed reach (same path only) and a separate guard for merge commits
  - Change 9: F10 blocking, recommendation marker, INV-003, INV-004, INV-006
  - Change 10: F11 blocking, recommendation marker, INV-001, INV-002, INV-005, INV-007; does not say two locks are enough
  - Change 11: F12 medium with marker, F13 medium with pointer to F7, F14 and F15 notes; check lists merged. Reviewer-1's "ledger job's lock was not located" is attributed to that reviewer, because INV-002 did read the lock

### Change 12: Probe inputs section
- **Status**: Applied (heading differs, see Departures)
- **Source**: invariant-probe.md, INV-001 to INV-009
- **Target**: new section before the findings block
- **Before**: section did not exist
- **After**: introduction and nine-row table; the four HIGH items marked as blocking convergence

### Change 13: Findings block rebuilt
- **Status**: Applied
- **Source**: both findings blocks as changed by Changes 2 to 11
- **Target**: Base, Findings block
- **Before**: 8 rows
- **After**: 15 rows, F1 to F15, each with `sources`; exact duplicate citations removed (two citations of the same line that differ by a `quote` key are both kept)

## Post-Merge Validation

Checked by a script on the written card: row count and order, grade counts, source ids, citations and refs against both source cards, claim length, headings. The script ran before a last one-sentence wording edit to the "Not checked" paragraph, which touches no row, heading or id.

### Structural Integrity
- Heading hierarchy: PASS. Four level-2 headings (Assessment, Shared assumption A-001, Open design inputs from the invariant probe, Findings block); no skipped or orphaned levels.
- Section ordering: PASS.
- Document flow: PASS.

### Internal References
- Total references: 25 distinct targets (15 finding ids, 9 INV ids, 1 section pointer)
- Resolved: 25
- Broken: 0
- All 20 source findings are used exactly once. Row citations equal the union of their sources' citations. Longest claim: 283 characters.
- Plan, spec and direction line numbers were carried from the source cards, not each re-verified. T1-F1 to T1-F10 point to an earlier pass outside this card.

### Contradiction Re-Scan
- New contradictions introduced: 0
- Residual tension left because the plan changed only the grade and one sentence: the F6 bullet still says "Correcting this changes which verification is permitted and required", which reads like the reason for a blocking grade, now medium. The same bullet also states the two-files-against-five fact twice.

### Findings by Grade
- Blocking: 7 (F1, F2, F4, F8, F9, F10, F11)
- Medium: 5 (F3, F5, F6, F12, F13)
- Note: 3 (F7, F14, F15)

The probe's four HIGH items (INV-001, INV-002, INV-003, INV-007) remain open; this merge does not clear them.

## Summary
- Total changes planned: 13
- Successfully applied: 13
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
