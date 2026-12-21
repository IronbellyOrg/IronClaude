# Merge Log

## Metadata

- Merge date: 2026-12-20 (UTC 18:04:48 at the start of the merge)
- Executor: merge-executor, adversarial Step 5
- Base variant: Variant 1, `variant-1-original.md` (reviewer-1-analyzer-sonnet), the `card: |` block; the YAML wrapper and the calibration block are dropped
- Non-base variant: Variant 2, `variant-2-original.md` (reviewer-2-qa-haiku)
- Refactoring plan: `refactor-plan.md` (12 changes, all Low risk)
- Context only: `debate-transcript.md`, `invariant-probe.md`
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/reflect/pre-workflowSource2-20261220171904/adversarial/merged-output.md`
- Row map (merged number: source): 1 to 4: base 1 to 4; 5: V2 1; 6: V2 2; 7: V2 4; 8 to 10: base 5 to 7; 11, 12: new; 13 to 15: base 8 to 10; 16, 17: new

## Changes

### Change 1: withdraw "Eighteen of the 19 listed are fixed"
- Status: applied
- What changed: the intro paragraph now says "14 of the 19 first-review corrections are fixed by a task whose check can pass; D-003, D-004, D-007, D-008 and D-017 are incomplete (rows 1, 4, 6, 7, 9, 10)." The Adherence summary carries the same count. The base's third intro sentence "All four blocking findings..." was changed to "All seven blocking findings are points where the plan's own text would make a check or a step fail", because "four" is wrong after the merge (consequence of the plan's final counts).
- Provenance: [BASE: Variant 1 intro] replaced per plan; debate X-002

### Change 2: add Variant 2 row 1 as merged row 5
- Status: applied
- What changed: row 5 (Blocking (Missing), HIGH, category Drift) with the plan's text and Fix; evidence copied from the plan's text (`common.sh:92-93`, `:106`, `:167`, `:77-80`; design.md:48, :51, :36, :41-58; plan:64, plan:75).
- Provenance: [NEW: Variant 2 row 1], A-003

### Change 3: add Variant 2 row 2 as merged row 6, widened, with INV-003
- Status: applied
- What changed: row 6 (Blocking (Missing), HIGH, Drift) with the four groups (G01, G02, G04, G17), the `NOBLOCK` behaviour, the real-HOME `check` fix, the rerun after every later `ready`, and the Task 12 `real.cksum` check. The Evidence cell lists every citation of the plan text; the G02, G04, G17 and G01 file names were given a `docs/testing/release/` prefix and D05 a `docs/testing/v5.0.0/user/` prefix (all five files exist); line numbers are as the plan gives them.
- Provenance: [NEW: Variant 2 row 2, widened]; invariant INV-003

### Change 4: add Variant 2 row 4 as merged row 7
- Status: applied
- What changed: row 7 (Blocking (Decision), label HIGH, Drift) with the plan's text and Fix (`D05...:174-175`, plan:105, plan:190, design.md:56; plan:182 added to Evidence from V2's own cite).
- Provenance: [NEW: Variant 2 row 4]; label corrected from MEDIUM to HIGH

### Change 5: merge Variant 2 row 3 into base row 7 (merged row 10)
- Status: applied
- What changed: row 10 (Medium) holds the base statement (40-hex head against 12 hex digits, no pass condition for the G01 clone block) plus the two halves (a) staging head versus "newest staging commit that has one" and (b) "the version before it" naming a second build of the same commit, the reason for Medium, and the plan's Fix. Evidence merges the base's `plan:181, :182, :189-190; design.md:47` with the plan's `source.md:25`, `design.md:102, :121`, `.dev/issues/1479/proof/before.txt:5-6`. The Blocking (Decision) grade of V2 row 3 is not used (X-001).
- Provenance: [MERGED: Variant 1 row 7 + Variant 2 row 3]; X-001

### Change 6: base row 5 location (merged row 8)
- Status: applied
- What changed: Location is now "Task 8 (plan:134), effect in Task 12 (plan:182, :189)". Text kept; the base's last sentence became the `Fix:` sentence.
- Provenance: [BASE: Variant 1 row 5] edited per calibrator

### Change 7: base row 6 fix deletes the pin (merged row 9)
- Status: applied
- What changed: Fix is now "reword as 'before the first live part' and delete the pin at `tests/skills/test_release_testing_protocol.py:1344-1347` (plan:19: a pin of changed text is deleted)". The body still cites the pin as `lines 1345-1347` and the Evidence cell keeps `:1345-1347`, as the base wrote; the first line of the pin's `assert (` is 1344 (checked in the repository), so the two ranges agree.
- Provenance: [BASE: Variant 1 row 6] edited per invariant INV-004

### Change 8: add a Medium row for G01 Step 8's folder (merged row 11)
- Status: applied
- What changed: row 11 (Medium, Drift) with the plan's text and Fix (`setup` ending `cd /tmp/d05/plain` before `open --shell`).
- Provenance: [NEW: invariant INV-008]

### Change 9: add a Medium row for `close` on an exited terminal (merged row 12)
- Status: applied
- What changed: row 12 (Medium, category Risk note) with the plan's text and Fix.
- Provenance: [NEW: round2-v1 section 3 item 4; round2-v2 section 3 item 1]; INV-001

### Change 10: relabel base rows 8 to 10 as risk notes (merged rows 13 to 15)
- Status: applied
- What changed: row 13 (base 8) category Risk note, grade Medium, adds "This is a gap in the design (design.md:50, :54); its fix goes into design.md first" and design.md:50 in Evidence. Row 14 (base 9) category Risk note, grade Note. Row 15 (base 10) grade Note, category "Coverage note (INF-003); Risk note (run-file handle and first run)", adds INV-006 (a missing run file or state folder counts as no session open) and plan:69-70, :72 in Evidence.
- Provenance: [BASE: Variant 1 rows 8, 9, 10] edited per calibrator; invariant INV-006

### Change 11: add two Notes (merged rows 16 and 17)
- Status: applied
- What changed: row 16 (Note, `--environment <name>` missing from the `orca terminal` calls of plan:69-71, with Fix) and row 17 (Note, the clone block assumes a public repository, with Fix). The plan gives no Category for these two; I set row 16 to Drift and row 17 to Risk note.
- Provenance: [NEW: round2-v2 section 3 item 3, INV-010]; [NEW: debate A-001, QUALIFY by both]

### Change 12: add the corrected per-correction coverage section
- Status: applied
- What changed: new section `## Coverage of the first review's corrections` after the Adherence summary: Covered (14) D-001, D-002, D-005, D-006, D-011, D-012, D-013, D-014, D-015, D-016, D-018, D-019, D-020 (no `close` refusal test named), D-021; Incomplete (5) D-003 (row 1), D-004 (row 6), D-007 (row 7), D-008 (row 10), D-017 (rows 4 and 9).
- Provenance: [NEW: Variant 2 section "Coverage of the first review's corrections", corrected per S-001]

## Other edits made to satisfy the task brief (not plan changes)

- Provenance header (three HTML comment lines) and 17 `<!-- Source: ... -->` comments placed before the table.
- Header field "Total deviations" set to "17 (7 Blocking, 6 Medium, 4 Note)".
- A "Citation names" line added to the header, taken from the plan's Overview (what "plan", "design.md", `common.sh` and `run-test.sh` stand for).
- Fix sentences: every row must end with one. Base rows 1, 2, 3, 4 and 6 already had a `Fix:` (base row 1's was moved to the end of the cell, with "The half of D-003 the plan did not fix" reworded as "This is the half of D-003 the plan did not fix" and placed before "Affected action"). Base rows 5 (merged 8) and 8 (merged 13) had a recommendation in other words; I turned them into `Fix:` sentences. Base row 7 (merged 10) gets its Fix from Change 5. Base row 9 (merged 14) and base row 10 (merged 15) had none, so I wrote a short Fix from the cell's own facts: merged row 14 keeps the banned words out of the script header and sets `HOME` in the fake-`coder` tests; merged row 15 names INF-003 and states the run-file rules. These two are my wording and should be checked.
- Adherence summary: "Fully adherent: 18 of 19" replaced by the Change 1 count; Drift count restated as 12 (rows 1 to 11 and 16) with rows 12 to 15 and 17 called risk or coverage notes (counted from the Category column).
- Notes: the base's three notes kept; the plan withdraws nothing from them.

## Post-merge validation

- Heading structure: one H1 (title), then H2 `## Deviations`, `## Adherence summary`, `## Coverage of the first review's corrections`, `## Notes`; no skipped levels. Pass.
- Row count: grep of `^| <number> |` finds 17 rows numbered 1 to 17 in order. Pass.
- Grade counts by grep of the "What diverged" column start: Blocking 7 (rows 1 to 7), Medium 6 (rows 8 to 13), Note 4 (rows 14 to 17). Severity column: HIGH 7, MEDIUM 6, LOW 4. Matches the plan's "Final counts". Pass.
- Fix sentences: 17 of 17 rows contain `Fix:`. Pass.
- Provenance comments: 17 `<!-- Source: ... -->` lines, all before the table (between the `## Deviations` heading and the header row). Pass.
- Table shape: rows 2, 3 and 14 hold `\|` inside code spans, copied from the base; they are escaped, so the table still has 6 columns. Not changed.
- Citations: every `file:line` was copied as written by the plan or the base. Spot-checked in the repository: `common.sh:77-80` (`refuse` prints `REFUSE`), `:92-93` (fixed flag list), `:106` (value required), `:167` (`shift 2`), and the pin starting at `test_release_testing_protocol.py:1344`; all five cited docs files and the three `.dev/issues/1479/proof/` files exist. Not checked: line numbers in G02, G04, G17, D05, `run-test.sh`, design.md and plan, which are copied from the plan.
- Dashes: no em or en dash in the output (grep). Pass.
- Contradiction re-scan: no "Eighteen of 19", "18 of 19" or "four blocking" text remains; intro, Adherence summary, Coverage section and header all say 14 of 19 fixed, 5 incomplete, and 17 rows (7, 6, 4). Row 10's version fix agrees with row 7's `LIVE exited` and row 12's `close` fix. The incomplete list "rows 1, 4, 6, 7, 9, 10" matches the Coverage section (D-003 row 1, D-017 rows 4 and 9, D-004 row 6, D-007 row 7, D-008 row 10). The plan's Change 7 range 1344-1347 against the base's 1345-1347 is not a contradiction (noted above). No new contradiction found.

## Summary

- Changes: 12 planned, 12 applied, 0 failed, 0 skipped.
- Final grade counts: 17 rows; Blocking 7 (rows 1 to 7, HIGH); Medium 6 (rows 8 to 13, MEDIUM); Note 4 (rows 14 to 17, LOW).
- Judgment calls to confirm: the categories of rows 16 and 17 (the plan gives none), the Fix sentences of rows 14 and 15, the "Citation names" header line, and the Drift count of 12 in the Adherence summary.
