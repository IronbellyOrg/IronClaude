# Refactoring Plan

## Overview

- Base variant: Variant 1 (`variant-1-original.md`, reviewer 1 card, analyzer persona), combined score 0.7917
- Incorporated: Variant 2 (reviewer 2 card) and the debate and invariant-probe outcomes
- Planned changes: 9
- Rejected alternatives: 4
- Overall risk: Low (the output is a review verdict; no code or plan file is edited by this merge)
- Merged output: `../merged-output.md` (one merged reflect review card for the plan of issue 1153)

## Planned Changes

### Change 1: Keep the blocking scope finding and extend its repair (base F1; INV-001, INV-002, INV-007)
- Source: Variant 1 F1, Variant 2 F2, Round 2 outcome, INV-001/002/007
- Target: base F1
- Approach: replace (expand the repair text)
- Rationale: both advocates graded it blocking and agreed the repair (do not widen Files). The invariant probe showed the repair is incomplete as first stated: (a) Task 4's step 10(d) pins cannot live in an existing listed file, because test_static_grep.py never mentions conflict-mechanical, so they go in tests/pr_submit/test_pr_open_check.py, which must be created in Task 4 (Task 7 then appends to it; Task 7's "Create" wording must change); (b) Task 2's HALT_REASONS membership test moves to tests/pr_submit/test_pre_pr_checks.py (listed at source.md:19), with `Depends on: Task 1` added because both edit that file and its import lines, and Task 2's acceptance text rewritten to name that file.
- Risk: Low

### Change 2: Grade the lint and type finding Medium (base F4; Variant 2 F1; C-002, X-001)
- Source: debate Round 1 and Round 2 (both advocates), worker-brief.txt:13 and :37 (regression gate at level full-submit only)
- Approach: replace the grade (MAJOR, not blocking) and add the one-line fix: add a lint check line (the repository's make lint) to one task's acceptance criteria
- Rationale: Variant 2 advocate conceded blocking is not supported; nothing named rests on it; a partial backstop exists
- Risk: Low

### Change 3: Keep the REQ-id traceability finding as Medium (base F3; C-003)
- Source: Variant 1 F3, Round 2 (both advocates: Medium or Note)
- Approach: keep, with the fix: cite REQ-1153001 in the Acceptance criteria of Tasks 3 and 4 and REQ-1153002 in Tasks 6 and 7, and in the Goal line
- Risk: Low

### Change 4: Keep the fence first-word finding and add the fence shape constraint (base F2; C-004; INV-005)
- Source: Variant 1 F2, INV-005
- Approach: replace; the fix is `git ls-remote origin "refs/heads/<HEAD_BRANCH>"` and the 10(d) fence holds exactly two plain command lines (the `gh pr view` line and the `git ls-remote` line), no comment lines, none mentioning push, placed after line 176 and before line 185
- Risk: Low

### Change 5: Add the whole-line key coverage finding (INV-003)
- Source: invariant probe
- Approach: insert a new Medium finding: Task 5's acceptance must run tests/skills/test_worker_contract.py (it edits refs/merge-guard.md under the scanned root), and Tasks 3 and 4 must key every new line that matches the write-verb pattern, not one
- Risk: Low

### Change 6: Add the re-drive coverage finding (INV-008)
- Source: invariant probe
- Approach: insert a new Medium finding: step 10(d) or the re-drive row at conflict-mechanical.md:270-272 must say that a re-drive of kind merge, sync or ci runs the open check before its push, and Task 7's consumer assertions must cover it
- Risk: Low

### Change 7: Add the Task 1 name-set wording finding (INV-006)
- Source: invariant probe
- Approach: insert a new Medium finding: Task 1 must say Python None, since the string "None" is a legal branch name that _BAD_BRANCH_NAMES (fsm.py:635) does not reject; and the line-156 rewrite must list the open check as the fourth delta
- Risk: Low

### Change 8: Add the Variant 2 matrix finding as a Note (C-006)
- Source: Variant 2 F3
- Approach: insert as a Note about the reflect coverage matrix (not the plan): rows for source.md:48-50 and source.md:57 are absent from the matrix; the plan carries both (plan lines 23 and 114-116)
- Risk: Low

### Change 9: Keep the base's two small findings as Notes (base F5; the "or" wording of Task 3)
- Source: Variant 1 F5, Tier 1 card finding 3
- Approach: keep F5 (fake gh prints all of view.json, so the driver parses JSON) as Note; keep the Task 3 placement wording as Note
- Risk: Low

## Changes NOT Being Made

| Diff point | Non-base approach | Why rejected |
|------------|-------------------|--------------|
| C-002 | Variant 2 F1: lint gap blocking | Variant 2's own advocate conceded; nothing named rests on it; partial backstops exist; its own table rates it MEDIUM |
| C-001 | Widen the Files list instead of moving tests | Changes an owner-approved line (source.md:32); the repair needs no owner decision |
| S-003 | Variant 2's Deviations table and adherence counts (25 units, 23 covered) | Counts unverified; the table contradicts the card's own grades |
| X-002 | Treat Variant 2's identity mismatch as a plan finding | It concerns the reviewer, not the plan; recorded in telemetry only |

## Risk Summary

Every change edits text of a review verdict only. Rollback: discard `merged-output.md`; both source cards stay in `variant-N-original.md`.

## Review Status

Auto-approved (non-interactive run), 2026-12-21.
