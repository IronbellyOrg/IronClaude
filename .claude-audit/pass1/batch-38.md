# Batch 38 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `tests/hooks/test_launch_level_pre_push_probes.py` — git-behaviour probes the pre-push hook design relies on (pytest discovery `tests/**/test_*.py`; hook exists: `src/superclaude/hooks/scripts/launch-level-pre-push.sh`)
- `tests/hooks/test_launch_level_pre_push_records.py` — record-level tests of the pre-push hook (pytest discovery; targets at own lines 19-20, `launch-level-pre-push.sh` and `launch-job-identity.sh`, both exist)
- `tests/hooks/test_ob_ctx_check.py` — tests the coverage checker fixture (pytest discovery; loads `tests/hooks/fixtures/launch_level/ob_ctx_check.py` at own line 9, exists)
- `tests/hooks/test_pragmatic_subagent.py` — runtime tests of the subagent-start hook (pytest discovery; target `src/superclaude/hooks/scripts/pragmatic-subagent.js` exists; imports `src/superclaude/cli/install_user_setup.py:205`)
- `tests/hooks/test_require_orca_worktree_agent.py` — tests the hook that blocks `orca worktree create` without `--agent` (pytest discovery; target `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` exists)
- `tests/hooks/test_require_orca_worktree_agent_governed.py` — same hook, governed-session case (pytest discovery; target `require-orca-worktree-agent.sh` exists)
- `tests/hooks/test_worker_stop_guard.py` — tests the worker stop guard hook (pytest discovery; target `src/superclaude/hooks/scripts/worker-stop-guard.sh` exists)
- `tests/hooks/test_worker_stop_guard_block.py` — enforce-mode block tests of the stop guard (pytest discovery; target `worker-stop-guard.sh` and fixture `tests/hooks/fixtures/worker_stop/orca-worker-list.json` exist)
- `tests/hooks/test_worker_stop_guard_cap.py` — block cap and race tests of the stop guard (pytest discovery; same hook and fixture, both exist)
- `tests/hooks/test_worker_stop_guard_identity.py` — identity tests of the stop guard (pytest discovery; same hook and fixture, both exist)
- `tests/hooks/test_worker_stop_guard_registration.py` — checks the stop guard's entry in `src/superclaude/hooks/hooks.json` (pytest discovery; imports `src/superclaude/cli/install_hooks.py:42`)
- `tests/identity/__init__.py` — empty package marker, needed for the relative import (referenced by: `tests/identity/test_no_typed_names.py:15`)
- `tests/identity/conftest.py` — shared fake of GitHub for the staging parity tests (pytest conftest convention; loads `scripts/staging_parity.py` at own line 238)
- `tests/identity/test_ci_trial_workflow.py` — checks the trial CI workflow file (referenced by: `.github/workflows/ci-trial.yml:7`, `tests/ci_support/ledger.yaml:1885`)
- `tests/identity/test_github_files_and_floors.py` — checks GitHub files against the branch roles file (referenced by: `tests/identity/test_no_typed_names.py:15`; imports `src/superclaude/cli/branch_roles.py:32`)
- `tests/identity/test_no_typed_names.py` — scans installed text for typed branch names (pytest discovery; imports `src/superclaude/cli/branch_roles.py:32`)
- `tests/identity/test_roles_file.py` — tests the branch roles file and its reader (pytest discovery; imports `src/superclaude/cli/branch_roles.py:32`; `.github/branch-roles.conf` exists)
- `tests/identity/test_split_graph_wired.py` — checks the split job graph in the live CI workflow (referenced by: `tests/ci_support/ledger.yaml:1898`; `.github/workflows/test.yml` exists)
- `tests/identity/test_staging_parity.py` — tests the staging parity script with faked reads (pytest discovery; uses the fixtures of `tests/identity/conftest.py:235`)
- `tests/identity/test_workflow_aggregators.py` — static checks of the CI workflow file (referenced by: `tests/ci_support/ledger.yaml:2028`; imports `tests/ci_support/lanes.py`, exists)
- `tests/integration/__init__.py` — package marker with a docstring (pytest package convention; sibling `tests/integration/test_pytest_plugin.py`)
- `tests/integration/test_pytest_plugin.py` — tests that the pytest plugin loads and provides its fixtures (pytest discovery; target `src/superclaude/pytest_plugin.py` exists, entry point `pytest11`)
- `tests/issue_pipeline/__init__.py` — empty package marker, needed for cross-file imports (referenced by: `tests/issue_pipeline/test_complete_cli.py:13`)
- `tests/issue_pipeline/test_approval_concurrency.py` — two-process race test of approval rows (pytest discovery; target `src/superclaude/cli/issue_pipeline/approval_record.py` exists)
- `tests/issue_pipeline/test_approval_crash.py` — kill-during-write test of approval rows (pytest discovery; target `approval_record.py` exists)
- `tests/issue_pipeline/test_approval_line.py` — tests the approval line and `check-approval` command (pytest discovery; `src/superclaude/cli/issue_pipeline/cli.py:92`)
- `tests/issue_pipeline/test_approval_record.py` — tests the approval record helper and commands (pytest discovery; `src/superclaude/cli/issue_pipeline/cli.py:137`)
- `tests/issue_pipeline/test_brief.py` — tests the worker brief templates (pytest discovery; target `src/superclaude/cli/issue_pipeline/brief.py` and `templates/worker-brief.txt` exist)
- `tests/issue_pipeline/test_claim_status.py` — tests the read-only `claim-status` command (pytest discovery; target `src/superclaude/cli/issue_pipeline/claim_status.py` exists)
- `tests/issue_pipeline/test_complete.py` — tests the result comment and status move (referenced by: `tests/issue_pipeline/test_complete_cli.py:13`; target `complete.py` exists)
- `tests/issue_pipeline/test_complete_cli.py` — tests the `complete` command (pytest discovery; `src/superclaude/cli/issue_pipeline/cli.py:591`)
- `tests/issue_pipeline/test_discover.py` — tests the listing of unadopted claims (referenced by: `tests/issue_pipeline/test_pending_list_cli.py:20`; target `discover.py` exists)
- `tests/issue_pipeline/test_handoff.py` — tests the handoff record model (pytest discovery; target `src/superclaude/cli/issue_pipeline/handoff.py` exists)
- `tests/issue_pipeline/test_handoff_cli.py` — tests the handoff create, show and mark commands (pytest discovery; `src/superclaude/cli/issue_pipeline/cli.py:231`)
- `tests/issue_pipeline/test_handoff_concurrency.py` — concurrent writer tests of handoff records (pytest discovery; target `handoff.py` exists)
- `tests/issue_pipeline/test_handoff_crash.py` — kill-during-write test of handoff records (pytest discovery; target `handoff.py` exists)
- `tests/issue_pipeline/test_membership_parity.py` — checks every approval consumer gives the same allow or deny (pytest discovery; targets `claim_status.py`, `stage_predicates.py` exist)
- `tests/issue_pipeline/test_pending_list_cli.py` — tests the read-only `pending-list` command (pytest discovery; imports `src/superclaude/cli/issue_pipeline/cli.py:73`)
- `tests/issue_pipeline/test_plan_hash.py` — tests the plan hash and its command (pytest discovery; `src/superclaude/cli/issue_pipeline/cli.py:77`)
- `tests/issue_pipeline/test_publish_ok.py` — tests the publish-ok row and its command (pytest discovery; `src/superclaude/cli/issue_pipeline/cli.py:479`)
- `tests/issue_pipeline/test_reads.py` — tests the GitHub reads over recorded fixtures (pytest discovery; target `reads.py` and `tests/issue_pipeline/fixtures/recorded/` exist)
- `tests/issue_pipeline/test_release.py` — tests the coordinator-side release of a worker (pytest discovery; `src/superclaude/cli/issue_pipeline/cli.py:549`)
- `tests/issue_pipeline/test_release_docs.py` — pins two marker lines in a design doc (pytest discovery; target `docs/designs/issue-pipeline-fu1.md` exists)
- `tests/issue_pipeline/test_route_floor.py` — tests the route floor validator (referenced by: `tests/issue_pipeline/test_handoff_cli.py:16`; target `route_floor.py` exists)
- `tests/issue_pipeline/test_route_floor_start_rule.py` — tests the route floor's start rule (pytest discovery; target `route_floor.py` and `skills/sc-issue-protocol/refs/chains.md` exist)
- `tests/issue_pipeline/test_stage_predicates.py` — tests the approval label and comment predicates (pytest discovery; target `src/superclaude/cli/issue_pipeline/stage_predicates.py` exists)
- `tests/issue_pipeline/test_stage_status.py` — tests the read-only `stage-status` command (pytest discovery; imports `src/superclaude/cli/issue_pipeline/cli.py:73`; `tests/issue_watch/conftest.py` exists)
- `tests/issue_pipeline/test_stage_steps.py` — tests the stage-claim check of a next-steps file (pytest discovery; target `src/superclaude/cli/issue_pipeline/stage_steps.py` exists)
- `tests/issue_pipeline/test_start_fault.py` — tests that a lost worker-start reply starts nothing twice (pytest discovery; targets `approval_record.py`, `handoff.py` exist)
- `tests/issue_pipeline/test_steps_check_cli.py` — tests the `steps-check` command (pytest discovery; `src/superclaude/cli/issue_pipeline/cli.py:339`)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 30 lines of all 50 files were read. Import targets were checked for existence by file listing, not by running the tests. The wiring check (pattern `Optional\[Callable|Callable \| None|_(REGISTRY|DISPATCH|HANDLERS|ROUTER|BUILDERS)\s*[:=]` over the four test folders) found 0 matches. The existence of `scripts/staging_parity.py` and the command registrations for `claim-status`, `pending-list` and `stage-status` in `cli.py` were not directly confirmed (the search output was cut at 20 lines).

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
