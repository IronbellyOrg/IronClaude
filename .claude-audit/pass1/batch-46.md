# Batch 46 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete
- (none)

## Need Decision
- [ ] `tests/skills/test_implement_severity_replay.py` — 12 tests of a severity "replay oracle" defined in the same file; it has no import and reads no repo file (grep `^(import|from) |read_text|Path\(`: 0 hits), and its docstring says it does NOT test the protocol text. Uncertain whether it guards anything shipped.

## Keep (verified legitimate)
- `tests/skills/iteration_plan/test_untrusted_sites.py` — untrusted GitHub text checks for the iteration-plan skill scripts (pytest discovery `tests/**/test_*.py`; imports `lib` via tests/skills/iteration_plan/conftest.py:22; target src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py exists)
- `tests/skills/post_release_fixtures.py` — shared git-repo fixtures for the post-release resolver tests (referenced by: tests/skills/test_post_release_resolve.py:15, tests/skills/test_post_release_anchor.py:16, tests/skills/test_post_release_manifest.py:17)
- `tests/skills/release_testing_fakes.py` — shared fake `gh`/`git` harness for the release-testing skill tests (referenced by: tests/skills/test_release_testing_promote.py:22, tests/skills/test_release_protocol.py:35, plus 7 more test files)
- `tests/skills/test_allowed_files_eval.py` — tests the allowed-files eval script (pytest discovery; target src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py exists)
- `tests/skills/test_api_error_detection_run.py` — simulated API-error detection run (pytest discovery; imports tests/skills/api_error_coordinator_sim.py, reads tests/skills/fixtures/api_error_halt/, both exist)
- `tests/skills/test_api_error_recovery_run.py` — simulated API-error recovery run in a pseudo-terminal (pytest discovery; imports tests/skills/api_error_coordinator_sim.py and api_error_fake_worker.py, both exist)
- `tests/skills/test_brainstorm_protocol.py` — drift guard for the brainstorm skill text (pytest discovery; target src/superclaude/skills/sc-brainstorm-protocol/SKILL.md exists)
- `tests/skills/test_clickup_claim.py` — behaviour tests of the ClickUp claim script (pytest discovery; target src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py exists)
- `tests/skills/test_closeout_protocol.py` — runs the closeout skill's two scripts in a scratch repo (pytest discovery; targets src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh and settle.sh exist)
- `tests/skills/test_codegraph_adoption.py` — drift guards for codegraph use in four skills and commands (pytest discovery; targets such as src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md and commands/brainstorm.md exist)
- `tests/skills/test_confirmation_channels.py` — pins the wording of a person's three confirmation channels (pytest discovery; targets src/superclaude/core/WORKER-CONTRACT.md and sc-implement-protocol/refs/qa.md, ledger.md exist)
- `tests/skills/test_coordinator_decide_depth.py` — pins the Decide depth rules of the coordinator skill (pytest discovery; target src/superclaude/skills/sc-coordinator-protocol/refs/watch.md exists and still holds `depth_not_ready`)
- `tests/skills/test_coordinator_decide_step.py` — pins the coordinator's Decide step text (pytest discovery; target sc-coordinator-protocol/refs/watch.md exists; imports tests/skills/test_coordinator_protocol.py)
- `tests/skills/test_coordinator_guide_load.py` — runs the coordinator guide loader with a fake `orca` (pytest discovery; target src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh exists)
- `tests/skills/test_coordinator_protocol.py` — static layout checks of the coordinator skill (pytest discovery; also imported by tests/skills/test_coordinator_decide_step.py:13, test_coordinator_decide_depth.py:12, test_coordinator_shadow_step.py:10)
- `tests/skills/test_coordinator_return_contract.py` — checks the coordinator result block (pytest discovery; targets sc-coordinator-protocol/refs/return-contract.md and tests/skills/fixtures/coordinator_return/ exist)
- `tests/skills/test_coordinator_shadow_step.py` — pins the shadow-trial step of the coordinator skill (pytest discovery; target sc-coordinator-protocol/refs/watch.md exists and still holds `shadow-status`)
- `tests/skills/test_coordinator_startup_contract.py` — static checks of the coordinator startup rules (pytest discovery; targets sc-coordinator-protocol/SKILL.md, refs/orca-guide.md and core/WORKER-CONTRACT.md exist)
- `tests/skills/test_decide_debate.py` — tests the debate and sensitivity stages of Decide (pytest discovery; targets src/superclaude/cli/review/decide/pipeline/debate.py, sensitivity.py, resolve.py exist)
- `tests/skills/test_decide_dispatch.py` — tests `/sc:decide` dispatch by configuration (pytest discovery; targets src/superclaude/skills/sc-decide-protocol/SKILL.md and commands/decide.md exist)
- `tests/skills/test_decide_pipeline_suite.py` — scenario and mutation suite of the Decide pipeline (pytest discovery; targets src/superclaude/cli/review/decide/pipeline/blindread.py, cards.py, claims.py exist)
- `tests/skills/test_decide_protocol.py` — script checks of the Decide skill (pytest discovery; targets src/superclaude/cli/review/decide/eval/_proc.py and tests/skills/decide/fixtures/ exist)
- `tests/skills/test_decide_v0_primitive.py` — pins the v0 Decide command, skill and prompt hash (pytest discovery; target src/superclaude/skills/sc-decide-protocol/refs/v0-prompt.md exists)
- `tests/skills/test_git_protocol.py` — static tests of the git skill and `/sc:git` command (pytest discovery; targets src/superclaude/skills/sc-git-protocol/SKILL.md and commands/git.md exist)
- `tests/skills/test_implement_adviser_family.py` — pins the adviser family choice of the implement skill (pytest discovery; reads sc-implement-protocol/refs/retry.md, whose line 203 holds the pinned `GPT spawn path` text)
- `tests/skills/test_implement_commit_option.py` — pins the `--commit-tasks` wiring (pytest discovery; targets src/superclaude/commands/implement.md and plugins/superclaude/commands/implement.md exist)
- `tests/skills/test_implement_commit_rules.py` — pins the `--commit-tasks` rules (pytest discovery; target sc-implement-protocol/refs/commit-step.md exists; two tests are strict expected-failures at lines 284 and 391)
- `tests/skills/test_implement_evidence.py` — tests evidence capture of `/sc:implement` (pytest discovery; targets sc-implement-protocol/refs/evidence.md and sc-git-protocol/scripts/vcs.py exist)
- `tests/skills/test_implement_launch_alias.py` — pins the adviser launch-alias rule (pytest discovery; targets sc-implement-protocol/refs/retry.md and docs/reference/model-aliases.md exist)
- `tests/skills/test_implement_retry_citation.py` — runs the `sc_cite_check` shell block of the retry reference (pytest discovery; target sc-implement-protocol/refs/retry.md exists)
- `tests/skills/test_implement_retry_revert.py` — runs the `sc_retry_revert` shell block in a temp repo (pytest discovery; also imported by tests/skills/test_implement_evidence.py:18)
- `tests/skills/test_implement_saved_prompt_rule.py` — pins the saved reviewer prompt rules (pytest discovery; targets sc-implement-protocol/refs/qa.md, ledger.md, managed-workspace.md, retry.md exist)
- `tests/skills/test_implement_severity_static.py` — static pins of the implement severity text (pytest discovery; target sc-implement-protocol/scripts/archive_workspace.py exists)
- `tests/skills/test_implement_unattended.py` — static pins of the unattended mode of `/sc:implement` (pytest discovery; target sc-implement-protocol/refs/unattended.md exists)
- `tests/skills/test_implement_unattended_report.py` — tests the unattended report helper (pytest discovery; target sc-implement-protocol/scripts/unattended_report.py exists in src and plugins)
- `tests/skills/test_issue_allowed_files.py` — tests the allowed-files list checker (pytest discovery; target sc-issue-protocol/scripts/issue_allowed_files.py exists)
- `tests/skills/test_issue_allowed_files_agent.py` — static tests of the allowed-files finder agent (pytest discovery; target src/superclaude/agents/issue-allowed-files.md exists)
- `tests/skills/test_issue_build_shortlist.py` — tests the shortlist and merge scripts (pytest discovery; targets sc-issue-protocol/scripts/build_shortlist.py and merge_related_issues.py exist)
- `tests/skills/test_issue_create_kinds.py` — scenario tests of the five related-issue kinds (pytest discovery; also imported by tests/skills/test_issue_create_question_scenarios.py:16)
- `tests/skills/test_issue_create_question_scenarios.py` — contract tests of the create question rule (pytest discovery; targets sc-issue-protocol/templates/draft-notes.md and refs/create.md exist)
- `tests/skills/test_issue_criteria.py` — tests the issue-criteria script (pytest discovery; target sc-issue-protocol/scripts/issue_criteria.py exists)
- `tests/skills/test_issue_estimate_agent.py` — static and fixture tests of the estimate agent (pytest discovery; targets src/superclaude/agents/issue-estimator.md and sc-issue-protocol/scripts/estimate_lookup.py exist)
- `tests/skills/test_issue_estimate_apply.py` — tests `apply` of the estimate lookup script (pytest discovery; also imported by tests/skills/test_issue_estimate_record.py:14, test_issue_estimate_preflight.py:17, test_issue_estimate_claim_wiring.py:25)
- `tests/skills/test_issue_estimate_claim_wiring.py` — checks the estimate job wiring in the claim flow (pytest discovery; targets sc-issue-protocol/refs/claim.md and templates/issue-summary.md exist)
- `tests/skills/test_issue_estimate_constants.py` — static tests of the estimate constants block (pytest discovery; target sc-issue-protocol/refs/estimate.md exists)
- `tests/skills/test_issue_estimate_filter.py` — tests the estimate filter script (pytest discovery; target sc-issue-protocol/scripts/estimate_filter.py exists; imported by tests/skills/test_issue_estimate_agent.py:19)
- `tests/skills/test_issue_estimate_lookup.py` — tests `validate-breakdown` and `classify` of the lookup script (pytest discovery; targets sc-issue-protocol/scripts/estimate_lookup.py and src/superclaude/cli/estimate/classify_paths.py exist)
- `tests/skills/test_issue_estimate_preflight.py` — tests which copy of the estimate agent may run (pytest discovery; target sc-issue-protocol/scripts/estimate_lookup.py exists)
- `tests/skills/test_issue_estimate_record.py` — tests the shadow record written by `apply` (pytest discovery; target sc-issue-protocol/scripts/estimate_lookup.py exists)

## Add to .gitignore
- (none)

## Remaining / Not Audited
- (none) Method note: I read the first 30 lines of all 50 files and checked that each import target or tested file exists. I ran no test, so "target exists" does not prove the tests pass.
- Wiring check: grep for `Callable ... = None` and module-level `*_REGISTRY|_DISPATCH|_HANDLERS|_ROUTER|_BUILDERS` over tests/skills/*.py found no dictionary and no injectable parameter in this batch (`_REAL_REGISTRY` is a path, `NO_REGISTRY` a string), so no `[wiring]` flag.

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
