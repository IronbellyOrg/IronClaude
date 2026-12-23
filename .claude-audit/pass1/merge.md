# Merge candidates

Byte-identical files found by a hash check. The full comparison pass (pass 3) was not run, so files that
are only similar are not listed. Some copies are deliberate: check before merging.

## Identical groups outside the plugin copy (5)

- `plugins/superclaude/skills/confidence-check/confidence.ts` = `skills/confidence-check/confidence.ts`
- `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` = `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` = `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`
- `src/superclaude/rules/core/anti_hallucination_task_completion_rules.md` = `src/superclaude/rules/core/anti_sycophancy.md`
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-01-m.md` = `tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/bare-review-01-m.md` = `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/bare-review-01-m.md`
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-02-m.md` = `tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/bare-review-02-m.md` = `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/bare-review-02-m.md`

## Plugin folder copies identical to their source file (88 pairs)

`plugins/superclaude/` is a copy of `src/superclaude/`.

- `plugins/superclaude/agents/devops-architect.md` = `src/superclaude/agents/devops-architect.md`
- `plugins/superclaude/agents/finding-grader.md` = `src/superclaude/agents/finding-grader.md`
- `plugins/superclaude/agents/implement-retry-adviser.md` = `src/superclaude/agents/implement-retry-adviser.md`
- `plugins/superclaude/agents/pm-agent.md` = `src/superclaude/agents/pm-agent.md`
- `plugins/superclaude/agents/repo-index.md` = `src/superclaude/agents/repo-index.md`
- `plugins/superclaude/agents/requirements-analyst.md` = `src/superclaude/agents/requirements-analyst.md`
- `plugins/superclaude/agents/workflow-reviser.md` = `src/superclaude/agents/workflow-reviser.md`
- `plugins/superclaude/commands/agent.md` = `src/superclaude/commands/agent.md`
- `plugins/superclaude/commands/closeout.md` = `src/superclaude/commands/closeout.md`
- `plugins/superclaude/commands/git.md` = `src/superclaude/commands/git.md`
- `plugins/superclaude/commands/help.md` = `src/superclaude/commands/help.md`
- `plugins/superclaude/commands/implement.md` = `src/superclaude/commands/implement.md`
- `plugins/superclaude/commands/pm.md` = `src/superclaude/commands/pm.md`
- `plugins/superclaude/commands/recommend.md` = `src/superclaude/commands/recommend.md`
- `plugins/superclaude/commands/spec-panel-stoprule.md` = `src/superclaude/commands/spec-panel-stoprule.md`
- `plugins/superclaude/commands/workflow.md` = `src/superclaude/commands/workflow.md`
- `plugins/superclaude/core/CODEGRAPH.md` = `src/superclaude/core/CODEGRAPH.md`
- `plugins/superclaude/core/PRINCIPLES.md` = `src/superclaude/core/PRINCIPLES.md`
- `plugins/superclaude/core/RULES.md` = `src/superclaude/core/RULES.md`
- `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh` = `src/superclaude/hooks/scripts/auggie-flag-clear.sh`
- `plugins/superclaude/hooks/scripts/block-bare-python.sh` = `src/superclaude/hooks/scripts/block-bare-python.sh`
- `plugins/superclaude/hooks/scripts/codegraph-session-start.sh` = `src/superclaude/hooks/scripts/codegraph-session-start.sh`
- `plugins/superclaude/hooks/scripts/freshness-subagent-stop.sh` = `src/superclaude/hooks/scripts/freshness-subagent-stop.sh`
- `plugins/superclaude/hooks/scripts/launch-job-identity.sh` = `src/superclaude/hooks/scripts/launch-job-identity.sh`
- `plugins/superclaude/hooks/scripts/launch-level-guard.sh` = `src/superclaude/hooks/scripts/launch-level-guard.sh`
- `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` = `src/superclaude/hooks/scripts/launch-level-pre-push.sh`
- `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` = `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`
- `plugins/superclaude/hooks/scripts/run-ledger-record.sh` = `src/superclaude/hooks/scripts/run-ledger-record.sh`
- `plugins/superclaude/mcp/configs/context7.json` = `src/superclaude/mcp/configs/context7.json`
- `plugins/superclaude/mcp/configs/morphllm.json` = `src/superclaude/mcp/configs/morphllm.json`
- `plugins/superclaude/modes/MODE_Brainstorming.md` = `src/superclaude/modes/MODE_Brainstorming.md`
- `plugins/superclaude/modes/MODE_Introspection.md` = `src/superclaude/modes/MODE_Introspection.md`
- `plugins/superclaude/modes/MODE_Token_Efficiency.md` = `src/superclaude/modes/MODE_Token_Efficiency.md`
- `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` = `src/superclaude/rules/prompts/document_review_loop_prompts.md`
- `plugins/superclaude/scripts/clean_command_names.py` = `src/superclaude/scripts/clean_command_names.py`
- `plugins/superclaude/scripts/session-init.sh` = `src/superclaude/scripts/session-init.sh`
- `plugins/superclaude/skills/sc-closeout-protocol/LICENSE` = `src/superclaude/skills/sc-closeout-protocol/LICENSE`
- `plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md` = `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`
- `plugins/superclaude/skills/sc-closeout-protocol/SKILL.md` = `src/superclaude/skills/sc-closeout-protocol/SKILL.md`
- `plugins/superclaude/skills/sc-closeout-protocol/refs/done-check.md` = `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md`
- `plugins/superclaude/skills/sc-closeout-protocol/refs/result.md` = `src/superclaude/skills/sc-closeout-protocol/refs/result.md`
- `plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md` = `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` = `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh`
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` = `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt`
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` = `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`
- `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md` = `src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`
- `plugins/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md` = `src/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md`
- `plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md` = `src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`
- `plugins/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md` = `src/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md`
- `plugins/superclaude/skills/sc-closeout-protocol/templates/result.md` = `src/superclaude/skills/sc-closeout-protocol/templates/result.md`
- `plugins/superclaude/skills/sc-git-protocol/SKILL.md` = `src/superclaude/skills/sc-git-protocol/SKILL.md`
- `plugins/superclaude/skills/sc-git-protocol/refs/branch.md` = `src/superclaude/skills/sc-git-protocol/refs/branch.md`
- `plugins/superclaude/skills/sc-git-protocol/refs/commit.md` = `src/superclaude/skills/sc-git-protocol/refs/commit.md`
- `plugins/superclaude/skills/sc-git-protocol/refs/safety.md` = `src/superclaude/skills/sc-git-protocol/refs/safety.md`
- `plugins/superclaude/skills/sc-git-protocol/refs/status.md` = `src/superclaude/skills/sc-git-protocol/refs/status.md`
- `plugins/superclaude/skills/sc-git-protocol/refs/submodule.md` = `src/superclaude/skills/sc-git-protocol/refs/submodule.md`
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py` = `src/superclaude/skills/sc-git-protocol/scripts/vcs.py`
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` = `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` = `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py` = `src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py`
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py` = `src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py`
- `plugins/superclaude/skills/sc-implement-protocol/SKILL.md` = `src/superclaude/skills/sc-implement-protocol/SKILL.md`
- `plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md` = `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md`
- `plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md` = `src/superclaude/skills/sc-implement-protocol/refs/evidence.md`
- `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` = `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`
- `plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` = `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`
- `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` = `src/superclaude/skills/sc-implement-protocol/refs/qa.md`
- `plugins/superclaude/skills/sc-implement-protocol/refs/retry.md` = `src/superclaude/skills/sc-implement-protocol/refs/retry.md`
- `plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md` = `src/superclaude/skills/sc-implement-protocol/refs/unattended.md`
- `plugins/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py` = `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`
- `plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` = `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py`
- `plugins/superclaude/skills/sc-recommend/SKILL.md` = `src/superclaude/skills/sc-recommend/SKILL.md`
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` = `src/superclaude/core/HOW-WE-WORK.md`
- `plugins/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md` = `src/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md`
- `plugins/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md` = `src/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md`
- `plugins/superclaude/skills/sc-recommend/refs/surface-enumeration.md` = `src/superclaude/skills/sc-recommend/refs/surface-enumeration.md`
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` = `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json` = `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json`
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md` = `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` = `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`
- `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md` = `src/superclaude/skills/sc-workflow-protocol/SKILL.md`
- `plugins/superclaude/skills/sc-workflow-protocol/refs/input-parse.md` = `src/superclaude/skills/sc-workflow-protocol/refs/input-parse.md`
- `plugins/superclaude/skills/sc-workflow-protocol/refs/overlap-routing.md` = `src/superclaude/skills/sc-workflow-protocol/refs/overlap-routing.md`
- `plugins/superclaude/skills/sc-workflow-protocol/refs/phase-templates.md` = `src/superclaude/skills/sc-workflow-protocol/refs/phase-templates.md`
- `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` = `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`
- `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`
- `plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` = `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`
- `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` = `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`
