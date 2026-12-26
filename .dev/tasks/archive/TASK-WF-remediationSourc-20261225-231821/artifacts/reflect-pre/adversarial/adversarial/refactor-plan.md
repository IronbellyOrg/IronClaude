# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base variant: variant-1 (reviewer-1, analyzer)
- Incorporated variant: variant-2 (reviewer-2, qa), plus debate and probe results
- Changes planned: 4
- Overall risk: Low (all additive)

## Planned Changes

### Change 1: Add the coverage-record note (from Variant 2)
- Source: variant-2, section "Findings" and its finding F1
- Target: a new section "Notes (not blocking)" after the base's Finding F1 section
- Integration approach: append
- Rationale: C-002 won by Variant 2 at 100% (Variant 1's advocate conceded)
- Risk: Low

### Change 2: Complete the fix for Finding F1 (from the debate)
- Source: Round 1 and Round 2 statements of both advocates; probe INV-003
- Target: the base's "Fix" paragraph under Finding F1
- Integration approach: insert. Add three statements: (a) the plan's "exactly as in the source" wording at plan lines 61 and 64 must allow the wrapped form; (b) the `ruff format --check` acceptance line must be on Task 3, not only beside Task 2's lint line; (c) two formatter runs with ruff 0.17.7 during the debate exit 1 on the 91-character line and produce the wrapped form
- Rationale: both advocates conceded the base's fix was incomplete
- Risk: Low

### Change 3: Add the shared-assumption note A-001 (from the debate)
- Source: both advocates, QUALIFY
- Target: "Notes (not blocking)"
- Integration approach: append. The four `git status --short` acceptance lines (plan lines 38, 53, 69, 84) should apply only to paths outside `.dev/`, because new package files count as tracked changes once they are staged
- Risk: Low

### Change 4: Add the probe notes INV-005 and INV-009
- Source: invariant-probe.md
- Target: "Notes (not blocking)"
- Integration approach: append. INV-005: in CI the tests run in parallel worker processes (`-n auto --dist worksteal`), so the guard test is reliable only in one process in file order. INV-009: the three-file run takes about 594 seconds and should run in the background or with a longer time limit
- Risk: Low

## Changes NOT Being Made (with rationale)
- S-001 (verdict-first layout of Variant 2): only a one-line verdict is added at the top; the base's section order stays, because later steps read the findings block and the evidence order.
- Variant 2's verdict "PASS" and "No blocking correction is required": rejected, withdrawn by its own advocate (X-001).
- The Round 1 claim of 22 requirement rows: rejected, wrong on disk (21).
- The findings-v2 block of the base stays byte-identical; Variant 2's finding is appended to it as F2 with its own fields unchanged except the id.

## Risk Summary
| Change | Risk | Impact | Rollback |
|---|---|---|---|
| 1 to 4 | Low | Additive notes and a fuller fix text | Remove the added section |

## Review Status
- Approval: auto-approved
- Timestamp: 2026-12-25T23:33:30Z
