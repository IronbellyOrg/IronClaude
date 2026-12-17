# Refactor Plan (merge of the three reviewer cards onto the base variant 3)

## Overview

- Base: variant 3 (`variant-3-original.md`)
- Incorporated variants: variant 1, variant 2
- Output to write: `merged-verdict.md` in this directory (the orchestrator writes `merged-verdict.yaml` from it)
- Approval: auto-approved (non-interactive)

## Planned Changes

Change 1. Replace the base's C-002 row (Note, finding 10) with a Blocking row taken from variant 1 finding 2 and variant 2 finding 2. Rationale: the debate graded C-002 Blocking, 2 of 3 advocates; the acceptance check names three places and the task requires a fourth edit. Risk: Low.

Change 2. Add C-006 (variant 1 finding 6) as Medium: the "live" wording of Task 6 contradicts source.md:45. Integration: append to the Medium rows. Risk: Low.

Change 3. Add C-007 (variant 1 finding 7) as Medium: Task 1 is silent on the cause classes and the same-class rule at :201. Risk: Low.

Change 4. Add C-010 (variant 2 finding 3) as Medium: Constraints (plan:19-20) say documentation and docstring edits only, Tasks 15 and 16 edit Python tests; record the dissent that variant 2 graded it Blocking and that the plan template says a per-task reviewer sees only that task and the Constraints. Risk: Low.

Change 5. Keep the base's C-004 as Medium (debate 2 of 3) and add the dissent that variants 1 and 2 graded it Blocking (a step asked for by source.md:38 is absent). Risk: Low.

Change 6. Add the Notes C-014, C-015 (variant 1) and C-016 (variant 2) to the Note rows.

Change 7. Add a "Shared assumptions" section with A-001 and A-002 as QUALIFY, from the debate.

Change 8. Replace the base's verdict paragraph with the merged verdict: FAIL, 4 Blocking findings (C-001, C-002, C-008, C-009), 7 Medium, 5 Note.

## Changes NOT Being Made

- Variant 1's Blocking grades for C-003 and C-004 and variant 2's Blocking grade for C-010 are not adopted: the debate majority graded them Medium (kept as recorded dissent).
- Variant 3's Note grade for C-002 is not adopted.
- Variant 2's "Drift" category labels are not carried over; the plan review has no code deviations to classify.

## Risk Summary

All changes are text edits to a findings list; no rollback needed beyond keeping the three original cards.

## Review Status

Auto-approved.
