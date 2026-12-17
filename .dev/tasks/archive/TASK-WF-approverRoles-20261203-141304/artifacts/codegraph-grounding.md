# Codegraph grounding for TASK-WF-approverRoles-20261203-141304

This package is the one regenerate of the run that built TASK-WF-planSource-20261203-131231 (its review failed with 5 blocking findings). The readiness check is not repeated: it is carried over from that run (one per run).

## Run state

- index_state: fresh
- checked_at: 2026-12-03T13:14:39Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-753
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-753
- access: mcp (carried over from the first package's run)
- tokens: none. Markdown files written in this run are not indexed by design.
- Switch `SUPERCLAUDE_CODEGRAPH_PRIMITIVES`: unset.
- Lookups in this regeneration used Read, Grep and the first run's graph rows; no new graph call was needed, because every fix names ranges that were read directly.

## Resolved symbols

Located and read before a task named them (this regeneration read the ranges marked new):

- Carried over: predicates.py `approval_of`, `ApprovalResult`, `_not_approved`, `implement_mover_check`; cycle.py `_Cycle`, `_Cand`, `_Skip`, `_steps`, `_sweep`, `_origin_ok`, `_approve`, `_revalidate`, `_approval_still_binds`, `_rearm`, `_issue_line`, `_decision`, `_warn`, `_tf_shared`, `validate_approvers`, `validate_setup`, `approvers_summary`, `_TOP_KEYS`, `Config`; github.py `_rest_read`, `_call`, `_failed`, `GH_ERROR_SIGNS`, `rate_limit_wait`, `retry_after`, `_Malformed`, `_repo_arg`, `_argv_rest_page`, `PAGE_CAP`, `CallBudget`; audit.py `_KEYS`, `_TYPES`, `REASON_TABLE`, `_optional`, `decision_line`, `warning_line`, `line`; stage_predicates.py `_is_allowed_actor`, `ChannelResult`, `_label_channel`, `_comment_channel`, `evaluate`; claim_status.py `ClaimInputs`, `ClaimStatus`, `claim_status`; issue_pipeline/cli.py `_load_stage_inputs`, `_load_claim_inputs`, `_stage_status`, `_channel`, `_timeout`, `_GH_TIMEOUT_S`; generate.py `argv_maintainers`, `_maintainers`, `ensure_config`.
- New in this regeneration (ranges read): cycle.py `status_report` (1864-1967), `_last_skip_reasons` (1841-1861), `_streak_for` (1819-1838), `_revalidate` (1240-1280), `_approval_still_binds` (1328-1366), `_replay` (1542-1609) and its `_Transient` handler (1525-1531), `_close_unspent` (1533-1540), `_Transient` (548); issue_watch/cli.py `status_command` (198-220), `check_config_command` (223-247), `_print_status` (152); github.py `Reply` (419), `Read` (604), `classify` (482-508), `_g1_header` (517-522), `retry_after` (533-535), `rate_limit_wait` (555-568), `_SHARED_REASONS` (626), `_call` (694-714), `_failed` (717), `_NO_CALL` (725), `_rest_read` (729-765), `argv_user` (286, the existing `--include` form); predicates.py `implement_mover_check` (382-405); claim_status.py `ClaimStatus` (63-93), `claim_status` (110-137); tests/issue_watch/conftest.py `FakeClock` (56-76), `FakeRunner` callable replies (95-111); launch.py `AUTO_RETRY_ALLOWED` (107, False).
- Correction to the source: the cycle class is `_Cycle`, not `Cycle` (cycle.py:596).
- To be created by tasks (0 matches today, expected): `roster_report`, `bounded_timeout_for`, `approver_snapshot`, `repo_role_holders`, `argv_role_holders`.

## Dependents

From the first run's `codegraph_callers` and `codegraph_impact` and word-boundary greps, plus this regeneration's greps.

| Symbol | Dependent files | Named by a task |
|---|---|---|
| `approval_of` | cycle.py, predicates.py, stage_predicates.py (comment only), claim_status.py, tests/issue_watch/test_github.py, tests/issue_watch/test_predicates.py, docs/designs/issue-watcher.md, docs/designs/issue-watcher-status-pipelines.md | Tasks 6, 8, 9, 15 |
| `implement_mover_check` | cycle.py, predicates.py, tests/issue_watch/test_predicates.py, docs/designs/issue-watcher-status-pipelines.md | Tasks 6, 9, 15 |
| `ClaimInputs` | issue_pipeline/cli.py, claim_status.py, tests/issue_pipeline/test_claim_status.py | Task 8 |
| `ChannelResult`, `_is_allowed_actor` | stage_predicates.py, issue_pipeline/cli.py, tests/issue_pipeline/test_stage_predicates.py | Task 7 |
| `validate_approvers`, `approvers_summary` | generate.py, cycle.py, issue_watch/cli.py, issue_pipeline/cli.py, tests (test_generate, test_cycle), docs/designs/issue-watcher.md | Tasks 2, 7, 8, 11, 13, 15 |
| `argv_maintainers`, `maintainers_read_failed`, `no_approvers` | generate.py, dispatch.py, tests (test_generate, test_security_invariants) | Task 13 |
| `_rest_read` | github.py, issue_pipeline/reads.py | Task 4 (reads.py stays unedited) |
| `status_report`, `_print_status` | cycle.py, issue_watch/cli.py, tests/issue_watch/test_cli.py, tests/issue_watch/test_cycle.py, docs/designs/issue-watcher.md; tests/asks/test_asks.py, tests/unit/test_ccsession_tiers.py, tests/swarm/test_e2e_user_guide.py and docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md match the word only and were not read | Tasks 10, 15 (the unrelated matches are not touched) |
| test closed-key copy | tests/issue_watch/test_no_text.py `CLOSED_KEYS` (76-82) | Task 10 |

## Pre-check

Run before the review, read-only, by symbol and file existence.

- Files named by tasks: 0 missing.
- Symbols named by tasks that must exist today: 0 missing (25 checked by name in `src`).
- Symbols that tasks create: 5, none exists yet (expected).
- Dependents of touched symbols that no task names: 0 (the three unrelated `status_report` matches are not dependents).
- Count: 15 tasks, 5 phases, 0 missing files, 0 missing symbols, 0 unnamed dependents.
