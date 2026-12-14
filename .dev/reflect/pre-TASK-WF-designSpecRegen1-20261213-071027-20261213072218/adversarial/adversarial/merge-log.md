# Merge log

- Base: variant-1-original.md
- Plan: refactor-plan.md (21 planned changes)
- Output: ../merged-output.md
- Merge date: 2026-12-13

## Per-change log

Each "before" is the base (Variant 1) state. Each "after" is the state in `merged-output.md`. All 21 changes were applied. Line numbers cited in the card were re-read in the files before use (see the last section for the two that differed).

| # | Change | Status | Before | After | Provenance tag |
|---|---|---|---|---|---|
| 1 | Header | Applied | `persona: analyzer`, `model_class: sonnet`, verdict "two blocking findings (F1, F2)" | `persona: merged (analyzer + qa)`, `model_class: merged`, new title, verdict "FAIL, 3 blocking findings, 7 Medium, 8 Notes" | Plan change 1 |
| 2 | What was checked | Applied | Variant 1 list covering F1 to F5 of its own numbering | Merged list: files read, FR1 to FR8 first-review fixes, R1 to R9 and five sequences, Depends-on and `-k` checks, "nothing was run" | Plan change 2; Variant 1 and Variant 2 |
| 3 | What holds | Applied | Variant 1 "Code and test citations" and "Tier 1 leads" | Merged list with line numbers, twin set, G2 refuted, G4 not a defect, INV-015 to INV-019 | Plan change 3; Variant 1 and the probe |
| 4 | F1 Blocking, task 6 CLI tests | Applied | Variant 1 F2, two sentences, no fix | `#### F1 (Blocking)` with 5 evidence bullets, Source, Fix (delete bullets 1 and 2 or restate as red until task 8) | Plan change 4; V1 F2, V2 F1 |
| 5 | F2 Blocking, task 19 pr-notes | Applied | Variant 1 F1, no fix | `#### F2 (Blocking)` with 5 evidence bullets, Source, Fix (delete bullet, correct task 21 range) | Plan change 5; V1 F1, V2 F2, INV-008 |
| 6 | F3 Blocking, task 8 `-k` filter | Applied | Not in Variant 1 | New `#### F3 (Blocking)` with 4 evidence bullets, Source, Fix (select by name or node id) | Plan change 6; Round 2 N-1, INV-001, INV-002 |
| 7 | F4 Medium, REF 83, 90, 91 | Applied | Variant 1 F3 (REF 90 and 91 only, category missing-requirement) | `#### F4 (Medium)` adding the last sentence of line 83, the MR contradiction, S:253 as final, a new pin; category now contradiction | Plan change 7; V1 F3, X-001, INV-007 |
| 8 | F5 Medium, task 21 deps | Applied | Variant 1 F5 | `#### F5 (Medium)` with 3 evidence bullets, Source, Fix (add task 18) | Plan change 8; V1 F5 |
| 9 | F6 Medium, unnamed tests | Applied | Not in Variant 1 | New `#### F6 (Medium)` with 3 evidence bullets, Source, Fix | Plan change 9; INV-001, INV-002 |
| 10 | F7 Medium, R<n> comments | Applied | Not in Variant 1 | New `#### F7 (Medium)` with 3 evidence bullets, Source, Fix | Plan change 10; INV-003 |
| 11 | F8 Medium, block-less copy | Applied | Not in Variant 1 | New `#### F8 (Medium)` with 4 evidence bullets, Source, Fix | Plan change 11; INV-005 |
| 12 | F9 Medium, `supersedes` reader | Applied | Not in Variant 1 | New `#### F9 (Medium)` with 3 evidence bullets, Source, Fix | Plan change 12; INV-004 |
| 13 | F10 Medium, flags.md | Applied | Not in Variant 1 | New `#### F10 (Medium)` with 4 evidence bullets, Source, Fix | Plan change 13; INV-010 |
| 14 | F11 Note, REF 67 | Applied | Variant 1 F4, graded Medium | `#### F11 (Note)` graded down, optional fix | Plan change 14; V1 F4 |
| 15 | F12 Note, "two reports" | Applied | Variant 1 F6 | `#### F12 (Note)` with S:236 named as the second report | Plan change 15; V1 F6 |
| 16 | F13 Note, merge base | Applied | Variant 1 F7 | `#### F13 (Note)` with S:207 and P:21 added | Plan change 16; V1 F7, Tier 1 G3 |
| 17 | F14 Note, coverage inventory | Applied | Variant 2 F3, graded Medium | `#### F14 (Note)`, "Fix: none for the plan" | Plan change 17; V2 F3 |
| 18 | F15 Note, 637-700 | Applied | Not in Variant 1 | New `#### F15 (Note)`, fix "say 637-707" | Plan change 18; INV-009 |
| 19 | F16 Note, reviser line 14 | Applied | Not in Variant 1 | New `#### F16 (Note)` | Plan change 19; INV-011 |
| 20 | F17 Note, S3 beside S2 | Applied | Not in Variant 1 | New `#### F17 (Note)`, fix "record it in pr-notes.md" | Plan change 20; INV-012 |
| 21 | F18 Note, unreadable archive and skips | Applied | Not in Variant 1 | New `#### F18 (Note)` | Plan change 21; INV-013, INV-014 |

The plan's "Changes NOT Being Made" list is carried into the card's "Changes not made" section (8 bullets). It has its own `<!-- Source: -->` tag.

## Post-merge validation

- Heading hierarchy: the card has one `#` title, one `##` ("Merged review"), `###` for "What was checked", "What holds", "Findings" and "Changes not made", and `####` for F1 to F18. The plan asked for the finding headings under a `### Findings` heading, so the three sections that sit beside it were also put at `###`, and a `##` parent was added so no level is skipped. No `## Findings block` section and no fenced `findings-v2` block was written, as instructed; the orchestrator appends it.
- Finding headings: 18 headings of the form `#### F<n> (Blocking|Medium|Note): <title>`, in order F1 to F18: 3 Blocking (F1 to F3), 7 Medium (F4 to F10), 8 Note (F11 to F18). This matches the verdict line.
- Per finding: each has 2 to 6 evidence bullets with a file and line, one `Source:` line and one `Fix:` line (F14 uses "Fix: none for the plan").
- Internal references: the path keys P, S, MR, REF, REM and TEST are defined once under "Merged review" and used only after it. The first-review findings are named FR1 to FR8 in "What was checked" so they do not clash with F1 to F8 of this card. "Changes not made" refers to F1, F2, F4, F11 and F14, and each of them exists with the meaning stated there. F3, F6, F7 and F8 are named in the INV-020 bullet and exist.
- Contradictions: no new contradiction was found. The verdict counts match the headings. The F1 fix (delete task 6 bullets 1 and 2) and the F3 fix (select task 8's tests by name) do not conflict, because F3 keeps the task 2 CLI tests in task 8's list. The F2 fix and the F10 fix both touch the task 21 or `pr-notes.md` disposition list and agree.
- Style: the card has no em dash. Nothing was run and no repo file other than the two outputs was edited.

## Summary

- Planned changes: 21
- Applied: 21
- Failed: 0
- Skipped: 0

## Refactor-plan line numbers corrected

- F3 (change 6): the plan says task 12's text is at "P:185". P:185 is task 12's `Depends on: Task 11` line. The task 12 text that rewrites the pinned sentences is at P:187, so the card cites P:187.
- F15 (change 18): the plan lists four sites for "lines 637-700": P:55, P:60, P:97 and P:148. P:148 does not contain that range (it is task 9's first acceptance bullet). The range appears at P:55, P:60 and P:97 only, so the card cites three sites and says so in its source comment.

Additions that are not corrections, all re-read in the files: F4 also cites P:191 (task 12 acceptance), REF:90 and REF:91 text, and MR:282; F11 also cites MR:282 and the "lines 59-67" scope at P:173; F12 also cites S:236; F13 also cites S:207 and P:21; F17 also cites S:138; F18 also cites P:45, P:58, P:71 and P:82. Each is evidence for a statement the plan already makes.

