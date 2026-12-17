# Refactoring plan (Step 4)

## Overview
- Base: Variant 2 (`variant-2-original.md`, reviewer 2, qa).
- Other variant: Variant 1 (`variant-1-original.md`). Debate evidence: `debate/round-1-advocate-1.md`, `round-1-advocate-2.md`, `round-2-advocate-1.md`, `round-2-advocate-2.md`, `invariant-probe.md` (INV-nnn ids below).
- Output: one merged card, `../merged-card.md` (that is `.../adversarial/merged-card.md`, one level above this folder), plus `merge-log.md` here. Every claim and citation in the merged card must be copied from the variants or from `invariant-probe.md`; the executor adds no new claim, no new citation and no new grade.
- Approval: auto-approved (non-interactive).

## Planned changes (apply in this order)

| # | Change | Source and target | Integration | Rationale (debate evidence) | Risk |
|---|---|---|---|---|---|
| 1 | Replace the verdict with `FAIL`, one line: one Blocking finding (Task 7 has no "no id left, no read" step). Remove the sentence "No Blocking finding: ..." | Variant 2 `## Verdict` | replace | Round 2: both advocates agree on FAIL; invariant probe summary confirms it converged on evidence | Low |
| 2 | Rewrite Variant 2 F1 (Task 7) as finding **F1**, grade `Blocking (Decision)`, label `HIGH`. Keep its Location and Evidence lines. Replace "Nothing named rests on it, so it is Medium, not Blocking" by the reason both advocates reached: correcting the text changes Task 7's required behaviour, and the plan names the outcome that depends on it (the unchanged-tests gate at plan line 25 and the text-only save test kept at plan line 84); a gate that detects a defect does not lower its grade. Replace its Recommended fix by the INV-001 wording: after the all-zero skip and de-duplication, read nothing and return None when no id remains (as `_object_hit` does at 2957-2958); key it on the id set left, not on the binary path list; add a control test "a staged new binary only is saved" (old id all zeros). Add Variant 1 F2's evidence (`scripts/worktree_cleanup.py:533-549`, `:603-606`, `test_archive.py:1841-1849`) | Variant 2 F1, Variant 1 F2, INV-001 | replace plus append | C-001, X-002 resolved to Variant 1's grade in Round 2 (advocate 2 conceded); INV-001 | Low |
| 3 | Add Variant 1 F1 as finding **F2**, grade `Medium`, label `MEDIUM` (both advocates reached Medium in Round 2). Keep Variant 1's evidence (plan:79, MR:94-98). State: the required probe "126 labels before `.test`" is a 256-character name (126 one-character labels, 126 dots, `test`), so the promised comment "names beyond the DNS limit are not exempt" and the phrase "253 characters, 126 labels before the last one" are false; no probe result or required behaviour changes, so it is not Blocking. Add INV-005: the largest DNS-valid label counts are 124 before `.test`, 123 before `.example` or `.invalid`, 122 before `.localhost`, 121 before `example.com`; no security effect. Recommended fix: correct the phrase and the comment to say the bound is a cap, not an exact DNS check, or choose the repeat count from the DNS limit; verify by checking each probe's full host length. Drop Variant 1's proposal to add a total-length check (withdrawn in Round 2) | Variant 1 F1, INV-005 | insert | C-002 resolved to Medium (advocate 1 withdrew Blocking) | Low |
| 4 | Keep Variant 2 F2 (Task 2 packed fixture without a skip clause) as finding **F3**, grade `Medium`, label `LOW` kept as printed. Extend it with INV-010: Task 3's index-only fixture also depends on unverified git behaviour (`rev-list --indexed-objects` naming) and also has no skip clause. Recommended fix: add the skip-with-recorded-reason bullet to Task 2 and Task 3 acceptance, mirroring plan:138 | Variant 2 F2, INV-010 | append | C-003; INV-010 | Low |
| 5 | Add INV-013 as finding **F4**, grade `Medium` (follow-up, not a defect of the plan; an unverified safety claim stays open for verification), label `HIGH`, Tag `Grounded` for the code lines and `[INFERRED]` for the git split behaviour. State that it is pre-existing, outside the plan's scope (Task 6 keeps `_new_blob_ids` unchanged by design) and unconfirmed against real git. Recommended fix: one real-git check, then a follow-up issue; not part of this plan | `invariant-probe.md` INV-013 | insert | Round 2.5 probe, missed by both reviewers | Low |
| 6 | Keep Variant 2 F3 and F4 as findings **F5** (notes-and-output rule) and **F6** (requirement-id traceability), grade `Note` | Variant 2 F3, F4 | keep, renumber | C-004, C-005 | Low |
| 7 | Add three Notes from the probe: **F7** INV-006 (Task 2's "ten cases of MR section 7" omit the name-holding-`/` unreadable condition), **F8** INV-004 (the claim that the runner accepts `ls-files -z --cached` only in a registered nested folder is wider than the mechanism; the generic shape accepts other flag orders; a read only), **F9** residuals INV-002 (Task 7 newly reads the HEAD blob of `big.dat`, bytes never URL-scanned, deterministic, unverified) and INV-009 (a `\r` or escape byte in a tree or index name reaches a printed reason, same precedent as existing reasons). Grade `Note`, label `LOW`, copy evidence from the probe rows | `invariant-probe.md` | insert | Round 2.5 | Low |
| 8 | Keep Variant 2's `## Coverage adjudication` (all 18 rows) and its "What I checked and found correct" list unchanged; in the INF-063 row (INF-063 is the "rules every test follows" row) point to F5; in the INF-071 row point to F3. Add Variant 1's five adjudications only where they agree (they do) | Variant 2 | keep | S-002, C-006 | Low |
| 9 | Drop Variant 2's self-reported confidence and calibrated-confidence trailer; add one line `merged_from: reviewer-1 (haiku, analyzer, C 0.79), reviewer-2 (opus, qa, C 0.87); judge class sonnet`. Keep the header lines `persona:`, `model_class:` replaced by `persona: merged (analyzer + qa)` and `model_class: haiku + opus` | Variant 2 header | replace | | Low |

## Changes NOT being made
- Variant 1's recommendation to replace the 126-label probe and add a total-length check in the pattern: withdrawn by its own advocate in Round 2 (no check rests on the false length statement).
- Variant 1's coverage adjudication (5 rows): subsumed by Variant 2's 18 rows, which agree with it.
- Variant 2's `PASS` verdict and its sentence "Nothing named rests on it": wrong after Round 2.
- Self-reported confidences: replaced by the calibrated values.

## Risk summary
Every change is a text edit of one card; rollback is restoring `variant-2-original.md`.

## Review status
Auto-approved.
