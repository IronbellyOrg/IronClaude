# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (`variant-1-original.md`, reviewer 1, persona analyzer)
- Incorporating strengths from: Variant 2 (`variant-2-original.md`, reviewer 2, persona qa), the debate (`debate-transcript.md`) and the invariant probe (`invariant-probe.md`)
- Planned changes: 8
- Risk level: Low (overall). Every change adds evidence, a correction or a condition; no finding of the base is removed.
- Finding ids in the merged card: base F1 to F7 keep their ids; the finding taken from Variant 2 becomes F8.

## Planned Changes

### Change 1: Add Variant 2's citations and correction to F4 (from Variant 2)
- **Source**: Variant 2, finding 1 (lines 13 and 25)
- **Target**: Base, F4 prose and F4 row of the findings block (append)
- **Rationale**: C-001, winner Variant 1 at 95%, with Variant 2's citations and "Tasks 3 to 9" added by agreement of both advocates (round 1 tables). INV-006 (ADDRESSED) confirms the range covers all 15 other pointer files.
- **Integration point**: Add to the F4 block row the citations plan 195-198 and `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md` 1-8 (role spec). Add to the prose: "Correction: change the permitted range at plan line 71 to Tasks 3 to 9." Add `merged_from: ["reviewer-1:F4", "reviewer-2:F1"]` information in the prose (a line "Sources: reviewer-1 F4, reviewer-2 F1").
- **Concrete anchors preserved**: REQ-1418007; plan lines 71, 43, 195-198; `WORKER-CONTRACT.md`, `start-worker.md`; "Tasks 3 to 8", "Tasks 3 to 9".
- **Risk**: Low — additive.

### Change 2: Add Variant 2's citation and correction to F5, with the word-limit condition (from Variant 2 and INV-001)
- **Source**: Variant 2, finding 2 (lines 15 and 26); invariant probe INV-001
- **Target**: Base, F5 prose and F5 row of the findings block (append)
- **Rationale**: C-002, winner Variant 2 at 92%; Variant 1's advocate conceded the missing block citation (round 2, point 4). A-001 was qualified by both advocates and measured by the fault-finder.
- **Integration point**: Add to the F5 block row the citation `src/superclaude/core/HOW-WE-WORK.md` 415 (role spec). Add to the prose: the finding rests first on "several worktrees" and second on "a worktree missing from `orca worktree list`" (round 2, Variant 2, answer c); "Correction: keep both stop cases and trim explanatory wording elsewhere in the section."; and the condition from INV-001: measured with `wc -w`, the section is 499 words, the plan as written lands at 497, keeping "several worktrees" alone gives 499, keeping both cases gives 506, so 6 more words must be trimmed to stay at or under the tested 500. Add "Sources: reviewer-1 F5, reviewer-2 F2".
- **Concrete anchors preserved**: REQ-1418001; plan lines 67-70; guide line 415; both stop-case quotes; 499, 497, 506, 500.
- **Risk**: Low — additive.

### Change 3: Add Variant 2's finding 3 as F8 at grade medium (from Variant 2)
- **Source**: Variant 2, finding 3 (lines 17 and 27)
- **Target**: Base, new finding F8 after F7, and a new block row (insert)
- **Rationale**: U-007, keep at medium by agreement after round 2 (Variant 1's advocate moved from minor to medium). Ground: `source.md:34` is a row of an effort estimate, not one of the acceptance criteria at `source.md:77-84`; CI runs lint and formatting (`.github/workflows/test.yml:235-241`); the final whole-diff review stays uncarried.
- **Integration point**: Prose heading "**F8 (medium): final checks named by the source have no task.**" with the three facts above. Block row: id F8, severity MAJOR, blocking false, category missing-requirement, lens reflect-pre, refs empty, citations `source.md` 34 (role spec) and plan 29 and 202-208 (role plan). The citation of the reviewer brief (lines 460-476, role plan) is not carried: it was flagged `missing-file` by the citation pre-check and both advocates named it a wrong-role citation.
- **Concrete anchors preserved**: `source.md:34`; plan lines 29, 202-208.
- **Risk**: Low — additive.

### Change 4: Correct the byte figures of F3 and add its budget condition (from the debate and INV-003)
- **Source**: Round 1 concession of Variant 1's advocate; round 2 of both advocates; invariant probe INV-003
- **Target**: Base, F3 prose and the F3 claim in the block (replace the estimated numbers)
- **Rationale**: U-003 keep, blocking; both advocates agree the number is 61 and the remedy is separate from F2 (S-003, 95%).
- **Integration point**: Replace "at least 18773 and under 18786 bytes, so there is room for 73 bytes at most" with the measured "18785 bytes, so there is room for 61 bytes". Replace "The new sentence for line 155 alone is about 115 bytes, before counting the longer line 128" with "The planned change to line 128 alone adds about 70 bytes net (30 removed, 29 and 71 added), so the limit is exceeded even when the line 155 edit is dropped". In the block claim replace "within 73 bytes" by "61 bytes under". Add the condition from INV-003: the correction needs a byte budget (net growth of lines 128 plus 132 at most 61, which means no pointer on line 128) and `tests/core/test_project_claude_md_absolute_rules.py` added to Task 3's check.
- **Concrete anchors preserved**: REQ-1418002; 18846; plan line 83; lines 128, 132, 155.
- **Risk**: Medium — modifies numbers of the base; the new numbers were measured twice (advocate and orchestrator: 18785 bytes; lines 128, 132, 155 are 142, 73, 534 bytes without the line end).

### Change 5: Relabel the ground of F2 and F3 and add the residue of F2's remedy (from the debate and INV-002)
- **Source**: Round 1 critique by Variant 2's advocate; round 2 concession of Variant 1's advocate (point 3); invariant probe INV-002
- **Target**: Base, F2 and F3 prose and block rows (modify)
- **Rationale**: U-002 and U-003 keep, blocking, "relabel category": no check that Task 3 itself names fails (plan line 90); the ground is a lost rule (the owner approval of the locked section, the size limit) and plan line 22.
- **Integration point**: In the block rows of F2 and F3 change category `unpassable-check` to `contradiction` (the plan contradicts a locked rule of the repository; the block's category list has no separate value for a lost rule) and say in the prose of each: "Ground: a locked rule is broken, not a check Task 3 names; the failure appears in the full test run." Add to F2 the residue from INV-002: once the line 155 edit is dropped, `CLAUDE.md:155` still says "Two exceptions, as in the guide" while the guide draft (plan line 65) adds a list headed "Exceptions:"; either the guide draft avoids calling the new items exceptions, or line 155 needs the owner approval.
- **Concrete anchors preserved**: REQ-1418002; plan lines 83, 90, 22, 65; `CLAUDE.md:139`, `CLAUDE.md:155`; issue 769.
- **Risk**: Medium — modifies an existing label; grade unchanged.

### Change 6: Add the remedy condition to F1 (from INV-004)
- **Source**: Invariant probe INV-004
- **Target**: Base, F1 prose (append)
- **Rationale**: U-001 keep, blocking. The consensus named no remedy; the fault-finder showed dropping the edit is closed by `source.md:80` (REQ-1418004).
- **Integration point**: Append: "Correction: Task 7 refreshes the pinned digest at `tests/skills/test_issue_protocol.py:2840` with a comment naming the previous digest (precedent at lines 2821-2839), adds that test file to its edits, and plan lines 22 and 161 state this one exception. Condition: the new sentence stays outside the `stage.md` clause of the template."
- **Concrete anchors preserved**: REQ-1418004; plan lines 155-161, 22; test lines 2816-2841, 2886-2893.
- **Risk**: Low — additive.

### Change 7: Add Variant 2's coverage statement (from Variant 2)
- **Source**: Variant 2, line 19
- **Target**: Base, after "What I checked" (insert)
- **Rationale**: U-008 keep as a note.
- **Integration point**: One sentence: all eight numbered requirements have task mappings; the two inferred requirements marked unmatched are covered in substance by the warning, pointer and agreement-test tasks (statement of reviewer 2, not rechecked in the debate).
- **Risk**: Low — additive.

### Change 8: Update the header and verdict lines to the merged result
- **Source**: Scoring matrix of `debate-transcript.md`
- **Target**: Base, header fields and verdict line (replace)
- **Rationale**: C-003, winner Variant 1 at 95%; the merged set is five blocking, one medium, two minor.
- **Integration point**: Header: replace the three fields with `merged_from: reviewer-1 (analyzer, claude-sonnet-5-6), reviewer-2 (qa, pinned claude-haiku-5-5, observed gpt-6.1-sol)`. Remove the two lines that concern only reviewer 1's own session (the sentence about the blocked message tool at base line 5 and the last line `reviewer_model_self_report`). Verdict line: "It has 5 blocking defects, 1 medium and 2 minor ones."
- **Risk**: Low.

## Threshold preservation

| Source variant | Value | Target disposition |
|----------------|-------|--------------------|
| Variant 1 | 18846 bytes (ceiling of `CLAUDE.md`) | preserved-exact |
| Variant 1 | "at least 18773 and under 18786 bytes" | modified-with-rationale: measured 18785 (Change 4) |
| Variant 1 | "73 bytes at most" | modified-with-rationale: measured 61 (Change 4) |
| Variant 1 | "about 115 bytes" (line 155 sentence) | modified-with-rationale: replaced by the measured net of line 128, about 70 (Change 4) |
| Variant 1 | run of 2 to 4 digits (F6, F7) | preserved-exact |
| Variant 1 | 5 blocking, 2 minor | modified-with-rationale: 5 blocking, 1 medium, 2 minor (Changes 3 and 8) |
| Variant 1 and 2 | Tasks 3 to 8 | preserved-exact |
| Variant 2 | Tasks 3 to 9 | preserved-exact (Change 1) |
| Variant 2 | "two blocking defects and one non-blocking coverage gap" | dropped-with-rationale: X-001, conceded in full by Variant 2's advocate |
| Variant 2 | "All eight numbered requirements" | preserved-exact (Change 7) |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|----------------------------|
| S-001 | Variant 2's status table and four-field header | Presentation only; both advocates rated it equal |
| X-001 / C-003 | Variant 2's count of two blocking defects | Three more locks confirmed on disk; conceded in full (round 2, Variant 2, point 1) |
| U-007 (label) | Variant 2's prose label "Medium" against block label MAJOR | Kept as it is in the block (severity MAJOR, blocking false), which the consumer maps to medium; a label of form only |

Omitted anchors of Variant 2:

| Source variant | Anchor type | Anchor | Reason for omission | Evidence from debate |
|----------------|-------------|--------|---------------------|----------------------|
| Variant 2 | citation | reviewer brief `reviewer-2.md:460-476` with role plan | Not a plan file; flagged by the citation pre-check | Round 1, Variant 2 concessions: "cites a reviewer brief under the role plan" |
| Variant 2 | header | `model_observed`, `reviewer_model_self_report` | Carried in the merged header as provenance instead (Change 8) | Round 2, Variant 2, point 3: form only |
| Variant 2 | count | "two blocking defects" | Wrong on disk | X-001, 97% |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | F4 lacks the correction | Remove the appended lines |
| 2 | Low | F5 lacks the word-limit condition | Remove the appended lines |
| 3 | Low | The medium finding is missing | Remove F8 |
| 4 | Medium | F3 carries a wrong number | Revert to base F3 |
| 5 | Medium | F2 and F3 carry the old category | Revert the two rows |
| 6 | Low | F1 has no remedy | Remove the appended lines |
| 7 | Low | Coverage note missing | Remove the sentence |
| 8 | Low | Verdict line shows the old counts | Revert the two lines |

## Review Status
- Auto-approved (default): yes
- User-approved (--interactive): not applicable
- Approved by: auto
- Approval timestamp: 2026-12-26T01:08:00Z
