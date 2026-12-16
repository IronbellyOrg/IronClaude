# Merge Log

## Metadata

- Base: Variant 1 (reviewer-1-card), `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/artifacts/reflect-1/adversarial/adversarial/variant-1-original.md`
- Non-base variant (provenance only): Variant 2 (reviewer-2-card), `variant-2-original.md` in the same folder
- Plan: `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/artifacts/reflect-1/adversarial/adversarial/refactor-plan.md` (18 changes)
- Merged output: `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/artifacts/reflect-1/adversarial/merged-review-card.md`
- Executor: merge-executor
- Changes applied: 18 of 18
- Status: success
- Timestamp: 2026-12-15T22:31:57Z
- Deviations from the plan: none that change a number, line number, issue number or anchor. Two notes are recorded under Changes 1 and 14: (1) path shorthands `IF/`, `P` and `source.md` in the plan's reasons and citations were expanded to full repo-relative paths, as the plan's specification requires; (2) Change 14 has no separate source tag value, so F tags of blocking findings carry the clause line and the Change #14 effect is logged here.

## Changes Applied

### Change 1: Restructure the base card into the merged-card layout
- Status: Applied
- Source: Variant 1, whole card
- Target: `merged-review-card.md` (new file)
- Before: Variant 1 card: verdict prose, 7-bullet list, one findings block of 11 findings, self-report, calibration.
- After: provenance header comments, title, header block, `## Verdict`, `## Shared precondition: the owner's decision on closed stories`, `## Merged findings` (F1 to F16), `## Where the two cards graded differently`, `## Defects found only by the invariant probe (not in either card)`, `## What was not verified`, `## Findings block`, in the order the plan gives.
- Provenance tag: header comments `Provenance`, `Base`, `Merge date: 2026-12-15T22:28:48Z`; section tag on the header block `Source: Base (original, modified) -- Change #1`.
- Validation: heading list checked with grep; order matches the plan. Note: the plan's path shorthands `IF/`, `P` and `source.md` were written as full repo-relative paths (required by the plan's specification).

### Change 2: Amend F1 (check 2)
- Status: Applied
- Source: Variant 2 F1; probe INV-009, INV-019
- Target: F1
- Before: Variant 1 F1 claim: 28 CLOSED plan stories, `check-workmap.py` lines 79-80.
- After: spec claim (34 of 208), reason, 5 citations (74-83, 109-118, 1-208, source.md 17) and the section text with the 34 breakdown (28 closed Iteration 4 keys listed, 4 closed Later, 2 not found) and the note that "28 CLOSED rows" stays true for `plan-stories-live.tsv`.
- Provenance tag: `<!-- Source: Variant 1 ... V1-F1; Variant 2 ... V2-F1 -> Target F1, Change #2, Disposition: merged-from-multiple, Decision basis: debate C-001, X-001, X-004; gate INV-009, INV-019 -->`
- Validation: claim text equals the plan's claim character for character (script compare); 5 citations parsed.

### Change 3: Regrade F2 to MAJOR
- Status: Applied
- Source: Variant 2 F4
- Target: F2
- Before: Variant 1 F2 severity CRITICAL.
- After: MAJOR, blocking true, clause Missing, claim and reason from the specification, citations 37-38, 140, 153.
- Provenance tag: `... V1-F2; ... V2-F4 -> Target F2, Change #3, Disposition: modified, Decision basis: debate X-002`
- Validation: claim and reason equal to the plan.

### Change 4: Split V1-F3 into F3 and F5, amend F3
- Status: Applied
- Source: Variant 1 F3; probe INV-018
- Target: F3, F5
- Before: one finding mixing the author-field cause and the count of seven.
- After: F3 (MAJOR, blocking, Decision, lines 10955 and 10989 kept, repair-together sentence) and F5 (MINOR, not blocking, five issues 973, 961, 956, 927, 672).
- Provenance tag: F3 `Disposition: merged-from-multiple, Decision basis: debate X-003; gate INV-018`; F5 `Disposition: modified, Decision basis: both advocates' Round 2 tables`.
- Validation: both claims equal to the plan; MINOR finding has blocking false.

### Change 5: Insert F4 (live-refresh defect)
- Status: Applied
- Source: Variant 2 F6 second half; probe INV-001, INV-018
- Target: F4 (after F3)
- Before: absent from the base.
- After: F4 (MAJOR, blocking, Decision) with the closed set #672, #825, #1163 and the one-rule repair note; the unused citation `check-workmap.py:120-122` is recorded as not carried, with 230-232 used.
- Provenance tag: `... V2-F6 (second half) -> Target F4, Change #5, Disposition: modified, Decision basis: debate C-003; gate INV-001, INV-018`
- Validation: claim equal to the plan.

### Change 6: Keep F6 (reassign-rows.tsv), add Variant 2 as source
- Status: Applied
- Source: Variant 1 F4; Variant 2 F2
- Target: F6
- Before: V1-F4 only.
- After: F6 from the specification; sources V1-F4, V2-F2; calibration V1 0.65, V2 0.75.
- Provenance tag: `Disposition: merged-from-multiple, Decision basis: debate C-004`
- Validation: claim equal to the plan; numbers 22, 23, #376, #1261, #313, #825, #1163 kept.

### Change 7: Amend F7 (17 versus 18 Clay keys)
- Status: Applied
- Source: Variant 1 F5; Variant 2 F3; probe INV-022
- Target: F7
- Before: V1-F5 ("13 remain").
- After: F7 with "13 stay (12 if closed stories are excluded under F1)", corrected loop text "the 18 Clay keys minus the five moved ones" and the note that a closed story is among the 13.
- Provenance tag: `Disposition: merged-from-multiple, Decision basis: debate C-005; gate INV-022`
- Validation: claim equal to the plan.

### Change 8: Split V1-F6 into F8 and F9, merge V2-F7 into F9
- Status: Applied
- Source: Variant 1 F6; Variant 2 F7; probe INV-023
- Target: F8, F9
- Before: one finding covering Tasks 6 and 8, with `split4.sh` lines 12, 25, 27, 31.
- After: F8 (Task 6; lines 25, 27, 31) and F9 (Task 8; allow-list must name check 10's line).
- Provenance tag: F8 `Disposition: modified, Decision basis: debate C-006; gate INV-023`; F9 `Disposition: merged-from-multiple, Decision basis: debate C-006; gate INV-023`.
- Validation: claims equal to the plan. Line 12 of `split4.sh` is dropped from the claim as the anchor table says (Task 6 rewrites the header rule list that holds it); logged under the Dropped-Anchor Audit.

### Change 9: Amend F10 (snapshot omissions)
- Status: Applied
- Source: Variant 1 F7; probe INV-021, INV-003
- Target: F10
- Before: V1-F7 cited `check-workmap.py` line 292 and listed three omissions.
- After: F10 citing line 294, with the ten omitted files listed and the flat-snapshot note in the section text.
- Provenance tag: `Disposition: modified, Decision basis: debate C-007 (line 292 corrected to 294 by orchestrator check); gate INV-021, INV-003`
- Validation: claim equal to the plan; the number 292 survives only in the section text that records the correction.

### Change 10: Insert F11 (Task 9 snapshot path), non-blocking
- Status: Applied
- Source: Variant 2 F5; probe INV-016
- Target: F11 (after F10)
- Before: absent from the base (V2-F5 was graded blocking in Variant 2).
- After: F11, MAJOR, blocking false, no clause line.
- Provenance tag: `Disposition: modified, Decision basis: debate X-005; gate INV-016, INV-003`
- Validation: claim equal to the plan; blocking false in both the section and the block.

### Change 11: Keep V1-F8, V1-F9, V1-F10 as F12, F13, F14
- Status: Applied
- Source: Variant 1 F8, F9, F10; probe INV-013, INV-017
- Target: F12, F13, F14
- Before: V1-F8, V1-F9 ("so the id may shift", "Clay gains 18 stories"), V1-F10.
- After: spec claims; F13 drops the hedge "may" and states the mechanism (13 stories gained, 2 lost; "the id can change").
- Provenance tag: `Disposition: modified, Decision basis: debate C-008` (F13 also `gate INV-013`; F12 also `gate INV-017`). The disposition is `modified` rather than `preserved-exact` because the claim wording now follows the specification rather than the base text.
- Validation: claims equal to the plan.

### Change 12: Keep V1-F11 as F15 with the case qualifier
- Status: Applied
- Source: Variant 1 F11; probe INV-010
- Target: F15
- Before: "check-workmap has 16 William lines not 15", "E1 goal has no William (only E2 and E4 do)".
- After: "16 lines matching grep -i william (15 with a capital W)"; "the E1 goal names no William".
- Provenance tag: `Disposition: modified, Decision basis: both advocates' gate-response tables; gate INV-010`
- Validation: claim equal to the plan.

### Change 13: Insert F16 (coverage matrix gap)
- Status: Applied
- Source: Variant 2 F8
- Target: F16 (last finding)
- Before: absent from the base.
- After: F16, MAJOR, blocking false; the claim prefix "Medium:" is not carried.
- Provenance tag: `Disposition: modified, Decision basis: debate C-009`
- Validation: claim equal to the plan; citations 14-34, 1, 19-26.

### Change 14: Show the blocking clause for every blocking finding
- Status: Applied
- Source: Variant 2 claim prefixes "Blocking (Missing)" and "Blocking (Decision)"
- Target: `Blocking clause:` line in F1, F2, F3, F4, F6, F7, F8, F9, F10
- Before: no clause shown in the base.
- After: F2 and F10 show Missing; F1, F3, F4, F6, F7, F8, F9 show Decision. Non-blocking findings have no clause line. The clause is not in any findings-v2 claim.
- Provenance tag: carried by each F section's requirement-level tag (decision basis S-003 is not repeated in each tag).
- Validation: script check shows the nine blocking sections have the line; claims are equal to the plan and hold no grade label.

### Change 15: Add the shared-precondition section
- Status: Applied
- Source: invariant-probe.md INV-015; gate response
- Target: `## Shared precondition: the owner's decision on closed stories`
- Before: absent.
- After: options (a) exclude through `plan/excluded.tsv` (row 895 precedent) and (b) keep and relax check 2, the unverified third option "mark done", and the `split4.sh:25` versus `check-workmap.py:232` note. No grade changes.
- Provenance tag: `<!-- Source: invariant-probe.md INV-015; gate response (both advocates ACCEPT) -- Change #15, additive -->`
- Validation: F1, F3, F4, F7 and Task 8 check 11 all named; every F id used exists.

### Change 16: Add the grading-disagreement section
- Status: Applied
- Source: debate-transcript.md scoring matrix
- Target: `## Where the two cards graded differently`
- Before: absent.
- After: table with the 8 rows the plan lists (F1 severity, F1 category, F1 size, F2 severity, F3 citation, F3 and F4 bundling, F8 and F9 scope, F11 blocking), each with merged grade and which card was right.
- Provenance tag: `<!-- Source: Change #16 (additive), from debate-transcript.md scoring matrix -->`
- Validation: 8 data rows counted.

### Change 17: Add the probe-only defects section
- Status: Applied
- Source: invariant-probe.md and both gate responses
- Target: `## Defects found only by the invariant probe (not in either card)`
- Before: absent.
- After: statement that these are not card findings and not in the findings-v2 block, then a table: INV-005, INV-007, INV-012, INV-002, and one row for INV-006, INV-008, INV-014 (the plan lists the three together in one bullet; the three descriptions are kept in the plan's order).
- Provenance tag: `<!-- Source: Change #17 (additive), from invariant-probe.md and both gate responses -->`
- Validation: the findings block holds F1 to F16 only; no INV id appears in it.

### Change 18: Write the verdict, the unverified list and the findings-v2 block
- Status: Applied
- Source: plan specification and Change 18 text
- Target: `## Verdict`, `## What was not verified`, `## Findings block`
- Before: absent (merged forms).
- After: verdict "FAIL." with the counts 9 blocking (1 CRITICAL, 8 MAJOR), 5 MAJOR not blocking, 2 MINOR, plus Variant 2's sentence; seven not-verified items; one fenced block labelled `findings-v2` with 16 JSON lines.
- Provenance tag: section tags `Change #18` on the three sections.
- Validation: see the findings-v2 parse result below.

## Post-Merge Validation

### Structural Integrity

PASS. Heading levels in the merged card: one `#` title, seven `##` sections (Verdict, Shared precondition, Merged findings, Where the two cards graded differently, Defects found only by the invariant probe, What was not verified, Findings block; the header block sits under the title without a heading), sixteen `###` sections F1 to F16 all under `## Merged findings`. A script walked every heading: no level jumps by more than one and no `###` outside `## Merged findings`. Section order matches Change 1. Every F section holds the lines Severity, Blocking, Category, Reason, Claim, Sources, Source calibration, Refs, Evidence; the nine blocking sections also hold the Blocking clause line (F2 and F10 Missing, the other seven Decision); the seven non-blocking sections hold none.

### Internal References

PASS. A script collected every `F<n>` token in the card: the set is F1 to F16 and all exist as sections and as block lines. Every `Change #n` named in a tag is between 1 and 18 (the tags name changes 1 to 13 and 15 to 18; Change 14 is the clause lines and has no tag of its own). Every probe id named in the card (INV-001, 002, 003, 005, 006, 007, 008, 009, 010, 012, 013, 014, 015, 016, 017, 018, 019, 021, 022, 023) is a probe id the plan itself cites. The card's cross-references (F1 named in F7, F3 and F4 naming each other, "see F4" in the F3 claim, F1 named in the shared precondition) point at existing sections. The card's tags cite debate ids (C-, X-) from `debate-transcript.md` and probe ids (INV-) from `invariant-probe.md`; both files exist in `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/artifacts/reflect-1/adversarial/adversarial/` (directory listing at the start of the run). The ids were copied from the plan and not re-read inside those two files.

### Contradiction Re-Scan

PASS. No new contradiction found. Checks made:

- Verdict counts versus findings (script count of the block and the sections): blocking 9, of which CRITICAL 1 (F1) and MAJOR 8 (F2, F3, F4, F6, F7, F8, F9, F10); MAJOR not blocking 5 (F11, F12, F13, F14, F16); MINOR 2 (F5, F15); total 16. Equal to the verdict sentence.
- Severity and blocking in each F section versus the block line: equal for all 16 (script).
- Grading table versus findings: F1 CRITICAL, F2 MAJOR, F11 not blocking, F3 lines 10955 and 10989, the 34 of 208 size: all match the F sections.
- F7 "12 if closed stories are excluded" versus the shared precondition option (a) "Task 10's Clay loop gives 12 keys": same number.
- F3 and F4 both say they are repaired together; the shared precondition names both under the closed-story decision. No section says otherwise.
- Probe-only section says INV-007 is not blocking; the verdict counts do not include any probe item. No section counts a probe item as a finding.
- "28 CLOSED rows" (base card) appears only as the Iteration 4 count of `plan-stories-live.tsv` in the F1 Detail, next to the 34 total; the claim and the grading row say 34 of 208 and that 28 is the Iteration 4 count.

### Threshold Preservation

PASS. All 19 rows of the plan's "Threshold and Anchor Preservation" table checked against the card text (fixed-string search plus reading the section).

| Source variant | Anchor | Target value or disposition | Found in card |
|---|---|---|---|
| V1-F1 | closed rows in `plan-stories-live.tsv`: 28 | preserved-exact as the Iteration 4 count | yes, F1 Detail ("28 closed Iteration 4 stories", "28 CLOSED rows") and grading table |
| V1-F1, V2-F1 | check-2 failures: 28 (V1), two William stories (V2) | 34 of 208 (modified with rationale) | yes, F1 claim and grading row "F1 size" |
| V1-F1 | `check-workmap.py` lines 79-80 | merged into citation 74-83 | yes, F1 citation 74-83 (range contains 79-80) |
| V1-F1 | `plan-stories-live.tsv` lines 109, 118 | preserved-exact | yes, F1 citation lines 109-118 |
| V2-F1 | `source.md` lines 17-19 | preserved as line 17 (holds the quoted text) | yes, F1 citation 17-17 and reason |
| V1-F2, V2-F4 | epic count 3; script lines 37-38 | preserved-exact | yes, F2 claim and citation 37-38 |
| V1-F3 | author-field lines 10955, 10989 | preserved-exact | yes, F3 claim and citations |
| V2-F6 | author-field range 10984-10990 | dropped with rationale (X-003) | yes, named only in the grading row "F3 citation" |
| V1-F3 | swill-ib assignee issues: 5, not seven | preserved-exact | yes, F5 claim |
| V2-F6 | closed stories written back: #825, #1163 | modified to #672, #825, #1163 (INV-001) | yes, F4 claim |
| V1-F4, V2-F2 | 23 rows; plan's 22 | preserved-exact | yes, F6 claim |
| V1-F5, V2-F3 | 18 Clay keys; plan's 17; remaining 13 | preserved-exact plus "12 if closed stories are excluded" | yes, F7 claim |
| V1-F6 | `split4.sh` lines 25, 12, 27, 31 | 25, 27, 31 kept; 12 dropped because Task 6 rewrites the header rule list that holds it (INV-023) | yes, F8 claim names 25, 27, 31; F8 provenance tag records the drop of line 12 |
| V1-F7 | `check-workmap.py` line 292 | modified to 294 (orchestrator check) | yes, F10 citation 294 and the F10 Detail records 292 as corrected |
| V1-F9 | lane id E2-L13 | preserved-exact | yes, F13 claim |
| V1-F11 | 16 William lines; brief's figure 15 | preserved with the case qualifier (INV-010) | yes, F15 claim "16 lines ... (15 with a capital W)" |
| V1-F11 | script banner "ALL CHECKS PASS" (line 322) | preserved-exact | yes, F15 claim and citation 322 |
| V2-F8 | brief lines of the matrix 14-34 | preserved-exact | yes, F16 citation |
| V1, V2 | per-finding calibration V1 0.55 to 0.85; V2 0.50 to 0.75 | copied, no new number | yes, "Source calibration" line in each F section (V1 values 0.55, 0.65, 0.70, 0.75, 0.85; V2 values 0.50, 0.55, 0.60, 0.70, 0.75) |

### Dropped-Anchor Audit

PASS, with six recorded wording drops that the plan's specification makes. Method: each anchor of the plan's table and of its "Anchor-level rule for the non-base variant" was searched in the card; each is present with a provenance tag or is logged below.

Accepted anchors, all present (see the Threshold Preservation table for the 19 numeric rows). Variant 2 anchors: F1 spec link `source.md` line 17 (F1 citation and reason), F2 grade MAJOR (F2), F3 and F4 live-refresh content (F3, F4), F6 (F6), F7 (F7), F9 (F9), F11 (F11, blocking false), F16 citations (F16). Replacements carried by documented equivalents: range 10984-10990 replaced by 10955 and 10989 (F3, grading row "F3 citation"); category `missing-requirement` replaced by `unpassable-check` (F1, grading row "F1 category"); blocking flag of V2-F5 replaced by false (F11, grading row "F11 blocking"). Not carried on purpose: Variant 2's advocate-only citation `check-workmap.py:120-122` (stated in the F4 Detail).

Wording drops that come from the specification text, which the plan says to copy and not re-derive. They carry no number or line that the plan's anchor table lists; they are recorded here and were not re-added:
1. V1-F2: "published folder has E1,E2,E4" is not in the F2 claim (the spec claim names the Task 10 requirement and the missing script edit; the E4 file is named in the F2 citation quote at plan line 140).
2. V1-F3: "only 5 issues have a swill-ib assignee, not seven" moved to F5 (Change 4).
3. V1-F8: "Clay by theme" and "Task 2 gives owners for 24 keys only" are not in the F12 claim.
4. V1-F9: "Clay gains 18 stories" replaced by "gains 13 stories and loses 2" in F13 (Change 11).
5. V1-F11: "(only E2 and E4 do)" after "E1 goal has no William" is not in the F15 claim.
6. V1 verdict counts ("7 blocking, 4 non-blocking") replaced by the merged counts 9, 5, 2 (Change 18).

Variant 2's "Medium:" and "Blocking (Missing)" or "Blocking (Decision)" claim prefixes are not carried in claim text, as Changes 13 and 14 state; the clauses appear as Blocking clause lines.

### findings-v2 parse result

PASS.

Command: `cd /tmp && uv run --no-project python -I -` with a script on standard input that (1) extracts the text between the line "```findings-v2" and the next "```" in `merged-review-card.md`, (2) runs `json.loads` on each non-empty line, and (3) checks: exactly 16 lines; ids F1 to F16 in order; the key set is exactly id, severity, blocking, category, lens, claim, refs, citations; lens equals "reflect-pre"; claim length at most 300; blocking false whenever severity is MINOR; 1 to 8 citations; each citation has role, path, line_start, line_end (and only an optional quote besides); role is plan or spec; path starts with `.dev/`.

Output summary: `lines: 16`; every line printed `ok`; claim lengths between 209 and 286 characters; citation counts 1 to 5; `ALL_OK True`. A second pass compared each section's Claim, Severity, Blocking and Category lines with the block line of the same id: all 16 equal. A third pass compared each section's Claim line with the plan's claim list character for character: all 16 equal. Counts from the block: blocking 9, CRITICAL 1, MAJOR blocking 8, MAJOR not blocking 5, MINOR 2. No stub placeholder (double curly braces) remains in the card or in this log.

## Summary

- Planned changes: 18
- Applied: 18
- Failed: 0
- Skipped: 0
- Deviations logged: 0 that change a number or anchor; the six wording drops under the Dropped-Anchor Audit come from the plan's own specification text and are recorded there
- Post-merge validation: PASS (structural integrity, internal references, contradiction re-scan, threshold preservation, dropped-anchor audit, findings-v2 parse)
- Dash check: both files were searched for the em dash and en dash characters at the end of the run: 0 found in each.
