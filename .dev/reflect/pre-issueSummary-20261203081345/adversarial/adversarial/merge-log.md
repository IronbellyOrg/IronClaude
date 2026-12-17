# Merge Execution Log

## Metadata
- Base: Variant 1 (opus:analyzer, reviewer-1-card)
- Executor: merge-executor agent
- Changes applied: 7 of 7 planned
- Status: success
- Timestamp: 2026-12-03

## Changes Applied

### Change 1: Keep R1-1 as Blocking (Decision)
- **Status**: Applied
- **Source**: Variant 1, R1-1
- **Target**: Base, merged finding M1 (keep)
- **Before**: R1-1 in the base card, Blocking (Decision)
- **After**: M1 written unchanged in grade, in merged-verdict.yaml and merged-reflection-verdict.md (Blocking section)
- **Provenance tag**: `<!-- Source: Variant 1 (base original), R1-1 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 2: Add R2-3 as Blocking (Decision)
- **Status**: Applied
- **Source**: Variant 2, R2-3
- **Target**: Base, new merged finding M2 (insert)
- **Before**: Finding did not exist in the base card
- **After**: M2 added as Blocking (Decision), disposition confirmed
- **Provenance tag**: `<!-- Source: Variant 2, R2-3 (inserted) -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 3: Merge R1-5 into R2-2 as Blocking (Missing)
- **Status**: Applied
- **Source**: Variant 2 R2-2 and Variant 1 R1-5
- **Target**: Base, merged finding M3 (one finding, origin both)
- **Before**: R1-5 was a Note in the base card; R2-2 was a Blocking in variant 2
- **After**: M3 written as one Blocking (Missing), disposition regraded
- **Provenance tag**: `<!-- Source: Variant 2, R2-2 merged with Variant 1, R1-5 (regraded from Note) -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 4: Keep R1-2, R1-3, R1-4 as Medium; regrade F2 to Medium; add A-002 as Medium
- **Status**: Applied
- **Source**: Variant 1 (R1-2, R1-3, R1-4, F2), Variant 2 (R2-4), probe INV-001
- **Target**: Base, merged findings M4 to M8
- **Before**: R1-2, R1-3, R1-4 Medium in the base; F2 Medium in variant 1 and Note (R2-4) in variant 2; A-002 absent from both cards
- **After**: M4 (R1-2), M5 (A-002, probe), M6 (R1-3), M7 (R1-4) and M8 (F2 and R2-4) all Medium
- **Provenance tag**: `<!-- Source: Variant 1 (base original), R1-2 -->` and equivalents for M5 to M8
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 5: Regrade R2-1 (Blocking Missing) to Note
- **Status**: Applied
- **Source**: Variant 2, R2-1
- **Target**: Base, merged finding M9 (Note)
- **Before**: R2-1 was Blocking (Missing) in variant 2
- **After**: M9 is a Note with only the re-run sentence kept; disposition regraded
- **Provenance tag**: `<!-- Source: Variant 2, R2-1 (regraded from Blocking Missing, following Variant 1's reading) -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 6: Keep R2-5/F4 and F3 as Notes; add probe Notes; drop F1 and F5
- **Status**: Applied
- **Source**: Variant 1, Variant 2, probe INV-002, INV-003, INV-004, INV-008
- **Target**: Base, merged findings M10 to M16
- **Before**: F3 Medium in the base, F1 and F5 Medium or Note in variant 1, rejected by variant 2; probe items absent from both cards
- **After**: M10 (R2-5, F4), M11 (F3), M12 (INV-002), M13 (INV-003, INV-008), M14 (INV-004) are Notes; M15 (F1) and M16 (F5) are dropped
- **Provenance tag**: `<!-- Source: ... -->` per finding (variant 1, variant 2 or probe)
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 7: Record reviewer 2's identity as unverified
- **Status**: Applied
- **Source**: variant-2-original.md (`model_observed`, `reviewer_model_self_report`)
- **Target**: merged-reflection-verdict.md, section "Process notes" only
- **Before**: Section did not exist
- **After**: Process note states that reviewer 2 self-reports a non-Anthropic vendor, so its identity is unverified and no merged grade rests on it; the YAML keeps its fixed keys and carries no such field
- **Provenance tag**: none inline (process note)
- **Validation**: Structural integrity OK | References OK | Contradictions none

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: OK. One H1, then H2 sections Verdict, Counts, Findings, Disputed points settled, Process notes; Findings holds H3 Blocking, Medium, Note, Dropped, and each finding is an H4.
- Section ordering: OK. Order follows the executor brief.
- Document flow: OK.

### Internal References
- Total references: 16 finding ids in the md and 16 in the yaml, plus 11 rows in the disputed-points table that point to M1 to M9, M11, M15 and M5
- Resolved: all
- Broken: 0

### Contradiction Re-Scan
- New contradictions introduced: 0
- Details: Each M-id in the md equals the yaml in grade and disposition. M1 and M2 Blocking (Decision) confirmed; M3 Blocking (Missing) regraded; M4, M6, M7 Medium confirmed; M5, M8 Medium regraded; M9, M11 to M14 Note regraded; M10 Note confirmed; M15, M16 Note dropped. Counts: Blocking 3, Medium 5, Note 6 (M9 to M14, without dropped), dropped 2.

## Summary
- Total changes planned: 7
- Successfully applied: 7
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
