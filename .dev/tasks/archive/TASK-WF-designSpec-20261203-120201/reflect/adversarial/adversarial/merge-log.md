# Merge Log (Step 5)

## Metadata

- Base variant: Variant 2 (`variant-2-original.md`, Reviewer 2, qa persona, opus class)
- Incorporated: Variant 1 (`variant-1-original.md`), debate Round 2 outcomes, Round 2.5 probe findings INV-001 to INV-011
- Executor: merge-executor (Step 5)
- Output: `.dev/tasks/to-do/TASK-WF-designSpec-20261203-120201/reflect/adversarial/merged-output.md`
- Changes applied: 11 of 11 (see entries below)
- Timestamp: 2026-12-03T12:31:08Z
- Line checks: plan and design lines copied into the merged file were re-read in `TASK-WF-designSpec-20261203-120201.md` (244 lines) and `source.md` (260 lines). Code line numbers (`probes.py`, `report.py`, `view.py`, `collector.py`, `export.py`, tests) are copied from the cards and were not re-read.

## Changes

| # | Status | Result in merged-output.md | Notes |
|---|---|---|---|
| 1 | applied | M-01 Blocking: R1-1 merged with the Q3 half of R2-F6; line 116 claim called false; INV-001 downstream condition (Tasks 10 to 16, mainly 12, 13, 16, need the Q3 gate or a fallback) | Grade Blocking as the plan states |
| 2 | applied | R2-F6 narrowed: Q3 half is in M-01; Q4 half is Note M-21 (plan line 26 wording) | |
| 3 | applied | M-06 Blocking (Missing): branch header is the whole header, `probes.py:608-649` | Card tags the claim [INFERRED from the parser]; the plan says the orchestrator and both advocates verified it, so no tag is kept |
| 4 | applied | M-07 Blocking (Decision): null limited to worktree-dependent facts (path, branch, origin, issue link) | Design 92-107 and 122 cited as the card cites them; not re-read |
| 5 | applied | M-08 Blocking (Missing): reader compatibility test; names the wrongly cited `tests/sweep/test_asks.py` | |
| 6 | applied | M-02 (R2-F1 plus R2-F3) and M-03 (R2-F2), M-04 (R2-F4), M-05 (R2-F5) all Blocking; INV-003 and INV-004 added to M-02 | R2-F3 was folded into M-02 with F1 because both are age, stale and note rules, as the task statement lists the "age/skew/stale/note rules" as one Blocking finding |
| 7 | applied | M-09 Blocking (Missing): Q7 gate on Tasks 13 and 14; M-10 Medium: unrecorded owner answers with the INV-011 rule; the "Q7 half weak" argument removed | Plan change 7 lists plan lines 24, 28, 116, 198 for the owner answers; line 116 is the `to_json` task text, not an owner answer, so M-10 cites 24, 28, 87, 143, 198 (87 and 143 are the "option (a)" gates INV-011 relies on) |
| 8 | applied | M-11 Medium: Task 16 depends on Task 14 only, with the INV-002 reason (plan lines 28, 213, 217) | |
| 9 | applied | R2-F9 Note (M-22); F10 (M-12), F11 (M-13), F12 (M-14), F13 (M-15), F16 (M-16) Medium; F14 (M-23) and F15 (M-24) Note | |
| 10 | applied | M-17 (INV-005), M-18 (INV-006), M-19 (INV-007), M-20 (INV-008), all Medium | Plan change 10 names INV-006 twice in its list; one finding was written for it |
| 11 | applied | M-25 (INV-009) and M-26 (INV-010), both Note | See validation note on Tasks 9 and 14 |

"Changes NOT Being Made" from the plan were honoured: no Q4 Blocking finding for Tasks 11, 13, 16 (C-011); the unrecorded owner answers stay Medium (C-010 first half); the reviewer's "MEDIUM" table label is not carried; INV-001 is not a separate finding.

## Post-merge validation

- Heading hierarchy: one H1 (after the provenance comments), `## Merged findings`, `### Blocking`, `### Medium`, `### Note`, with every finding at `####`; then `## Checked and found correct` and `## Not checked`. No level skipped.
- Finding ids: M-01 to M-26, 26 headings, checked with `sort | uniq -d`: no duplicates. Every finding has exactly one `<!-- Source: ... -->` tag (26 tags).
- Counts in merged-output.md: Blocking 9 (M-01 to M-09), Medium 11 (M-10 to M-20), Note 6 (M-21 to M-26). The count line in the file matches a `grep -c` of the grade lines.
- Order: Blocking first, then Medium, then Note, as required.
- Contradiction re-scan: no finding contradicts another. Two points to know, neither changed by the executor:
  - Dependencies: M-05 (Task 12 depends on Task 13) and M-11 (Task 16 depends on Task 14 only) leave the chains 11, 13, 12 and 13, 14, 16 acyclic; M-25 records the numbering problem.
  - INV-010 and plan change 11 say Tasks 9 and 14 were unread by both cards. Card 1 lists Task 9 as checked, and card 2 raises R2-F7 and R2-F10 on Task 14 without listing it as checked. The merged file states the probe's position and notes both cards' actual coverage in `## Not checked`, rather than repeating "unread by both" as a flat fact.
- Checked-correct list: union with duplicates removed (the two "no new command / no Orca command or write path" statements were combined).

## Summary

planned 11, applied 11, skipped 0
