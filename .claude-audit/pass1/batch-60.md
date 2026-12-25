# Batch 60 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `skills/confidence-check/SKILL.md` — third copy of the confidence-check skill (others in `src/superclaude/skills/` and `plugins/superclaude/skills/`). The root `skills/` folder is only a fallback at src/superclaude/cli/install_skill.py:95, tried after the packaged copy, so it looks shadowed; not in the wheel (pyproject.toml:74-78).

## Keep (verified legitimate)

- `plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md` — plugin copy of the unattended-run rules (referenced by: plugins/superclaude/skills/sc-implement-protocol/SKILL.md:20; plugins/superclaude/commands/implement.md:101)
- `plugins/superclaude/skills/sc-recommend/SKILL.md` — plugin copy of the recommend skill (referenced by: tests/commands/test_routing_plugin_parity.py:17)
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` — plugin copy of the routing guide, pinned to the source copy (referenced by: tests/core/test_how_we_work_routing_table.py:1110)
- `plugins/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md` — rubric for when to delegate (referenced by: plugins/superclaude/skills/sc-recommend/SKILL.md:190)
- `plugins/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md` — search targets for `--plugin` mode (referenced by: plugins/superclaude/skills/sc-recommend/SKILL.md:285)
- `plugins/superclaude/skills/sc-recommend/refs/surface-enumeration.md` — how to list installed primitives (referenced by: plugins/superclaude/skills/sc-recommend/SKILL.md:132)
- `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md` — plugin copy of the workflow skill (referenced by: tests/commands/test_workflow_command.py:94)
- `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` — plan template (referenced by: plugins/superclaude/skills/sc-workflow-protocol/SKILL.md:73)
- `plugins/superclaude/skills/sc-workflow-protocol/refs/input-parse.md` — input and flag validation rules (referenced by: plugins/superclaude/skills/sc-workflow-protocol/SKILL.md:45)
- `plugins/superclaude/skills/sc-workflow-protocol/refs/overlap-routing.md` — handoff rules to neighbour commands (referenced by: plugins/superclaude/skills/sc-workflow-protocol/SKILL.md:107)
- `plugins/superclaude/skills/sc-workflow-protocol/refs/phase-templates.md` — phase skeleton per strategy (referenced by: plugins/superclaude/skills/sc-workflow-protocol/SKILL.md:61)
- `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` — plan schema and gates (referenced by: plugins/superclaude/skills/sc-workflow-protocol/SKILL.md:73)
- `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` — plan repair rules (referenced by: plugins/superclaude/skills/sc-workflow-protocol/SKILL.md:91; tests/skills/test_issue_worker_agents.py:907)
- `plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` — result file format (referenced by: plugins/superclaude/skills/sc-workflow-protocol/SKILL.md:107)
- `scripts/README.md` — scripts folder guide, cited as the source for "not published to PyPI" (referenced by: docs/developer-guide/release-procedure.md:22)
- `scripts/dependency_baseline.txt` — allowed-dependency list for `make verify-deps` (referenced by: scripts/verify_deps.py:25; .github/workflows/test.yml:80)
- `scripts/merged_pr_log_orca_automation.md` — definition of the scheduled merged-PR log job, not switched on (referenced by: tests/merged_pr_log/test_merged_pr_log.py:778)
- `scripts/worktree_cleanup_PROVENANCE.md` — licence and source record for the cleanup script (referenced by: scripts/worktree_cleanup.py:6; tests/worktree_cleanup/test_runner.py:1198)
- `scripts/worktree_cleanup_orca_automation.md` — definition of the daily cleanup job, not switched on (referenced by: tests/worktree_cleanup/test_automation_definition.py:12; docs/user-guide/commands.md:972)
- `src/superclaude/agents/README.md` — maintainer note for the agents folder, deliberately skipped by the installer (referenced by: src/superclaude/cli/install_agents.py:14)
- `src/superclaude/agents/audit-analyzer.md` — Pass 2 audit agent (referenced by: src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68)
- `src/superclaude/agents/audit-comparator.md` — Pass 3 audit agent (referenced by: src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68)
- `src/superclaude/agents/audit-consolidator.md` — audit report merger agent (referenced by: src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:70)
- `src/superclaude/agents/audit-scanner.md` — Pass 1 audit agent (referenced by: src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68)
- `src/superclaude/agents/audit-validator.md` — audit spot-check agent (referenced by: src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:69)
- `src/superclaude/agents/auggie-reviewer.md` — second reviewer for deep Augment reviews (referenced by: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:206)
- `src/superclaude/agents/backend-architect.md` — backend design persona (referenced by: src/superclaude/commands/pm.md:66; src/superclaude/skills/sc-pm-protocol/SKILL.md:64)
- `src/superclaude/agents/confidence-calibrator.md` — blind re-grader of hypothesis cards (referenced by: src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:343)
- `src/superclaude/agents/debate-orchestrator.md` — process manager of the adversarial debate (referenced by: src/superclaude/skills/sc-adversarial-protocol/SKILL.md:127)
- `src/superclaude/agents/decide-collector.md` — evidence collector of the Decide pipeline (referenced by: src/superclaude/cli/review/decide/pipeline/resolve.py:42)
- `src/superclaude/agents/decide-grader.md` — grader of the Decide pipeline (referenced by: src/superclaude/cli/review/decide/pipeline/resolve.py:42)
- `src/superclaude/agents/decide-reader.md` — blind reader of the Decide pipeline (referenced by: src/superclaude/cli/review/decide/pipeline/resolve.py:42)
- `src/superclaude/agents/decide-seat-claude-sonnet-5-6.md` — Decide panel seat for one model (referenced by: tests/agents/test_agent_frontmatter_policy.py:265; name built by rule at resolve.py:50)
- `src/superclaude/agents/decide-seat-glm-5-4.md` — Decide panel seat for one model (referenced by: tests/agents/test_agent_frontmatter_policy.py:266; tests/review/decide/test_run.py:190)
- `src/superclaude/agents/decide-seat-gpt-6-1-sol.md` — Decide panel seat for one model (referenced by: tests/agents/test_agent_frontmatter_policy.py:267; name built by rule at resolve.py:50)
- `src/superclaude/agents/decide-seat-gpt-6-1-terra.md` — Decide panel seat for one model (referenced by: tests/agents/test_agent_frontmatter_policy.py:268; name built by rule at resolve.py:50)
- `src/superclaude/agents/decide-seat-gpt-6-luna.md` — Decide panel seat, also the direct seat for one configuration (referenced by: src/superclaude/cli/review/decide/pipeline/resolve.py:39)
- `src/superclaude/agents/decide-seat-grok-4-7.md` — Decide panel seat for one model (referenced by: tests/agents/test_agent_frontmatter_policy.py:270; name built by rule at resolve.py:50)
- `src/superclaude/agents/decide-seat-muse-ember-1-1.md` — Decide panel seat for one model (referenced by: tests/agents/test_agent_frontmatter_policy.py:271; name built by rule at resolve.py:50)
- `src/superclaude/agents/decide-seat-muse-wonder-1-0.md` — Decide panel seat for one model (referenced by: tests/agents/test_agent_frontmatter_policy.py:272; name built by rule at resolve.py:50)
- `src/superclaude/agents/decide-seat-muse-wonder-full-1-0.md` — Decide panel seat for one model (referenced by: tests/agents/test_agent_frontmatter_policy.py:273; name built by rule at resolve.py:50)
- `src/superclaude/agents/decide-seat-qwen4-max.md` — Decide panel seat, also the direct seat for one configuration (referenced by: src/superclaude/cli/review/decide/pipeline/resolve.py:38)
- `src/superclaude/agents/deep-research-agent.md` — research specialist used by the research command (referenced by: src/superclaude/commands/research.md:7)
- `src/superclaude/agents/deep-research.md` — research specialist with a near-identical header to deep-research-agent; both ruled "keep" in docs/developer-guide/agent-dispositions.md:29 (referenced by: src/superclaude/commands/agent.md:36)
- `src/superclaude/agents/devops-architect.md` — infrastructure design persona (referenced by: src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:388)
- `src/superclaude/agents/eval-docs-loader.md` — loads current eval docs before an eval run (referenced by: src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:52)
- `src/superclaude/agents/eval-run-reporter.md` — reports eval run results (referenced by: src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:166)
- `src/superclaude/agents/eval-suite-author.md` — writes eval suite files (referenced by: src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:100)
- `src/superclaude/agents/evidence-validator.md` — re-checks citations in a draft report (referenced by: src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:532)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 12 to 40 lines of all 50 files were read. No Python files in this batch, so the wiring check did not apply. Not checked: byte-level drift between the `plugins/` copies and their `src/` twins, and whether the three confidence-check copies differ (both are Pass 3 matters).

## Summary

- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
