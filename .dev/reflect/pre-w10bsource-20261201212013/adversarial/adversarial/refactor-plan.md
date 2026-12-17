# Refactoring Plan: Merge into Base (Variant 2, reviewer-2-card, opus-class:qa)

## Overview
- Base: Variant 2 (combined 0.915 vs 0.788; see base-selection.md).
- Output: merged-verdict.md in the parent directory, in the caller's required order: verdict line, one deduplicated findings table (ids M1 to M12), disagreements and resolutions, Medium follow-up candidates.
- Grades are those of the debate-transcript.md scoring matrix under the caller's definition.

## Planned Changes

### Change 1: Add the Safety finding (from Variant 1, R1-3)
- Target: new row M2. Evidence plan:22, plan:23; fact (c); setup.md:645. Grade Blocking (Safety). Risk: low.

### Change 2: Regrade R2-7 to Blocking (Decision) and join R1-5 and T1-F5 (from Variant 1 + INV-001)
- Target: row M4. Rationale: wrong acceptance check (moving ref; untracked files invisible). Risk: low.

### Change 3: Add T1-F4 as a Blocking row joined with R1-6 (from Variant 1)
- Target: row M3, replacing V2's Note in its T1 check. Risk: low.

### Change 4: Regrade T1-F2 to Note, join R1-7 (from Variant 1)
- Target: row M10. Rationale: wrong citation on a true statement; item 3 is not in the amend request. Risk: low.

### Change 5: Join R1-1 into R2-1, R1-2 into R2-3, R1-4 into R2-6
- Targets: rows M1 (Blocking), M5 (Medium), M6 (Medium). Risk: low.

### Change 6: Keep R2-2, R2-4, R2-5, R2-8, and T1-F3 (Note)
- Targets: rows M7, M8, M9, M11, M12.

## Changes NOT Being Made
- T1-F6 (PR body as evidence of the owner decision) is not a row: V1 refuted it (the spec requires citing the PR and saying the owner's words are in chat, source.md:68-73; plan:70 does so), V2 did not raise it.
- V1's R1-2 and R1-4 Blocking grades are not kept (conditional rule; fact (d)).
- V2's runbook cross-check list is not copied into the verdict; it stays in the card.

## Risk Summary
All changes are grade or row edits with re-checked evidence; no new defect is introduced by the orchestrator except INV-001, which strengthens an existing row.

## Review Status
Auto-approved (non-interactive). Merge executed inline (fallback_mode true).
