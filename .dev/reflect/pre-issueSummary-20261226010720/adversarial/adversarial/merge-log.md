# Merge Execution Log

## Metadata
- Base: Variant 2 (qa reviewer card, `variant-2-original.md`), source ids `reviewer-2:*`
- Executor: merge-executor
- Changes applied: 9 of 9
- Status: success (all planned changes applied; see "Open item for the orchestrator" under Summary)
- Timestamp: 2026-12-26T01:45:00Z (the merge date given in the task)

Merged output: `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/reflect/pre-issueSummary-20261226010720/adversarial/merged-output.md`

## Changes Applied

### Change 1: Add the attribution defect
- Status: applied
- Source: Variant 1, Deviations row 3 and findings-block F3
- Target: Deviations (after M4) and Findings block
- Before: base had no such finding
- After: M5, Blocking (Decision)
- Provenance tag: `Variant 1, Deviations row 3 and findings-block F3 (Change 1)`
- Validation: text, `create.md:22` citation and fix copied from the card; JSON line present

### Change 2: Add the unfrozen observer prompt
- Status: applied
- Source: Variant 1, row 4 and F4
- Target: Deviations and Findings block
- Before: base had no such finding
- After: M6, Blocking (Decision)
- Provenance tag: `Variant 1, Deviations row 4 and findings-block F4 (Change 2)`
- Validation: citations plan:25, 59, 85 copied; JSON line present

### Change 3: Add the wrong-folder marker check
- Status: applied
- Source: Variant 1, row 5 and F5
- Target: Deviations and Findings block
- Before: base had no such finding
- After: M7, Blocking (Decision), with a "Related: M4" line; the two findings stay separate
- Provenance tag: `Variant 1, Deviations row 5 and findings-block F5, with a cross-reference to M4 (Change 3)`
- Validation: cross-reference resolves to M4

### Change 4: Add the unpassable final status check
- Status: applied
- Source: Variant 1, row 6 and F6
- Target: Deviations and Findings block
- Before: base had no such finding
- After: M8, Blocking (Decision)
- Provenance tag: `Variant 1, Deviations row 6 and findings-block F6 (Change 4)`
- Validation: the card's table labels this row MEDIUM while calling it blocking; the merged card states only the grade, as the plan sets it

### Change 5: Correct base F2 with the guard evidence and the disclosure fix
- Status: applied
- Source: Variant 1, row 2, F2 and the "Points from the first-pass card" guard paragraph
- Target: base F2, now M2
- Before: "The claim that a worker cannot start a main session has no supporting evidence in the supplied materials." Fix: "Specify a verified main-session execution route, or obtain an explicit scope change before replacing that deliverable."
- After: the claim is stated as true with `launch-level-guard.sh:99-102`, a real run is possible through the coordinator, and the missing disclosure sentence is added. Fix: route through the coordinator or a person, or record a scope change with authority, and disclose the stand-in in the comment text (plus row 2's acceptance-check sentence). Grade unchanged.
- Provenance tag: `Base (original, modified) ... (Change 5)`
- Validation: matching Notes bullets updated so they no longer say the claim is unverified or unsupported

### Change 6: Regrade base F3
- Status: applied
- Source: debate round 2, point X-002
- Target: base F3, now M3, and its Findings block line
- Before: Blocking (Decision), blocking true
- After: Medium, blocking false; the claim prefix changed to "Medium:" to match
- Provenance tag: `Base (original, modified) ... (Change 6)`
- Validation: no other text changed

### Change 7: Drop the correction of base F7
- Status: applied
- Source: Variant 1, "Points from the first-pass card" (`quality-gates.md:30`)
- Target: base F7, now M11
- Before: "this is a misleading label, not a missing product change" with the fix "Label it as deferred"
- After: Note recording the ruling "not a defect"; Correction: None
- Provenance tag: `Base (original, modified) ... (Change 7)`
- Validation: JSON claim rewritten to match; category and citations kept

### Change 8: Add the Variant 1 Medium findings the base lacks
- Status: applied
- Source: Variant 1 rows 7, 9, 11 (F7, F9, F11); rows 8 and 10 merged into base F5 and F6
- Target: Deviations and Findings block
- Before: base had no findings for rows 7, 9, 11; base F5 and F6 listed one source each
- After: M12, M13, M14 (Medium); M9 and M10 list both source ids; base F1 and row 1 are likewise one finding, M1
- Provenance tag: per finding, see the Source comments
- Validation: rows 9 and 11 give no fix in the card, and M13 and M14 say so rather than supplying one

### Change 9: Add the invariant-probe section
- Status: applied
- Source: `invariant-probe.md`, INV-001 to INV-010
- Target: new section "Invariant probe (Round 2.5)" before the Adherence summary
- Before: no section
- After: ten-row table copied unchanged, plus a short key for the letters "fix a" to "fix g" that the rows use (mapping taken from the rows' own wording)
- Provenance tag: `invariant-probe.md, INV-001 to INV-010, rows copied unchanged (Change 9)`
- Validation: 10 rows; 3 HIGH, 6 MEDIUM, 1 LOW; all UNADDRESSED, matching the probe summary

### Other edits required by the plan or by the changes above
- Adherence summary: per the plan's "Changes NOT Being Made" table (last row), posting was removed from the "Necessary deviation" line, which now reads 2 instead of 3. The other matrix counts were not recomputed, and the section says so.
- Title block, "In plain words" NEXT row and Deviations intro: finding counts updated to 14 and seven blocking; "all Drift" replaced by the per-card categories.
- Findings renumbered M1 to M14 throughout, including the Notes.
- Not carried over: the base card's persona/model header lines and self-report footer (they describe one reviewer, not the merge), the reviewers' HIGH/MEDIUM/LOW severity lines (the grade replaces them), and the Variant 1 "Notes: not verified" bullets (not in the plan).

## Post-Merge Validation

### Structural Integrity
- Base section order kept: title block, In plain words, Deviations, (new) Invariant probe, Adherence summary, Notes, Findings block.
- 3 provenance header lines; 21 Source comments covering the title block, every section and every finding.
- 14 finding headings, 14 JSON lines, 10 invariant rows.
- A text search found no em or en dashes.

### Internal References
- Finding cross-references in body text (outside headings, comments and the JSON block): 15, all resolve to M1 to M14.
- Finding cross-references in Source comments: 3, all resolve.
- Invariant ids named in the section intro: 3 (INV-001, INV-002, INV-007), all in the table.
- Unresolved references: 0.
- Not checked: source-file and plan line numbers were copied from the cards and the probe and were not re-read against the repository.

### Contradiction Re-Scan
- M2 and the Notes now agree on the launch guard.
- M3 (Medium) and INV-001 are consistent: INV-001 says the real main-session route would add retry calls beyond what rewording the limit covers.
- M10: the two cards differed on when to compare the scratch copies; the merged text keeps "before the calls" and records the other proposal.
- M1's fix has a known gap (INV-004: it drops refusals for numbers outside the part). Both are in the output; neither is altered.
- M2's disclosure fix does not by itself satisfy `source.md:44` (INV-010). Both are in the output.
- M8's fix (allow `.dev/reflect/`) does not cover a kept marker file (INV-003). Both are in the output.

## Summary

9 of 9 planned changes applied. Merged findings: 7 Blocking (3 Missing: M1, M2, M4; 4 Decision: M5 to M8), 6 Medium (M3, M9, M10, M12, M13, M14), 1 Note (M11). Total 14.

Open item for the orchestrator: the debate transcript says the unaddressed invariants are "carried into the merged output as findings", but the refactor plan (Change 9) places them in a table section only. The plan was followed, so the Findings block holds no INV entries. A consumer that reads only the Findings block will miss INV-001, INV-002 and INV-007 (all HIGH).
