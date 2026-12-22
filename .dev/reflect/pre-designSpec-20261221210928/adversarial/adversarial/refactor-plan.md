# Refactoring Plan: merged reviewer verdict (second review; base = variant-2-original, reviewer 2)

## Overview
- Base variant: variant-2-original (reviewer 2, qa lens, opus class).
- Incorporated from variant-1-original: A3 (Task 7 contradiction), A1's empty-baseline framing, A2's accepted-resend trace.
- Added from the invariant probe (`invariant-probe.md`): INV-001..INV-012 folded as listed below; INV-002 (HIGH) is resolved by a FIX inside finding F2 (carry over only records that carry `held_at` or a late-join marker, never every missing baseline key, and never resurrect a row removed by a delivered `row_gone`); it was verified by the orchestrator against `pending.py:163-180, :253, :349-358, :389-392` and was not debated.
- Output shape: `merged-output.md` in this folder; the caller derives `merged-verdict.yaml` from it.
- Review status: auto-approved (non-interactive).

## Planned Changes

| # | Merged finding | Final grade | Source | Change to the base |
|---|----------------|-------------|--------|--------------------|
| 1 | F1 Task 4 marker rule uncomputable and wrong for an empty old baseline | Blocking (Decision) | Q4 (base, Medium) + A1 + INV-001 | Merge into one finding at the higher grade; state the row-to-source mapping fix; add where the marker is set (`_seed`, load, `detect`) and the empty and workers-only old-baseline tests |
| 2 | F2 Task 5 two-map write does not survive an accepted resend | Blocking (Decision) | Q2 (base) + A2 + INV-002 + INV-012 | Narrow the consequence to a slipped timer or re-hold; add the carry-over rule limited to `held_at` and late-join records; add a test that a delivered `row_gone` is not resurrected and that a drop during a retry is not undone |
| 3 | F3 Task 7 contradictory never-reset sentence | Blocking (Decision) | A3 (variant 1, label MEDIUM regraded) + INV-009 + INV-010 | Add as a new finding; reworded sentence; note that an unusable payload never reaches the counter (INV-009 as Medium F13); the pin needs planted state (N5) |
| 4 | F4 Task 5 fixture search too narrow | Blocking (Missing) | Q1 (base) + INV-007 | Keep; add the sort test the plan says passes unchanged |
| 5 | F5 Task 5 uses kinds that Tasks 11 and 12 add | Blocking (Decision) | Q3 (base) + INV-006 | Keep; add that Tasks 11 and 12 must not add the names twice and the `OBLIGATION_KINDS` check |
| 6 | F6 Task 3 needs `fake_modules.py` | Medium | Q5 | Keep |
| 7 | F7 Static call-site check cannot see a gh call | Medium | Q6 + INV-011 | Keep; add that the walker matches only list literals, so the self-test must use the real call shape |
| 8 | F8 Start state bullets uneven | Medium | Q7 | Keep |
| 9 | F9 Task 13 sentence overlaps the contract's per-wake read | Medium | Q8 | Keep |
| 10 | F10 Task 14 misses the date lines 164-165 | Medium | Q9 | Keep at Medium (both advocates) |
| 11 | F11 `sources` carriers beyond `DetectorState` | Medium | INV-003 | Add as a finding |
| 12 | F12 Held row that enters a terminal ask | Medium | INV-004 | Add as a finding |
| 13 | F13 Unusable payload never reaches the fault counter | Medium | INV-009 | Add as a finding |
| 14 | Notes N1..N6 | Note | Q11, INV-005, INV-007 (part), INV-008, INV-010, INV-012 (part) | Add as Notes |
| 15 | Report note R1 | (report coverage note) | Q10 | Move out of the plan findings |
| 16 | Header and counts | | | FAIL, merge_method adversarial, `finding_counts` blocking 5, medium 8, note 6 |

## Changes NOT Being Made

| Diff point | Non-base approach | Why rejected |
|------------|-------------------|--------------|
| S-001 | Variant 1's extra keys and null `model_class` | Forced round: the base card form is better for a merge |
| S-002 | A3 labelled MEDIUM but graded Blocking | Label and grade are made to agree (Blocking (Decision)) |
| C-013 | Separate rows for partly-fixed first-review items | One status table only; each already has a finding |
| A2 wording | "rows discarded silently" | Overstated; consequence is a slipped timer or re-hold |
| Q2 wording | "cannot pass" | Overstated for the refused-retry subcase |
| C-003 at Medium | Variant 2's Round 2 grade | The contradiction makes the pinned test unsatisfiable; graded like the paging finding of the first review |

## Review Status
Auto-approved, 2026-12-21.
