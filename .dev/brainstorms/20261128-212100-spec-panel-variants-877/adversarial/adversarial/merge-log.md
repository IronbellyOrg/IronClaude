# Merge Execution Log

## Metadata
- Base: Variant A (unmodified; the merge was applied to a copy)
- Plan: `refactor-plan.md` (29 planned changes, applied in the plan's order, Change 1 first)
- Executor: merge-executor agent
- Changes applied: 29 of 29 planned
- Status: success
- Timestamp: 2026-11-28T22:51:41Z
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-877/.dev/brainstorms/20261128-212100-spec-panel-variants-877/adversarial/merged-output.md`

Validation column key: S = structural integrity, R = references, C = contradictions. All three were run on the merged text as a whole after the last change (see Post-Merge Validation) and per change by reading the changed sentence in place.

## Changes Applied

### Change 1: Seed's three outcomes; keep-and-commit and fold as the two forms of align
- **Status**: Applied
- **Source**: Variant B, Section 3 (Definitions)
- **Target**: Base, Section 3 Outcome bullet; token rename in FR-5, FR-6, FR-7, FR-11, C-3, template fields 9 and 10, Section 8 append-only bullet, R-8, R-10, OQ-3, OQ-4
- **Before**: Outcome set KEEP, ALIGN, RETIRE, ITERATE in upper case.
- **After**: Seed's closed set of three (align, retire, iterate) with keep-and-commit and fold as the two forms of align; "Kept, folded, aligned" definition added; all 13 token places renamed.
- **Provenance tag**: `<!-- Source: Variant B, Section 3 (Definitions), rows Outcome, ... - merged per Change #1 -->` plus `Base (original, modified)` tags on each renamed requirement
- **Validation**: S ok | R ok | C ok (search for upper-case KEEP, ALIGN, RETIRE, RETIRED, ITERATE in the body finds nothing)

### Change 2: Pre-approval copy ban covers every copy location
- **Status**: Applied
- **Source**: Variant B, Section 6 C-2
- **Target**: Base, C-2
- **Before**: C-2 named `src/`, `tests/`, `docs/`, `plugins/` and today's `spec-panel.md`.
- **After**: C-2 also covers the plugin mirror, installed copies, any new `spec-panel-*` command, the sync-dev output folder and the installed command folder.
- **Provenance tag**: `<!-- Source: Variant B, Section 6 C-2 - merged per Change #2 -->`
- **Validation**: S ok | R ok | C ok

### Change 3: Promotion change sets (FR-16) and behaviour cases (FR-17)
- **Status**: Applied
- **Source**: Variant B, FR-15 and FR-1 acceptance; Variant C, FR-15 and test surface
- **Target**: Base, FR-13 acceptance clause (written by Change 5); new FR-16 and FR-17 after FR-15
- **Before**: A `git status` acceptance clause; no change-set or case requirements.
- **After**: FR-13 acceptance clause names the sync-dev output and installed command folders; FR-16 and FR-17 added, with "proposed, never passed" kept.
- **Provenance tag**: `<!-- Source: Variant B, Section FR-15 (with Variant C, Section FR-15 cases) - merged per Change #3 -->`, `<!-- Source: Variant C, Section FR-15 and Test surface and regression priorities - merged per Change #3 -->`
- **Validation**: S ok | R ok (FR-16 cites P-5, C-8, C-6, FR-5, FR-17; FR-17 cites FR-5, C-2, FR-16, OQ-1) | C ok

### Change 4: #890 search check in the evidence acceptance
- **Status**: Applied
- **Source**: Variant B, FR-5 acceptance (as amended by INV-009)
- **Target**: Base, FR-10 acceptance
- **Before**: Evidence index "none in the excluded folders".
- **After**: Two sentences appended: each citation of `.dev/eval-workspaces/tasklist-review-panel/` labelled #890-affected and supporting no outcome; every cited path openable at `44e877319` or later. (The phrase before them was replaced by Change 23c.)
- **Provenance tag**: `<!-- Source: Variant B, Section FR-5 - merged per Change #4 -->`
- **Validation**: S ok | R ok | C ok (see observation 1)

### Change 5: Manifest rows from `product-paths.txt`
- **Status**: Applied
- **Source**: Variant B, FR-10
- **Target**: Base, FR-13 first sentence and acceptance line
- **Before**: Manifest "per file" list with a `git status` acceptance.
- **After**: New first sentence (rows from `product-paths.txt`, source sha256, byte-identical flag, allowed-edit rule), A's second sentence kept, slots 1 to 4 filled in plan order, acceptance line rewritten with the bracketed slot filled by Change 17b.
- **Provenance tag**: `<!-- Source: Variant B, Section FR-10 - merged per Change #5 -->`
- **Validation**: S ok | R ok | C ok (acceptance says "every NEW row", consistent with Change 18)

### Change 6: Missing archive file shows as an unfillable row
- **Status**: Applied
- **Source**: Variant B, FR-10
- **Target**: Base, FR-13 body slot 1
- **Before**: No handling of a missing archive file.
- **After**: Sentence inserted: row stays with sha256 "missing", cannot be filled in, is not promoted.
- **Provenance tag**: `<!-- Source: Variant B, Section FR-10 - merged per Change #6 -->`
- **Validation**: S ok | R ok | C ok

### Change 7: Four named unverified claims in the installed-state disclosure
- **Status**: Applied
- **Source**: Variant B, FR-13
- **Target**: Base, FR-2 body and acceptance
- **Before**: One-line disclosure only.
- **After**: Four named UNVERIFIED items added to the body; acceptance requires at least these four.
- **Provenance tag**: `<!-- Source: Variant B, Section FR-13 - merged per Change #7 -->`
- **Validation**: S ok | R ok | C ok

### Change 8: Transformation principles P-1 to P-6
- **Status**: Applied
- **Source**: Variant B, Section 4 and template field 7
- **Target**: New Section 4; renumbering of old 4 to 10 as 5 to 11; template field 8; FR-9; R-10
- **Before**: No principles; sections 1 to 10.
- **After**: New `## 4. Transformation principles` with P-1 to P-6; six internal section references retargeted (FR preamble to section 7, C-1 to section 5, findings items 5, 9, 10 to sections 7, 10, 11, R-9 to section 9); field 8 cites a principle; FR-9 carries the P-1/P-3 sentence; R-10 cites P-6.
- **Provenance tag**: `<!-- Source: Variant B, Section 4 (Transformation principles) - merged per Change #8 -->` plus `Base (original, modified)` tags on each retargeted reference
- **Validation**: S ok (sections 1 to 11 consecutive) | R ok (every section reference resolves) | C ok

### Change 9: Unavailable checker is a gap, not a pass
- **Status**: Applied
- **Source**: Variant C, FR-18 acceptance and FR-15
- **Target**: Base, C-6 and the guards bullet in Section 9
- **Before**: C-6 stated only the check; guards bullet ended at "outlive their authors."
- **After**: Gap rule appended to C-6; guards bullet extends it to each guard.
- **Provenance tag**: `<!-- Source: Variant C, Section FR-18 and FR-15 - merged per Change #9 -->`
- **Validation**: S ok | R ok | C ok

### Change 10: #549 handoff as three lists, and a disposition check
- **Status**: Applied
- **Source**: Variant C, FR-16 and FR-1 acceptance
- **Target**: Base, FR-12 first two sentences; FR-9 acceptance
- **Before**: One table with "port" or "do not port".
- **After**: Three lists (proposed, excluded, undecided); FR-9 acceptance gains "no component action contradicts its variant's outcome".
- **Provenance tag**: `<!-- Source: Variant C, Section FR-16 - merged per Changes #10 and #13 -->`
- **Validation**: S ok | R ok | C ok

### Change 11: No endorsement of a second review loop
- **Status**: Applied
- **Source**: Variant C, FR-11
- **Target**: Base, C-5 after its first sentence
- **Before**: C-5 first sentence only.
- **After**: "The findings must not endorse a second independent review loop." inserted.
- **Provenance tag**: `<!-- Source: Variant C, Section FR-11 - merged per Change #11 -->`
- **Validation**: S ok | R ok | C ok

### Change 12: Hard-gate merge stays an owner question; stoprule promotion waits
- **Status**: Applied
- **Source**: Variant C, FR-9
- **Target**: Base, C-9
- **Before**: C-9 ended at "#734 owns adding `## Unattended mode`".
- **After**: Two sentences appended (stoprule not promoted until OQ-1 answered; ownership recorded before promotion).
- **Provenance tag**: `<!-- Source: Variant C, Section FR-9 - merged per Change #12 -->`
- **Validation**: S ok | R ok | C ok

### Change 13: No contract "known to port" before its record is decided
- **Status**: Applied
- **Source**: Variant C, FR-16
- **Target**: Base, FR-12 third sentence
- **Before**: "The table names the contracts #549 is known to port: the stoprule cap and the sealed ledger."
- **After**: Cap and sealed ledger each placed explicitly in one of three lists; an iterate record's contract is undecided.
- **Provenance tag**: `<!-- Source: Variant C, Section FR-16 - merged per Changes #10 and #13 -->`
- **Validation**: S ok | R ok | C ok

### Change 14: Stoprule consumer matrix with cap-boundary cases
- **Status**: Applied
- **Source**: Variant C, FR-8 and test surface
- **Target**: Base, FR-5 body slot 1 and acceptance
- **Before**: FR-5 listed the gate fields only.
- **After**: Compatibility checks per gate field, cap-and-beyond cases, label-not-invent rule; acceptance requires the proposed test matrix.
- **Provenance tag**: `<!-- Source: Variant C, Section FR-8 - merged per Change #14 -->`
- **Validation**: S ok | R ok | C ok

### Change 15: "Already in today's command" needs evidence and kind of match
- **Status**: Applied
- **Source**: Variant C, template note
- **Target**: Base, FR-8 body phrase and acceptance
- **Before**: "whether today's command already carries it as prose."
- **After**: "...already carries it, and whether as prose, executable enforcement, or both"; acceptance requires evidence reference and match kind. Template field 4 is updated once, by Change 28b.
- **Provenance tag**: `<!-- Source: Variant C, Section template note - merged per Change #15 -->`
- **Validation**: S ok | R ok | C ok

### Change 16: Every handoff entry links to its record and approval status
- **Status**: Applied
- **Source**: Variant C, FR-16 acceptance
- **Target**: Base, FR-12 acceptance
- **Before**: "every FR-9 contract appears once; no retired-only contract is marked "port"."
- **After**: Exactly-one-of-three-lists rule, retired-variant rule, link to record and approval status, no unconditional instructions.
- **Provenance tag**: `<!-- Source: Variant C, Section FR-16 acceptance - merged per Change #16 -->`
- **Validation**: S ok | R ok | C ok

### Change 17: Approval binds a committed snapshot
- **Status**: Applied
- **Source**: Round 3 amendment INV-001 (Variant B's wording)
- **Target**: Base, FR-14 body slot 1; FR-13 acceptance slot
- **Before**: FR-14 named a commit but had no re-approval rule.
- **After**: Commit-before-presenting, return-to-pending and FR-8 rebuild rule appended to FR-14; "Before the copy, each source's sha256 is compared with the value in the approved commit's manifest." placed in the FR-13 acceptance slot; the bracketed slot marker is gone.
- **Provenance tag**: `<!-- Source: Round 3 amendment INV-001 - merged per Change #17 -->`
- **Validation**: S ok | R ok | C ok

### Change 18: NEW and EXISTING manifest rows
- **Status**: Applied
- **Source**: Round 3 amendment INV-002 (agreed text)
- **Target**: Base, FR-13 body slot 2; Section 3 Promotion bullet; new Baseline commit bullet; FR-16 first bullet (confirmed only)
- **Before**: "Promotion: copying a kept or aligned artifact into `src/<pkg>/` after approval."
- **After**: NEW/EXISTING paragraph in FR-13; Promotion redefined as applying manifest rows (copy NEW, reviewed edit EXISTING); "Baseline commit" defined.
- **Provenance tag**: `<!-- Source: Round 3 amendment INV-002 - merged per Change #18 -->`
- **Validation**: S ok | R ok (OQ-8 defined) | C ok (FR-16 first bullet already reads "edits only the targets on the approved manifest")

### Change 19: Proof that the owner approved
- **Status**: Applied
- **Source**: Round 3 amendment INV-003 (Variant A's wording, disclosure sentence from the round 3 B row)
- **Target**: Base, FR-14 body slot 2
- **Before**: No proof requirement.
- **After**: Status changes only with a link to Clay's own act naming the findings commit; author never sets it alone; silence and deadlines are not approval; limit of the proof disclosed.
- **Provenance tag**: `<!-- Source: Round 3 amendment INV-003 - merged per Change #19 -->`
- **Validation**: S ok | R ok | C ok

### Change 20: Variant arm's base text
- **Status**: Applied
- **Source**: Round 3 amendment INV-005 (Variant B's wording)
- **Target**: Base, FR-11 new field 11 and "eleven"; FR-7 owner note
- **Before**: Ten fields; no rule on the variant arm's base.
- **After**: Field 11 added; acceptance reads "all eleven fields filled"; armb note appended to FR-7.
- **Provenance tag**: `<!-- Source: Round 3 amendment INV-005 - merged per Change #20 -->`
- **Validation**: S ok | R ok (FR-7 cites FR-11 field 11) | C ok

### Change 21: Iterate approval authorizes only its test; default is retire
- **Status**: Applied
- **Source**: Round 3 amendment INV-006
- **Target**: Base, FR-11 fields 9 and 10; FR-14 body slot 3
- **Before**: Field 9 "normally RETIRE"; field 10 "Who runs it, and the deadline."
- **After**: Field 9 "retire, never another iterate", covering inconclusive results; field 10 gains the C-2 run-location owner note; FR-14 gains the iterate-only authorization and second-approval sentences. "Temporary checkout" is not used.
- **Provenance tag**: `<!-- Source: Round 3 amendment INV-006 - merged per Change #21 -->`
- **Validation**: S ok | R ok | C ok

### Change 22: Approval covers manifest rows by path
- **Status**: Applied
- **Source**: Round 3 amendment INV-008 (Variant A's wording)
- **Target**: Base, FR-5 body slot 3; FR-13 body slot 4
- **Before**: No row-level approval rule.
- **After**: Definition of the six decided items, reconciliation with the 16 rows and the imported-modules rule in FR-5; by-path approval, installed-hash scope and armb inventory sentences in FR-13.
- **Provenance tag**: `<!-- Source: Round 3 amendment INV-008 - merged per Change #22 -->`
- **Validation**: S ok | R ok (cites C-3) | C ok

### Change 23: One definition of #890-affected evidence
- **Status**: Applied
- **Source**: Round 3 amendment INV-009 (Variant A's wording)
- **Target**: Base, Section 3 #890 bullet; FR-11 field 3; FR-10 acceptance phrase; C-4
- **Before**: Two-folder definition.
- **After**: Whole-folder-or-derived definition; field 3 uses it; FR-10 phrase "none that is #890-affected evidence"; C-4 owner note appended.
- **Provenance tag**: `<!-- Source: Round 3 amendment INV-009 - merged per Change #23 -->`
- **Validation**: S ok | R ok (field 3 points to section 3, which is still the Definitions) | C ok

### Change 24: Empty input and known-debt reports at #733's boundary
- **Status**: Applied
- **Source**: Round 3 amendment INV-010 (agreed text)
- **Target**: Base, FR-5 body slot 2
- **Before**: No empty-input or known-debt rule.
- **After**: Paragraph appended after the matrix, with "C's FR-15" pointed at FR-17; owner decision is OQ-9.
- **Provenance tag**: `<!-- Source: Round 3 amendment INV-010 - merged per Change #24 -->`
- **Validation**: S ok | R ok (FR-17 contains the quoted sentence verbatim) | C ok

### Change 25: Edits allowed after the copy
- **Status**: Applied
- **Source**: Round 3 amendment INV-012 (agreed text)
- **Target**: Base, FR-13 body slot 3
- **Before**: No allowed-edit rule.
- **After**: Three mechanical edits plus owner-adopted OQ-1 hunks, excluding rubric-controlled hunks (C-7); test edits ship in the same change set; rubric-hash tests never edited; #734 owns `## Unattended mode`.
- **Provenance tag**: `<!-- Source: Round 3 amendment INV-012 - merged per Change #25 -->`
- **Validation**: S ok | R ok | C ok

### Change 26: The #520 conflict goes to the owner
- **Status**: Applied
- **Source**: Round 3 amendment INV-013 (agreed text, pointer retargeted to FR-14)
- **Target**: Base, C-5 (clause deleted, paragraph appended); "Debt is named" bullet deleted; R-2, R-3, template field 6
- **Before**: C-5 allowed "named debt with an owner"; a Debt is named bullet; R-2, R-3, field 6 cited the debt path.
- **After**: Debt escape and bullet removed; conflict listed under Decisions asked of the owner, blocked until an explicit owner instruction "proved as in FR-14"; R-2, R-3, field 6 retargeted.
- **Provenance tag**: `<!-- Source: Round 3 amendment INV-013 - merged per Change #26 -->` and `Base (original, modified) - debt path removed per Change #26`
- **Validation**: S ok | R ok | C ok (search for "named debt", "Debt is named", "convergence debt", "declared exception", "debt register" finds nothing)

### Change 27: A retire record keeps and merges nothing
- **Status**: Applied
- **Source**: Round 3 amendment INV-014 (Variant B's wording)
- **Target**: Base, FR-9 body after the P-1 sentence
- **Before**: No rule on retire records.
- **After**: Paragraph appended (no keep or merge on a retire record; surviving contract moves the variant to fold; explanation is evidence, not approval).
- **Provenance tag**: `<!-- Source: Round 3 amendment INV-014 - merged per Change #27 -->`
- **Validation**: S ok | R ok | C ok

### Change 28: Full per-variant diff with every hunk classified
- **Status**: Applied
- **Source**: Round 3 amendment INV-015 (Variant B's wording)
- **Target**: Base, FR-8 body paragraph; template field 4
- **Before**: Template field 4 listed section difference and prose-carried contracts only.
- **After**: FR-8 paragraph on the full diff, hunk classes and stoprule examples; field 4 reworded to carry the full diff and Change 15's enforcement field.
- **Provenance tag**: `<!-- Source: Round 3 amendment INV-015 - merged per Change #28 -->`
- **Validation**: S ok | R ok | C ok (no adopt or decline labels on hunks)

### Change 29: Open questions for the owner
- **Status**: Applied
- **Source**: Owner-level unresolved items (base-selection.md and the convergence assessment)
- **Target**: Base, Section 11 after the OQ table; Section 8 item 2
- **Before**: OQ-1 to OQ-8 only.
- **After**: Block with OQ-9 to OQ-12 (options, recommendation, owner, needed by) and the "not a default" sentence; item 2 says it includes OQ-9 to OQ-12 and every #520 conflict. C-9 not changed (the OQ-11 sentence enters only if the owner picks option a).
- **Provenance tag**: `<!-- Source: Base (original, modified) - owner-level items left open by the debate added per Change #29 -->`
- **Validation**: S ok | R ok | C ok

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: ok. One `#` title, then `##` sections 1 to 11 in consecutive order; no `###` or deeper headings exist, so no level gaps and no orphans.
- Section ordering: ok. New section 4 sits between Definitions and Functional requirements; old sections 4 to 10 are now 5 to 11.
- Document flow: ok. FR-1 to FR-17 in order (FR-16 and FR-17 follow FR-15); C-1 to C-9, R-1 to R-10 and OQ-1 to OQ-12 unrenumbered; the template still has twelve fields; FR-11 has eleven fields and its acceptance says "eleven".
- Provenance: 80 single-line HTML comments, including the three-line header; no multi-line comments, so none breaks a table or list. No model names appear (the only match of a case-insensitive search for "claude" is the repository name `IronbellyOrg/IronClaude` in FR-14).

### Internal References
- Defined and referenced IDs checked by search on the body text with comments removed: FR-1 to FR-17, C-1 to C-9, P-1 to P-6, R-1 to R-10, OQ-1 to OQ-12. Every referenced ID is defined; every defined ID is referenced at least once.
- Section references (seven): "section 7" (FR preamble, findings item 5), "section 5" (C-1), "section 3" (FR-11 field 3), "section 10 below" and "section 11 below" (findings items 9, 10), "section 9" (R-9). All point to the right headings.
- Debate IDs (INV-NNN, S-/C-/X-/A-NNN) in body text outside comments: none.
- Total references: 7 section references plus all requirement IDs above. Resolved: all. Broken: 0.

### Contradiction Re-Scan
- Sentences allowing a copy or command change before approval: none. C-2 bars every location until FR-14 shows approval; the other copy mentions (P-4, FR-13, FR-16, Promotion, C-7, C-8) describe promotion after approval or the manifest as the plan's input; FR-17's cases are "proposed, never passed" and none is run before approval; the iterate test runs from `.dev/`.
- "Named debt" escape for the #520 conflict: none left (search for "named debt", "Debt is named", "convergence debt", "declared exception", "debt register" finds nothing). The phrase "known debt" appears only in the #733 report name ("PASS with known debt") and is unrelated.
- Old outcome names: search for upper-case KEEP, ALIGN, RETIRE, RETIRED and ITERATE in the body finds nothing. Lower-case "retire" and "iterate" remain only as the seed's outcome names; "kept", "aligned" and "folded" are covered by the "Kept, folded, aligned" definition.
- New contradictions introduced: 0.

### Observations (not defects; no plan fix applies)
1. FR-10 acceptance says the evidence index lists "none that is #890-affected evidence" and, in the next sentence, that each citation of the tasklist-review-panel folder is labelled #890-affected. Both come from the plan's text. They fit together if the labelled citations live in the excluded-evidence list the FR-10 body already requires, not in the evidence index; the text does not say so in one place.
2. P-1 quotes "report line 2934" with no named report. The plan gives this wording exactly (Variant B's sentence) and the base never defines "the report". Left as planned.
3. FR-5 and FR-13 are now long single paragraphs because they take four to six changes each; the plan's slot order is kept inside each.

## Summary
- Total changes planned: 29
- Successfully applied: 29
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
