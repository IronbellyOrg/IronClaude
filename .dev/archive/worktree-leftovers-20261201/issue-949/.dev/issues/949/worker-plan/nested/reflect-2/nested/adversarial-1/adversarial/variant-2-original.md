# Reviewer card 2 (qa, haiku class)

Saved copy note: the duplicate "Deviations" table and "Adherence summary" of the original reply (same ids R2-F1 to R2-F7, all Drift, plan-relative, 11 of 19 task units adherent, affected Tasks 1, 4, 5, 12, 13, 15, 17) are omitted here; every finding is in the table below. Paths are shortened: `plan` = `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-204955/TASK-WF-designReport-20261130-204955.md`, `source.md` = `.../TASK-WF-designReport-20261130-204955/source.md`, `orca_worktree.py` = `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`.

## Verdict summary

FAIL: seven blocking findings remain in the plan. The most direct behavioural defect is that Task 1 rejects the null lookup key returned by a successfully created worktree, so the normal new-worktree handoff cannot validate as specified. Other blockers concern existing tests that the plan leaves incompatible, an excluded plugin mirror, missing command-line inputs, contradictory edit limits, a forward-dependent acceptance check, and a required Dispatch-id check moved out of its specified checkpoint. Most of the earlier plan's fixes are present, and the design explicitly permits deferring the listed live-Orca scenarios to the observation gate; that deferral is not itself a blocker.

## Findings

| id | claim | evidence (file:line read) | grade | reason |
|---|---|---|---|---|
| R2-F1 | Task 1 requires a non-empty `worktree_key` for a ready handoff, but a successfully created worktree has `match_key: null`. | plan:35,94,178; orca_worktree.py:549,737-745; source.md:81 | Blocking (Decision) | Affected action: creating the ready handoff after a successful new-worktree creation. The script deliberately supplies `None` as the lookup key. The spec says to store that result, while the plan rejects it and requires the corresponding CLI option. The acceptance checks cover null fields on failure but omit this normal success case. |
| R2-F2 | The plan changes the claim and contract wording without scheduling updates to existing tests that require the old behaviour. | tests/skills/test_issue_protocol.py:571-574,585-601; tests/skills/test_worker_contract.py:3700-3710; plan:178,215,270 | Blocking (Missing) | Affected acceptance check: the final whole-suite gate. Existing assertions require the Wave 8 launch instruction and "no brief has a level slot." Those assertions conflict with the required rewrite. Adding the new agreement test does not update these existing tests. Confirms T1-F1. |
| R2-F3 | Task 17 changes only the source guard, while the allowed edit scope excludes the plugin mirror that existing tests require to match it. | plan:21,239,270; tests/hooks/test_launch_level_guard_l2_tokens.py:149-151; Makefile:109-158; source.md:268 | Blocking (Decision) | Affected acceptance check: the final whole-suite gate. The planned development sync does not update `plugins/superclaude/hooks/scripts/launch-level-guard.sh`. Following the edit constraint therefore leaves the byte-equality assertion failing. Confirms T1-F2. |
| R2-F4 | Task 5 supplies no interface for the worktree status, first-tab result, or warnings that Task 12 must pass into the record. | plan:35,42,94,178; source.md:84,214 | Blocking (Missing) | Affected action: recording the real Wave 7 result through `handoff-create`. The record-side fixture can pass while the actual caller cannot supply these facts. Neither flags nor another ingestion mechanism is specified. This leaves the required `first_tab: left` behaviour untested through the public interface. Confirms T1-F4. |
| R2-F5 | Task 13 requires every unlisted line to remain unchanged, but several unlisted lines still instruct the claim to launch the agent. | plan:190,194; src/superclaude/skills/sc-issue-protocol/SKILL.md:3,17,187 | Blocking (Decision) | Affected acceptance check: Task 13's "No line ... still says the claim launches" requirement. The edit list and the preservation instruction cannot both satisfy it. The unchanged output fields and launch-warning description at lines 131-132 and 162 also remain inconsistent with the new handoff output. Confirms T1-F5. |
| R2-F6 | Task 13's first acceptance line depends on a test that Task 18 creates later. | plan:188,193,248,250; source.md:309 | Blocking (Decision) | Affected acceptance check: Task 13's own checkpoint. Its named checker does not yet exist, and Task 18 depends on Task 13. This repeats the prohibited forward-check pattern even though all explicit dependency declarations point backward. |
| R2-F7 | Task 4 moves the Dispatch-id equality check to an observation instead of providing the record-side acceptance check expressly required by Section 10. | plan:85,178; source.md:220,312 | Blocking (Missing) | Affected acceptance check: INV-015. Storing an arbitrary supplied id and naming a pointer after it does not expressly check equality with an Orca-row fixture. Section 10 keeps INV-015 among the record-side checks, not the deferred live checks. Task 12's observation list also does not explicitly name this equality check. |

## Coverage assessment

| Requirement | Assessment |
|---|---|
| INF-029 pending is called once | Covered by Task 15's explicit acceptance line and Task 18's text assertion. This checks the instruction, not an actual coordinator execution. That distinction is consistent with the revised spec. |
| INF-031 zero or several Dispatch matches require a person, never a second start | Task 15 imports H1-H10 "with their refusals," so there is a task carrying the requirement. Neither its acceptance lines nor Task 18 explicitly asserts the zero/multiple-match refusal. This is weaker checking, not proof that the required contract text is absent. |
| INF-033 nothing starts while the coordinator is down | Already stated in `WORKER-CONTRACT.md:311`. Tasks 4 and 6 address record-level duplicate-start protection; Task 12 names the live two-coordinator observation. The matcher's unmapped result is not a missing task. |
| INF-038 launch and enforce share the helper | Explicitly carried by Task 10 (plan:155). Its old-launch regression checks and new-enforce checks are appropriate. |
| INF-039 observed binding remains a rollout condition | Constraints and Task 12 retain the unobserved worker-start path and its observation list. Task 9 adds hook binding checks, but those do not establish live worker-start enforcement. The spec itself retains that distinction. |

The plan schedules the final three source gates in Task 19 and the principal record, crash, concurrency, brief, binding and copy tests in their relevant tasks. The live scenarios listed in Section 10 may remain observations rather than newly invented unit-test interfaces. The significant exception is INV-015 / INF-065, reported in R2-F7.

Further acceptance-check weaknesses, not additional blockers: Task 18 does not explicitly check the terminal-closure conditions, the JSON-versus-markdown identity rule, the eligibility-level mismatch refusal, or enforcement failure leaving the handoff unchanged. Task 6's concurrency expectations omit `lock-held`; a test can retry that outcome, so the checkpoint is not impossible, but the plan should say whether results are measured before or after that retry.

## Notes: independent disposition of Tier 1 findings

- T1-F1, T1-F2, T1-F4 and T1-F5: confirmed as blockers above.
- T1-F3: not confirmed as unconditionally impossible. An exact stale-revision replay must return `conflict`, but a fresh-revision, permitted same-state update could reach the intent-file check. Task 4 does not specify the second call precisely enough. The crash-before-progress-write case already supplies an unambiguous `intent-exists` scenario (plan:63,66,69,78-83).
- T1-F6: optional `claim_started_at` on failure is underspecified, but the asserted repeated-id collision is not established: an implementation could supply a timestamp. Retained as a clarification note (plan:38,94,99).
- T1-F7: the sibling-instruction mismatch is real; reported below as advisory.
- T1-F8: the restricted state machine has no settlement route from `start-reserved` without a Dispatch. The source also leaves zero or multiple matches to a person and forbids another automatic start, so this is an inherited recovery limitation (plan:63; source.md:239-240).
- T1-F9: closed error vocabularies are not enumerated, but the spec also leaves those values open; not independently blocking.
- T1-F10: retained as notes only.
- The brief's grounding statement places the "launch one agent" assertion at line 887; its actual location is `tests/skills/test_issue_protocol.py:722`. This does not change R2-F2.
- The plan has no verification-only task, checkbox list, numbered instruction list, or explicit forward `Depends on` reference. R2-F6 is a forward dependency hidden inside acceptance wording.

## Correctness gaps (advisory, non-gating)

A1: governed launch briefs have no command lines, but inherited liveness instructions use completion of those lines to decide whether to report done (`WORKER-CONTRACT.md:168`; Task 16 defines completion by finishing the launch-prompt chain, plan:228). Not counted in the verdict.

## Recommendations

- R2-F1: allow the actual new-worktree lookup-key value. Check: a fixture with successful creation, a valid path and branch, and a null lookup key produces a ready handoff.
- R2-F2: schedule affected old-test updates alongside the corresponding text changes. Check: the revised tests assert coordinator ownership and preserve the intended level-none behaviour rather than requiring obsolete launch wording.
- R2-F3: permit and schedule the tracked plugin-mirror update. Check: source and plugin guard bytes remain identical after Task 17.
- R2-F4: define how the CLI receives the worktree facts. Check: a CLI round trip preserves status, first-tab outcome and warnings from representative Wave 7 results.
- R2-F5: expand Task 13's permitted edit list. Check: the description, claim overview, return fields and "Will" section all agree on coordinator-owned starts.
- R2-F6: make Task 13's checker available at its own checkpoint, or make that checkpoint's check independent of Task 18. Check: no Task 13 acceptance line requires an artifact created later.
- R2-F7: keep the required record-side equality assertion. Check: the stored execution id and pointer correspond to a supplied Orca-row fixture, with the live observation tracked separately.

## Self-reported confidence

0.88. I read all 19 tasks, the driving specification, the coverage matrix, the Tier 1 card, and the source/test ranges supporting the findings. I ran and requested no commands and changed no files. Not checked: live Orca behaviour, actual test outcomes, or every Task 14 document citation.

## Calibration (blind, card-only)
- calibrated confidence C: 0.84
- calibration record: /home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-plan/nested/reflect-2/artifacts/calibration-reviewer-2.yaml
- calibrator_diversity: degraded (all three alias classes are used by the reviewers)
