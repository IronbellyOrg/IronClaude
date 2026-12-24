# Merge Execution Log

## Metadata

- Base: Variant 1 (sonnet:analyzer)
- Executor: merge-executor agent
- Changes applied: 5 of 5
- Status: success
- Timestamp: 2026-12-24

The refactor plan's header says 5 planned changes and lists 6 findings. This log reads F1 as the kept base finding and F2 to F6 as the 5 changes; the plan does not say which it meant.

## Changes Applied

The merged output is a findings list, not a copy of the base card's layout, as the plan directs.

### Kept: F1, Task 5 acceptance check cannot pass
- **Status**: Applied
- **Source**: Variant 1, F1
- **Target**: Merged F1
- **Before**: Blocking in the card's text (its findings block says MAJOR and blocking)
- **After**: Blocking, restated with the smallest fix
- **Provenance tag**: `<!-- Source: Variant 1 (card 1), F1, kept -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 1: F2, missing final checks
- **Status**: Applied
- **Source**: Variant 2 (card 2)
- **Target**: Merged F2
- **Before**: Not in the base
- **After**: Medium, graded down from Blocking
- **Provenance tag**: `<!-- Source: Variant 2 (card 2), graded down from Blocking, refactor plan F2 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 2: F3, signed-in account not dropped by the report
- **Status**: Applied
- **Source**: Variant 1, F4, plus invariant probe INV-006
- **Target**: Merged F3
- **Before**: Note
- **After**: Medium, widened
- **Provenance tag**: `<!-- Source: Variant 1 (card 1), F4, raised from Note and widened by invariant probe INV-006 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions: see re-scan

### Change 3: F4, guide sentence true only with role approval off
- **Status**: Applied
- **Source**: Invariant probe INV-005
- **Target**: Merged F4
- **Before**: Not in either card
- **After**: Medium
- **Provenance tag**: `<!-- Source: invariant probe INV-005, new -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 4: F5, confirmation by a person
- **Status**: Applied
- **Source**: Variant 1, F2
- **Target**: Merged F5
- **Before**: Medium
- **After**: Note
- **Provenance tag**: `<!-- Source: Variant 1 (card 1), F2, lowered from Medium -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 5: F6, wrong handoff line number
- **Status**: Applied
- **Source**: Variant 1, F3
- **Target**: Merged F6
- **Before**: Note
- **After**: Note, renumbered
- **Provenance tag**: `<!-- Source: Variant 1 (card 1), F3 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Also carried: "Checked and found sound" line
- **Status**: Applied
- **Source**: Variant 1, restated by the refactor plan
- **Before**: "Old shared list with role approval off" and the other items
- **After**: The plan's wider wording ("old shared list", adds the seeded entry, "No tests were run by anyone")

### Changes not made
C-001, X-001, S-001 and A-001 were left out, as the plan lists.

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: ✅ one title, three sections, six finding headings
- Section ordering: ✅ verdict, F1 to F6 in plan order, sound line, paths
- Document flow: ✅ verdict counts (1 Blocking, 3 Medium, 2 Note) match the six headings

### Internal References
- Total references: 9 distinct cited files
- Resolved: 9 (file existence only; line numbers and quoted content were not re-checked)
- Broken: 0
- The four short path names (PLAN, SPEC, GUIDE, CYCLE) are all defined in the Paths section.

### Contradiction Re-Scan
- New direct contradictions introduced: 0
- Details: one wording tension. The sound line now covers the "old shared list" case as a whole, while F3 reports a report gap inside that case (old shared list with no `owner_account_id`). The base line was narrower ("with role approval off"). Both are kept as the plan states them. F3 says the gap existed before this plan.

## Summary

- Total changes planned: 5
- Successfully applied: 5
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS

## Note

`diff-analysis.md` row X-002 quotes Variant 1 as saying "The issue's four points each have a task", but that sentence is not in `variant-1-original.md`.

Orchestrator follow-up: the sound line in merged-verdict.md was narrowed to "old shared list with role approval off (apart from the signed-in account gap in F3)", which removes the wording tension above.
