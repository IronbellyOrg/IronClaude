# Merge log

## In plain words

Background: this records how the merged review card for the plan of sub-issue 1886 (choosing the past cases of the issue 1670 experiment and saving their file snapshots) was built from the base reviewer card.
What each answer does: No answer needed.
Risks: all 9 planned changes are applied, but one tension between the two recommended fixes M2 and M3 remains (see "Post-merge check"). The git behaviour behind M1 was never run.

## Metadata

- Merge date: 2026-12-25
- Base: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225154726/adversarial/adversarial/variant-1-original.md`
- Other card: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225154726/adversarial/adversarial/variant-2-original.md`
- Plan of changes: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225154726/adversarial/adversarial/refactor-plan.md`
- Also read: `invariant-probe.md` and `debate-transcript.md` in the same folder
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225154726/adversarial/merged-output.md`
- Changes applied: 9 of 9

## Changes

| Change | Status | Place in merged-output.md | Note |
|---|---|---|---|
| 1. Verdict line | Applied | Line "Verdict: FAIL (2 blocking findings: M1, M2)" after "In plain words" | Placed after the plain-words section, which the task puts near the top. |
| 2. Archive completeness proof | Applied | M1 | Claim and evidence are the base F1. Grade changed from the base's "Decision" to "Safety", as the plan orders. The base's listed-id lookup fix is replaced by the probe's walk or checkout. |
| 3. Extra eligibility conditions | Applied | M2 | Narrowed to the second-review and criteria-block conditions. Dispute stated. |
| 4. Starting list never compared | Applied | M3 | Base F2 and second card F1 merged. |
| 5. Census test too weak | Applied | M4 | Claim unchanged. |
| 6. Ruling text match | Applied | M5 | Raised from MINOR to Medium and widened. |
| 7. Archive hash record rewritten | Applied | M6 | New, from INV-002. |
| 8. Second copy never compared | Applied | M7 | New, from INV-012. |
| 9. Notes and kept text | Applied | M8, "Notes", "Checked and found sound", "Not checked" | |

## Readings the plan does not spell out

1. The plan says "The base's Medium grade for the extra eligibility conditions is not kept". The base card gave no grade: it rejected the point (its T1-F4). The Medium grade came from the base card's advocate. M2 says both things.
2. The plan says to keep the base's rejections, including "the three others", which counts T1-F4. Keeping that rejection as written would contradict M2, so it is listed and marked as not kept. The other four rejections are kept.
3. The base card has no section headed "not checked". The "Not checked" section holds its three statements of what was not run or not recounted.
4. The base card's coverage list is kept, labelled as written before M2 was added, with F1 renumbered to M1 and F2 to M3. It does not mention M2 because the base card did not. The base card's opening summary, its note that sending the card was blocked, its model self-report and its calibration scores are not carried over.
5. The base card's T1-F1 and T1-F7 lines only pointed to its F2 and F1. They are covered by M3 and M1 and are not repeated.
6. M4 and M8 have no separate recommended change in the sources. Both say so and only restate the gap.
7. The sources give no category or requirement ids for M6 and M7. Their rows use category "other" and an empty "refs" list. M2's category "contradiction" comes from the second card. M3 combines the requirement ids of both source findings.
8. The findings block keeps the base's repository-relative paths, to keep its field layout. The finding text uses absolute paths. The only quotes in the block are the two the base row had.
9. M3's claim drops the base's words "nothing would report it", because the base card's advocate conceded in Round 1 that the save step does name a missing snapshot.
10. M5 uses the plan's wording "on a ruling line". The probe's narrower form is a `T<id>: Ruling:` line.
11. Line numbers were copied from the sources. They were not re-checked against the plan, specification or scripts.

## Post-merge check

- Internal references: M1 to M8 each exist once in the text and once in the findings block. Every "see M" reference points to an existing finding. The verdict line names M1 and M2, the only two rows with blocking true.
- No finding outside the plan: M1 to M8 map to changes 2 to 9. No other finding was added.
- Contradiction scan: one tension, not resolved here because it would need a decision the plan does not make. M2 says the selection function keeps only the specification's conditions, so that the extra conditions no longer change which cases are drawn. M3 says `prepare` also leaves out an eligible case that is not on the starting list. The list was built with the extra conditions (census script lines 114-115), so a case that M2 newly admits would be named and then left out by M3. Both fixes can be implemented together (the debate says both advocates accept the repair), but the plan repair should know that M3's step keeps the old restriction in effect for cases not on the list, and that M2's "replaced by the next reserve" would only apply to listed cases.
- No other contradiction between findings was found.
