# Merge Log

- Base: variant-2-original.md
- Plan: refactor-plan.md (6 planned changes)
- Output: /home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/reflect/pre-designSpecRev1-20261222031129/adversarial/merged-output.md

## Change 1: Final findings list in the Deviations table
- Source: variant-2-original rows 1 to 14, variant-1-original rows 1 to 3, debate-transcript.md scoring matrix, invariant-probe.md.
- Target: merged-output.md, section "## Deviations" (restructured to 20 rows: 1 Blocking, 5 Medium, 14 Note, in the plan's order).
- Status: applied. Each row uses the plan's text, evidence, label, confidence and provenance. The table gained two columns (Confidence, Provenance) because the plan gives both per row. Rows with no stated confidence (3, 4, 5, 17, 18, 19, 20, all "Not debated") carry "not scored (not debated)"; no number was invented.
- Validation: 20 rows, every "What diverged" cell starts with a grade prefix, no row added, dropped or regraded.

## Change 2: Grade corrections taken from the debate
- Source: debate-transcript.md round 2, calibrator notes.
- Target: the rows that came from variant-2-original rows 1 to 14 (merged rows 1, 2, 6 to 16).
- Status: applied. Grades are the regraded ones (variant 2's two Blocking and nine Medium findings became 1 Blocking, 1 Medium and Notes, plus the probe's Medium rows). The words "cannot pass" were not carried into row 2 and "root artifacts folder is staged" was not carried into row 11. Variant 1's second Blocking finding appears only as its residue in row 11.
- Validation: the final counts match the plan (1 Blocking, 5 Medium, 14 Note).

## Change 3: Spec section 9 row map
- Source: variant-2-original, Adherence summary, "Spec section 9 verification table".
- Target: merged-output.md, "## Adherence summary".
- Status: applied. All 14 rows kept; "row N" references replaced by merged row numbers: spec:149 (row 10), spec:150 (row 1), spec:153 (row 6), spec:154 (row 12), spec:155 (row 2). The first-person "I checked by grep" in the spec:144 row became "Checked by grep".
- Validation: every row number cited exists in the Deviations table and names the matching finding.

## Change 4: Earlier findings status
- Source: variant-1-original and variant-2-original Adherence summaries, round 2 C-015.
- Target: merged-output.md, "## Adherence summary".
- Status: applied. Both variants' lists replaced by one list: B1, B2 (row 12 residue), B3, M6 (row 9 residue), M7, M8, M9, M10, M11 resolved (9); B4 partly resolved (row 2); M5 partly resolved (row 1); 0 open. Plan line citations for each item come from the two source lists.
- Validation: 9 + 2 + 0 = 11 findings.

## Change 5: Origin of the staging contradiction
- Source: variant-1-original row 1.
- Target: merged-output.md, row 1.
- Status: applied. Row 1 cites spec:213 and plan:212 as the origin of the widened constraint at plan:28; the fix text names only `scripts/ruff.sh`.
- Validation: spec:213 and plan:212 appear in the row and in its Evidence cell.

## Change 6: Header, provenance, withdrawn claims and probe summary
- Source: base header, round 2 concessions, invariant-probe.md.
- Target: merged-output.md, header and "## Notes".
- Status: applied. Header: persona `qa + analyzer (merged)`, grounding root `/home/coder/workspaces/worktrees/IronClaude/issue-618` (live worktree, no snapshot), total deviations 20, convergence 1.00, base variant-2-original. Notes: (a) withdrawn claims, (b) probe summary (24 invariants, 10 ADDRESSED, 14 UNADDRESSED, HIGH 0, MEDIUM 4, LOW 10, two guards), (c) not verified by anyone. Two items were added at the caller's request, not by the plan: the executor-protocol evidence list (compiled only from citations already in the rows) and the line that rows 3 to 6 and 16 to 20 draw on the probe and were not debated (stated precisely: rows 6 and 16 also have a debated base finding).
- Validation: no new citation introduced.

## Skipped changes
- None. The plan's "Changes NOT Being Made" table (C-002, C-003, C-013, X-004) was respected: no Blocking for the evidence log, no Medium for the Task 8 dependency line, no row for the PATH setup (mentioned only as withdrawn in Notes (a)).
