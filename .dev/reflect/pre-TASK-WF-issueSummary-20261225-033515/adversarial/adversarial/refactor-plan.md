# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (`variant-1-original.md`, reviewer 1, analyzer lens, sonnet class)
- Incorporating strengths from: Variant 2 (`variant-2-original.md`, reviewer 2, qa lens, haiku class) and the Round 2.5 invariant probe (`invariant-probe.md`)
- Planned changes: 7
- Risk level: Low (overall). Every change adds or regrades a finding; no base evidence is removed.

## Grading rule used for every finding (answers INV-006)

A finding is blocking when correcting the plan text would change a named task step or acceptance check that a later step rests on, when a required step is absent in substance, or when following the text could lose data. "A later check would expose it" does not make a finding non-blocking when that later check runs after a step that cannot be undone. A real weakness that nothing named rests on is Medium (`"severity":"MAJOR","blocking":false`). A form-only defect is a note (`MINOR`).

## Planned Changes

### Change 1: Renumber all findings M1 to M14 and record their origin (from the invariant probe)
- **Source**: `invariant-probe.md`, INV-009
- **Target**: Base, section "Findings block" and every finding heading (restructure)
- **Rationale**: Both cards use the id `F1` for different findings, and four different blocking counts are in play. One numbering with an origin column removes both problems.
- **Integration point**: Replace ids as follows and add an "Origin" table directly above the findings block: M1 = V1 F1; M2 = new (INV-001); M3 = V1 F2; M4 = V1 F3; M5 = V1 F4; M6 = V1 F5; M7 = V1 F6; M8 = V1 F7; M9 = V1 F8; M10 = V2 F1; M11 = V1 F9; M12 = V1 F10; M13 = V1 F11; M14 = V1 F12.
- **Risk**: Low. Ids change, content does not.

### Change 2: Add the restore write-flag finding as M10 (from Variant 2)
- **Source**: Variant 2, finding F1 (prose section and findings-block row)
- **Target**: Base, new finding after the Task 13 and 14 findings; findings-block row `M10`
- **Rationale**: Diff point C-004, Variant 2 wins at 90%; the Variant 1 advocate concedes in Round 2. Unique contribution of Variant 2.
- **Integration point**: Copy the prose and the row unchanged apart from the id; keep `"severity":"MAJOR","blocking":true`, refs `REQ-1442007`, `REQ-1442009`, and both citations (plan lines 87-94, `source.md` lines 60-62).
- **Risk**: Low. Additive.

### Change 3: Add a new finding M2 for files written into a `.dev` folder whose submodule was never fetched (from the invariant probe)
- **Source**: `invariant-probe.md`, INV-001 (HIGH, unaddressed)
- **Target**: Base, new finding directly after M1; findings-block row `M2`
- **Rationale**: A new worktree does not fetch submodules: `.gitmodules` lines 1-3 declare `.vendor/anthropic-skills` and that folder is empty in this worktree (checked by the orchestrator on 2026-12-25). After the move the normal state is an empty `.dev` folder that workers write plain files into. There is then no `.git` file, so the "holds another checkout" rule (`scripts/worktree_cleanup.py:1640-1645`, `:2511-2512`) does not fire, and Task 7 (plan lines 131-141) is written "from inside the `.dev` repository", which does not exist in that state. No task covers it. Repairing M1 and M3 as written can pass and leave this loss path open.
- **Integration point**: Row: `{"id":"M2","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"A new worktree does not fetch submodules, so .dev is an empty folder that workers write plain files into; no task checks or saves those files before removal, and Task 7 assumes a .dev repository exists.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":131,"line_end":141},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":71,"line_end":71}]}`. In the prose, say plainly that whether git's status call lists files inside an unfetched submodule path was not tested by a run.
- **Risk**: Low. Additive; the git behaviour half is labelled untested.

### Change 4: Regrade under the one rule and say what must be repaired before Phase 4 (from the debate and the probe)
- **Source**: Debate point A-001 (split); `invariant-probe.md`, INV-002, INV-005, INV-006, INV-008, INV-011
- **Target**: Base, findings M7, M8, M9, M11 (replace the blocking flag and add one sentence of reason each)
- **Rationale**:
  - M11 (V1 F9, stale index after converting archives): both advocates agree it is not blocking today. Set `"blocking":false`. It stays a Medium finding and the text says it must be repaired before the move (Task 14) is approved.
  - M8 (V1 F7, the test that runs an ignore check under `.dev`): both advocates called it not blocking because "Task 14's own check would expose it". INV-005 shows that check runs after Task 14 has already stopped tracking `.dev` and added the submodule, and that Task 12's run uses a copy with `.dev` moved aside, where the test still passes. The later check does not protect anything, so M8 stays blocking. Record that this overrides the advocates' agreement and why.
  - M7 (V1 F6, more tests pin the staging rule wording): disputed. INV-011 shows Task 13's own acceptance check ("no installed primitive still states the old rule", plan line 227) and the pinned test `tests/unit/test_shadow_results_rules.py:19-24` cannot both pass unless the plan gives wording, so correcting it changes a named acceptance check. Blocking.
  - M9 (V1 F8, local files left in `.dev` at the move): disputed. It is a data-loss risk, and INV-008 widens it: every open worker branch carries committed files under `.dev/tasks/` and would conflict at the `.dev` path when Task 14 replaces the folder. Blocking.
- **Integration point**: In each finding's prose add a line "Grade:" with the reason above; update the four rows.
- **Risk**: Low.

### Change 5: Extend M4, M7 and M9 with the probe's additions
- **Source**: `invariant-probe.md`, INV-004, INV-007, INV-008, INV-010
- **Target**: Base, findings M4 (V1 F3), M7 (V1 F6), M9 (V1 F8) (append)
- **Rationale and integration**:
  - M4: add that a recorded layout answer already exists and is conditional ("Submodule if the test passes", `artifacts/owner-answers.md` lines 15-18), so a passing Task 11 can open Phase 4 with no new owner input; this makes a test that cannot fail more serious, and the repair must say who records the layout answer after the test. Add that the repair has to be designed together with M3: getting past the "not our repo" rule needs a GitHub address on the owner list (`scripts/worktree_cleanup.py:1356-1357`, `:2377-2378`) and the save step pushes to a separate evidence repository (`:4246`), while Task 11 says nothing is pushed (plan line 186). Replace the imprecise citation `:1373-1380` with `:2377-2378`.
  - M7: list the pinning test files by name instead of a count, because a case-insensitive search finds 8 files (one a fixture) and a case-sensitive one 7.
  - M9: add the committed-work-on-other-branches case from INV-008, labelled as untested git behaviour.
- **Risk**: Low.

### Change 6: Rewrite the verdict summary (from the probe)
- **Source**: `invariant-probe.md`, INV-002, INV-003, INV-009
- **Target**: Base, opening verdict paragraph (replace)
- **Rationale**: The counts change, and the summary must not imply that repairing the blocking findings makes the later phases correct.
- **Integration point**: State: verdict FAIL; 14 findings: 10 blocking (M1 to M10), 3 Medium (M11 to M13), 1 note (M14); 3 labelled CRITICAL (M1, M2, M3). State that Tasks 1 and 2 (the archive format research) have no finding against them and are the only tasks before the first stop-and-ask point (start of Task 3, plan line 70); every blocking finding sits behind that point (Tasks 4, 5, 7, 8, 11, 12, 13, 14). State that M11 must also be repaired before Phase 4. Correct the two wrong debate statements in passing (Task 4 and Task 5 are behind the first stop).
- **Risk**: Low.

### Change 7: Update the "What I checked and what I did not" section
- **Source**: Variant 2 notes; probe closing note
- **Target**: Base, that section (append)
- **Rationale**: Keep the limits honest after the merge.
- **Integration point**: Add: nobody in the review ran a git or pre-commit behaviour test; the git halves of M2, M3, M8 and M9 rest on knowledge of the tool; the orchestrator confirmed only that the existing submodule folder is empty in this worktree.
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| X-001 | Variant 2: coverage is complete, one contradiction only | Variant 2's advocate conceded in Round 2; Variant 1's findings on Tasks 7, 8, 11 and 13 show gaps in substance. |
| S-001 | Variant 2's shorter card layout | Tie; the base layout already orders findings by task. |
| INV-006 (downgrade M6) | Treat the always-passing large-file test like the downgraded findings | Under the one rule an acceptance check that cannot fail is blocking. The probe's point that the harm is less certain (seven archives are already tracked and no workflow runs pre-commit) is added to M6 as one sentence, and the verdict is FAIL either way. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Ids inconsistent between prose and block | Re-apply the mapping table |
| 2 | Low | Additive | Remove M10 |
| 3 | Low | Additive | Remove M2 |
| 4 | Low | Blocking count off by up to three | Restore base flags |
| 5 | Low | Additive | Remove appended sentences |
| 6 | Low | Summary disagrees with block | Recount from the block |
| 7 | Low | Additive | Remove appended lines |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-25T04:15:00Z
