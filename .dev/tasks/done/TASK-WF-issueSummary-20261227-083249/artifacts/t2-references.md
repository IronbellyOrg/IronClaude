# Reference search before the removals (issue 1788, task 2)

Command: `git grep -n -F '<name>' -- . ':!.dev' ':!.claude-audit'`. Run before the files were removed.

## package.json (root npm wrapper)

No hit reads the removed root file.

- Another file of the same name (any project's `package.json`): `src/superclaude/cli/audit/`, `cli/sweep/probes.py`, the `sc-cleanup-audit-protocol`, `sc-post-release-protocol` and `sc-implement-protocol` skills and their plugin copies, `src/superclaude/agents/`, `core/RULES.md`, `templates/documents/agent_template_analysis.md`, `commands/sc-recommend.md`.
- Test or sample data: `tests/audit/`, `tests/sweep/`, `tests/skills/test_post_release_anchor.py`.
- Dated records: `docs/testing/v6.4.0/`, `docs/testing/v6.4.1/` and any `CHANGELOG.md` hit.
- Design notes about other package files: `docs/designs/`, `docs/architecture/`, `docs/mcp/mcp-integration-policy.md`.
- Hash-pinned rule text that stays true: `CLAUDE.md:54` (says the file is not read).

## return-contract.yaml

Every hit is another file of the same name (the per-run output contract that commands write into their own output folders, in `src/`, `plugins/`, `scripts/`, `tests/` and `docs/`) or a dated record (`CHANGELOG.md`, `docs/testing/`). None reads the root copy. The files are listed below.

## POST-REFLECT-TASK.md

Test or sample data only: `tests/review/test_review_card_convert.py:338-339` (a sample location string). The file moved to `.dev/tasks/archive/TASK-RF-reflect-reviewer-guard-20260622-200400/`.

## superclaude (root wrapper script)

`git grep -n -F superclaude` finds 15270 lines: it is also the package name, so hits are judged by command use. `git grep -n -E '\./superclaude'` finds no line that runs the root script (the hit in `src/superclaude/cli/install_templates.py:148` is a path in a comment).

## Every file that hit, with its hit count (tree before the change)

### package.json
```
CLAUDE.md:1
commands/sc-recommend.md:3
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:5
docs/designs/orchestrator-mode.md:5
docs/mcp/mcp-integration-policy.md:1
docs/testing/v6.4.0/audit.log:1
docs/testing/v6.4.0/post-release-manifest.json:2
docs/testing/v6.4.0/post-release-report.md:3
docs/testing/v6.4.1/post-release-manifest.json:2
docs/testing/v6.4.1/post-release-report.md:3
plugins/superclaude/core/RULES.md:1
plugins/superclaude/skills/sc-implement-protocol/SKILL.md:3
src/superclaude/agents/audit-analyzer.md:2
src/superclaude/agents/audit-scanner.md:1
src/superclaude/agents/rf-qa-qualitative.md:1
src/superclaude/cli/audit/batch_decomposer.py:2
src/superclaude/cli/audit/profiler.py:1
src/superclaude/cli/sweep/probes.py:2
src/superclaude/core/RULES.md:1
src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md:1
src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass2-structural-audit.md:2
src/superclaude/skills/sc-cleanup-audit-protocol/rules/verification-protocol.md:2
src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md:2
src/superclaude/skills/sc-implement-protocol/SKILL.md:3
src/superclaude/skills/sc-post-release-protocol/SKILL.md:2
src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:2
src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:3
src/superclaude/templates/documents/agent_template_analysis.md:1
tests/audit/test_batch_decomposer.py:8
tests/skills/test_post_release_anchor.py:1
tests/sweep/test_probes_allowlist.py:1
tests/sweep/test_readonly.py:1
```

### return-contract.yaml
```
CHANGELOG.md:4
POST-REFLECT-TASK.md:1
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:35
docs/designs/issue-watcher-chain-map.md:1
docs/designs/issue-watcher-live-test.md:1
docs/designs/issue-watcher-status-pipelines.md:1
docs/designs/sc-issue-launch-level-hook.md:1
docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:6
docs/developer-guide/codegraph-integration.md:1
docs/developer-guide/orchestration-cli-internals.md:4
docs/guides/reflect-cli-tools-guide.md:5
docs/memory/reflect/deviation-patterns-issue-774.md:1
docs/memory/reflect/deviation-patterns-issue-926.md:1
docs/reference/complexity-evaluator-evaluation.md:1
docs/swarm/README.md:5
docs/swarm/command-reference.md:8
docs/swarm/lens-catalog.md:1
docs/swarm/observability-procedure.md:12
docs/swarm/operator-runbook.md:1
docs/swarm/oq-resolutions.md:2
docs/swarm/post-release-metrics.md:9
docs/swarm/release-notes-v1.md:2
docs/swarm/rollback-procedure.md:1
docs/swarm/user-guide.md:7
docs/swarm/wizard-guide.md:1
docs/testing/master-51f0c9a1/post-release-manifest.json:1
docs/testing/master-51f0c9a1/sysop/E09-sweep-asks-contract.md:17
docs/testing/master-51f0c9a1/user/D03-codegraph-graph-impact.md:8
docs/testing/master-51f0c9a1/user/D05-plan-implement-troubleshoot.md:4
docs/testing/master-51f0c9a1/user/D06-pr-submit.md:1
docs/testing/master-51f0c9a1/user/D09-reflect.md:23
docs/testing/master-51f0c9a1/user/D10-swarm.md:16
docs/testing/master-51f0c9a1/user/D13-cleanup-audit-swarm-wizard.md:8
docs/testing/release/G02-plan-implement.md:3
docs/testing/release/G03-review-reflect.md:1
docs/testing/release/G09-swarm.md:2
docs/testing/release/G12-graph-context.md:2
docs/testing/v5.0.0/post-release-manifest.json:1
docs/testing/v5.0.0/user/D03-codegraph-graph-impact.md:7
docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md:4
docs/testing/v5.0.0/user/D12-reflect.md:23
docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:12
docs/testing/v5.0.0/user/D14-swarm.md:15
docs/testing/v6.0.0/post-release-manifest.json:1
docs/testing/v6.4.0/post-release-manifest.json:1
docs/testing/v6.4.0/sysop/E09-sweep-asks-contract.md:17
docs/testing/v6.4.0/sysop/E19-implement-unattended.md:13
docs/testing/v6.4.0/user/D03-codegraph-graph-impact.md:8
docs/testing/v6.4.0/user/D05-plan-implement-troubleshoot.md:16
docs/testing/v6.4.0/user/D06-pr-submit.md:1
docs/testing/v6.4.0/user/D09-reflect.md:23
docs/testing/v6.4.0/user/D10-swarm.md:18
docs/testing/v6.4.0/user/D13-cleanup-audit-swarm-wizard.md:8
docs/testing/v6.4.0/user/D15-spec-panel-stoprule.md:2
docs/testing/v6.4.1/post-release-manifest.json:1
docs/user-guide/brainstorm.md:2
docs/user-guide/cli-groups.md:1
docs/user-guide/codegraph.md:2
docs/user-guide/commands.md:8
docs/user-guide/flags.md:3
docs/user-guide/observer.md:1
docs/user-guide/orchestrator-mode.md:3
plugins/superclaude/commands/implement.md:4
plugins/superclaude/commands/recommend.md:2
plugins/superclaude/commands/spec-panel-stoprule.md:2
plugins/superclaude/commands/workflow.md:3
plugins/superclaude/skills/sc-implement-protocol/SKILL.md:2
plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:1
plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md:3
plugins/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:2
plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:6
plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:2
plugins/superclaude/skills/sc-workflow-protocol/SKILL.md:3
plugins/superclaude/skills/sc-workflow-protocol/refs/input-parse.md:3
plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md:3
plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:4
plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:24
scripts/reflect_shadow_exit.py:2
scripts/reflect_stage0a_replay.py:4
scripts/reflect_verdict_replay.py:3
src/superclaude/cli/contract.py:2
src/superclaude/cli/reflect/__init__.py:1
src/superclaude/cli/reflect/commands.py:1
src/superclaude/cli/reflect/contract.py:2
src/superclaude/cli/reflect/ensemble.py:3
src/superclaude/cli/reflect/models.py:2
src/superclaude/cli/reflect/panel_lint.py:4
src/superclaude/cli/review/handoff/engine.py:1
src/superclaude/cli/review/manifest.py:5
src/superclaude/cli/review/manifest_cmd.py:1
src/superclaude/cli/swarm/__init__.py:1
src/superclaude/cli/swarm/commands.py:8
src/superclaude/cli/swarm/models.py:4
src/superclaude/cli/swarm/preflight.py:6
src/superclaude/cli/swarm/reduce.py:8
src/superclaude/cli/sweep/models.py:2
src/superclaude/cli/sweep/probes.py:3
src/superclaude/commands/adversarial.md:1
src/superclaude/commands/analyze.md:1
src/superclaude/commands/auggie-review.md:1
src/superclaude/commands/brainstorm.md:2
src/superclaude/commands/business-panel.md:1
src/superclaude/commands/cleanup-audit.md:3
src/superclaude/commands/cleanup.md:1
src/superclaude/commands/cli-eval.md:1
src/superclaude/commands/decide.md:1
src/superclaude/commands/design.md:1
src/superclaude/commands/document.md:1
src/superclaude/commands/explain.md:1
src/superclaude/commands/graph.md:3
src/superclaude/commands/impact.md:3
src/superclaude/commands/implement.md:4
src/superclaude/commands/init-lite.md:2
src/superclaude/commands/recommend.md:2
src/superclaude/commands/reflect.md:1
src/superclaude/commands/release-split.md:1
src/superclaude/commands/research.md:1
src/superclaude/commands/spec-panel-stoprule.md:2
src/superclaude/commands/spec-panel.md:1
src/superclaude/commands/task.md:2
src/superclaude/commands/test.md:1
src/superclaude/commands/troubleshoot.md:4
src/superclaude/commands/workflow.md:3
src/superclaude/core/HOW-WE-WORK.md:2
src/superclaude/core/WORKER-CONTRACT.md:4
src/superclaude/skills/sc-adversarial-protocol/SKILL.md:3
src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:1
src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md:1
src/superclaude/skills/sc-bare-review/SKILL.md:1
src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:4
src/superclaude/skills/sc-brainstorm-protocol/refs/handoff-routing.md:2
src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:2
src/superclaude/skills/sc-crash-recovery/refs/pipelines.md:1
src/superclaude/skills/sc-decide-protocol/SKILL.md:1
src/superclaude/skills/sc-graph-protocol/SKILL.md:4
src/superclaude/skills/sc-impact-protocol/SKILL.md:6
src/superclaude/skills/sc-implement-protocol/SKILL.md:2
src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:1
src/superclaude/skills/sc-implement-protocol/refs/unattended.md:3
src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:2
src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:6
src/superclaude/skills/sc-init-lite-protocol/SKILL.md:4
src/superclaude/skills/sc-issue-protocol/refs/claim.md:1
src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:1
src/superclaude/skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md:1
src/superclaude/skills/sc-reflect-protocol/SKILL.md:23
src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md:4
src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md:1
src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md:3
src/superclaude/skills/sc-reflect-protocol/refs/report-template.md:1
src/superclaude/skills/sc-release-split-protocol/SKILL.md:1
src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:4
src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md:5
src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md:3
src/superclaude/skills/sc-swarm-wizard-protocol/templates/summary.md:1
src/superclaude/skills/sc-task-protocol/SKILL.md:2
src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:7
src/superclaude/skills/sc-troubleshoot-protocol/refs/diagnosability-audit.md:2
src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md:2
src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:1
src/superclaude/skills/sc-workflow-protocol/SKILL.md:3
src/superclaude/skills/sc-workflow-protocol/refs/input-parse.md:3
src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:3
src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:4
src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:24
tests/cli/reflect/conftest.py:4
tests/cli/reflect/test_ensemble_fallback_engage.py:1
tests/cli/reflect/test_ensemble_stub_integration.py:7
tests/cli/reflect/test_ensemble_unit.py:2
tests/cli/reflect/test_panel_contract_lint.py:8
tests/cli/reflect/test_panel_engine.py:4
tests/cli/reflect/test_shadow_exit_script.py:4
tests/cli/reflect/test_shadow_skill_contract.py:1
tests/cli/reflect/test_verdict_mapping.py:1
tests/cli/reflect/test_verdict_replay_script.py:6
tests/cli/reflect/test_writeback.py:2
tests/cli/test_contract_keep.py:16
tests/commands/test_auggie_review_engine.py:1
tests/commands/test_graph_command.py:2
tests/commands/test_impact_command.py:3
tests/pr_submit/fixtures/codex-findings-pr336.json:3
tests/review/test_reflect_stage0a_replay.py:1
tests/review/test_review_manifest.py:1
tests/skills/fixtures/stoprule/ctl-r1/spec-v2.md:11
tests/skills/fixtures/stoprule/ctl-r1/spec-v3.md:11
tests/skills/test_implement_unattended.py:3
tests/skills/test_implement_unattended_report.py:22
tests/skills/test_issue_protocol.py:2
tests/skills/test_issue_worker_agents.py:1
tests/skills/test_plan_gate.py:5
tests/skills/test_plan_gate_head.py:3
tests/skills/test_plan_gate_record_schema.py:1
tests/skills/test_spec_panel_stoprule.py:2
tests/skills/test_spec_panel_stoprule_unattended.py:1
tests/skills/test_task_workspace_smoke.py:2
tests/skills/test_worker_contract.py:10
tests/skills/test_workflow_archive.py:3
tests/skills/test_workflow_remediation.py:66
tests/swarm/fixtures/bare_review_v1/golden/README.md:2
tests/swarm/test_amalgamation_modes.py:6
tests/swarm/test_bare_review_golden_regen.py:5
tests/swarm/test_bare_review_parity.py:3
tests/swarm/test_battle_resume_20261120.py:6
tests/swarm/test_commands_run.py:17
tests/swarm/test_contract_emission.py:4
tests/swarm/test_done_sentinel.py:17
tests/swarm/test_e2e_user_guide.py:3
tests/swarm/test_imm6_atomic_write.py:5
tests/swarm/test_inv007_empty_pool.py:4
tests/swarm/test_non_claude_caller.py:1
tests/swarm/test_normalize.py:5
tests/swarm/test_raw_retention.py:3
tests/swarm/test_reduce.py:2
tests/swarm/test_result_contract.py:2
tests/swarm/test_resume_context.py:25
tests/swarm/test_resume_crash_recovery.py:6
tests/swarm/test_sentinel_artifacts_caller.py:1
tests/swarm/test_status_cmd.py:1
tests/swarm/test_swarm_run_inputs.py:1
tests/swarm/test_three_layer_artifacts.py:4
tests/swarm/test_tmux_detached.py:5
tests/sweep/conftest.py:2
tests/sweep/fixtures/ask-format-coverage.jsonl:1
tests/sweep/test_asks.py:1
tests/sweep/test_classify.py:22
tests/sweep/test_inbox_source.py:1
tests/sweep/test_probes_allowlist.py:81
tests/sweep/test_project_scope.py:1
tests/sweep/test_readonly.py:5
tests/sweep/test_report.py:7
tests/test_precommit_evidence_exclusions.py:3
tests/test_progress.py:2
```

### POST-REFLECT-TASK.md
```
tests/review/test_review_card_convert.py:2
```
