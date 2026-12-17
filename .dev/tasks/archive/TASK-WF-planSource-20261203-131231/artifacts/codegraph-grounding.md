# Codegraph grounding for TASK-WF-planSource-20261203-131231

## Run state

- index_state: fresh
- checked_at: 2026-12-03T13:14:39Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-753
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-753
- access: mcp (`codegraph_status` and the lookup tools are listed)
- tokens: none. Note: markdown files written in this run (the plan, `source.md`) are not indexed by design; "Changes since index: 0" refers to source files only.
- Switch `SUPERCLAUDE_CODEGRAPH_PRIMITIVES`: unset.

## Resolved symbols

Every symbol below was located and its range read before a task named it (the design run and this run). Graph rows were used to locate; ranges were read.

- predicates.py: `approval_of`, `ApprovalResult`, `_not_approved`, `implement_mover_check`
- cycle.py: `_Cycle` (class), `_Cand`, `_Skip`, `_steps`, `_sweep`, `_origin_ok`, `_approve`, `_revalidate`, `_approval_still_binds`, `_rearm`, `_issue_line`, `_decision`, `_warn`, `_tf_shared`, `validate_approvers`, `validate_setup`, `approvers_summary`, `_TOP_KEYS`, `Config`
- github.py: `_rest_read`, `_call`, `_failed`, `GH_ERROR_SIGNS`, `rate_limit_wait`, `retry_after`, `_Malformed`, `_repo_arg`, `_argv_rest_page`, `PAGE_CAP`, `CallBudget`
- audit.py: `_KEYS`, `_TYPES`, `REASON_TABLE`, `_optional`, `decision_line`, `warning_line`, `line`
- stage_predicates.py: `_is_allowed_actor`, `ChannelResult`, `_label_channel`, `_comment_channel`, `evaluate`
- claim_status.py: `ClaimInputs`, `ClaimStatus`, `claim_status`
- issue_pipeline/cli.py: `_load_stage_inputs`, `_load_claim_inputs`, `_stage_status`, `_channel`, `_timeout`, `_GH_TIMEOUT_S`
- generate.py: `argv_maintainers`, `_maintainers`, `ensure_config`
- tests: `FakeRunner` and the `_assumed_shape` fixture loader in `tests/issue_watch/conftest.py`
- Correction to the source: the cycle class is `_Cycle`, not `Cycle` (cycle.py:596); `_Cand` is a plain dataclass (cycle.py:565-566), so adding two attributes is safe.

## Dependents

From `codegraph_callers` and `codegraph_impact` (design run) and a word-boundary grep over `src`, `tests`, `scripts` and `docs` in this run.

| Symbol | Dependent files | Named by a task |
|---|---|---|
| `approval_of` | cycle.py, predicates.py, stage_predicates.py (comment only), claim_status.py, tests/issue_watch/test_github.py, tests/issue_watch/test_predicates.py, docs/designs/issue-watcher.md, docs/designs/issue-watcher-status-pipelines.md | all named (Tasks 6, 8, 9, 11, 16) |
| `implement_mover_check` | cycle.py, predicates.py, tests/issue_watch/test_predicates.py, docs/designs/issue-watcher-status-pipelines.md | all named (Tasks 6, 9, 11, 16) |
| `ClaimInputs` | issue_pipeline/cli.py, claim_status.py, tests/issue_pipeline/test_claim_status.py | named (Task 8) |
| `ChannelResult` | stage_predicates.py, issue_pipeline/cli.py | named (Task 7) |
| `_is_allowed_actor` | stage_predicates.py, tests/issue_pipeline/test_stage_predicates.py | named (Task 7) |
| `validate_approvers` | generate.py, cycle.py, issue_watch/cli.py, issue_pipeline/cli.py, tests (test_generate, test_cycle), docs/designs/issue-watcher.md | named (Tasks 2, 7, 8, 12, 14, 16) |
| `approvers_summary` | cycle.py, issue_watch/cli.py, tests/issue_watch/test_cycle.py | named (Tasks 2, 12) |
| `argv_maintainers`, `maintainers_read_failed`, `no_approvers` | generate.py, dispatch.py, tests (test_generate, test_security_invariants) | named (Task 14) |
| `_rest_read` | github.py, issue_pipeline/reads.py | reads.py was NOT named in the first draft; added to Task 4 (acceptance criteria) before the gate was re-run |

Honest note: the dependents grep was first run after the first draft of the plan, not during Wave 2. Two unnamed dependents were found and added to the plan before the review: `issue_pipeline/reads.py` (Task 4) and `docs/designs/issue-watcher-status-pipelines.md` plus the `approval_of` and `validate_approvers` descriptions in `docs/designs/issue-watcher.md` (Task 16).

## Pre-check

Run in Wave 4 before the reflect call, read-only.

- Files named by tasks: 0 missing (every source file, test file, fixture directory and doc named exists).
- Symbols named by tasks: 0 missing (listed above).
- Dependents of touched symbols not named by any task: 0 after the two additions above.
- Count: 16 tasks, 5 phases, 0 missing files, 0 missing symbols, 0 unnamed dependents.
