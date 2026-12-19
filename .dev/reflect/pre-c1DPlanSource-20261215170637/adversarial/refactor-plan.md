# Refactoring Plan (merge of the two review cards)

## Overview

- Base: Variant 1 (sonnet:analyzer)
- Incorporated: Variant 2 (haiku:qa) findings F1 and F2; the fault-finder's confirmed items INV-001, INV-006, INV-007, INV-012, INV-014, INV-015, INV-018, INV-020 (as adopted by both advocates in the forced round)
- Changes planned: 7
- Overall risk: Low (a review text; nothing is executed)
- Approval: auto-approved

## Planned Changes

1. **Merge F1 of both cards into M1 (Blocking, Decision).** Source: Variant 1 F1, Variant 2 F1. Target: merged-review M1. Rationale: both advocates, 98 percent (C-001). Integration: replace; cite page 499, 843, 866, 1062 and copy 501, 845, 868, 1064.
2. **Merge the scan findings into M2 (Blocking, Decision).** Source: Variant 1 F3 (buildability), Variant 2 F2 (first-joined-name key), INV-012, INV-015. Rationale: both advocates moved to Blocking in Round 2 (C-002, X-002); two forced-round items refine the repair. Integration: insert the longest-chain and per-function-assignment requirements.
3. **Merge page line 499 findings into M3 (Blocking, Decision).** Source: Variant 1 F2, INV-006, INV-007, INV-021. Rationale: the wording Task 7 quotes for 499, 843 and 1062 is false for GitHub reads, for "nothing written" and for a wait over the maximum. Integration: replace Variant 1 F2 (Medium) with the merged finding.
4. **Add Medium findings M4 to M7** from the fault-finder: Task 8 hash pre-check (INV-001), `refs/read.md:35` (INV-020), behaviour test with two features (INV-014), page-versus-copy equality of the rewording (INV-018).
5. **Keep Variant 1 F4 as a Note** (wording "lines 125 and 127"), and add Notes for INV-003, INV-005, INV-008, INV-011, INV-019.
6. **Drop Variant 1 F5** (false as worded) and **drop Variant 2 F3** as a Blocking claim (row 873 is about the DELETE); keep the optional wording point as a Note.
7. **Correct the base's line numbers** as listed in `base-selection.md`.

## Changes NOT Being Made

- Variant 2's grade of Variant 2 F3 as Blocking (Missing): rejected, both advocates agree row 873's "nothing is sent" is the DELETE (page 755, 873).
- Variant 1's grade of F2 and F3 as Medium: replaced (F3 became Blocking after Round 2; F2 merged into the Blocking M3).
- Grading INV-001 as Blocking (Safety): not adopted. The overwrite is the one declared write outside the worktree, the destination equals a committed twin today, and the guard is added as a Medium repair.

## Risk Summary

Low: every change is to the text of this review. The one judgement the orchestrator made against one advocate is INV-001 (Medium rather than Blocking) and INV-007 (merged into M3), both recorded.

## Review Status

Auto-approved.
