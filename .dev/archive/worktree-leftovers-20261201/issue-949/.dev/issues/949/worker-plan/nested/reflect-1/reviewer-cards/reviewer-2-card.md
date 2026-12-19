# Reviewer card 2 (qa, haiku class)

## Verdict summary
FAIL: the plan contains contradictory and prematurely scheduled acceptance checks, and omits required tests of the coordinator's start and recovery behaviour. The record-level tests are useful, but they can pass without demonstrating the required end-to-end outcomes.

## Findings
| id | claim | evidence (file:line you read, or [INFERRED]) | grade | reason |
|---|---|---|---|---|
| R2-F1 | **Drift:** Task 2 gives conflicting expected results for an identical retry. | `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md:44-49,89` | Blocking (Decision) | After the first create, the same record is both an existing identical id and an open handoff. Line 48 requires `already`; line 49 and the stated check order require `blocked`. Correcting this changes the duplicate-create acceptance result. Define precedence and distinguish identical retries from new attempts. |
| R2-F2 | **Drift:** Tasks 2 and 7 cannot satisfy their acceptance checks in the stated execution order. | `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md:50-58,111-123,134` | Blocking (Decision) | Task 2's test uses the mark operation introduced by dependent Task 3. Task 7's governed brief accesses the `launch` section introduced by dependent Task 8; its signature change also leaves the old signature test until Task 9. These choices make named checks fail or become unavailable at their own task checkpoints. |
| R2-F3 | **Drift:** H2/H3 validation has no sufficient acceptance check. | `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:144-145,280`; `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md:205-211,239-244` | Blocking (Missing) | Task 15 carries H2/H3 by reference, so they are not wholly unimplemented instructions. However, its checks and Task 18's word/order assertions would pass without verifying changed input hashes, wrong repository/worktree, stale eligibility or pipeline-level mismatch. The required AC-5 rejection checks are missing. Affected action: deciding whether a governed start is eligible. |
| R2-F4 | **Drift:** Record locking tests substitute for required coordinator lifecycle tests. | `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:213-229,275,280`; `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md:98-105,239-244` | Blocking (Missing) | No task checks the AC-12 simulated claim -> `worker-start` argv -> Orca Dispatch result, or AC-7's zero `pending`/`worker-start` calls for failed handoffs. Missing required fixtures also include foreign-agent versus plain-tab counting, disagreeing identity sources and unbound-Run completion. Racing two marks does not demonstrate one actual start; storing a failed record does not demonstrate no start. |
| R2-F5 | **Drift:** The required final verification gates have no execution task. | `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:278`; `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md:137,254-258` | Blocking (Missing) | The plan specifies a focused two-file test run but never schedules the full test suite, lint or sync verification. These are explicitly required acceptance gates, not optional additional coverage. |
| R2-F6 | The coverage matrix omits requirement-bearing spans, including requirements already carried elsewhere. | `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:135,139,145,213-230,275-278` | Medium | Missing independent rows include governed-session refusal of `handoff-mark`, wake ordering, H3 pipeline/eligibility checks and the Section 4 test obligations. Task 17 carries the guard refusal, but that does not make the matrix complete. The reported percentage cannot establish acceptance coverage. |

## Coverage assessment
INF-025 is only partially verified: storing hashes and validating their format do not test comparison with current files. INF-006/015 lack the required Dispatch-producing scenario. INF-027/031/032 and INF-022 lack checks for foreign agents, ambiguous read-back, live-count reporting and conflicting sources. INF-033 is not proved by concurrent mark calls. INF-058 is genuinely uncovered.

Beyond those existing rows, the matrix needs separate coverage for the omitted spans in R2-F6. Task 15's instruction to carry all ten steps prevents treating every omitted detail as absent implementation, but its acceptance checks do not establish those details.

## Recommendations
- Revise Tasks 2-3 and 7-9 in `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md` so each checkpoint is runnable and duplicate-create expectations agree.
- Extend Tasks 6 and 18 with the named rejection, launch/read-back and recovery scenarios. Verify observable calls, reports and unchanged files, not just required words.
- Add a final task for all three repository gates and the observations-test rerun.
- Rebuild the coverage rows against `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md`, distinguishing implementation instructions from acceptance evidence.

## Self-reported confidence
0.95 (static audit only; no commands, tests or live Orca behaviour were checked. Runtime enforcement remains unverified.)

## Calibration (blind, card-only)
- calibrated confidence C: 0.78
- calibration record: .dev/issues/949/worker-plan/nested/reflect-1/artifacts/calibration-reviewer-2.yaml
- calibrator_diversity: degraded (all three alias classes are used by the reviewers)
