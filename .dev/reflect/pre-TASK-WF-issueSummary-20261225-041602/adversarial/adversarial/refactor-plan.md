# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (`variant-1-original.md`, reviewer 1, analyzer lens, sonnet class)
- Incorporating strengths from: Variant 2 (`variant-2-original.md`, reviewer 2, qa lens, haiku class) and the Round 2.5 invariant probe (`invariant-probe.md`)
- Planned changes: 8
- Risk level: Low (overall). Every change adds, widens or regrades a finding; no base evidence is removed.

## Grading rule used for every finding

A finding is blocking when correcting the plan text would change a named task step or acceptance check that a later step rests on, when a required step is absent in substance, or when following the text could lose or expose data. A finding about data loss or a safety boundary is not downgraded because it rests on git behaviour nobody ran; it stays open until a run settles it. A real weakness that nothing named rests on is Medium (`"severity":"MAJOR","blocking":false`). A form-only defect is a note (`MINOR`).

## Planned Changes

### Change 1: Renumber all findings M1 to M18 and record their origin
- **Source**: `invariant-probe.md`, INV-009 (counts differ between the cards and the debate)
- **Target**: Base, every finding heading and the section "Findings block" (restructure)
- **Rationale**: Both cards use the id `F1` for different findings, and the debate regraded three findings. One numbering with an origin table removes both problems.
- **Integration point**: Use these ids and add an "Origin" table directly above the findings block: M1 = V1 F1; M2 = V1 F2; M3 = V1 F3; M4 = V1 F4; M5 = V1 F5 with V2 F1; M6 = V1 F6; M7 = V1 F7; M8 = new (INV-005); M9 = V1 F8; M10 = V1 F9; M11 = V1 F10; M12 = V1 F11; M13 = V1 F12; M14 = V1 F13; M15 = V1 F14; M16 = V1 F15; M17 = new (INV-004); M18 = new (INV-008). Replace the base's findings block with the content of `merged-findings-block.txt` (same folder), copied byte for byte.
- **Risk**: Low. Ids change, content does not.

### Change 2: Merge Variant 2's finding into M5 (from Variant 2)
- **Source**: Variant 2, finding F1 (prose and findings-block row)
- **Target**: Base finding F5, now M5 (append)
- **Rationale**: Diff point C-003 ends "both": the two findings are the same defect. Variant 2 adds the consuming acceptance check (plan line 160), the spec lines (83-84) and a stated repair; diff point C-004, Variant 2 wins at 90%.
- **Integration point**: Keep the base's three bullets. Add a line that reviewer 2 reported the same defect, with its citations, and its repair in its own words: "Add a probe case that observes the fallback procedure and verifies subsequent unforced removal before the implementation task relies on it."
- **Risk**: Low (additive).

### Change 3: Keep M2 at full scope and widen it (from the invariant probe, INV-003)
- **Source**: `invariant-probe.md`, INV-003; round 2 of both advocates
- **Target**: Base finding F2, now M2 (modify)
- **Rationale**: Both advocates narrowed F2 to stashes because the plan's "clean" definition covers commits on no branch. The probe shows the narrowing is unsafe: the pattern the script uses today (`rev-list HEAD --not --remotes`, `scripts/worktree_cleanup.py:383`, `394-395`) sees only commits reachable from the current commit, so a commit on another local branch, or one left behind when the checkout moves back to the recorded commit, is missed by the check and by the bundle, and the test at plan line 159 passes anyway. The script already uses `--all --reflog` for nested repositories (line 417).
- **Integration point**: State the finding as: the "unsaved work" list and the "clean" definition of plan line 152 disagree, the list names no stash, and neither the list nor the test at line 159 covers a commit reachable only from another local branch, the reflog or a stash. Say that both advocates narrowed it and why the merged card does not. Repair needed: one definition used by both the rule and the bundle (every commit reachable from any local ref, the current commit, the reflog or a stash that is not reachable from a remote ref), and one test per kind.
- **Risk**: Medium (modifies an agreed debate outcome; the reason is recorded).

### Change 4: Widen M1, M3 and M7 with what their repairs must cover (from the invariant probe)
- **Source**: `invariant-probe.md`, INV-002 (M1), INV-001 (M3), INV-007 (M7)
- **Target**: Base findings F1, F3 and F7 (append one "Repair needed" paragraph each)
- **Rationale**: The probe shows that the one-clause repairs named in round 2 are not complete. INV-001 is HIGH: with tracked-only packing or a secret scan, the plan still removes originals (line 73) and requires packed items gone (line 128), so ignored files in a packed item are either deleted without being archived or left behind, and a scan hit has no stated outcome. INV-007: the new `.dev` read of plan line 198 does not carry `--ignore-submodules=all`, so a submodule nested inside `.dev` brings settings the inspection never reads.
- **Integration point**:
  - M1 repair needed: a rule for a period whose archive or index already exists that never overwrites (for example a new numbered part and appended index rows), with a test of two runs in one period.
  - M3 repair needed: pack tracked files only, or scan first; and say what happens to an item that holds an ignored file or a scan hit (it is skipped and reported, and nothing in it is removed), with a test.
  - M7 repair needed: read configuration so that included files are seen (or report unknown when any include key is present), and keep `--ignore-submodules=all` on the new read; one test for each.
- **Risk**: Low (additive).

### Change 5: Add M8, the move's preflight misses modified and staged files (from the invariant probe, INV-005)
- **Source**: `invariant-probe.md`, INV-005 (HIGH); orchestrator check recorded in that file's notes
- **Target**: Base, new blocking finding after M7
- **Rationale**: Plan line 264 lists untracked and ignored files under `.dev/` and open branches' commits. Modified or staged tracked `.dev` files are in neither list, and plan line 26 keeps `.dev/tasks/` staged, so staged but uncommitted records are the normal state of a worktree. The plan's own goal (line 15) is that no unsaved `.dev` work can be lost in any state a worktree can be in, so a missing state is a required step absent in substance. What git does to such files when the checkout takes the commit that replaces `.dev` is not observed by any case of Task 7 (line 139 covers a committed change only).
- **Integration point**: New finding M8 (data loss, blocking, labelled MAJOR, origin: the probe, no reviewer id). Repair needed: add modified and staged tracked files to the preflight list and to the saved archive of line 264, and add the matching case to Task 7.
- **Risk**: Low (additive).

### Change 6: Regrade F8 and F9 as Medium (M9, M10)
- **Source**: round 2, both advocates ("F8: not blocking, Medium", "F9: not blocking, Medium")
- **Target**: Base findings F8 and F9 (modify the grade; move below the blocking findings)
- **Rationale**: F8: the reason "not our repo" alone supports the plan's decision not to claim a real removal, the other clauses of plan line 219 can fail, and plan line 275 repeats archive and retire on the real repository. F9: history is not rewritten (line 266) and local files are saved (line 264), so nothing is lost for good, and the spec requires no content comparison. Add to M9 that the false sentence comes from the spec itself (`source.md` line 84), so the plan copied it.
- **Integration point**: M9 and M10 under "Findings that do not block".
- **Risk**: Low.

### Change 7: Keep F6 blocking as M6 and record the orchestrator's decision
- **Source**: round 2 (the advocates disagree: blocking against Medium); unresolved diff point C-002
- **Target**: Base finding F6, now M6 (append)
- **Rationale**: The facts are agreed by both advocates and were read by the orchestrator in `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1847-1873`: today's code compares against the merge base with the base branch, plan line 169 names no commit, and under the reading "compare with `.dev`'s own latest commit" a failed package that is committed in `.dev` and still on disk is not looked at, while the tests at plan lines 174-176 all pass. The spec requires that the gate "still counts the task packages" after the move (REQ-1442016). Correcting the text adds a named compare commit and one acceptance check, so the finding meets the rule's first test. The Variant 2 advocate called it "a close call".
- **Integration point**: Append the decision and the repair needed: name the commit to compare against (the `.dev` commit recorded in this repository at the merge base), and add the test "a failed package committed in `.dev` after that commit and still on disk is refused".
- **Risk**: Low.

### Change 8: Add M17 and M18 and widen M15 (from the invariant probe, Medium items)
- **Source**: `invariant-probe.md`, INV-004 (M17), INV-008 (M18), INV-006 (M15)
- **Target**: Base, section of findings that do not block (append)
- **Rationale**: Real weaknesses that nothing named rests on today.
- **Integration point**: M17: the `.dev` state is read once and the `.dev` checkout is removed before the worktree, with no re-read before removal and no case for a worktree removal that fails after `.dev` is gone. M18: no rule for a single item over the part limit, and Task 6 requires an archive and fewer files even when nothing is selected. M15 (base F14): add that after the move new archives are governed by the template ignore rules, so a template that ignores `*.zip` would let a later packing run commit deletions without the archive.
- **Risk**: Low (additive).

## Also required in the merged card

- A verdict paragraph with the counts: 18 findings, 8 blocking (M1 to M8), 10 Medium (M9 to M18), no note; 6 labelled CRITICAL (M1 to M6).
- A statement that Tasks 1 and 2 (the archive format research, the only tasks before the first stop-and-ask point at Task 3) have no finding against them.
- A "Repair needed" line under every blocking finding (M1 to M8). For M4 use the base's own repair (use `git check-ignore -q`, expect exit code 1 for the archive and 0 for a `.zip` elsewhere, and say that the spec's wording "prints nothing" is met in substance by "not ignored"). For M5 use Variant 2's repair plus cases for `orca worktree rm` and for `git clean` inside a submodule.
- The limits: no reviewer, advocate or fault-finder ran a git or hook behaviour test; the orchestrator's one attempt to observe `git check-ignore -v` in a throwaway folder was refused by this session's launch guard; M2, M4, M5, M7 and M8 rest in part on git's documented behaviour.
- Corrections to the base found in the debate: F3's `.gitignore` citation is lines 166-175, not 166-174; the base says it read plan lines 130-219 while it cites lines 73 to 277.

## Changes NOT Being Made

| Diff Point | Non-Base Approach | Rationale for Rejection |
|------------|-------------------|------------------------|
| X-001 | Variant 2: "One blocking gap remains" after checking all 19 criteria | Checks outside Tasks 7 and 8 fail as written (M1, M4, M7); the Variant 2 advocate conceded the miss in round 2. |
| C-003 | Variant 2: label the shared finding MAJOR | The merged block keeps the base's CRITICAL label for M5; the label does not change the grade (blocking in both cards). |
| C-005 | Variant 2: the 13 carried-forward findings are handled | Not carried as a statement of the merged card, because the claim has no evidence per item; it is recorded as a claim of reviewer 2 only. |
| INV-003 debate outcome | Both advocates: narrow F2 to stashes only | Rejected for the reason in Change 3. |

## Risk Summary

| Change | Risk | Impact | Rollback |
|--------|------|--------|----------|
| 1 | Low | Ids only | Restore the base ids from `variant-1-original.md` |
| 2 | Low | One finding gains citations and a repair | Remove the added line |
| 3 | Medium | One finding keeps a wider scope than the debate agreed | Narrow to stashes |
| 4 | Low | Three findings gain a repair paragraph | Remove the paragraphs |
| 5 | Low | One new blocking finding | Remove M8 |
| 6 | Low | Two findings move to Medium | Move back |
| 7 | Low | One disputed finding stays blocking | Regrade M6 Medium |
| 8 | Low | Two new Medium findings, one widened | Remove them |

## Review Status
- Approval: auto-approved
- Timestamp: 2026-12-25T04:45:00Z
