# Merge log (second review)

Plan: `refactor-plan.md`. Base: `variant-2-original.md`. Non-base: `variant-1-original.md`. Output: `../merged-output.md` (`.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/merged-output.md`). Merged row numbers below are the row numbers of the merged card.

## Applied changes

| Plan | Item | Status | Where in the merged card | Reason or note |
|---|---|---|---|---|
| A | V2 row 1 / C-003: Blocking (Decision) to Medium, keep fix text | APPLIED | row 7 | Reason added: interface gap, first snapshot survives, scan runs once (P:109, P:155). Fix text unchanged. |
| A | V2 row 2 / C-002: stays Blocking (Missing); add V1 row 2 repository-naming check for acquisition; add INV-009 | APPLIED | row 1 | Glob over `tools/*.py`, run-time argument lists, `gh search issues` and `gh repo list` not `gh api repos/...`. Evidence quotes of P:52 and P:75 taken from the probe row INV-009. |
| A | V2 row 3 / C-005: stays Blocking (Decision); add INV-011 (P:26 and P:40 both corrected) | APPLIED | row 3 | Base text kept, including the base wording "P:26 reports it to Clay" (calibrator drift, see conflicts). |
| A | V2 row 4 / C-004: stays Blocking (Missing); add INV-010 re-freeze rule | APPLIED | row 2 | Re-freeze rule: new hash, new snapshot, reason recorded. |
| A | V2 row 5 / C-006: stays Blocking (Decision); replace "Most folders" by the verified count (35 plain, 18 worded of 53, 11 of the 18 issue 655); add INV-012 | APPLIED | row 4 | Count re-checked on this host with `ls -d ~/.claude/projects/*issue-*`: 35 end in `issue-<N>`, 18 contain `issue-<N>-`, 11 contain `issue-655-` (55 matches of `*issue-*` in all; 53 of the two shapes). Number boundary and test needs added. |
| A | V2 row 6 / C-007: stays Medium; add INV-003 | APPLIED | row 8 | Store survey read time or re-run the count at acquisition. INV-003 is HIGH and is tagged so. |
| A | V2 row 7 / X-001: Medium to Blocking (Decision); take V1 row 1 wording; add INV-013 | APPLIED | row 5 | Wording of V1 row 1 and its evidence quotes used; per-pull-request accounting check and `files_truncated` handling added. |
| A | V2 row 8 / C-008: Medium to Note | APPLIED | row 12 | Reason: S:260 says read the flag from the raw labels and the plan follows it. |
| A | V2 row 9 / C-009: drop | APPLIED | Dropped section | Listed under "Dropped". |
| A | V2 rows 10, 11, 12 / C-010, C-011, C-012: stay Medium | APPLIED | rows 9, 10, 11 | Row 9 also carries the B item below. |
| A | V2 row 13 / C-013: drop | APPLIED | Dropped section | Listed under "Dropped". |
| A | V2 row 14 / C-014: stays Note | APPLIED | row 13 | Text unchanged except the finding references that replaced `#2` and `#4`. |
| B | V1 row 3 and G1 / C-001: new Medium row | APPLIED | row 6 | V1 wording and evidence copied as written. |
| B | V1 G4 and V2 row 10 / C-010: name the snapshot identifier beside every reused figure | APPLIED | row 9 | Merged into the fix. V1 G4 statement (P:131 earlier snapshot, P:192 later one) used as evidence. |
| B | V1 closing line: overall verdict, final line "FAIL, 5 Blocking" | APPLIED | Overall verdict (last section) | Final line is "FAIL, 5 Blocking (C-002, C-004, C-005, C-006, X-001)." |
| C | Invariant probe section with all 13 rows, counts, HIGH items refine C-007, C-004, C-005 | APPLIED | "Invariant probe (Round 2.5)" | Table has ID, category, assumption in one sentence, status, severity. 12 unaddressed (3 HIGH, 9 MEDIUM), 1 addressed (INV-008). |
| D | Coverage verdict kept; add one line on INF-065 | APPLIED | "Coverage verdict" | Added: delivered but its negative check cannot fail as written, see X-001. |
| D | Confirmed T1 findings replaced by final results | APPLIED | "Confirmed T1 findings" | G1 Medium (C-001); G2, G3 not a defect; G4 Medium (C-010); G5 not a defect. |
| D | Notes kept; both UNVERIFIED items kept; add INV-001 open question | APPLIED | "Notes" | INV-001 stated as open and not graded. |
| D | Calibration block of the base kept | APPLIED | "Calibration" | Copied unchanged; one sentence says it scores the base card and maps its "row 3" and "row 5". |
| E | Dropped or not carried: C-009, C-013, X-002, X-003, S-001, S-002 | APPLIED | "Dropped" section | Not carried as findings. No other finding invented. |
| F | Changes not made: V1 rows 1 and 2 folded, not copied twice | APPLIED | rows 5 and 1 | Confirmed: no duplicate rows. |
| G | Final counts stated | APPLIED | Findings intro and Overall verdict | Blocking 5, Medium 6, Note 2; invariant 3 HIGH and 9 MEDIUM unaddressed. |

No change was SKIPPED.

## Plan versus base text conflicts and small adjustments

1. Row order. The plan lists changes in base-row order; the instruction asks for Blocking, Medium, Note. Rows were reordered (C-002, C-004, C-005, C-006, X-001; then C-001, C-003, C-007, C-010, C-011, C-012; then C-008, C-014). Row numbers in the merged card are therefore new.
2. Row references. The base card refers to its own rows (`#1`, `#5`, `#6`, `#7`, `#8`, `#12`) in the Coverage verdict and Notes; these were replaced by the finding ids (C-003, C-006, C-007, X-001, C-008, C-012) so the references stay true after the reordering. No cited line or quote changed.
3. INV-005 name clash. Base row 4 says "repeats INV-005", which is INV-005 of the earlier report quoted at S:268 (the manifest hash item). The probe's INV-005 is the quantile item. The merged row says "of the earlier report at S:268, not the quantile item INV-005 of the probe below". Row 1 got the same clarification for INV-008 and M-16.
4. C-006 wording. "Most folders are `issue-<N>-<words>`" was replaced by the count as the plan says; "so their sessions" became "so those sessions" because the subject changed.
5. Calibration drift kept. The base calibration notes that base row 3 says P:26 "reports it to Clay" although P:26 does not say that. The plan says keep the C-005 base text, so the wording stays and the drift note stays in the calibration block.
6. Evidence added beyond the plan text, all re-read in the source files and copied exactly: row 2 quote P:99 "refuses to run when `.dev/estimation/policy.json` is missing" (also the probe's INV-010 evidence); row 3 quote P:40 "no owner value is null" (probe INV-011); row 5 quotes P:71 and P:161 (probe INV-013); row 12 quotes S:260 and P:155 (reason named in the plan). No new finding results from them.
7. V1 row 3 evidence is a paraphrase in the V1 card (no quotation marks); it was copied as written and not turned into a quote.
8. The G3 line under "Confirmed T1 findings" gives its reason from the V1 card's G3 (one connected deliverable, no task-size limit); G2 gives its reason from consensus X-002.

## Validation

- Structural integrity: PASS. Headings in order: Findings, Coverage verdict, Confirmed T1 findings, Invariant probe (Round 2.5), Notes, Dropped, Calibration, Overall verdict, under the single title. All 13 finding rows have six columns and an id in the first column; no stub placeholder is left (grep for `SECTION:` finds none).
- Citations copied unchanged: PASS. Every `path:line "quote"` of the base card appears as written. All quoted P lines (26, 37, 40, 48, 52, 71, 75, 84, 95, 99, 109, 112, 131, 155, 158, 159, 161, 181) were re-read in the plan, and S lines 252 to 281 in `source.md`. R:625 and R:107 and the story line 22 were taken from the base card and the probe and not re-read. The line `P:52,75 test only visibility.py and acquire.py` is the base card's own wording.
- Final counts match section G: PASS. Blocking 5 (C-002, C-004, C-005, C-006, X-001), Medium 6 (C-001, C-003, C-007, C-010, C-011, C-012), Note 2 (C-008, C-014); invariant probe 3 HIGH (INV-003, INV-010, INV-011) and 9 MEDIUM unaddressed, 1 addressed (INV-008).
- No finding invented: PASS. Every row maps to a consensus id; the 13 probe rows are the probe's; the dropped ids are listed and absent from the table.
- Not done: the invariant-probe and consensus files were taken as the record of the debate; their own claims (for example the retry.md line numbers in INV-007) were not re-verified here.
