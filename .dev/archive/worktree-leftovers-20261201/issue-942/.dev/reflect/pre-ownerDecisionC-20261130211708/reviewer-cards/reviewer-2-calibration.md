Persisted by the orchestrator on receipt, 2026-11-30T21:31Z, copied from the calibrator reply without edits. Calibrator class sonnet slot (claude-gw-tier1b), disjoint from the reviewers, equal to the executor class (three-way partition degraded).

# Calibration Report

- **Card:** `/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/reflect/pre-ownerDecisionC-20261130211708/reviewer-cards/reviewer-2-card.md`
- **Rubric:** `/home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md`, the five reflection dimensions.
- **Tier:** 2. **Persona:** qa. **Calibrator class:** the model I run on is `claude-gw-tier1b`. The card is `claude-gw-tier2`, so the classes are disjoint. I was given no executor class, so I can't check the three-way partition.

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.90 | Every plan line and spec line I checked says what the card claims. The code citations (`orca_worktree.py` 197-198, 957-969, 1045-1055; `SUMMARY.md` 10 and 25; `test_worker_contract.py` 856-867 and 1241-1248; `.gitignore` 127-128) also match. The `[INFERRED]` tags are honest. I could not open a few secondary citations (see the last section). |
| Coverage completeness | 0.80 | The card walks the full plan and spec and maps its 7 findings onto 11 of 31 Tier 1 units. It rebuts G1 to G4, R1 to R7 and six INF rows, and it names its skips (issue 949's worktree, 8 consumer test files). It never names the 20 adherent units, and the deep-nesting test gap is a Note while the plan has no task for it. |
| Deviation-classification clarity | 0.60 | All 7 findings are "Drift" and all 7 are graded Blocking. Under the rule given, F2, F3, F4, F6 and F7 are Medium. The HIGH/MEDIUM label column is separate from the grade, so it is not what is wrong here. The weakness is the lack of any gradient: a real defect and a doc nit are graded the same. The rationales are single and unhedged. |
| Risk surface coverage | 0.85 | It finds the permission-widening window, the preflight contradiction, the post-turn control gap, the measurement interval and the overlap gate. It also raises the symlink race (R4) and the unverified environment-variable precedence. It misses that `W-WORKER-SETTINGS-FAILED` offers "remove" as a remedy for a tracked file. |
| Recommendation actionability | 0.90 | Each recommendation names a task, plan lines and a testable success criterion, for example "a delete-then-rename writer fails the check". F3 and F5 are slightly less specific. |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| Arithmetic mean of the five | 0.81 | (0.90 + 0.80 + 0.60 + 0.85 + 0.90) / 5 = 4.05 / 5 |
| Cap defined by this rubric | none | The reflection rubric defines no cap; the troubleshoot gate and verdict caps do not apply. |
| **Calibrated C** | **0.81** | The card's own 0.90 was not used. The delta is -0.09, mainly from the over-graded findings. |

C is below the 0.85 floor, so the rubric's automatic-ESCALATE threshold applies.

## Verdict on each finding

| Finding | True? | Card grade | My grade | Reason |
|---|---|---|---|---|
| F1: 0600 file published at 0644 | Yes | Blocking (Safety) | Blocking (Safety) | `atomic_write_text` chmods the temp file to 0644 and then calls `os.replace` (lines 197-198). Plan line 44 restores the mode only afterwards. If the restore fails, the file stays 0644, so the plan's "leaves the old file as it was" is false. The file can hold the owner's `env` entries. |
| F2: "carries no `disableAllHooks`" contradicts the merge | Yes, as an overbroad sentence | Blocking (Decision) | Medium | Plan line 59 is false for a merged file whose `disableAllHooks` is true, and `enforcement_preflight` (1050-1055) still refuses it. The sentence reads most naturally as being about a fresh file, and the Task 6 test uses a fresh file. No named decision or behaviour changes when the wording is fixed. |
| F3: remedy omits rerunning preparation | Yes | Blocking (Decision) | Medium | Plan line 83 says "fix or remove ... then restart" and never says to rerun the worktree step. A real documentation defect. The only check on it (the Task 3 test) looks for a row, not its content. Removing the file just restores today's behaviour and loses no data. |
| F4: atomic test passes delete-then-rename | Yes | Blocking (Decision) | Medium | Plan line 122 checks only final state: a new inode, no temp file and a read-only-directory refusal. A delete-then-rename writer would pass. The plan reuses `atomic_write_text` unchanged, which uses a single `os.replace`, so the risk is a weak test, not wrong behaviour. |
| F5: no post-turn control | Yes | Blocking (Decision) | Blocking (Missing/Decision) | Plan lines 157-159 take the control read at startup only. `SUMMARY.md` row D2 shows an unprepared session also reads a bare `❯` after a turn, so the second-read pass rule cannot show post-turn suppression. The spec (lines 11 and 29) requires the paired control. This is the one check that settles the open fact. |
| F6: checksum baseline starts at Task 2 | Yes | Blocking (Decision) | Medium | Plan line 67 starts the baseline after Task 1, and line 167 says "no task of this plan changed either owner file". The claim overreaches by one task. Tasks 2 to 7 are covered, and Task 1 edits one repository file and runs no install, so a hidden change is unlikely. |
| F7: empty commit log lets Task 1 proceed | Yes | Blocking (Decision) | Medium | An empty log does not show that 949's future edits don't overlap, and the missing-branch fallback relies on the coordinator's word. The plan's design is one new function, one call and one list entry, and its stated rule is that whoever lands second rebases. The worst outcome is a merge conflict, and the plan stops before any commit or push. |

The card's FAIL verdict still holds on F1 and F5 alone.

## Citations that could not be verified

I could not open:
- `tests/skills/test_issue_orca_worktree.py` and `tests/skills/test_issue_protocol.py` (card "what I checked" items 5 and 6).
- `src/superclaude/skills/ccsession-tag/ccsession-orca` (item 9).
- The card's claim that `orca_worktree.py` lines 1826-1829 always pass `--prompt` (quoted in plan line 156).
- The Tier 1 card's INF-001 to INF-029 and the reviewer brief, which the rebuttal section refers to. I scored it only from what the plan and spec show.
- Issue 949's branch and plan. The card also marks this unverified.
