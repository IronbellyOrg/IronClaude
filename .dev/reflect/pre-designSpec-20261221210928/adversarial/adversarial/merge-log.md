<!-- Merge log for merged-output.md (merge-executor, 2026-12-21) -->
<!-- Plan: refactor-plan.md in the same folder; base: variant-2-original.md -->

# Merge log

## Planned changes (refactor-plan.md, 16 rows)

Merged file: `merged-output.md` in this folder. Base: `variant-2-original.md` (Q1 to Q11). Each entry says what the base had, what the merged file has, the source, and the status.

| # | Planned change | Status | Before (base) | After (merged-output.md) | Source |
|---|----------------|--------|---------------|--------------------------|--------|
| 1 | F1 Task 4 marker rule, Blocking (Decision) | APPLIED | Q4 at Medium: source of a row never defined | F1 at Blocking (Decision); row-to-source mapping stated; where the marker is set (`_seed`, load, `detect`); empty and workers-only old-baseline tests | Q4 + A1 + INV-001 |
| 2 | F2 Task 5 two-map write and the older pending slot, Blocking (Decision) | APPLIED | Q2 with "cannot pass" wording | F2 with the consequence narrowed to a slipped timer or re-hold; carry-over limited to `held_at` and late-join records; tests for a delivered `row_gone` not resurrected and a drop during a retry not undone; INV-002 (HIGH) resolved by the FIX inside F2 | Q2 + A2 + INV-002 + INV-012 |
| 3 | F3 Task 7 contradictory never-reset sentence, Blocking (Decision) | APPLIED | Not in the base (variant 2 graded first-review F10 fixed) | New finding F3 at Blocking (Decision) (A3 label MEDIUM regraded to match its grade); reworded sentence; INV-009 kept as F13 and INV-010 kept as N5, both pointed to | A3 + INV-009 + INV-010 |
| 4 | F4 Task 5 fixture search, Blocking (Missing) | APPLIED | Q1 | F4 kept at Blocking (Missing); sort test that plan:149 says passes unchanged added to claim and fix (count of moves is N3) | Q1 + INV-007 |
| 5 | F5 KIND_ORDER, Blocking (Decision) | APPLIED | Q3 | F5 kept; added that Tasks 11 and 12 must not add the names twice and the `OBLIGATION_KINDS` and `row_gone` literal check | Q3 + INV-006 |
| 6 | F6 Task 3 `fake_modules.py`, Medium | APPLIED | Q5 | F6 kept as written | Q5 |
| 7 | F7 static call-site check, Medium | APPLIED | Q6 | F7 kept; added that the walker matches only list literals, so the self-test must use the real call shape | Q6 + INV-011 |
| 8 | F8 Start state bullets, Medium | APPLIED | Q7 | F8 kept as written | Q7 |
| 9 | F9 Task 13 contract overlap, Medium | APPLIED | Q8 | F9 kept; round 2 reasoning on `WORKER-CONTRACT.md:165, :167` added | Q8 |
| 10 | F10 Task 14 date lines, Medium | APPLIED | Q9 | F10 kept at Medium (both advocates); date search added to the fix per consensus M-M5 | Q9 |
| 11 | F11 `sources` carriers, Medium | APPLIED | Not in the base | New finding F11 | INV-003 |
| 12 | F12 held row entering a terminal ask, Medium | APPLIED | Not in the base | New finding F12 | INV-004 |
| 13 | F13 unusable payload never reaches the fault counter, Medium | APPLIED | Not in the base | New finding F13 | INV-009 |
| 14 | Notes N1 to N6 | APPLIED | Q11 as a Note | N1 = Q11 slips; N2 = INV-005; N3 = INV-007 (count of fixture moves and the sort test at plan:149); N4 = INV-008; N5 = INV-010; N6 = INV-012 | Q11, INV-005, INV-007, INV-008, INV-010, INV-012 |
| 15 | Report note R1 moved out of the plan findings | APPLIED | Q10 as a graded Note finding | `## Report coverage notes` section (R1), not counted in the totals | Q10 |
| 16 | Header and counts | APPLIED | Base header (reviewer 2, FAIL, 0.8) | Provenance comments, `## Verdict` (FAIL, adversarial, convergence 0.95, calibrated confidences 0.85 and 0.89, scores 0.912098 and 0.711666, cite key), `## Counts` with `finding_counts: {blocking: 5, medium: 8, note: 6}` | refactor-plan.md, base-selection.md, consensus |

Also written, as the task required: `## Invariants` (table of INV-001 to INV-012 with INV-002 resolved by the FIX in F2) and `## First-review status table` (first-review F1, F5, F6, F10 and F13, each partly fixed with a pointer).

### Items the plan lists as NOT made (checked, none applied)

| Diff point | Not-made item | Status |
|------------|---------------|--------|
| S-001 | Variant 1's extra keys and null `model_class` | SKIPPED as planned: the base card form is used (forced round L1) |
| S-002 | A3 labelled MEDIUM but graded Blocking | SKIPPED as planned: one grade, Blocking (Decision) |
| C-013 | Separate rows for partly-fixed first-review items | SKIPPED as planned: one status table, no extra findings |
| A2 wording | "rows discarded silently" | SKIPPED as planned: F2 says slipped timer or re-hold |
| Q2 wording | "cannot pass" | SKIPPED as planned: F2 says a test asserting only "kept" could pass |
| C-003 at Medium | Variant 2's round 2 grade | SKIPPED as planned: F3 is Blocking (Decision) |

### Points where the executor had to choose (reported, not hidden)

1. The plan text says to give the first-review status table "F1 to F5, F6, F10, F13". The consensus (C-013) maps first-review F1 to C-004, F5 to C-005, F6 to C-002, F10 to C-003, F13 to C-001. The table uses that mapping with the merged ids (F4, F5, F2, F3, F1), five rows.
2. The invariant probe states the problem for INV-003, INV-004, INV-005, INV-008, INV-009 and INV-010 but gives no fix text. The `fix:` lines of F11, F12, F13, N2, N4 and N5 were written by the executor from the probe's own statement of the problem (for F12 from Q-D1 as the probe quotes it). They are the least source-backed lines in `merged-output.md` and the orchestrator may want to review them.
3. The unresolved diff point is written as A-003 (Task 5 changes only `changes.py`, which both advocates handled as QUALIFY), as the task states; the split on C-003 and its adjudication are stated separately in the verdict and in F3.
4. Q10 is shown as R1 under `## Report coverage notes` with its fix and evidence, and is not counted.

## Post-merge validation

Checks were run by a read-only script over `merged-output.md` after the last section was written (grep counts; nothing was run against the repository code).

| Check | Result |
|-------|--------|
| Ids F1 to F13 present exactly once each (one `- id:` line and one `###` heading per id) | PASS (13 of 13) |
| Ids N1 to N6 present exactly once each | PASS (6 of 6) |
| Grade strings are exactly `Blocking (Decision)`, `Blocking (Missing)`, `Medium`, `Note` | PASS (Blocking (Decision) 4, Blocking (Missing) 1, Medium 8, Note 6; no other grade string) |
| Counts equal the findings: blocking 5 = 4 + 1, medium 8, note 6; `finding_counts: {blocking: 5, medium: 8, note: 6}` | PASS |
| Blocking ids are F1 to F5, medium ids are F6 to F13, notes are N1 to N6 | PASS |
| Every block carries a `<!-- Source: ... -->` tag (19 finding and note blocks plus the verdict, coverage notes, counts, invariants and status sections = 24 tags) | PASS (24) |
| Required sections present in order: provenance header, Verdict, Findings, Report coverage notes, Counts, Invariants, First-review status table | PASS |
| No placeholder text left in `merged-output.md` (no unfilled section markers, no to-do words, no template braces) | PASS (0 matches) |
| No em dashes or en dashes in `merged-output.md` | PASS (0 matches) |
| Cross references (F1 to F13, N1 to N6, INV ids, first-review ids) resolve to a block in the file | PASS |
| Evidence cites copied from the card, advocate, probe and consensus files only; labels "read, not run" and "UNVERIFIED" kept | PASS by construction (see the executor choices above for the six `fix:` lines written from the probe's problem statements) |
| Contradiction re-scan: F3 and N5 agree on the reworded sentence; F2 and N6 agree on the carry-over limit; F4 and N3 agree on the sort test; F1 and F11 agree on where the marker is carried | PASS |

## Summary

- Planned changes: 16 of 16 APPLIED, 0 SKIPPED. The 6 "not made" items were respected (S-001, S-002, C-013, the A2 and Q2 wording, C-003 at Medium).
- Result: `merged-output.md` holds 13 findings (F1 to F5 blocking, F6 to F13 medium), 6 notes (N1 to N6), report coverage note R1, the counts block, the invariants table and the first-review status table. Verdict FAIL.
- Base kept: variant 2 (Q1, Q3, Q5 to Q9 carried over; Q2 and Q4 merged with A2 and A1 and the probe; Q10 moved to the report notes; Q11 became N1). From variant 1: A3 (as F3), A1's empty-baseline framing (in F1) and A2's accepted-resend trace (in F2).
- Escalation for the orchestrator: none blocking. One item to review: the `fix:` text of F11, F12, F13, N2, N4 and N5 is the executor's reading of the probe's problem statements, because the probe gave no fix text (see "Points where the executor had to choose").
- No file other than `merged-output.md` and this log was written or edited.
