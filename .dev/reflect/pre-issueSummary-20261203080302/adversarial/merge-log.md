# Merge Log

## Metadata
- Base: Variant 3 (reviewer-3, opus:refactorer), adversarial/variant-3-original.md
- Executor: merge-executor (Step 5 of /sc:adversarial)
- Plan: adversarial/refactor-plan.md (14 planned changes; binding)
- Output: /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/reflect/pre-issueSummary-20261203080302/merged-review-card.md
- Changes applied: 14 of 14
- Status: COMPLETE, post-merge validation PASS
- Timestamp: 2026-12-03

## Changes Applied

| # | Change | Status | Provenance tag used | Before | After |
|---|---|---|---|---|---|
| 1 | Earlier blockers | applied | `Change 1 (debate-transcript.md Round 2 tally; the three cards' "Earlier blockers" sections; ...)` | Base V3: M1 to M6 all "resolved" | M1 OPEN (counted through F1), M2-M6 resolved, each with the plan's evidence and residual finding ids |
| 2 | F1 = M1 open | applied | `Change 2 (V3-F1 kept from base, evidence verbatim; counted as M1)` | V3-F1 Blocking, consequence labelled "Blocking (Decision)" | F1 Blocking, reason (b) with (a) also; R3-F1 evidence verbatim; debate evidence plan:64,67, source.md:35, earlier card M1 text; fault-finder INV-003 |
| 3 | F2 | applied | `Change 3 (V2-F2 inserted; claim, consequence and evidence verbatim)` | not in base | F2 Blocking, reason (a); V2-F2 claim, consequence, evidence verbatim; debate harness.py:550-571 etc.; fault-finder INV-004 |
| 4 | F3 | applied | `Change 4 (V2-F1, V1-F2 and V3-F3 merged; base V3-F3 modified; ...)` | V3-F3 Medium with "d + tick wait + automation delay" and "600 s delivery limit bounds it" | F3 Medium with w + U + e + 120 < 540; all three cards' evidence verbatim; correction to V3-F3 under "debate:" |
| 5 | F4 | applied | `Change 5 (V3-F2 kept from base, evidence verbatim; regraded Blocking to Medium; ...)` | V3-F2 Blocking (Safety) | F4 Medium, reason "not (c)"; transcripts survive; fault-finder INV-008 |
| 6 | F5 | applied | `Change 6 (V1-F1 and V3-F10 merged; base V3-F10 upgraded Note to Medium)` | V3-F10 Note | F5 Medium; R1-F1 and R3-F10 evidence verbatim; asks.py:85 note; R3 dissent recorded |
| 7 | F6 | applied | `Change 7 (V1-F3 and V3-F6 merged; fault-finder INV-011)` | V3-F6 Medium | F6 Medium; both cards' evidence verbatim; INV-011 |
| 8 | F7 | applied | `Change 8 (V3-F4 kept from base, evidence verbatim; fault-finder INV-005)` | V3-F4 Medium | F7 Medium; debate on source.md:44 forced start boundary; INV-005 extra misses |
| 9 | F8 | applied | `Change 9 (V3-F5 kept from base, evidence verbatim)` | V3-F5 Medium | F8 Medium (weak); R1/R2 moved up in Round 2 |
| 10 | F9 | applied | `Change 10 (V3-F7 and V1-F5 merged; base V3-F7 downgraded Medium to Note)` | V3-F7 Medium | F9 Note; R3-F7 and R1-F5 evidence verbatim; stub feasibility (test_terminal_asks_real.py:108-110) |
| 11 | F10, F11, F12 | applied | `Change 11 (V1-F4 inserted ...)`, `Change 11 (V3-F8 kept ...)`, `Change 11 (V3-F9 kept ...)` | V1-F4 not in base; V3-F8, V3-F9 Notes | F10, F11, F12 Notes, evidence verbatim |
| 12 | F13, F14, F15 | applied | `Change 12 (fault-finder INV-006/INV-007/INV-010, verified by the orchestrator; invariant-probe.md)` | not in base | Three Medium findings marked "raised by: fault-finder (fault-finder-raised; verified by the orchestrator)"; invariant-probe evidence and orchestrator check copied verbatim |
| 13 | Checked and found sound | applied | `Change 13 (union of the three cards' sound lists, refuted items removed; plus ...)` | V3 sound list only | Union of V1, V2, V3 lists plus INV-002, INV-003, INV-008, INV-012, A-001, A-002; R1's "Task 2 boundary rule" removed (callers kept) |
| 14 | Rejected, Unresolved, Grade changes, Counts | applied | `Change 14 (...)` (three tags, one per section) | not in base | Nine rejected items; "None" plus F5 dissent; five grade changes and two earlier-blocker status changes; `Counts: Blocking 2 / Medium 9 / Note 4` |

### Execution notes (no strategic change)
- The base card's earlier-blocker and finding ids were renumbered to the plan's F1-F15. Card-local references in the sound list (V3 "F1", "F3"; V1 "F3") were mapped to merged ids (F1, F3, F6).
- Change 1, M6: the plan cites harness.py:526-530; the base card cited harness.py:527-530. The plan's citation was used, as Change 1 is the source for that section.
- Change 3: V2-F2's claim begins with its own label "Blocking (Missing)". It was copied verbatim as the plan requires; the settled reason (a) is stated after "debate:" and in the final grade.
- Change 5: V3-F2's consequence label "Blocking (Safety, loses paid-run evidence)" was not carried into F4's consequence, because Change 14 rejects that reason; the remedy text was kept. V3-F2's claim phrase "loses the paid evidence behind an OPEN BLOCKER row and the per-attempt totals" was narrowed to what is overwritten, in line with Change 5's debate evidence.
- Change 13: the plan labels INV-003 "timestamps comparable". INV-003 in invariant-probe.md is about the ledger row and `delivered_at`; it was entered with its actual content, and timestamp comparability is entered under A-002.
- Change 13: the plan removes "R2's Task 2 boundary rule sound". R2's card has no such sound-list item, so nothing was removed from R2's list; R2's own refuted "Task 2 checked sound" is listed under Rejected (item 6) per Change 14.
- Claim and consequence fields were rewritten as complete sentences, except F2's, which the plan requires verbatim. All "evidence:" text before "debate:" is copied character for character from the raising cards (or from invariant-probe.md for F13-F15).

## Post-Merge Validation

### Structural integrity
- Heading levels: one H1 (`# Merged plan-review card`), then H2 sections in the required order: Earlier blockers, Findings, Checked and found sound, Rejected findings, Unresolved disagreements, Debate grade changes. No H3 or deeper. PASS.
- Provenance header: three comment lines (produced by /sc:adversarial; Base: Variant 3 (opus:refactorer); Merge date: 2026-12-03). PASS.
- Source tags: 21 `<!-- Source: ... -->` tags: header 1, Earlier blockers 1, findings 15 (one before each), Checked and found sound 1, Rejected 1, Unresolved 1, Grade changes 1. PASS.
- Finding order: F1, F2, F3, ..., F15, each on one line with id, grade, where, spec, claim, consequence, evidence, raised by and final grade. PASS.
- Final line is exactly `Counts: Blocking 2 / Medium 9 / Note 4`. PASS.

### Internal references
- Earlier blockers reference F1, F3, F4, F5, F6, F8, F11, F12, F13, F15: all exist. PASS.
- Rejected findings reference F1, F3, F4, F5, F7: all exist. PASS.
- Debate grade changes reference F3, F4, F5, F9: all exist. PASS.
- Checked and found sound references F1, F3, F6, F7: all exist. PASS.

### Counts check (counted from the `grade:` field of each entry)
- Blocking: F1, F2 = 2.
- Medium: F3, F4, F5, F6, F7, F8, F13, F14, F15 = 9.
- Note: F9, F10, F11, F12 = 4.
- Each entry's "final grade" equals its "grade" (F8's final grade reads "Medium (weak)"). Matches the Counts line. PASS.

### Contradiction re-scan
- M1 is OPEN in Earlier blockers and counted once, through F1; F1 says it is counted as M1, not as a new finding. Consistent.
- M2 is resolved and F3 is Medium; Rejected item 2 rejects V2's "M2 open" and Blocking. Consistent.
- F4 Medium and Rejected item 3 (V3-F2's Safety reason) agree.
- F5 Medium, the Unresolved dissent (R3 Blocking at about 60 percent) and Rejected item 7 agree.
- F7 Medium and the sound list ("Task 2 callers sound; the boundary rule itself is not") agree; R1's "Task 2 boundary rule sound" is not in the sound list.
- F2's verbatim claim carries the card label "Blocking (Missing)" while its final reason is (a); the debate field states that the label was settled as (a). Recorded, not a contradiction in grade.
- No contradiction found.

## Summary
- Planned: 14
- Applied: 14
- Failed: 0
- Skipped: 0
- Validation failures: none

## Orchestrator post-merge correction (2026-12-03)
- Rejected findings item 6 and F7's "raised by" field claimed that R2's card had judged Task 2 sound. R2's card contains no such entry, so the orchestrator reworded both. R1's card lists the Task 2 boundary rule as checked sound. R2's card raises no Task 2 defect, and R2's advocate conceded the omission in Round 1. No grade or count changed.
- In diff-analysis.md, row C-004, R2's column was corrected in the same way.
