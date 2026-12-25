# Batch 47 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/skills/test_issue_jev_forms.py` — offline test of one-time issue 1731 research code `.dev/issues/1731/research/jevforms.py` (line 26), also reads `.dev/issues/1104/research/run.py` (line 71); target is in the `.dev/` archive, not shipped code; target exists, so the test still runs.
- [ ] `tests/skills/test_issue_jev_forms_equal_terms.py` — offline test of `.dev/issues/1731/research/equal_terms.py` (line 107); tests one-time research code in the `.dev/` archive, not shipped code; target exists; not in `tests/ci_support/timings.json`.
- [ ] `tests/skills/test_issue_jev_forms_run.py` — offline test of `.dev/issues/1731/research/jevrun.py` (line 28); tests one-time research code in the `.dev/` archive, not shipped code; target exists; not in `tests/ci_support/timings.json`.
- [ ] `tests/skills/test_issue_jev_forms_score.py` — offline test of `.dev/issues/1731/research/jevscore.py` (line 27); tests one-time research code in the `.dev/` archive, not shipped code; target exists; not in `tests/ci_support/timings.json`.
- [ ] `tests/skills/test_issue_research_jev.py` — tests the Jev arm of the issue 1104 research runner under `.dev/issues/1104/research/` (manifest.json, line 37); target is archive research code, not shipped code; depends on test_issue_research_runner.py.
- [ ] `tests/skills/test_issue_research_runner.py` — offline tests of `.dev/issues/1104/research/run.py`, `score.py`, `finish.py` (lines 21, 32, 1158, 1696); target is one-time research code in the `.dev/` archive; exists; listed at tests/ci_support/timings.json:3140.

## Keep (verified legitimate)

- `tests/skills/test_issue_fetch_candidates.py` — tests sc-issue-protocol/scripts/fetch_candidates.py, which exists (pytest discovery; referenced by: tests/ci_support/timings.json:3096)
- `tests/skills/test_issue_find_comment.py` — tests sc-issue-protocol/scripts/find_related_comment.py, exists (pytest discovery; referenced by: docs/testing/release/XC-cross-cutting.md:243)
- `tests/skills/test_issue_handoff_agreement.py` — text agreement of refs/claim.md, SKILL.md, core/WORKER-CONTRACT.md, all exist (pytest discovery; referenced by: tests/ci_support/timings.json:3104)
- `tests/skills/test_issue_jev_trial.py` — tests sc-issue-protocol/scripts/jev_trial.py, exists (pytest discovery convention `tests/**/test_*.py`; no filename reference found in the live tree)
- `tests/skills/test_issue_judge_agents.py` — static tests of the issue screening and judging agents, agents exist (referenced by: docs/developer-guide/agent-dispositions.md:40)
- `tests/skills/test_issue_l2_install.py` — tests install_l2 in scripts/orca_worktree.py and launch-level hooks, exist (referenced by: docs/designs/sc-issue-launch-level-hook.md:583)
- `tests/skills/test_issue_orca_worktree.py` — tests sc-issue-protocol/scripts/orca_worktree.py, exists (referenced by: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1105)
- `tests/skills/test_issue_post_guards.py` — tests validate_related_issues.py and comment_scan.py, both exist (pytest discovery; referenced by: tests/ci_support/timings.json:3120)
- `tests/skills/test_issue_precedent.py` — tests sc-issue-protocol/scripts/precedent_lookup.py, exists (referenced by: tests/skills/test_issue_protocol.py:3541)
- `tests/skills/test_issue_prepare.py` — tests scripts/issue_prepare.py and cli/issue_watch modules, exist (referenced by: docs/designs/sc-release-testing.md:153)
- `tests/skills/test_issue_protocol.py` — static tests of the sc-issue-protocol skill package, exists (referenced by: docs/testing/release/G07-issue-pipeline.md:7)
- `tests/skills/test_issue_repo_resolution.py` — tests sc-issue-protocol/scripts/origin_repo.py, exists (referenced by: docs/designs/sc-issue-command.md:430)
- `tests/skills/test_issue_t1_fallback.py` — static tests of the tier 1 to tier 2 fallback wording in SKILL.md and refs, exist (pytest discovery; referenced by: tests/ci_support/timings.json:3144)
- `tests/skills/test_issue_template_consistency.py` — layout of the 8 issue-body templates and scripts/issue_criteria.py, exist (pytest discovery; referenced by: tests/ci_support/timings.json:3148)
- `tests/skills/test_issue_worker_agents.py` — static tests of issue-worker-t1/t2/t3 agents; helpers imported by other tests (referenced by: tests/skills/test_issue_judge_agents.py:20)
- `tests/skills/test_iteration_clickup_protocol.py` — static checks of sc-iteration-clickup-protocol, SKILL.md exists (referenced by: docs/testing/release/G07-issue-pipeline.md:7)
- `tests/skills/test_iteration_plan_protocol.py` — structure tests of sc-iteration-plan-protocol and agents/iterplan-worker.md, exist (referenced by: docs/designs/sc-iteration-plan.md:15)
- `tests/skills/test_iteration_plan_return_contract.py` — result block of scripts/iterplan.py with fixtures/iteration_plan_return, exist (referenced by: docs/designs/sc-iteration-plan.md:15)
- `tests/skills/test_launch_prompt_handoff.py` — golden tests of templates/launch-prompt.md and orca_worktree.py, exist (referenced by: tests/skills/test_worker_contract.py:8600)
- `tests/skills/test_mcp_proxy_names.py` — guard for proxy MCP tool names over src and plugins trees (referenced by: docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1079)
- `tests/skills/test_model_alias_policy.py` — model alias policy over src/superclaude (referenced by: src/superclaude/skills/sc-issue-protocol/refs/tiers.md:64)
- `tests/skills/test_plan_gate.py` — tests the gate of sc-workflow-protocol/scripts/remediate.py, exists (pytest discovery; referenced by: tests/ci_support/timings.json:3180)
- `tests/skills/test_plan_gate_head.py` — gate checks of the committed HEAD in remediate.py, exists (pytest discovery; referenced by: tests/ci_support/timings.json:3184)
- `tests/skills/test_plan_gate_record_schema.py` — keeps remediate.py row schema equal to approval_record (referenced by: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2069)
- `tests/skills/test_post_release_anchor.py` — tests sc-post-release-protocol/scripts/resolve.py anchor answers, exists (pytest discovery; referenced by: tests/ci_support/timings.json:3192)
- `tests/skills/test_post_release_base_branch.py` — base-branch text of sc-post-release-protocol SKILL.md, exists (referenced by: docs/testing/release/G06-pr-git-closeout.md:7)
- `tests/skills/test_post_release_contract.py` — text contract of post-release SKILL.md and refs/additive-diff.md, exist (pytest discovery; referenced by: tests/ci_support/timings.json:3200)
- `tests/skills/test_post_release_manifest.py` — post-release manifest and report templates plus resolve.py, exist (pytest discovery; referenced by: tests/ci_support/timings.json:3204)
- `tests/skills/test_post_release_resolve.py` — behaviour of post-release scripts/resolve.py, exists (pytest discovery; referenced by: tests/ci_support/timings.json:3208)
- `tests/skills/test_primitive_dual_surface_lookup.py` — dual-surface lookup guard named in the project CLAUDE.md (referenced by: docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:144)
- `tests/skills/test_raw_output_spool_wording.py` — spool wording of reflect, auggie-review and post-release skills, exist (pytest discovery; referenced by: tests/ci_support/timings.json:3216)
- `tests/skills/test_reflect_coverage_parsing.py` — pins sc-reflect-protocol/refs/coverage-mapping.md ID rule, exists (referenced by: docs/testing/release/G03-review-reflect.md:9)
- `tests/skills/test_reflect_input_snapshot.py` — reflect snapshot isolation text, sc-reflect-protocol exists (referenced by: docs/testing/release/G03-review-reflect.md:9)
- `tests/skills/test_release_prep_ends_at_open_pr.py` — text of release-prep and release-testing skills and docs, all exist (pytest discovery; referenced by: tests/ci_support/timings.json:3228)
- `tests/skills/test_release_prep_protocol.py` — pins sc-release-prep-protocol SKILL.md, exists (referenced by: tests/skills/test_release_testing_protocol.py:255)
- `tests/skills/test_release_prep_recovery.py` — ties release-prep skill, refs/prep-items.md, command and tests/release_prep, exist (pytest discovery; referenced by: tests/ci_support/timings.json:3236)
- `tests/skills/test_release_prep_runs_post_release.py` — text contract across release skills, commands/post-release.md exists (referenced by: docs/developer-guide/release-pipeline.md:146)
- `tests/skills/test_release_protocol.py` — tests sc-release-protocol/scripts/release.sh, exists (referenced by: tests/commands/test_release_command.py:23)
- `tests/skills/test_release_testing_baselines.py` — plugin-drift and fork-targeting baselines (referenced by: docs/testing/release/plugin-drift.md:3)
- `tests/skills/test_release_testing_build_template.py` — tests release-testing scripts/build-template.sh, exists (referenced by: tests/ci_support/trials/S-02.txt:4)
- `tests/skills/test_release_testing_coverage.py` — catalogue coverage of templates/catalogue.md, exists (referenced by: docs/designs/sc-release-testing.md:131)
- `tests/skills/test_release_testing_e2e_install.py` — tests docs/testing/release/e2e-install.sh, exists (referenced by: tests/ci_support/trials/S-01.txt:7)
- `tests/skills/test_release_testing_file_tests.py` — tests release-testing scripts/file-tests.sh, exists (referenced by: docs/testing/release/G01-routing-help.md:73)
- `tests/skills/test_release_testing_live_session.py` — tests release-testing scripts/live-session.sh, exists (pytest discovery; referenced by: tests/ci_support/timings.json:3268)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 30 lines of all 50 files were read; test targets were checked for existence by path listing, not by running the tests. The wiring check (pattern `Optional\[Callable|Callable\s*\|\s*None|_(REGISTRY|DISPATCH|HANDLERS|ROUTER|BUILDERS)` in these files) found only a string constant `LIST_DISPATCH` at tests/skills/test_release_testing_build_template.py:461, which is not a dispatch dictionary, so no file is flagged.

## Summary

- DELETE: 0 | REVIEW: 6 | KEEP: 44 | .gitignore: 0
