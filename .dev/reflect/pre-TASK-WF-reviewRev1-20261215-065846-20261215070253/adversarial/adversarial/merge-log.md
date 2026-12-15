# Merge Execution Log

## Metadata
- Base: Variant 1 (sonnet:analyzer, reviewer-1)
- Executor: merge-executor agent
- Changes applied: 7 of 7 planned
- Status: success
- Timestamp: 2026-12-15T08:23:20Z

## Changes Applied
### Change 1: Apply the judge's grades to the seven base findings
- **Status**: Applied
- **Source**: Variant 1, findings-v2 F1 to F7; debate scoring matrix; judge verification table
- **Target**: Base, merged table rows M1 to M7 (restructure)
- **Before**: Seven reviewer-labelled findings (F1 CRITICAL, F2 CRITICAL, F3 to F6 MAJOR, F7 MINOR; two marked blocking) in the card text
- **After**: Rows M1 to M7 with judge grades: M1 Blocking, M2 Note, M3 Note, M4 Medium, M5 Note, M6 Note, M7 Note, each with rule, evidence and repair transcribed from the plan
- **Provenance tag**: `<!-- Source: Base (original, modified) — Variant 1 findings F1-F7 regraded per Changes #1, #2, #5; Variant 2 F1-F3 merged per Changes #2, #3, #4 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 2: Lead M1 with Variant 2's assumption-free proof and add its remedy
- **Status**: Applied
- **Source**: Variant 2, gap 1 and F1
- **Target**: Base, row M1 (grade basis and repair)
- **Before**: Base F1 argued the before-run failure from the fixture choice
- **After**: M1 grade basis opens with the PASS-text proof (`scripts/staging_parity.py:652-655`), then lists the conditional extras; repair text transcribed from the plan; source ids list reviewer-1:F1 and reviewer-2:F1
- **Provenance tag**: same table tag as Change 1 (Changes #2, #5)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 3: Merge Variant 2 F2 into base F5 (duplicate)
- **Status**: Applied
- **Source**: Variant 2, gap 2 and F2
- **Target**: Base, row M5
- **Before**: Base F5 (MAJOR) and Variant 2 F2 (blocking) as two separate findings about the P2 read command
- **After**: One row M5, graded Note, source ids reviewer-1:F5 (0.70) and reviewer-2:F2 (0.45), with the rejected parts named
- **Provenance tag**: same table tag as Change 1 (Changes #2, #3, #4)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 4: Add Variant 2 F3 as a Rejected row and a tooling note
- **Status**: Applied
- **Source**: Variant 2, gap 3 and F3
- **Target**: Base, row M8 and new section "Tooling note (outside the plan grade)"
- **Before**: Section did not exist in the base card
- **After**: Row M8 (Rejected) in the card table; tooling note section about the coverage matrix, outside the verdict
- **Provenance tag**: `<!-- Source: Variant 2 (haiku:qa), gap 3 — merged per Change #4 -->` before the tooling note; M8 sits under the table tag of Change 1
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 5: Correct the base's citation errors inside M1
- **Status**: Applied
- **Source**: Judge verification (diff point C-009)
- **Target**: Base, row M1 grade basis
- **Before**: Base cited `test_staging_parity.py:589-590` and called the extra-name case a preservation case
- **After**: M1 cites the real place `:216-217` and records both card errors as Notes
- **Provenance tag**: same table tag as Change 1
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 6: Add the judge-verified invariant-probe rows
- **Status**: Applied
- **Source**: `invariant-probe.md` INV-002, INV-003, INV-004, INV-005, INV-006, INV-007, INV-017 (INV-001 is folded into M1's repair)
- **Target**: Base, new second table "Invariant-probe findings verified by the judge (not raised by either card)", rows P1 to P7, plus the one line about the seven LOW items
- **Before**: Section did not exist
- **After**: Rows P1 (Blocking), P2, P3, P4 (Medium), P5, P6, P7 (Note), transcribed exactly from the plan
- **Provenance tag**: `<!-- Source: Round 2.5 invariant probe, judge-verified — merged per Change #6 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 7: Fill the remaining placeholders
- **Status**: Applied
- **Source**: Judge rulings (plan blocks "Exact text")
- **Target**: Base header (base variant, merge date), Verdict, Convergence, Grading rule applied, Tooling note, Counts
- **Before**: `{{RF_PLACEHOLDER:*}}` markers in the stub
- **After**: Header comments filled (Variant 1; 2026-12-15T08:23:20Z); Verdict (FAIL), Convergence (0.71, NOT_CONVERGED), Grading rule (Overview rule verbatim plus the two added sentences), tooling note, counts line, last line `blocking 2, label_high 0, medium 4, note 8, rejected 1`
- **Provenance tag**: `<!-- Source: judge rulings — Change #7 -->` before Verdict, Convergence and Counts
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

## Post-Merge Validation
### Structural Integrity
- Heading hierarchy: ✅ One H1 (line 5). H2 sections: Verdict, Convergence, Grading rule applied, Merged findings, Tooling note, Counts. H3 only under "Merged findings" (Card findings; Invariant-probe findings verified by the judge). Grep for headings confirmed it.
- Section ordering: ✅ Same order as the stub.
- Document flow: ✅ Each provenance comment sits directly above its section text or table.
- Placeholders left: 0 (Grep for `RF_PLACEHOLDER` in `merged-verdict.md` found no match). ✅

### Internal References
- Total references: 4 merged ids named in the Verdict and Counts text (M1, M2, M5, P1), plus M8 named in the Tooling note
- Resolved: 5 (rows M1, M2, M5, M8 in the card table; row P1 in the probe table)
- Broken: 0

### Counts Re-Scan
- Card table, final grade column: Blocking 1 (M1), Medium 1 (M4), Note 5 (M2, M3, M5, M6, M7), Rejected 1 (M8). Matches the split line "1, 1, 5, 1". ✅
- Probe table, final grade column: Blocking 1 (P1), Medium 3 (P2, P3, P4; the grades read "Medium (safety-conditional)" and "Medium (spec-scoped)"), Note 3 (P5, P6, P7). Matches "1, 3, 3". ✅
- Sum: blocking 2, medium 4, note 8, rejected 1. Equals the final line `blocking 2, label_high 0, medium 4, note 8, rejected 1` (last line of the file, Grep confirmed). ✅

### Contradiction Re-Scan
- New contradictions introduced: 0
- Details: The Verdict names M1 and P1 as the two Blocking findings (both Blocking in the tables) and M2 and M5 as Notes (both Note in the tables). No row grade disagrees with the Verdict text. The tooling note says it does not count toward the verdict, and M8 is Rejected, consistent with that.

## Summary
- Total changes planned: 7
- Successfully applied: 7
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
