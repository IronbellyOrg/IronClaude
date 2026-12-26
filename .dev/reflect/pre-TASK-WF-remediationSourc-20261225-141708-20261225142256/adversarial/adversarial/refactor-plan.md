# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (`variant-1-original.md`, the analyzer card)
- Incorporating strengths from: Variant 2 (`variant-2-original.md`, the qa card), the debate (`debate-transcript.md`) and the invariant probe (`invariant-probe.md`)
- Planned changes: 8
- Risk level: Low (overall): the merged file is a review card; every change adds or narrows text and none removes a confirmed finding
- Merged output: `../merged-review.md` (one folder above this one)

Finding ids in the merged card: M1 to M5 and N1, in this order. M1 = base F1, M2 = base F2, M3 = Variant 2 finding 2 (regraded), M4 = base F3, M5 = base F4, N1 = probe item INV-010.

## Planned Changes

### Change 1: Use Variant 2's repair wording for the fail-first finding (from Variant 2)
- **Source**: Variant 2, finding 1 ("Separate newly failing rows from rows that already pass") and its test citation `tests/hooks/test_launch_level_guard_worker.py:90-106`
- **Target**: Base, F1 (replace the "Fix:" line; widen the test citation from 93-96 to 90-106)
- **Rationale**: Round 2, C-001, confidence 95%: the Variant 1 advocate conceded that its own repair rests on an unverified claim about the other lists
- **Integration point**: M1 keeps the base's mechanism (the leading push) and grade Blocking (Decision); its repair reads: split the swapped rows into rows that newly fail and rows that already pass before and after; the swapped timing rows belong to the second group
- **Risk**: Low — wording only

### Change 2: Link the two blockers and state the size condition per name form (from the debate and the probe)
- **Source**: A-001 (both advocates: QUALIFY), INV-001, INV-002, INV-005
- **Target**: Base, F2 (append to the finding and replace its "Fix:" line)
- **Rationale**: Round 2, C-002 and A-001, confidence 95% and 90%; probe items INV-001 and INV-002 (MEDIUM, unaddressed) show the base's example count fails for the path form and that helper-swapped rows cannot be resized
- **Integration point**: M2 says: M1 and M2 are repaired together. Every timing row that is meant to time the second name is under 65,536 bytes in the name form it uses. 3,000 repeats of the bare `status` row is 48,019 bytes; the path form of the same row at 3,000 repeats is 120,019 bytes and the largest path-form count that fits is 1,637. The timing rows are hand-sized new rows and are not taken from the name-swap helper, because a swap cannot change a repeat count; the existing rows under the first name keep their counts. If the timing rows are listed with the "stay refused" rows, the count "four other" in plan line 138 is corrected or the timing rows keep their own group
- **Risk**: Low — additive

### Change 3: Add the path-form coverage finding as Medium (from Variant 2)
- **Source**: Variant 2, finding 2, with its citations (plan lines 82-87 and 93-96, requirements line 104)
- **Target**: Base, new finding M3 after M2
- **Rationale**: C-003, confidence 85%: the finding is real (unique contribution U-002, High value) and its grade is Medium by agreement of both advocates in Round 2: requirements line 55 controls what Task 2 writes and the plan matches it; requirements line 104 is the behaviour, which the Task 5 edit delivers because the worktree guard compares the name after the path is stripped (`src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:86`, `:141`, `:145`)
- **Integration point**: M3, Medium. Repair: Task 2 runs the swappable blocked rows in both the bare and the path form, with distinct keys per form or a stated row count (INV-008: the list is a dictionary keyed by row name, so a second form under the same keys would replace the first without notice)
- **Risk**: Low — additive; the grade change against Variant 2 is recorded under "Changes NOT Being Made"

### Change 4: Complete the stale-line list of the document finding (from the probe)
- **Source**: INV-004
- **Target**: Base, F4 (append)
- **Rationale**: probe item INV-004 (LOW, unaddressed): lines 2021 and 2033 of the technical reference go stale as well
- **Integration point**: M5 lists lines 84, 1494, 1698, 2021 and 2033, says the requirements name rows 1696 and 2044 only, and keeps the grade Medium with the repair "fix them or record a follow-up"
- **Risk**: Low — additive

### Change 5: Correct the verdict line (from the debate)
- **Source**: X-001, Round 2 (both advocates)
- **Target**: Base, first line (replace)
- **Rationale**: X-001, confidence 90%: "Both blockers are in Task 1's timing rows" is wrong by silence about Task 2
- **Integration point**: the verdict reads: FAIL, 2 blocking findings (M1, M2, both in Task 1 and repaired together), 3 Medium findings (M3 in Task 2, M4 in Task 6, M5 in Task 7) and 1 note
- **Risk**: Low

### Change 6: One name per grade (base weakness, criterion CORR-3)
- **Source**: base-selection.md, CORR-3 NOT MET for Variant 1
- **Target**: Base, prose and Findings block
- **Rationale**: the base calls F3 and F4 "Medium" in prose and "MAJOR" in the block
- **Integration point**: the prose uses Blocking (Decision), Medium and Note only; the findings-v2 block keeps its own scale (`severity` with `blocking` true or false) and each claim starts with the prose grade word
- **Risk**: Low

### Change 7: Add the second size limit as a note (from the probe)
- **Source**: INV-010
- **Target**: Base, new note N1 after M5
- **Rationale**: probe item INV-010 (MEDIUM robustness, unaddressed): the send-or-ask check runs only at or under 8,192 bytes (guard line 649) and its own timing test (`tests/hooks/test_launch_level_guard_worker.py:81-87`) is not re-run under the second name; the requirements ask for one timing row only, so this is not a plan defect
- **Integration point**: N1, Note (follow-up candidate), no repair demanded
- **Risk**: Low — additive

### Change 8: State what was not run and name the requirement ids (from Variant 2)
- **Source**: Variant 2 ("No commands or tests were run ... Runtime results remain unverified") and its `refs`
- **Target**: Base, "Checked and sound" heading line and the Findings block `refs`
- **Rationale**: base-selection.md, strengths to incorporate, item 3
- **Integration point**: one sentence after the checked list; M1 `refs` REQ-1853007 and REQ-1853008; M3 `refs` REQ-1853001 and REQ-1853007
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-003 (grade) | Variant 2 grades the path-form gap Blocking (Missing) | Round 2: the Variant 2 advocate conceded Medium; every deliverable requirements line 55 names is in the plan, so nothing named is absent in substance |
| C-002 (silence) | Variant 2's "Checked and found sound" paragraph, which covers timing by silence | Conceded wrong in Round 2 ("That paragraph is wrong about timing and the merged review should not carry it") |
| S-001 | Variant 2's layout (status table, input paths first) | Both advocates: layout changes no finding; the base layout is kept |
| S-002 | Variant 2's MAJOR label for blockers | Label is information only; the base's block is kept and Change 6 makes the prose consistent |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | M1 repair wording unclear | Restore the base "Fix:" line |
| 2 | Low | A reviser sizes the path-form rows wrongly | Remove the appended sentences |
| 3 | Low | Path-form gap dropped from the review | Remove M3 |
| 4 | Low | Two stale lines unlisted | Restore the base list |
| 5 | Low | Verdict line understates Task 2 | Restore the base line |
| 6 | Low | Grade words inconsistent | None needed |
| 7 | Low | Note missing | Remove N1 |
| 8 | Low | "Nothing run" unstated | Remove the sentence |

## Review Status
- Approved by: auto (default, non-interactive)
- Approval timestamp: 2026-12-25T15:20:00Z
