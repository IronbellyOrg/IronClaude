# Batch 61 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `src/superclaude/scripts/README.md`: listed at `tests/unit/test_cli_install.py:165`, but outdated: omits the `ic` launcher and mentions a future v5.0.
- [ ] `src/superclaude/skills/sc-bare-review/refs/templates/bare-review-output.md`: only the install list (`test_cli_install.py:187`) names it; code reads a separate copy (`bare_review.py:35`).

## Keep (verified legitimate)
- `src/superclaude/rules/prompts/agent_library.md`: `src/superclaude/rules/core/ib_agent_core.md:343`; still names a removed command (`CHANGELOG.md:445`).
- `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md`: `tests/skills/test_review_severity_rule.py:187`
- `src/superclaude/rules/prompts/automated_qa_workflow_worker_prompt.md`: `src/superclaude/rules/core/ib_agent_core.md:368`
- `src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md`: `tests/skills/test_review_severity_rule.py:188`
- `src/superclaude/rules/prompts/doc_code_analyst_worker_prompt.md`: `src/superclaude/rules/prompts/agent_library.md:58`
- `src/superclaude/rules/prompts/document_review_loop_prompts.md`: `tests/review/test_review_rules_text.py:9`; identical plugin copy exists.
- `src/superclaude/rules/prompts/documentation_expert_qa_prompt.md`: `tests/skills/test_review_severity_rule.py:189`
- `src/superclaude/rules/prompts/documentation_expert_worker_prompt.md`: `src/superclaude/rules/prompts/agent_library.md:59`
- `src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md`: `tests/skills/test_review_severity_rule.py:190`
- `src/superclaude/rules/prompts/recruiting_expert_worker_prompt.md`: `src/superclaude/rules/prompts/agent_library.md:60`
- `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`: `tests/unit/test_cli_install.py:170`
- `src/superclaude/skills/ccsession-tag/README.md`: `tests/core/test_orca_session_launch_guidance.py:8`
- `src/superclaude/skills/ccsession-tag/SKILL.md`: `tests/unit/test_cli_install.py:171`; retired command, but the folder installs only with this file.
- `src/superclaude/skills/confidence-check/SKILL.md`: `tests/unit/test_cli_install.py:175`
- `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`: `tests/unit/test_cli_install.py:177`
- `src/superclaude/skills/sc-adversarial-protocol/refs/artifact-templates.md`: `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:122`
- `src/superclaude/skills/sc-adversarial-protocol/refs/debate-protocol.md`: `tests/unit/test_cli_install.py:180`
- `src/superclaude/skills/sc-adversarial-protocol/refs/scoring-protocol.md`: `src/superclaude/skills/sc-adversarial-protocol/scripts/validate_scoring.py:21`
- `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`: `tests/unit/test_cli_install.py:183`
- `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md`: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:154`
- `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:324`
- `src/superclaude/skills/sc-auggie-review-protocol/refs/severity-rubric.md`: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:223`
- `src/superclaude/skills/sc-bare-review/SKILL.md`: `tests/unit/test_cli_install.py:186`
- `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`: `tests/unit/test_cli_install.py:188`
- `src/superclaude/skills/sc-brainstorm-protocol/refs/handoff-routing.md`: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:176`
- `src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md`: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:119`
- `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`: `tests/unit/test_cli_install.py:192`
- `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`: `src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md:90`
- `src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md`: `tests/unit/test_cli_install.py:194`; folder loaded by `SKILL.md:67`.
- `src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass2-structural-audit.md`: `tests/unit/test_cli_install.py:195`; folder loaded by `SKILL.md:67`.
- `src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass3-cross-cutting.md`: `tests/unit/test_cli_install.py:196`; folder loaded by `SKILL.md:67`.
- `src/superclaude/skills/sc-cleanup-audit-protocol/rules/verification-protocol.md`: `tests/unit/test_cli_install.py:197`; folder loaded by `SKILL.md:67`.
- `src/superclaude/skills/sc-cleanup-audit-protocol/templates/batch-report.md`: `src/superclaude/agents/audit-analyzer.md:143`
- `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`: `src/superclaude/agents/audit-consolidator.md:129`
- `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md`: `tests/unit/test_cli_install.py:201`; no agent or skill names it.
- `src/superclaude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md`: `src/superclaude/agents/audit-consolidator.md:128`
- `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`: `tests/unit/test_cli_install.py:203`
- `src/superclaude/skills/sc-cli-eval-protocol/refs/create-pipeline.md`: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:70`
- `src/superclaude/skills/sc-cli-eval-protocol/refs/eval-contracts.md`: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:72`
- `src/superclaude/skills/sc-cli-eval-protocol/refs/integration-map.md`: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:71`
- `src/superclaude/skills/sc-cli-eval-protocol/refs/run-pipeline.md`: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:124`
- `src/superclaude/skills/sc-cli-eval-protocol/templates/run-report.md`: `src/superclaude/skills/sc-cli-eval-protocol/refs/run-pipeline.md:70`
- `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`: `src/superclaude/skills/sc-closeout-protocol/SKILL.md:32`; licence record.
- `src/superclaude/skills/sc-closeout-protocol/SKILL.md`: `tests/commands/test_closeout_command.py:12`
- `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md`: `src/superclaude/skills/sc-closeout-protocol/SKILL.md:34`
- `src/superclaude/skills/sc-closeout-protocol/refs/result.md`: `src/superclaude/skills/sc-closeout-protocol/SKILL.md:35`
- `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:65`
- `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt`: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:64`

## Add to .gitignore
- none

## Remaining / Not Audited
- none (classification rests on file openings and reference searches; no tests were run)

## Summary
- DELETE: 0 | REVIEW: 2 | KEEP: 48 | .gitignore: 0
