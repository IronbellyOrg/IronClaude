# Batch 44 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/skills/iteration_plan/test_shared_code_import.py` - pytest-discovered (pyproject.toml:103); iteration-plan driver runs from installed skill
- `tests/skills/iteration_plan/test_state.py` - pytest-discovered (pyproject.toml:103); iteration-plan run folder and waves
- `tests/skills/iteration_plan/test_tables.py` - pytest-discovered (pyproject.toml:103); iteration-plan table reader and writer
- `tests/skills/iteration_plan/test_untrusted_names.py` - pytest-discovered (pyproject.toml:103); hostile GitHub names are made safe
- `tests/skills/iteration_plan/test_untrusted_sites.py` - pytest-discovered (pyproject.toml:103); every insertion point of GitHub text
- `tests/skills/post_release_fixtures.py` - imported by tests/skills/test_post_release_anchor.py:16
- `tests/skills/release_testing_fakes.py` - imported by tests/skills/test_release_protocol.py:33
- `tests/skills/test_allowed_files_eval.py` - pytest-discovered (pyproject.toml:103); allowed-files eval script
- `tests/skills/test_api_error_detection_run.py` - pytest-discovered (pyproject.toml:103); simulated API-error detection
- `tests/skills/test_api_error_recovery_run.py` - pytest-discovered (pyproject.toml:103); simulated API-error recovery
- `tests/skills/test_brainstorm_protocol.py` - pytest-discovered (pyproject.toml:103); brainstorm skill drift guard
- `tests/skills/test_clickup_claim.py` - pytest-discovered (pyproject.toml:103); ClickUp claim script behavior
- `tests/skills/test_closeout_protocol.py` - pytest-discovered (pyproject.toml:103); closeout scripts
- `tests/skills/test_codegraph_adoption.py` - pytest-discovered (pyproject.toml:103); code-graph wording in skills
- `tests/skills/test_confirmation_channels.py` - pytest-discovered (pyproject.toml:103); valid channels for a person's confirmation
- `tests/skills/test_coordinator_decide_step.py` - pytest-discovered (pyproject.toml:103); coordinator decide step wording
- `tests/skills/test_coordinator_guide_load.py` - pytest-discovered (pyproject.toml:103); coordinator guide loader script
- `tests/skills/test_coordinator_protocol.py` - pytest-discovered (pyproject.toml:103); also imported by test_coordinator_decide_step.py:13
- `tests/skills/test_coordinator_return_contract.py` - pytest-discovered (pyproject.toml:103); coordinator result block
- `tests/skills/test_coordinator_startup_contract.py` - pytest-discovered (pyproject.toml:103); coordinator startup skill checks
- `tests/skills/test_decide_v0_primitive.py` - pytest-discovered (pyproject.toml:103); first-version decide command and prompt
- `tests/skills/test_git_protocol.py` - pytest-discovered (pyproject.toml:103); git skill and command text
- `tests/skills/test_implement_adviser_family.py` - pytest-discovered (pyproject.toml:103); choice of adviser model family
- `tests/skills/test_implement_commit_option.py` - pytest-discovered (pyproject.toml:103); commit option wiring
- `tests/skills/test_implement_commit_rules.py` - pytest-discovered (pyproject.toml:103); commit rules
- `tests/skills/test_implement_evidence.py` - pytest-discovered (pyproject.toml:103); evidence capture before ledger cites it
- `tests/skills/test_implement_launch_alias.py` - pytest-discovered (pyproject.toml:103); adviser model aliases
- `tests/skills/test_implement_retry_citation.py` - pytest-discovered (pyproject.toml:103); citation line counting block
- `tests/skills/test_implement_retry_revert.py` - pytest-discovered (pyproject.toml:103); also imported by test_implement_evidence.py:18
- `tests/skills/test_implement_saved_prompt_rule.py` - pytest-discovered (pyproject.toml:103); saved reviewer prompt rules
- `tests/skills/test_implement_severity_replay.py` - pytest-discovered (pyproject.toml:103); replays review severity rules
- `tests/skills/test_implement_severity_static.py` - pytest-discovered (pyproject.toml:103); severity rule text
- `tests/skills/test_implement_unattended.py` - pytest-discovered (pyproject.toml:103); unattended mode text
- `tests/skills/test_implement_unattended_report.py` - pytest-discovered (pyproject.toml:103); unattended report helper script
- `tests/skills/test_issue_allowed_files.py` - pytest-discovered (pyproject.toml:103); allowed-files list checker
- `tests/skills/test_issue_allowed_files_agent.py` - pytest-discovered (pyproject.toml:103); allowed-files finder agent tool limits
- `tests/skills/test_issue_build_shortlist.py` - pytest-discovered (pyproject.toml:103); related-issue shortlist scripts
- `tests/skills/test_issue_create_kinds.py` - pytest-discovered (pyproject.toml:103); also imported by test_issue_create_question_scenarios.py:16
- `tests/skills/test_issue_create_question_scenarios.py` - pytest-discovered (pyproject.toml:103); question rule for issue creation
- `tests/skills/test_issue_criteria.py` - pytest-discovered (pyproject.toml:103); acceptance-criteria script
- `tests/skills/test_issue_estimate_agent.py` - pytest-discovered (pyproject.toml:103); estimate agent file
- `tests/skills/test_issue_estimate_apply.py` - pytest-discovered (pyproject.toml:103); also imported by test_issue_estimate_record.py:14
- `tests/skills/test_issue_estimate_claim_wiring.py` - pytest-discovered (pyproject.toml:103); estimate step wired into issue claim
- `tests/skills/test_issue_estimate_constants.py` - pytest-discovered (pyproject.toml:103); estimate settings block
- `tests/skills/test_issue_estimate_filter.py` - pytest-discovered (pyproject.toml:103); also imported by test_issue_estimate_agent.py:19
- `tests/skills/test_issue_estimate_lookup.py` - pytest-discovered (pyproject.toml:103); estimate lookup script
- `tests/skills/test_issue_estimate_preflight.py` - pytest-discovered (pyproject.toml:103); which estimate agent copy may run
- `tests/skills/test_issue_estimate_record.py` - pytest-discovered (pyproject.toml:103); estimate result record file
- `tests/skills/test_issue_fetch_candidates.py` - pytest-discovered (pyproject.toml:103); issue fetch script
- `tests/skills/test_issue_find_comment.py` - pytest-discovered (pyproject.toml:103); related-comment finder script

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
