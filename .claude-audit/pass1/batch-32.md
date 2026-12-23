# Batch 32 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/cli/reflect/test_ensemble_fallback_engage.py` - pyproject.toml:103; backup-reviewer on/off switch
- `tests/cli/reflect/test_ensemble_fallback_stub.py` - pyproject.toml:103; incident replay for backup reviewers
- `tests/cli/reflect/test_ensemble_stub_integration.py` - pyproject.toml:103; multi-reviewer run with fake transport
- `tests/cli/reflect/test_ensemble_unit.py` - pyproject.toml:103; multi-reviewer unit tests
- `tests/cli/reflect/test_fallback_classify.py` - pyproject.toml:103; classifies reviewer outcomes
- `tests/cli/reflect/test_fallback_config.py` - pyproject.toml:103; backup-reviewer settings
- `tests/cli/reflect/test_fallback_plan.py` - pyproject.toml:103; backup-reviewer planning
- `tests/cli/reflect/test_fallback_select.py` - pyproject.toml:103; chooses which reviewer results count
- `tests/cli/reflect/test_fallback_slot_factory.py` - pyproject.toml:103; backup-reviewer slot naming
- `tests/cli/reflect/test_fix_loop.py` - pyproject.toml:103; audit, fix, re-check loop
- `tests/cli/reflect/test_grader_yaml_root.py` - pyproject.toml:103; loads `.dev/eval-workspaces/sc-reflect/grader.py` (exists), so keep that too
- `tests/cli/reflect/test_isolate_reviewers_cli.py` - pyproject.toml:103; reviewer isolation command flag
- `tests/cli/reflect/test_marker_suppression.py` - pyproject.toml:103; stops reflect launching itself again
- `tests/cli/reflect/test_no_nesting_guard.py` - pyproject.toml:103; bans nested agent launches
- `tests/cli/reflect/test_panel_contract_lint.py` - pyproject.toml:103; checks review-panel result files
- `tests/cli/reflect/test_panel_engine.py` - pyproject.toml:103; skill text for the panel option
- `tests/cli/reflect/test_preflight_phase_complete.py` - pyproject.toml:103; blocks unfinished task phases
- `tests/cli/reflect/test_preview_matches_process.py` - pyproject.toml:103; dry-run preview matches real run
- `tests/cli/reflect/test_promote_plumbing.py` - pyproject.toml:103; no-promote flag handling
- `tests/cli/reflect/test_remediation_route_table.py` - pyproject.toml:103; fix-routing table in reflect skill
- `tests/cli/reflect/test_remediation_source_template.py` - pyproject.toml:103; templates handed to the planning skill
- `tests/cli/reflect/test_reviewer_brief_constraints.py` - pyproject.toml:103; read-only rules for reviewers
- `tests/cli/reflect/test_reviewer_finding_parity.py` - pyproject.toml:103; read-only reviewers can still find planted defects
- `tests/cli/reflect/test_reviewer_isolation_gate.py` - pyproject.toml:103; snapshot isolation gate
- `tests/cli/reflect/test_reviewer_readonly_tools.py` - pyproject.toml:103; reviewer agent tool list
- `tests/cli/reflect/test_reviewer_swarm_target_grounding.py` - pyproject.toml:103; reports isolation level honestly
- `tests/cli/reflect/test_runner_e2e.py` - pyproject.toml:103; mocked full reflect run
- `tests/cli/reflect/test_shadow_exit_script.py` - pyproject.toml:103; tests `scripts/reflect_shadow_exit.py`
- `tests/cli/reflect/test_shadow_skill_contract.py` - pyproject.toml:103; skill text for trial (shadow) mode
- `tests/cli/reflect/test_verdict_mapping.py` - pyproject.toml:103; pass or fail verdicts and exit codes
- `tests/cli/reflect/test_verdict_replay_script.py` - pyproject.toml:103; tests `scripts/reflect_verdict_replay.py`
- `tests/cli/reflect/test_verify_denylist_git_mutations.py` - pyproject.toml:103; forbidden git commands list
- `tests/cli/reflect/test_writeback.py` - pyproject.toml:103; writes results back into task files
- `tests/cli/test_ask_format.py` - pyproject.toml:103; format of questions put to the owner
- `tests/cli/test_bash_inspection_policy.py` - pyproject.toml:103; installed shell-command batching policy
- `tests/cli/test_cli_registration.py` - pyproject.toml:103; top-level command list
- `tests/cli/test_codegraph_session_start_hook.py` - pyproject.toml:103; session-start script for the code index
- `tests/cli/test_contract_keep.py` - pyproject.toml:103; `superclaude contract keep` command
- `tests/cli/test_coordinator_standing_alert.py` - pyproject.toml:103; coordinator waiting state and 24-hour alert
- `tests/cli/test_coordinator_standing_commands.py` - pyproject.toml:103; coordinator record and clear commands
- `tests/cli/test_coordinator_standing_contract.py` - pyproject.toml:103; coordinator decision commands, output and exit codes
- `tests/cli/test_coordinator_standing_decide_connected.py` - pyproject.toml:103; decision when a coordinator terminal is connected
- `tests/cli/test_coordinator_standing_decide_idle.py` - pyproject.toml:103; decision when no coordinator terminal is connected
- `tests/cli/test_coordinator_standing_decide_match.py` - pyproject.toml:103; coordinator terminal matching
- `tests/cli/test_coordinator_standing_evidence.py` - pyproject.toml:103; read-only state readers
- `tests/cli/test_coordinator_standing_interface_doc.py` - pyproject.toml:103; checks `docs/developer-guide/coordinator-standing-interface.md`
- `tests/cli/test_coordinator_standing_owned.py` - pyproject.toml:103; worktree ownership report
- `tests/cli/test_coordinator_standing_store.py` - pyproject.toml:103; coordinator state files
- `tests/cli/test_estimate_registered.py` - pyproject.toml:103; estimate command; also points at data under `.dev/estimation/`
- `tests/cli/test_help_examples.py` - pyproject.toml:103; help text matches shipped package

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
- Checked: file openings only; pytest collects `test_*.py` under `tests/`, and none of these is in the everywhere-excluded list. Tests were not run.
- Risk: removing `.dev/` content in this cleanup could break the grader and estimate tests. I did not check that the estimate data exists.
