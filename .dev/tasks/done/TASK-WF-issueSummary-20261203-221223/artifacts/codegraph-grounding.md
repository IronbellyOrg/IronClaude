# Codegraph grounding: TASK-WF-issueSummary-20261203-221223

## Run state

- index_state: stale
- token: graph:stale
- checked_at: 2026-12-03T22:14:45Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-789
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-789
- access: none (lookup tools are listed, but `codegraph_status` was skipped by rule: `codegraph init --yes` for this worktree (pid 3918740) was still running after the 60 s wait of CODEGRAPH.md section 2 step 3)
- floor used for every step below: Glob, Grep, Read

## Resolved symbols

- `- **Wake order.**` bullet: src/superclaude/core/WORKER-CONTRACT.md line 453 (Read, current).
- `ClaimStatus.ok` property and `claim_status()`: src/superclaude/cli/issue_pipeline/claim_status.py lines 78 to 87 and 131 to 202 (Read). `ok` is true only when approval is `accepted`, assignee is `own`, labels are `ok`, `edited_since_approval` is `no` and `state` is `open`.
- `claim_status_command`: src/superclaude/cli/issue_pipeline/cli.py lines 877 to 913; it exits 1 exactly when `not result.ok` (Read).
- Existing cases in tests/issue_pipeline/test_claim_status.py: `test_a_closed_issue_is_refused_although_every_other_gate_holds` (line 170), `test_a_reassigned_issue` (line 238), `test_an_edit_after_the_approval` (line 258). Each runs the verb over the fake `gh` world (`GhWorld`) and asserts exit code 1 through `check(..., code=1)`, which is the `ok` false case.
- Wake order design copy: docs/designs/issue-watcher-status-pipelines.md line 197 (Read).
- `_duties()`, `_bullet()`, `_WO_STEPS`, `_WO_LOAD_BEARING`, `_DESIGN`: tests/skills/test_worker_contract.py lines 4422, 4868, 4853, 4865, 4851 (Read).
- src/superclaude/skills/sc-coordinator-protocol/refs/wake.md: a placeholder ("Scaffolding"), holds no Wake order text; no change needed.

## Dependents

- tests/skills/test_worker_contract.py reads the Wake order bullet in: `test_the_wake_order_text_is_the_same_in_the_duties_and_the_design_note` (line 4943: the whole bullet text must be a substring of the design note), `test_the_wake_order_reads_claim_status_first_and_stops_when_the_read_fails` (line 4948: phrase "if the read fails, do nothing else for that issue at this wake, so no walk and no send" must stay), the leftover-rule tests (`_leftover_rule_holds`, lines 4879 to 4940: step markers `(1) read `claim-status``, `(2) Leftover files`, `(3) Stage progress`, `(4) Continuations` must stay in order), `test_a_leftover_implement_stage_after_a_person_move_to_plan_causes_no_advance_r1` (line 4989) and `test_continue_md_at_a_live_status_other_than_implement_sends_nothing_m01` (line 5047).
- tests/skills/test_worker_contract.py line 4401 (a test over the bullets `- **Route B`, `- **Plan approval`, `- **Wake order`): the new text must not contain `terminal send`.
- docs/designs/issue-watcher-status-pipelines.md line 197 must carry the same bullet text as the contract (line 4943 test).
- No other tracked file outside `.dev/` holds the Wake order text (git grep for "Step 2 needs no send, no idle probe" finds only the contract, the design note and test_worker_contract.py).

## Pre-check

Floor only (graph:stale); read-only; the plan was not edited.

- Task 1: src/superclaude/core/WORKER-CONTRACT.md and docs/designs/issue-watcher-status-pipelines.md exist; both hold the phrase "so no walk and no send." in the Wake order bullet (line 453 and line 197, Read). The five named tests exist in tests/skills/test_worker_contract.py (lines 4943, 4948, 4916, 4935, 4927).
- Task 2: tests/skills/test_worker_contract.py has `_WO_STEP2_NO_SEND` (line 4859), `_WO_LOAD_BEARING` (line 4865) and `_bullet` (line 4868); tests/issue_pipeline/test_claim_status.py has the three named cases at lines 170, 238 and 258; `claim_status_command` exits 1 on `not result.ok` (cli.py line 912). All symbols resolve.
- Dependents of the touched text that no task names: the test at line 4401 of test_worker_contract.py (named in the plan Constraints, not a task) and `test_a_leftover_implement_stage_after_a_person_move_to_plan_causes_no_advance_r1` / `test_continue_md_at_a_live_status_other_than_implement_sends_nothing_m01` (covered by the full run of the file in Task 1 and Task 2). Count: 0 unnamed dependents that need a task.
