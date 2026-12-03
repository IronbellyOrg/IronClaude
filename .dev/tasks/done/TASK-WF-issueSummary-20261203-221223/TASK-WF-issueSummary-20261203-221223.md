---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issueSummary-20261203-221223
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Stop sends and advances for a closed, reassigned or edited issue (issue 789)

Source: ./source.md
Goal: At each wake, when the coordinator's `claim-status` read shows that an issue with a live worker is closed, assigned to someone other than the own login, or edited since approval, the Wake order in the worker contract tells the coordinator to report it to the person once and to send and advance nothing more for that issue; a test pins that sentence, and the existing fake-`gh` tests keep showing `ok` false for the three cases.

## Constraints

- Add one sentence and one pin test. Do not add a body hash, a per-issue state file, a new `claim-status` field or any change to `src/superclaude/cli/issue_pipeline/claim_status.py`: the source says both the hash and the state file were dropped, and that module already reports `state`, `assignee` and `edited_since_approval`.
- Edit only the source of truth under `src/superclaude/` and `docs/designs/`; the `.claude/` copies are sync output and are not edited by hand.
- The new text contains no em dash or en dash and no `terminal send`, and the step markers `(1) read`, `(2) Leftover files`, `(3) Stage progress` and `(4) Continuations` stay in this order, because `tests/skills/test_worker_contract.py` pins them.

## Phase 1: The Wake order states the stop

## Task 1: Add the stop sentence to the Wake order in the contract and in the design note

In `src/superclaude/core/WORKER-CONTRACT.md`, in the `- **Wake order.**` bullet of the Issue pipeline duties (line 453), insert this sentence inside step (1), directly after the words "so no walk and no send." and before "(2) Leftover files":

"When that read shows that an issue with a live worker is closed, assigned to someone other than the own login, or edited since approval, tell the person once, noting it in the run note, and run no step 3 or 4 for that issue until a later read shows none of the three."

Make the same insertion at the same place in the `- **Wake order.**` bullet of `docs/designs/issue-watcher-status-pipelines.md` (section 14.5, line 197), so the two copies stay identical: `test_the_wake_order_text_is_the_same_in_the_duties_and_the_design_note` in `tests/skills/test_worker_contract.py` requires the whole contract bullet to appear in the design note. Change nothing else in either file. `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md` is a placeholder with no Wake order text and needs no change.

Acceptance criteria:
- The `- **Wake order.**` bullet in `src/superclaude/core/WORKER-CONTRACT.md` holds the sentence above exactly once, between "so no walk and no send." and "(2) Leftover files", and the bullet in `docs/designs/issue-watcher-status-pipelines.md` holds the same sentence at the same place.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, in particular `test_the_wake_order_text_is_the_same_in_the_duties_and_the_design_note`, `test_the_wake_order_reads_claim_status_first_and_stops_when_the_read_fails`, `test_the_real_duties_text_satisfies_the_leftover_rule`, `test_the_design_note_states_the_same_leftover_rule` and `test_the_leftover_rule_check_fails_when_the_step_order_changes`, which are the dependents of this bullet.

## Phase 2: Pin the sentence and show the three ok-false cases

## Task 2: Pin the new Wake order sentence in the contract tests and run the three claim-status cases

Depends on: Task 1

In `tests/skills/test_worker_contract.py`, next to the other Wake order constants (`_WO_STEP2_NO_SEND`, `_WO_CLOSING`, near line 4859), add a constant `_WO_CLAIM_STOP` holding the sentence of Task 1, and add one test beside `test_the_wake_order_reads_claim_status_first_and_stops_when_the_read_fails` (line 4948). The test takes `_bullet("- **Wake order.**")` and asserts that the sentence is in it, that it comes after "so no walk and no send" and before "(2) Leftover files", and that the text "closed, assigned to someone other than the own login, or edited since approval" is in it. Do not add the sentence to `_WO_LOAD_BEARING`: that list feeds the mutation tests of the leftover rule, which this sentence is not part of.

The source also asks that a fake-`gh` test show `claim-status` `ok` false for a closed, a reassigned and an edited issue. `tests/issue_pipeline/test_claim_status.py` already has them: `test_a_closed_issue_is_refused_although_every_other_gate_holds` (line 170), `test_a_reassigned_issue` (line 238) and `test_an_edit_after_the_approval` (line 258). Each runs the verb over the fake `gh` world and asserts exit code 1 through `check(..., code=1)`, and `claim_status_command` in `src/superclaude/cli/issue_pipeline/cli.py` exits 1 exactly when `not result.ok`. Add no test there unless one of the three fails to assert that exit code.

Acceptance criteria:
- `_WO_CLAIM_STOP` and the new test exist in `tests/skills/test_worker_contract.py`, and the test fails when the sentence is removed from the contract bullet (check by deleting the sentence in a scratch copy of the text, not in the repo file).
- `uv run pytest tests/skills/test_worker_contract.py tests/issue_pipeline/test_claim_status.py -q` passes, so the closed, reassigned and edited cases still show `ok` false (exit code 1) and the contract pins hold.
- `git status --short` lists only `src/superclaude/core/WORKER-CONTRACT.md`, `docs/designs/issue-watcher-status-pipelines.md` and `tests/skills/test_worker_contract.py` as changed files outside `.dev/`.
