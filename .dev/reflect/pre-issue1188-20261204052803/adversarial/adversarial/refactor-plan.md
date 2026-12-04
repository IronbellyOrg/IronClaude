# Refactoring Plan

## Overview

- Base variant: Variant 2 (reviewer 2 card, `variant-2-original.md`)
- Incorporated variants: Variant 1 (reviewer 1 card, `variant-1-original.md`) and the Round 2.5 probe
- Planned changes: 7
- Overall risk: Low (the merged artifact is a review card, not a plan or code)

## Planned Changes

### Change #1: Add the Task 3 acceptance finding as Blocking
- Source: Variant 1, F1; Variant 2 brief item C1 (confirmed there but not graded); debate point C-001, Round 2 both advocates agree.
- Target: Findings section of the base.
- Integration approach: insert as the first finding, grade Blocking (Decision), Task 3, citations plan line 58 and tests/audit/test_dnsp_all_agents_fail_bypass.py:60-63, 258-260, 282-284.
- Fix direction: move the "still reads rf-qa and passes" check to Task 6, or have Task 3 also change `WRAPPER_SOURCES`; add `Depends on: Task 6` where the check stays.
- Risk: Low.

### Change #2: Raise the Task 14 finding from Medium to Blocking
- Source: debate point C-003; both advocates graded Blocking in Round 2 (88 and 95).
- Target: Variant 2 F1.
- Integration approach: replace the grade and add the `/sc:explain` detail: row 849 has learning-guide as primary agent and the command survives, so the row needs a replacement primary agent; rows 846 and 850 need only the supporting entry dropped.
- Fix direction: edit, not delete, rows 846, 849, 850 of docs/user-guide/agents.md; add an acceptance check that every `/sc:` command row present before Task 14 is still present afterwards.
- Risk: Low.

### Change #3: Add the Task 11 wording finding as Medium
- Source: Variant 1, F2, regraded in Round 2 from Blocking to Medium (both advocates now agree).
- Target: Findings section of the base.
- Integration approach: insert with grade Medium, citations plan line 128 and src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:789-791, 812-814; note that the template's "5 minimum" tension (02 template line 638) already exists.
- Fix direction: reword the parenthetical so each row keeps its own stated total and the 5 and 6 floors apply only to the rows that already state them.
- Risk: Low.

### Change #4: Keep Variant 2 F2 (Depends-on) and F3 (stale dev copies) as Medium
- Source: debate points C-004, C-005 (both advocates agree Medium; F3 conditional).
- Integration approach: keep text; add the trigger condition to F3 (a checkout where `make sync-dev` ran before Task 1) and the fix direction to both findings (add `Depends on: Task 6` to Task 11; state that leftover dev copies are removed by hand, unstaged, before `make verify-sync`).
- Risk: Low.

### Change #5: Keep F4 and F5 as Notes and add the probe's Task 12 gap as a Note
- Source: debate points C-006, C-007; Round 2.5 INV-002 and INV-004.
- Integration approach: keep F4; extend F5 with the other "20" mentions (lines 142, 150, 155 and the test name at line 210); add a Note that Task 12 has no pytest acceptance although it edits fixture-listed templates (fixtures decide by text presence, so line shifts are harmless).
- Risk: Low.

### Change #6: Replace the verdict
- Source: debate points X-001, X-002; Round 2, Variant 2 advocate withdrew PASS.
- Integration approach: verdict becomes FAIL (two Blocking findings); remove the sentence "no Blocking finding".
- Risk: Low.

### Change #7: Merge the brief-item and coverage sections
- Source: Variant 1 (C3 and C4 refuted, C5 an observation) and Variant 2 (C1 confirmed, C2 wider, coverage audit).
- Integration approach: one Brief items section with all five items; keep the coverage audit; keep the "Checked with no defect" lists of both, deduplicated.
- Risk: Low.

## Changes NOT Being Made

- Variant 1's Blocking grade for the Task 11 finding (C-002): both advocates agreed on Medium after Round 2.
- Variant 2's Medium grade for the Task 14 finding (C-003): superseded by Blocking.
- The `reviewer_model_self_report` line of Variant 1 ("GPT-5.5") is kept as recorded; the header of the card names the pinned model. Reported as a discrepancy, not resolved.

## Risk Summary

All changes are edits of a review card. Rollback: the two original cards are kept unchanged in `reviewer-cards/`.

## Review Status

Auto-approved (non-interactive run), 2026-12-04.
