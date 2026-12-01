# Merge Log

- Merged output: `/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/merged-output.md`
- Base variant: Variant 2 (`variant-2-original.md`, opus:qa). Other variant: `variant-1-original.md`.
- Plan: `refactor-plan.md` (9 changes). Brief: the team-lead message (section layout, row order M-01 to M-19, rules a to g).
- Merge date: 2026-11-29
- Result: 9 planned, 9 applied, 0 failed, 0 skipped. Deviations from the wording of the brief are listed below (all are source-assignment or form items; none changes a grade or a plan decision).

## Applied changes

| # | Planned | Status | What was done | Source |
|---|---|---|---|---|
| 1 | Re-grade the settled rows 1, 5, 6, 13, 14 of the base | Applied | Row 1 became M-01 (Blocking (Decision)); row 6 became M-03 (Blocking (Missing), narrowed per rule d); row 5 became M-09 (Blocking (Missing)); row 13 became M-07 (Blocking (Missing)); row 14 became M-08 (Blocking (Decision)). Before and after text is below. Rows 2, 3, 4 became M-02, M-05, M-06 with no change to text or grade. | `consensus-after-round2.md`, `refactor-plan.md` change #1, base rows |
| 2 | Remove the withdrawn row 11 (C-014) | Applied | Row 11 is not in Findings; C-014 is listed in `## Withdrawn or not required` with the reason (R:169, R:159). | `round2-advocate-2.md` as summarised in `consensus-after-round2.md`; plan text |
| 3 | Add the clock-start finding (C-004) from Variant 1 | Applied | M-04 copies V1 finding 8 (location, wording, evidence). One sentence from INV-004 appended to the Fix cell: the fix must move start resolution after Task 7 and recompute `elapsed_hours` and `pre-claim`. | `variant-1-original.md` finding 8; `invariant-probe.md` INV-004 |
| 4 | Add the test-location finding (X-002) at Medium | Applied | M-18 added with location `...md:20`, evidence S:201 against P:21 and the base card's note about `uv run pytest .dev/estimation/tools -q`, fix: list the departure as a decision for Clay. | `variant-1-original.md` finding 5; base Notes; plan change #4 |
| 5 | Add the docs-write note (C-018, Note) | Applied | M-19 added: the Wave 5 write to a tracked `docs/memory/reflect/` file is a tracked-file change that an untracked list cannot cover; the check needs an explicit allowance or the file must stay out of the diff. | Variant 1 confirmed T1 F8; `invariant-probe.md` INV-001 (b) |
| 6 | Add `## Verdict` and `## Debate outcome` | Applied | Verdict FAIL with counts (9 Blocking: 4 Decision and 5 Missing; 9 Medium; 1 Note). Debate outcome lists all 27 points with the agreed grade, the convergence status BLOCKED_BY_INVARIANTS and the reason; round 3 not run (standard depth). | `consensus-after-round2.md`; Variant 1 verdict (S-002) |
| 7 | Add `## Invariant probe findings (not debated)` | Applied | 16 rows (INV-001 to INV-015 UNADDRESSED, INV-016 ADDRESSED), columns ID, Category, Severity, Status, Assumption, Evidence, cells copied from the probe; states that they were not debated and that the orchestrator re-checked INV-002, INV-012 and INV-013. No pipe characters occurred inside cells, so no escaping was needed. | `invariant-probe.md` |
| 8 | Replace `## Confirmed T1 findings` with final dispositions | Applied | F1 Blocking (Decision); F2 Blocking (Missing); F3 Medium; F4 Medium; F5 not a defect; F6 Medium; F7 Medium; F8 Note. The extra remarks of the base card for F3, F4, F7 are kept. | Base card; Variant 1; consensus |
| 9 | Keep the base coverage verdict and notes, correct the matrix lines | Applied | INF-037 line now says the table rebuild-twice test is absent (Blocking, M-02). INF-003 and INF-038 line says the missing items are the proposal version and the place where Clay records the approval (Blocking, M-03) and that plan:19 already says "approval recorded". Notes kept, plus the calibration line (C 0.82 variant 1, C 0.90 variant 2). | Base card; plan change #9 |

## Re-graded rows: before and after

Only the changed parts are shown; every other cell of these rows is copied unchanged from `variant-2-original.md`.

| Base row | Merged row | Cell | Before | After |
|---|---|---|---|---|
| 1 | M-01 | Grade | Blocking (Missing) | Blocking (Decision) |
| 1 | M-01 | Fix | "...and allow only `.dev/estimation/` and the package." | Same text, then added: "The check must cover newly created untracked files as well as tracked changes, and the pre-existing untracked inputs are recorded separately." (a sentence built from Variant 1's Fix cell, finding 1: "Check tracked changes and newly created untracked files; record pre-existing untracked inputs separately.") |
| 5 | M-09 | Grade | Blocking (Decision) | Blocking (Missing) |
| 6 | M-03 | Grade | Blocking (Missing) | Blocking (Missing) (unchanged) |
| 6 | M-03 | What is wrong | "...The proposal has no version, and its closing step does not say where or how Clay records the approval. Affected action: ..." | Added between those sentences: "Plan line 19 already says "approval recorded"; the missing parts are a proposal version and a named place where Clay records the approval." |
| 13 | M-07 | Grade | Medium | Blocking (Missing) |
| 13 | M-07 | What is wrong | "...the snapshot no longer carries the thresholds it was built with." | Same text, then added: "Affected action: the dataset header that FR-6 requires before any active time is computed; the snapshot Clay approves cannot show the gap rule and thresholds its active-hour figures were built with." (see Deviations, item 2) |
| 14 | M-08 | Grade | Medium | Blocking (Decision) |
| 14 | M-08 | What is wrong | "...The final review checks every Constraint, so it may flag Tasks 3 and 4." | Same text, then added: "Affected action: the final review of the plan's Constraints and the acceptance of Tasks 3 and 4, which require these two calls." (see Deviations, item 2) |

## Deviations and notes for the orchestrator

These are points where the brief or the plan did not fix the exact text or source. I resolved each as shown and did not change any grade or decision. The orchestrator may overrule any of them.

1. **Source of M-10, M-11, M-12 (C-007, C-008, C-009).** The brief says variant 2 for M-05 to M-17, but variant 2's table has no rows for these three points (its only mention is the one-line dispositions of T1 F3, F4, F7). Variant 1 findings 3, 4 and 6 are the only cards with full row text, so M-10 to M-12 copy those findings (location, wording, evidence, fix) with the key style P:, S:, R:. Variant 2's extra remarks on F3, F4 and F7 are kept in `## Confirmed T1 findings`. The other Medium rows (M-13 to M-17) come from variant 2 rows 7, 8, 9, 10, 12, as the brief lists.
2. **Affected-action sentences on M-07 and M-08.** Rule (b) says a Blocking row must keep the sentence naming the affected action, but base rows 13 and 14 had none (they were Medium). I added one sentence each, built only from the row's own text (FR-6 header requirement for M-07; the final review of Constraints and Tasks 3 and 4 for M-08). No citation or quote was added. If the orchestrator wants these rows unchanged apart from the grade, delete those two sentences.
3. **M-03 narrowing.** Rule (d) text added as one sentence. The row already quoted plan:19 "with the approval recorded"; I confirmed that this quote is in line 19 of the plan file.
4. **M-04 Fix cell.** The INV-004 sentence is placed in the Fix cell (it states what the fix must do), with the probe named. The location cell keeps Variant 1's form (no backticks).
5. **M-18 and M-19 text.** No card has a finished row for these, so the "What is wrong" cells were composed from the sources named in plan changes #4 and #5 (Variant 1 finding 5 and the base Notes; Variant 1 F8 and INV-001 (b)). Quotes come from those sources; M-18's third evidence item is a quote of the base card's Notes, labelled as such. M-18 has no "Affected action" sentence because it is Medium.
6. **Row references remapped.** The base Coverage verdict and Notes cite base rows ("row 1", "row 2", "row 6", "row 12"). In the merged card these became (Blocking, M-01), (Blocking, M-02), (Blocking, M-03) and (M-17), since base row 6 is now M-03 and a bare "row 6" would point at M-06. Plan change #9 says keep as is; this is the minimal fix to keep references true.
7. **Base row 15 not carried.** The base card's last Findings row (a Note on spans missing from the coverage matrix) has no slot in the brief's list of 19 rows. I treated it as the matrix-walk point C-019 (not a defect). This is an inference from the topic; the brief and plan do not name row 15. The matrix facts stay in `## Coverage verdict`.
8. **Added scaffolding text.** A short preamble (plan and spec paths, key legend), one intro paragraph per section, the "Card row" column in Debate outcome, and the Withdrawn table (reasons taken from the plan's "Changes NOT Being Made" table, `consensus-after-round2.md` and the base notes). No new claim was added.
9. **Not re-verified.** Beyond plan line 19, I did not re-read plan, spec or requirement lines against the cell quotes; all quotes were copied from the cards, which two blind calibrators had checked ("citations_not_verified: none").

## Post-merge validation

Run on `merged-output.md` after the last edit, with grep and awk on the file (read-only).

| Check | Result |
|---|---|
| Heading hierarchy has no gaps | PASS. One H1 (`# Merged review card`), then eight H2 sections in the required order: Verdict, Findings, Invariant probe findings (not debated), Debate outcome, Withdrawn or not required, Confirmed T1 findings, Coverage verdict, Notes. No H3 or deeper. |
| Findings table has 19 rows, M-01 to M-19, no duplicate number | PASS. Ids found in order M-01 to M-19; duplicate count 0. |
| Debate point per row follows the brief | PASS. M-01 C-001, M-02 C-002, M-03 C-003, M-04 C-004, M-05 C-005, M-06 C-006, M-07 C-016, M-08 C-017, M-09 X-001, M-10 C-007, M-11 C-008, M-12 C-009, M-13 C-010, M-14 C-011, M-15 C-012, M-16 C-013, M-17 C-015, M-18 X-002, M-19 C-018. |
| Every Grade cell is one of the four allowed values | PASS. 0 bad grades. M-01 Decision, M-02 Missing, M-03 Missing, M-04 Missing, M-05 Decision, M-06 Decision, M-07 Missing, M-08 Decision, M-09 Missing; M-10 to M-18 Medium; M-19 Note. |
| Every Blocking row has a limb in its Grade | PASS. 9 of 9 Blocking rows carry (Decision) or (Missing). |
| Every Blocking row keeps a sentence naming the affected action | PASS. 9 of 9 contain "Affected action" (M-07 and M-08 via the added sentences, Deviations item 2). |
| Table cell structure | PASS. All 19 finding rows have 7 cells and all 16 invariant rows have 6 cells (counting unescaped pipes; the one `\|` in M-05 is escaped). |
| Invariant table has 16 rows | PASS. 16 rows INV-001 to INV-016; 15 UNADDRESSED, 1 ADDRESSED (INV-016). |
| No withdrawn item appears in Findings | PASS. C-014, X-003, C-019, S-001 appear in 0 Findings rows; they are listed only in Debate outcome and Withdrawn or not required. |
| No placeholder left | PASS. 0 matches of `PLACEHOLDER` in `merged-output.md`. |
| Provenance tag and section source comments | PASS. 1 `<!-- Provenance: ... -->` at the top; 9 `<!-- Source: ... -->` comments (preamble and each of the 8 H2 sections). |
| Dangling references | PASS. Row references in Coverage verdict and Notes point to M-01, M-02, M-03, M-17 (all exist). The Debate outcome "Card row" column points only to M-01 to M-19 or to existing sections. |
| Contradiction re-scan | PASS. Counts agree across Verdict, Debate outcome and Findings (9 Blocking, 9 Medium, 1 Note; limbs 4 Decision and 5 Missing). The convergence status BLOCKED_BY_INVARIANTS names the six HIGH ids INV-001, INV-002, INV-003, INV-004, INV-010, INV-012, which match the HIGH rows of the invariant table. |

Not checked: the exactness of every quote against the plan, spec and requirement files (copied from the cards; see Deviations item 9).

## Summary

- Planned changes: 9. Applied: 9. Failed: 0. Skipped: 0.
- Merged card: 19 findings (9 Blocking: 4 Decision, 5 Missing; 9 Medium; 1 Note), 16 invariant probe rows, 27 debated points, 4 withdrawn or not required (C-014, X-003, C-019, S-001), 8 confirmed T1 dispositions. Verdict FAIL; convergence BLOCKED_BY_INVARIANTS (6 HIGH invariant findings unaddressed; round 3 not run at standard depth).
- Grade moves applied: C-001 to Blocking (Decision), X-001 to Blocking (Missing), C-016 to Blocking (Missing), C-017 to Blocking (Decision), C-003 narrowed; C-014 removed; C-004, X-002 and C-018 added.
- Open items for the orchestrator: Deviations items 1, 2, 6 and 7 (source of M-10 to M-12, the two added affected-action sentences, remapped row references, base row 15 not carried).
- Artifacts: `merged-output.md` (one folder above this one) and this log. No file outside these two was written or changed.
