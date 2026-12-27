# Merge Execution Log

## Metadata

- Base: Variant 2 (haiku:qa), `variant-2-original.md`
- Other variant: Variant 1 (sonnet:analyzer), `variant-1-original.md`
- Plan followed: `refactor-plan.md`
- Executor: merge-executor agent
- Changes applied: 6 of 6
- Status: success
- Timestamp: 2026-12-25 (no command was run, so the exact time was not read)
- Output: `../merged-output.md`

## Changes Applied

In every entry, "Validation" covers heading structure, internal references and new contradictions (details under Post-Merge Validation).

### Change 1: New verdict and header
- **Status**: Applied
- **Source**: Variant 2, lines 6 to 13; counts from Change 6
- **Target**: Base title and header block (replace)
- **Before**: qa reviewer only; 3 deviations; "FAIL, two blocking findings and one non-blocking note"
- **After**: both reviewers named, scope line kept, verdict "13 findings, 5 blocking, 8 not blocking", debate result line, definition of blocking and severity meanings
- **Provenance tag**: `<!-- Source: Base (original, modified) - header block and verdict updated per Change #1, ... -->`
- **Validation**: Pass

### Change 2: Merged blocking findings
- **Status**: Applied
- **Source**: Variant 2 rows 1 and 2; Variant 1 F1 and F4; INV-001, INV-004, INV-009, INV-010
- **Target**: Base section "Deviations" (restructured and renamed)
- **Before**: a three-row deviation table
- **After**: "Why the blocking findings block, and what to change", entries M1 to M5 with the plan's reason and repair text
- **Provenance tag**: one on the section and one on each of M1 to M5
- **Validation**: Pass

### Change 3: Non-blocking repairs
- **Status**: Applied
- **Source**: Variant 1 F2, F3, F5; INV-002, INV-003, INV-005, INV-008, INV-011
- **Target**: Base, new section after Change 2
- **Before**: section did not exist
- **After**: "Repairs for the non-blocking findings", rows M6 to M13
- **Provenance tag**: `<!-- Source: Variant 1 (sonnet:analyzer), F2, F3, F5, and invariant probe items ... - merged per Change #3 -->`
- **Validation**: Pass

### Change 4: Named checks
- **Status**: Applied
- **Source**: Variant 1, "Checked and found consistent", lines 24 to 28
- **Target**: Base section "Adherence summary" (replaced and renamed)
- **Before**: unit totals (30 audited, 27 fully adherent) and category counts
- **After**: the four bullets with the three corrections (meaning of "covered", the missed generated copy, reading and not a test run)
- **Provenance tag**: `<!-- Source: Variant 1 (sonnet:analyzer), ... - merged per Change #4, ... -->`
- **Validation**: Pass

### Change 5: Scope readings and limits
- **Status**: Applied
- **Source**: Variant 2 lines 28, 29, 33, 34; Variant 1 line 30; Round 1 and Round 2 limits
- **Target**: Base section "Notes" (extended and renamed)
- **Before**: two notes on what was checked and not run
- **After**: "Scope and limits" with the plan's six points
- **Provenance tag**: `<!-- Source: Base (original, modified) - "Notes" renamed and extended per Change #5, ... -->`
- **Validation**: Pass

### Change 6: Closing table of merged findings
- **Status**: Applied
- **Source**: all surviving findings
- **Target**: Base section "Findings block" (replaced)
- **Before**: a `findings-v2` block with F1 to F3
- **After**: "Merged findings", the last section, holding only the 13-row table copied from the plan
- **Provenance tag**: `<!-- Source: Base (original, modified) - "Findings block" replaced per Change #6 ... -->`
- **Validation**: Pass

### Left out, as the plan's required shape asks
The old `findings-v2` blocks, the self-report lines (including the four model lines at the top of the base) and the calibration blocks were not copied. The base's "Total deviations" line is replaced by the verdict line. The plan's severity rulings and "Changes NOT Being Made" are not part of the card.

### Wording choices made while applying (no claim, severity, blocking flag or citation changed)
- The em dash in the base title became a colon, and the provenance tags use a hyphen where the template shows an em dash (the card may hold no dashes of that kind).
- "Grounding root" is written as "Folder the claims were checked against".
- The plan Overview's "Words used here" line was added to the header, so the card's short terms are explained.
- Short explanations were added for the debate status, issue 786, the four deviation categories and the four open debate points (meanings of C-002, C-003, C-004, A-003 taken from `diff-analysis.md`).
- One pointer sentence in the blocking section sends the reader to the closing table.
- The plan's shape lists Changes 2 and 3 for the blocking section. Every row of Change 3 is non-blocking, so all of them are in the repairs section.

## Post-Merge Validation

### Structural Integrity: PASS
- Heading hierarchy: pass. One level-1 title, five level-2 sections, five level-3 entries (M1 to M5) under the first level-2 section. No level is skipped.
- Section ordering: pass. It matches the plan's required shape, and "Merged findings" is last with only the table.
- Document flow: pass. No placeholder is left and a search found no em dash or en dash.

### Internal References: PASS
- Total references: 12 (mentions of merged ids and of the "Merged findings" section in the card's text, not counting headings, table rows and comments)
- Resolved: 12
- Broken: 0
- Not counted: INV-001, C-002, C-003, C-004 and A-003 name items in the debate records beside this log, not sections of the card. Plan line numbers and file citations point outside the card and were not re-read; the plan states that the judge read every cited range on 2026-12-25.

### Contradiction Re-Scan: PASS
- New contradictions introduced: 0
- Details: the verdict counts match the table (13 rows, 5 true, 8 false). M3's deletion step, M13's possible hold and the line "no permission to delete a file" agree with each other. This was a read-through by the merge executor, not a separate tool run.

## Summary

- Total changes planned: 6
- Successfully applied: 6
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
