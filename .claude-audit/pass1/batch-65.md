# Batch 65 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `src/superclaude/templates/documents/GFxAI_Master_Documentation_Template.md` — GFxAI product template; only functional reference found is the install list, tests/unit/test_cli_install.py:299.
- [ ] `src/superclaude/templates/documents/agent_template_analysis.md` — Header says no agent follows it; install test (test_cli_install.py:300) and agent-dispositions.md:58 mention it.
- [ ] `src/superclaude/templates/documents/agent_template_worker.md` — Header says no agent follows it; install test (test_cli_install.py:301) and agent-dispositions.md:59 mention it.
- [ ] `src/superclaude/templates/documents/prd_template.md` — Found no command or skill using it; only other templates link it (tdd_template.md:1299) plus install test.
- [ ] `src/superclaude/templates/documents/readme_template.md` — Found no command or skill using it; only the install test (test_cli_install.py:302) pins it.
- [ ] `src/superclaude/templates/documents/roadmap_template.md` — docs/releases/v6.1.0.md:152 says it still describes the retired task-file flow; install test pins it.
- [ ] `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md` — Depends on DOCUMENTATION_CONTENT_SPEC.md, absent from this repo; only the install test pins it.

## Keep (verified legitimate)
- `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md` — src/superclaude/skills/sc-release-prep-protocol/SKILL.md:23
- `src/superclaude/skills/sc-release-protocol/SKILL.md` — src/superclaude/commands/release.md:78
- `src/superclaude/skills/sc-release-protocol/templates/result.md` — src/superclaude/skills/sc-release-protocol/scripts/release.sh:824
- `src/superclaude/skills/sc-release-split-protocol/SKILL.md` — src/superclaude/commands/release-split.md:105
- `src/superclaude/skills/sc-release-split-protocol/refs/adversarial-integration.md` — src/superclaude/skills/sc-release-split-protocol/SKILL.md:195
- `src/superclaude/skills/sc-release-split-protocol/refs/phase-templates.md` — src/superclaude/skills/sc-release-split-protocol/SKILL.md:195
- `src/superclaude/skills/sc-release-split-protocol/refs/verification-protocol.md` — src/superclaude/skills/sc-release-split-protocol/SKILL.md:332
- `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md` — src/superclaude/commands/swarm-wizard.md:68
- `src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md` — src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:36
- `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md` — src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:48
- `src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md` — src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:123
- `src/superclaude/skills/sc-swarm-wizard-protocol/templates/summary.md` — src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:157
- `src/superclaude/skills/sc-sweep-protocol/SKILL.md` — src/superclaude/commands/sweep.md:51
- `src/superclaude/skills/sc-task-protocol/SKILL.md` — src/superclaude/commands/task.md:104
- `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md` — src/superclaude/commands/troubleshoot.md:84
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/agent-assertions.md` — sc-troubleshoot-protocol/SKILL.md:207; its "parity test not landed" comment looks stale.
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/calibrator-eval-cases.md` — tests/troubleshoot/test_calibrator_eval_cases.py:14
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/contract-enumeration.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:494
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/diagnosability-audit.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:130
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/doc-discovery.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:129
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/effective-input-proof.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:496
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/environment-deltas.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:208
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:20
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/hardening-output-contract.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:92
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/hypothesis-card-template.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:340
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/pipeline-hardening-closure.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:486
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/primitive-differential.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:287
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/probe-packs/read-parse.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:708
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:587
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:136
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/runtime-entrypoint-verification.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:215
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/triage-checklist.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:128
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/unmask-and-sweep.md` — src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:495
- `src/superclaude/skills/sc-workflow-protocol/SKILL.md` — src/superclaude/commands/workflow.md:16
- `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` — src/superclaude/skills/sc-workflow-protocol/SKILL.md:73
- `src/superclaude/skills/sc-workflow-protocol/refs/input-parse.md` — src/superclaude/skills/sc-workflow-protocol/SKILL.md:45
- `src/superclaude/skills/sc-workflow-protocol/refs/overlap-routing.md` — src/superclaude/skills/sc-workflow-protocol/SKILL.md:107
- `src/superclaude/skills/sc-workflow-protocol/refs/phase-templates.md` — src/superclaude/skills/sc-workflow-protocol/SKILL.md:61
- `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` — src/superclaude/skills/sc-workflow-protocol/SKILL.md:73
- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` — src/superclaude/skills/sc-workflow-protocol/SKILL.md:51
- `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` — src/superclaude/skills/sc-workflow-protocol/SKILL.md:107
- `src/superclaude/templates/documents/agent_template_qa.md` — tests/skills/test_review_severity_rule.py:184
- `src/superclaude/templates/documents/operational_guide_template.md` — docs/docs-product/ops/jev-litellm-gateway-operational-guide.md:17

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 7 | KEEP: 43 | .gitignore: 0
