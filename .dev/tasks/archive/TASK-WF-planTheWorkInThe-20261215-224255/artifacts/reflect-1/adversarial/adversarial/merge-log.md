# Merge Execution Log

## Metadata

- Base: Variant 1 (reviewer-1-card, analyzer persona, sonnet class)
- Non-base source: Variant 2 (reviewer-2-card, qa persona, haiku class), used for Changes 4, 5 and 9
- Executor: merge-executor agent
- Plan: `refactor-plan.md` in this folder (9 planned changes)
- Merged output: `/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/artifacts/reflect-1/adversarial/merged-review-card.md`
- Changes applied: 9 of 9 planned
- Status: success
- Timestamp: 2026-12-16T00:10:24Z (merge date in the merged output header: 2026-12-16T00:07:03Z, the time the output was created)
- Note on the plan: its Review Status block first showed an approval timestamp of 2026-12-16T00:12:00Z, later than this run's clock. Resolved: the orchestrator corrected it to 2026-12-16T00:06:00Z (the plan was approved before the merge started at 00:07).
- Amendments: three plan amendments (A1, A2, A3) were applied after orchestrator validation; see "Amendments after orchestrator validation" at the end of this log.

## Changes Applied

### Change 1: Replace the header and verdict line (restructure)
- **Status**: Applied
- **Source**: Variant 1, header lines 1 to 9 (persona, model, reviewer_id, `verdict: FAIL`, short-version line); Variant 2 verdict
- **Target**: Merged output, provenance header (3 comment lines), title, and `## Summary`
- **Before**: Base header named one reviewer's persona and model, then the verdict and a one-sentence short version.
- **After**: Three-line provenance header (base Variant 1, merge date), title, then Summary with `verdict: FAIL`, `merge_method: adversarial`, `convergence_score: 1.0`, `base_variant`, `source_cards`, three plain sentences (what was reviewed, count of 1 Blocking, 6 Medium, 9 Note, 2 probe additions, 1 part-finding dropped, why FAIL), and the path conventions paragraph.
- **Provenance tag**: `<!-- Source: Base (original, modified), Variant 1 header and verdict line, with Variant 2 verdict ... Change #1, Disposition: modified ... -->`
- **Note**: the card-level calibration values C = 0.80 and C = 0.81 first had no slot in the layout and were carried only in this change's provenance tag. Amendment A3 now adds the body line `calibration: ...` (see the amendments section).
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 2: Replace the Deviations table (restructure)
- **Status**: Applied
- **Source**: Variant 1 Deviations rows F1 to F14; Variant 2 Deviations rows F1, F2; plan section "Deviations rows"
- **Target**: Merged `## Deviations`, six columns (ID, Source, Grade, Class, Plan location, One-line claim), rows M1 to M16
- **Before**: Base 14-row table with columns ID, Grade, Label, Class, Plan location, One-line claim.
- **After**: 16 rows copied verbatim from the plan (M1 Blocking; M2 to M7 Medium, M6 marked consumer-unknown; M8 to M16 Note).
- **Provenance tag**: `<!-- Source: Variant 1 ... and Variant 2 ... Change #2, Disposition: merged-from-multiple ... -->`
- **Validation**: Structural integrity PASS | References PASS (16 rows, ids M1 to M16, each also a block and a findings-v2 line) | Contradictions PASS

### Change 3: Rewrite base findings F1 to F14 as M1 and M3 to M15 (restructure)
- **Status**: Applied
- **Source**: Variant 1 Findings F1 to F14; plan section "Merged finding texts" (blocks M1, M3 to M15)
- **Target**: Merged `## Findings`, blocks M1 and M3 to M15 (M2 inserted by Change 4, M16 by Change 5)
- **Before**: Base blocks F1 to F14 with Claim, Evidence, Consequence, Fix; four wrong citations, F2 evidence that did not reach the handoff, F1 overstated.
- **After**: 14 blocks with the plan's texts (Source, Claim, Evidence, Fix, and Debate note where given). Corrected citations: `work-map.sh:47` to line 60 (M1); `by-owner-table.py:503-504` to 46-47 and `:485` to 28 (M5); `split4.sh:1` to line 2 plus line 3 (M8); F2's seven lines replaced by `xlink/XLINK-21.md:629` (M3). Probe extensions: INV-001, INV-004, INV-008 (M1), INV-007 (M3), INV-002 and INV-008 (M6). Grades unchanged from the plan table.
- **Provenance tag**: one comment per block, `<!-- Source: Variant 1 (reviewer-1-card), F<n> -> Target M<m>, Change #3, Disposition: modified, Decision basis: ... -->`. Dispositions: all 14 modified (M1, M3, M5, M6, M7, M8, M9 with a debate-based reason; M4, M10 to M15 rewritten per the plan text with the same substance and grade).
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 4: Insert Variant 2's F1 as M2 (insert)
- **Status**: Applied
- **Source**: Variant 2, Findings F1, `variant-2-original.md` lines 28 to 44, narrowed by Round 2 and probe INV-005
- **Target**: Merged `## Findings`, block M2, between M1 and M3
- **Before**: Block did not exist in the base.
- **After**: M2 (Medium) with the plan's text: board part only, fix with `./artifacts/t4-board.json` and `./artifacts/t4-board-read.log`, debate note. The reassign-row part (rows 376 and 1261) is not in the block; it is listed under "Dropped and corrected".
- **Provenance tag**: `<!-- Source: Variant 2 (reviewer-2-card), F1 (board part only ...) -> Target M2, Change #4, Disposition: modified, Decision basis: ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 5: Insert Variant 2's F2 as M16 (append)
- **Status**: Applied
- **Source**: Variant 2, Findings F2, `variant-2-original.md` lines 46 to 58
- **Target**: Merged `## Findings`, block M16, after M15
- **Before**: Block did not exist in the base.
- **After**: M16 (Note), plan text with the corrected evidence line `reviewer-2.md:500`.
- **Provenance tag**: `<!-- Source: Variant 2 (reviewer-2-card), F2 ... -> Target M16, Change #5, Disposition: modified, Decision basis: ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 6: Add the probe additions P1 and P2 (insert new section)
- **Status**: Applied
- **Source**: `invariant-probe.md` INV-003 (P1, probe severity MEDIUM) and INV-006 (P2, probe severity LOW)
- **Target**: Merged `## Added by the invariant probe (not from either card)`
- **Before**: Section did not exist.
- **After**: P1 and P2 as two bullets with the plan's texts, each with its own provenance tag; they are not counted among M1 to M16 and have no findings-v2 line.
- **Provenance tag**: `<!-- Source: invariant-probe.md INV-003 -> Target P1, Change #6, Disposition: modified ... -->` and the same for INV-006 and P2
- **Validation**: Structural integrity PASS | References PASS (P1 names plan lines 180 and 183; P2 names plan lines 165, 171, 172, 180 and 206; both are plan lines, not card ids) | Contradictions PASS

### Change 7: Add "Dropped and corrected" (insert new section)
- **Status**: Applied
- **Source**: Round 1 concessions and Round 2 rebuttals of both advocates, calibration records, orchestrator evidence check
- **Target**: Merged `## Dropped and corrected`
- **Before**: Section did not exist.
- **After**: Six bullets from the plan: dropped part (reassign rows 376 and 1261), no whole finding dropped, grade changes, corrected citations, withdrawn statements, class labels kept.
- **Provenance tag**: `<!-- Source: debate-transcript.md Round 1 concessions and Round 2 rebuttals ... Change #7, Disposition: merged-from-multiple ... -->`
- **Validation**: Structural integrity PASS | References PASS (M2, M3, M5, M7, M8, M9, M1 each named exist) | Contradictions PASS

### Change 8: Merge "Checked and holds" (restructure)
- **Status**: Applied
- **Source**: Variant 1 and Variant 2 "Checked and holds" (without Variant 2's endorsement of plan lines 165-185 and 203-209), plus live facts both advocates read
- **Target**: Merged `## Checked and holds`
- **Before**: Base list of 12 bullets; Variant 2 list of 6 bullets.
- **After**: 13 bullets, the plan's text verbatim; amendment A1 later added a 14th bullet (the lane that holds #991), so the section now has 14 bullets.
- **Provenance tag**: `<!-- Source: Variant 1 ... and Variant 2 ... Change #8, Disposition: merged-from-multiple ... -->`
- **Note**: several detail anchors of the two source lists are not in the plan's Change 8 text; they are listed in the dropped-anchor audit below. The plan's "Changes NOT Being Made" row for C-005 said the "lane found by the story it holds" item is carried, but the first Change 8 text had no such bullet. Resolved by amendment A1, which added it.
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 9: Add "Review limits" and the merged findings block (append)
- **Status**: Applied
- **Source**: Variant 2 Review limits (`variant-2-original.md` lines 76 to 80), adapted per the plan; base findings-block shape
- **Target**: Merged `## Review limits`, `## Findings block`, and the closing `merge_provenance` line
- **Before**: Base had a findings block with F1 to F14 and no Review limits.
- **After**: Five Review limits bullets from the plan; one fenced `findings-v2` block with 16 JSON lines (M1 to M16; M1 CRITICAL blocking true, M2 to M7 MAJOR blocking false, M8 to M16 MINOR blocking false; lens `reflect-pre`; refs `["INF-021"]` for M2 only; categories as the plan lists; citations are the first evidence items of each finding with the corrected line numbers); last line `merge_provenance: ...`.
- **Provenance tag**: `<!-- Source: Variant 2 ... Review limits ... Change #9, Disposition: modified ... -->` and `<!-- Source: Variant 1 ... Findings block ... Disposition: merged-from-multiple ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS | JSON PASS (all 16 lines parse with `jq`)

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: PASS. One H1 (the title); eight H2 sections; 16 H3 headings, all `### M<n>.` and all under `## Findings` (checked with `grep`).
- Section ordering: PASS. Summary, Deviations, Findings, Added by the invariant probe, Dropped and corrected, Checked and holds, Review limits, Findings block, then the closing `merge_provenance` line as the last line of the file. This is the plan's layout order.
- Document flow: PASS. Findings run M1, M2, M3 to M15, M16 in order.
- Grade agreement across the three places (checked with `awk`, `sed` and `jq`): PASS. Each of M1 to M16 appears once in the Deviations table, once as a block heading and once as a findings-v2 line, with the same grade: M1 Blocking and CRITICAL with blocking true; M2 to M7 Medium and MAJOR with blocking false (M6 is "Medium (consumer-unknown)" in the table and "Medium (consumer-unknown)" in its heading); M8 to M16 Note and MINOR with blocking false. Counts: 1 Blocking, 6 Medium, 9 Note, matching the Summary sentence.
- findings-v2 block: PASS. 16 lines, each parses with `jq -c .`; field set id, severity, blocking, category, lens, claim, refs, citations; lens is `reflect-pre` on every line; refs is `["INF-021"]` for M2 and `[]` for the others; categories match the plan's list.
- Provenance tags: PASS. 25 comment lines starting `<!-- Source:` in the merged output: Summary (1), Deviations (1), M1 to M16 (16), P1 and P2 (2), Dropped and corrected (1), Checked and holds (1), Review limits (1), Findings block (1), closing line (1); plus the three header comment lines (`Provenance`, `Base`, `Merge date`).
- Dash check: PASS. `grep -c -P '[\x{2013}\x{2014}]'` prints 0 on the merged output (re-run on both files at the end of this log, see Summary).

### Internal References
- Total references: 10 (card-id and section references inside the merged output: Summary to M1; M1 fix to M6; M2 debate note to "Dropped and corrected"; Dropped and corrected to M2, M9, M7 on its grade-changes line and to M1, M5, M8, M3 on its corrected-citations line)
- Resolved: 10
- Broken: 0
- External references kept as written and not resolved by this merge: `INF-021` in M2 (refs field and Source line, from the review's coverage matrix); plan line numbers; planning-folder and published file paths; the reviewer brief paths.

### Contradiction Re-Scan
- New contradictions introduced: 0
- Tension found in the first pass and resolved by amendment A2: M1's Claim says Task 12's criterion (line 171) cannot hold on a correct rebuild, while "Dropped and corrected" said the earlier claim that Task 12 cannot pass was withdrawn. The withdrawal now reads "Task 12 as a whole cannot pass (Task 12's step can continue through its 'investigated' clause; its line 171 criterion still fails when the six classes are read as closed, which is part of M1)", which agrees with M1's Claim and Debate note.
- Other checks: Summary counts agree with the table and the findings block; M13's "four of its six William lines" agrees with its Claim (Task 7 rewrites two rules); M2 and Checked and holds agree on the five stories at "Iteration 5"; M1 (15 features instead of 13) and the Threshold table row agree.

### Threshold Preservation Check
Result: PASS. Each row of the plan's "Threshold and anchor preservation" table was searched in the merged output with `grep -c -F` (count of matching lines in brackets).

| Value | Where found in the merged card | Disposition | Result |
|---|---|---|---|
| 24 William Iteration 4 stories; 14 Later | Checked and holds, first two bullets [1 and 2 lines] | preserved-exact | PASS |
| 18 Clay keys (as "18 of the 24"), 6 Ryan keys ("Ryan 6"), 13 staying Clay keys | Checked and holds, first bullet | preserved-exact | PASS |
| 23 reassign rows (18 clayphi, 5 ironbelly), 21 of them among the 24 | Checked and holds, first bullet | preserved-exact | PASS |
| 26 new override rows | P1 ("the 26 new rows of `plan/person-overrides.tsv`") | preserved-exact | PASS |
| six comparison classes (plan line 165) | M1 Claim and Fix | preserved-exact | PASS |
| 13 to 15 Clay features; 51 of 103 same-owner story ids; 125 of 129 ids | M1 evidence ("15 Iteration 4 features instead of 13", "51 of the 103", "125 of the 129"); Review limits ("125 of 129") | modified (replay figures replace the card's qualitative "at least two new feature files"; the caveat "the exact counts come from the real run" is kept) | PASS |
| 5 removed, 21 owner changes (13, 6, 2), 103 unchanged, 124 total, Clay 71, Ryan 53 | M1 Fix, second bullet | preserved-exact | PASS |
| 84 published story files with William on line 5 | M1 evidence | preserved-exact | PASS |
| five moved stories (#869, #971, #993, #994, #995) | M1 Fix, M2 Claim, Checked and holds | preserved-exact | PASS |
| `apply-log.md:720-724` and `:718-719` | M2 evidence and fix [2 lines]; Dropped and corrected [1 line] | preserved-exact | PASS |
| six William lines in the QA template (6, 9, 10, 11, 13, 14) | M13 Claim and Evidence | preserved-exact | PASS |
| 16 William lines in `check-workmap.py` | Checked and holds | preserved-exact | PASS |
| 52 lines in `by-owner-table.py` | M5 Evidence ("the file has 52 lines") | modified (the calibration record said 53; `wc -l` prints 52) | PASS |
| calibration values per finding (0.75, 0.80, 0.85, 0.60, 0.70, 0.65) | each finding's Source line | preserved-exact | PASS |
| card-level calibration C = 0.80 and C = 0.81 | Summary body line `calibration: reviewer-1-card C = 0.80, reviewer-2-card C = 0.81 (blind, Wave 3C)` (amendment A3) and the Summary provenance tag | preserved-exact | PASS |

### Dropped-Anchor Audit
Result: PASS. Every anchor the plan accepts (the Threshold table rows and the texts under "Merged finding texts") is in the merged output with an inline provenance tag. The anchors below appear in a source variant but are not in the merged output. Each has an entry here, as debate-protocol.md Step 5 item 6 requires. None is a finding, a grade, a class, a count or a line number that the plan gives.

Dropped by the plan's own decision (listed in the plan's "Changes NOT Being Made"):

| Anchor | Source variant | Change | Decision basis | Replacement target |
|---|---|---|---|---|
| Reassign rows 376 and 1261 (`william-removal/reassign-rows.tsv:17-18`) as part of reviewer-2 F1 | Variant 2 | 4 | Round 2, both advocates dropped it; no plan output depends on it | "Dropped and corrected", first bullet |
| Variant 2 F1 grade Blocking (Missing), label MEDIUM, class Drift | Variant 2 | 2 and 4 | Both advocates moved it to Medium; class follows the reviewer brief | M2 (Medium, class missing) |
| Variant 2 "Adherence summary" (taxonomy counts: Authorized expansion 0, Necessary deviation 0, Drift 2, Regression 0) and its counts "67 brief rows", "nine additional unmatched rows" | Variant 2 | 9 | Counts a different taxonomy than the brief's classes and only Variant 2's two findings | Deviations table |
| Variant 2 Checked-and-holds endorsement of plan lines 165-169, 165-185 and 203-209 | Variant 2 | 8 | Withdrawn by Variant 2 in Round 2 (item 2); those lines hold M1's defect | none (M1 and M6) |
| Variant 2 header (persona qa, haiku class, model lines, OpenAI self-report) and Variant 1 header (persona analyzer, sonnet class, model lines, reviewer_id t5a-1) | both | 1 | The merged card speaks for both; model identity left to the calibration records | `source_cards` line; Summary |
| Variant 2's fix scope of verifying the assignees of every reassignment row; Variant 1's evidence `work-map.sh:47`, `by-owner-table.py:503-504`, `:485`, `split4.sh:1` | both | 3 and 4 | Corrected citations, see "Dropped and corrected" | M1, M5, M8 with the corrected lines |
| Variant 1 F1's statement that Ryan's features "shift the same way" and that Task 12 cannot pass | Variant 1 | 3 | Withdrawn in Round 1 | "Dropped and corrected", withdrawn statements |

Not carried because the plan's authoritative Checked-and-holds text (Change 8) does not contain them. They are verification notes (things that hold), not findings, and no finding rests on them. The plan's Change 8 text was used verbatim, so no replacement was written:

| Anchor | Source variant | Change | Decision basis | Replacement target |
|---|---|---|---|---|
| "rows 376 and 1261 are not William plan stories" (Variant 1 bullet 1); "10569 is Clay by theme 15 (`SPLIT-ALL.tsv` line 48)" | Variant 1 | 8 | Plan Change 8 text used verbatim | M7 evidence cites `SPLIT-ALL.tsv:48`; "Dropped and corrected" covers 376 and 1261 |
| "Dropping swill-ib from `nm` and from the jq filter together keeps #672, #961 and #973 from becoming Other (swill-ib)" | Variant 1 | 8 | Plan Change 8 text used verbatim | none |
| "`epic-files4.py:116` will not abort"; "`DEPENDENCIES.md` lines 27-31 and 76 match the plan's needs lines"; "`epic-files4.py:273`" (RYAN-BOARD-ACTIONS.md generated) | both | 8 | Plan Change 8 text used verbatim | The plan's bullets on the five moved stories and on RYAN-BOARD-ACTIONS.md |
| Same build stamp in README line 3 ("Generated Mon 07 Dec 2026 12:34"); required phrases in the epic template; `check-handoff-regressions.py` line 50 print | Variant 1 | 8 | Plan Change 8 text used verbatim | The plan's bullet "The published folder and the planning copy are identical" and the `assert len(epics) == 3` at line 38 |
| Old lane row E2-L13 in `lanes.tsv` lines 126-129 (#991, #993, #994, #995) | Variant 1 | 8 | Plan Change 8 text used verbatim; the `lanes.tsv` line numbers are not carried | The A1 bullet cites the published row `epics/E2-clayphi.md:59`; P1 cites the same lane |
| "Fresh review and lane identification" (plan lines 165-185: lane found by the story it holds, second fresh review allowed) | Variant 2 | 8 | The lane part is carried by amendment A1 (plan lines 165, 171, 180); the "second fresh review allowed" part is not in the plan text | A1 bullet in Checked and holds; plan lines 180 and 183 appear in P1 |
| Closed-story evidence lines `split4.sh:26-30`, `mapinputs.sh:23-26` and `check-handoff-regressions.py:11-50` | Variant 2 | 8 | Plan Change 8 text used verbatim | The plan's bullets on the five Later stories and the required-phrase checks |

The first-pass flag (the C-005 row promised a lane bullet that the Change 8 text lacked) is resolved by amendment A1.

## Summary
- Total changes planned: 9
- Successfully applied: 9
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS (structural integrity, internal references 10 of 10, contradiction re-scan, threshold preservation, dropped-anchor audit)
- Notes from the first pass, all resolved after orchestrator validation: (1) the plan's approval timestamp was later than this run's clock (plan corrected to 00:06:00Z); (2) the missing lane bullet (added by A1); (3) the Task 12 withdrawal wording against M1's Claim (rewritten by A2); (4) the calibration values now also appear as a Summary body line (A3).
- Amendments applied: A1, A2, A3 (3 of 3). Counts unchanged: 16 findings (1 Blocking, 6 Medium, 9 Note), 2 probe additions, 25 provenance tags, 16 findings-v2 lines, Checked and holds now 14 bullets (13 plus A1).

## Amendments after orchestrator validation

### Amendment A1 (Change 8): lane bullet in "Checked and holds"
- **Status**: Applied
- **Before**: 13 bullets; none said how the plan finds the lane that holds #991.
- **After**: New bullet inserted right after the `scripts/check-handoff-regressions.py` bullet (plan lines 116-120): "The plan finds the lane that holds #991 by the story it contains, not by its old id, in Task 12 and in the Task 13 checklist (plan lines 165, 171, 180); the old row E2-L13 is in the published `epics/E2-clayphi.md:59`." The "(amendment A1)" marker from the plan was dropped from the card text.
- **Provenance**: the section's tag now ends "lane bullet (plan lines 165, 171, 180) added per plan amendment A1"; Disposition stays merged-from-multiple.

### Amendment A2 (Change 7): Task 12 withdrawal wording in "Dropped and corrected"
- **Status**: Applied
- **Before**: "... and its claim that Task 12 cannot pass (Task 12 survives through its "investigated" clause);"
- **After**: "... and its claim that Task 12 as a whole cannot pass (Task 12's step can continue through its "investigated" clause; its line 171 criterion still fails when the six classes are read as closed, which is part of M1);"
- **Provenance**: the section's tag now ends "withdrawn-statement wording on Task 12 amended per plan amendment A2".

### Amendment A3 (Change 1): calibration line in the Summary
- **Status**: Applied
- **Before**: Summary lines ended at `source_cards:`; the calibration values were only in the provenance tag.
- **After**: New line `calibration: reviewer-1-card C = 0.80, reviewer-2-card C = 0.81 (blind, Wave 3C)` right after the `source_cards:` line. The plan marker "(amendment A3)" was dropped from the card text.
- **Provenance**: the Summary tag now ends "calibration body line added per plan amendment A3".

### Re-run of checks after the amendments
- Dash check: 0 en or em dashes in both files. PASS.
- findings-v2: 16 lines, all parse with `jq`; grades unchanged (M1 CRITICAL true; M2 to M7 MAJOR false; M8 to M16 MINOR false) and equal to the Deviations table and block headings. PASS.
- Heading order: one H1; H2 in layout order (Summary, Deviations, Findings, Added by the invariant probe, Dropped and corrected, Checked and holds, Review limits, Findings block); 16 H3, all under Findings. PASS.
- Provenance tags: 25 `<!-- Source:` lines, unchanged in number. No "(amendment A<n>)" marker remains in the card. The new Summary line is present and the A2 wording is present. Checked and holds has 14 bullets. PASS.
- Overall after amendments: PASS.
