# Merge Log

- Base: Variant 2 (`/home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/reflect/pre-design-20261204055304/adversarial/adversarial/variant-2-original.md`)
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/reflect/pre-design-20261204055304/adversarial/adversarial/refactor-plan.md`
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/reflect/pre-design-20261204055304/adversarial/merged-verdict.md`
- Merge date: 2026-12-04

## Change log

| # | Change | Status | Section touched | Source | Notes |
|---|---|---|---|---|---|
| 1 | Add the seven-item adherence mapping | Applied | new "## Coverage of the source items", after "## Findings" | variant-1-original.md:23, :27 | Copied the "Spec units audited" line (:23) and the "Grounded:" mapping paragraph (:27). Also copied its evidence line (variant-1-original.md:29) so the "Grounded:" label has the citation behind it; this is one line outside the planned :23-27 range. Line :24 ("Fully adherent: 7") and :25 were not carried, as the debate said. |
| 2 | Add the static-review scope statement | Applied | end of the card, before `reviewer_model_self_report` (after "## Notes") | variant-1-original.md:36 | Text copied exactly; bullet marker dropped because it now stands as a paragraph. |
| 3 | Add the `_REPO` check as a sound item | Applied | "What I checked and found sound", Task 8 bullet | variant-1-original.md:34 | Only the first sentence of :34 was appended ("The invalid repository value ... does not satisfy the repository pattern."). The second sentence (unknown-level exception remains tested) was not in the plan and was left out. |
| 4 | Add finding N1 as Blocking (Decision) | Applied | "## Findings" table, row after F1 | debate-transcript.md Round 2 (Variant 2 advocate); invariant-probe.md INV-001 | Claim text is the plan's Change 4 content. INV-001 folded into the fix (each pinned phrase once, no overclaim words, say so in Task 4). |
| 5 | Add finding N2 as Medium | Applied | "## Findings" table, row after F2 | debate-transcript.md Round 2 (Variant 2 advocate) | Claim text is the plan's Change 5 content; citation paths kept as the plan wrote them (`tests/issue_pipeline/test_handoff_cli.py:395-400`; the debate transcript writes `test_handoff_cli.py:395-400`). |
| 6 | Move F4 to F7 out of the plan findings | Applied | removed from the table; now a list "Orchestrator notes on the coverage matrix" under new "## Notes" | debate consensus C-004 | Claim and evidence text kept as in the base; ids F4 to F7 kept so references still resolve. |
| 7 | Regrade and renumber | Applied | verdict paragraph and "## Findings" table | debate-transcript.md Round 2 | Verdict reads `Verdict: FAIL` and names F1 and N1. F3 Medium to Note; F8 and F9 are Note (already Note in the base); F2 and N2 Medium; INV-002 and INV-003 added as Note; INV-001 is part of N1. Existing ids were kept rather than renumbered, because the debate and plan refer to F1 to F9 by id; new ids are N1, N2, INV-002 and INV-003. |

No change was skipped or failed.

## Evidence labelling

- Base findings (F1, F2, F3, F8, F9) keep their original "Grounded:" evidence lines unchanged.
- N1, N2, INV-002 and INV-003 are labelled "Cited in <source file>" and not "Grounded", because their citations come from the debate transcript or the invariant probe and were not re-read by the merge.
- The "Coverage of the source items" section keeps variant-1's "Grounded:" label with its own evidence line (variant-1-original.md:27 and :29).

## Post-merge validation

### Heading hierarchy

Pass. One level-1 heading (the card title), then four level-2 headings: Findings, Coverage of the source items, What I checked and found sound, Notes. No level is skipped.

### Findings by grade (rows in the Findings table)

| Grade | Count | Ids |
|---|---|---|
| Blocking | 2 | F1, N1 |
| Medium | 2 | F2, N2 |
| Note | 5 | F3, F8, F9, INV-002, INV-003 |

Total 9. F4 to F7 are now orchestrator notes and are not counted.

### Contradiction re-scan

No new contradiction found. Points checked:

- The verdict paragraph no longer says "most of the findings are gaps in the coverage matrix", which would have been false after Change 6; it now points to the Notes section. This wording change follows from Changes 6 and 7.
- N1 (Task 4 text) and the sound-list entry for Tasks 5, 6 and 7 (target text exists as quoted at `claim.md:106`) say different things: one is about the text existing, the other about a duplicated pinned phrase. They do not conflict.
- F1 and N1 are both on Task 4's acceptance (plan:69-70) and give different causes and fixes; both stand.
- The Variant 1 statement "no implementation or runtime PASS is claimed" agrees with the FAIL verdict. The PASS verdict, "Fully adherent: 7" and "independently checked" were not carried.
- Note for the reader, not a contradiction: F2 ("add `issue-dir-mismatch` to the list, or drop the list") and N2 ("drop the unknown level from that sentence") both edit the same Task 8 comment sentence (plan:100). Apply them together.
- The calibration block (C 0.88) is the base card's own and was not recalculated for the merged card; it is marked as such in a comment.
- Provenance: a header comment names Variant 2 as base and 2026-12-04; each section and each table row carries a `<!-- Source: ... -->` comment (row comments sit inside the evidence cell so the table still renders).
