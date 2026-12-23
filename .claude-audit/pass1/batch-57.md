# Batch 57 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `plugins/superclaude/modes/MODE_Business_Panel.md` — Stale copy; plugin build skips `modes/`; drift list (docs/testing/release/plugin-drift.md:58) would need updating.
- [ ] `plugins/superclaude/modes/MODE_DeepResearch.md` — Stale copy; plugin build skips `modes/`; listed at plugin-drift.md:59, which a test checks.
- [ ] `plugins/superclaude/modes/MODE_Orchestration.md` — Stale copy, not built; named by tests/core/test_codegraph_guide.py:141 and plugin-drift.md:60.
- [ ] `plugins/superclaude/modes/MODE_Task_Management.md` — Stale copy; plugin build skips `modes/`; listed at plugin-drift.md:61, which a test checks.
- [ ] `plugins/superclaude/modes/MODE_Token_Efficiency.md` — Identical to source copy; not built; no reference to this plugin path found.

## Keep (verified legitimate)
- `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` — tests/skills/test_spec_panel_review_loop.py:161
- `plugins/superclaude/skills/confidence-check/SKILL.md` — scripts/build_superclaude_plugin.py:76 ships skills; docs/testing/release/plugin-drift.md:62 records it as stale.
- `plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md` — tests/commands/test_closeout_command.py:171 (byte-identical copy check)
- `plugins/superclaude/skills/sc-closeout-protocol/SKILL.md` — tests/commands/test_closeout_command.py:171
- `plugins/superclaude/skills/sc-closeout-protocol/refs/done-check.md` — tests/commands/test_closeout_command.py:171
- `plugins/superclaude/skills/sc-closeout-protocol/refs/result.md` — tests/commands/test_closeout_command.py:171
- `plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md` — tests/commands/test_closeout_command.py:171
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` — tests/commands/test_closeout_command.py:171
- `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md` — tests/commands/test_closeout_command.py:171
- `plugins/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md` — tests/commands/test_closeout_command.py:171
- `plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md` — tests/commands/test_closeout_command.py:171
- `plugins/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md` — tests/commands/test_closeout_command.py:171
- `plugins/superclaude/skills/sc-closeout-protocol/templates/result.md` — tests/commands/test_closeout_command.py:171
- `plugins/superclaude/skills/sc-git-protocol/SKILL.md` — tests/skills/test_git_protocol.py:325 (byte-identical copy check)
- `plugins/superclaude/skills/sc-git-protocol/refs/branch.md` — tests/skills/test_git_protocol.py:325; loaded per sc-git-protocol/SKILL.md:39
- `plugins/superclaude/skills/sc-git-protocol/refs/commit.md` — tests/skills/test_git_protocol.py:325
- `plugins/superclaude/skills/sc-git-protocol/refs/safety.md` — tests/skills/test_git_protocol.py:325
- `plugins/superclaude/skills/sc-git-protocol/refs/status.md` — tests/skills/test_git_protocol.py:325; loaded per sc-git-protocol/SKILL.md:37
- `plugins/superclaude/skills/sc-git-protocol/refs/submodule.md` — tests/skills/test_git_protocol.py:325
- `plugins/superclaude/skills/sc-implement-protocol/SKILL.md` — tests/commands/test_workflow_command.py:220 (byte-identical copy check)
- `plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md` — tests/commands/test_workflow_command.py:220
- `plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md` — tests/commands/test_workflow_command.py:220
- `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` — tests/commands/test_workflow_command.py:220
- `plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` — tests/commands/test_workflow_command.py:220
- `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` — tests/commands/test_workflow_command.py:220
- `plugins/superclaude/skills/sc-implement-protocol/refs/retry.md` — tests/commands/test_workflow_command.py:220
- `plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md` — tests/commands/test_workflow_command.py:220
- `plugins/superclaude/skills/sc-recommend/SKILL.md` — tests/commands/test_routing_plugin_parity.py:35
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` — tests/commands/test_routing_plugin_parity.py:38
- `plugins/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md` — tests/commands/test_routing_plugin_parity.py:35
- `plugins/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md` — tests/commands/test_routing_plugin_parity.py:35
- `plugins/superclaude/skills/sc-recommend/refs/surface-enumeration.md` — tests/commands/test_routing_plugin_parity.py:35
- `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md` — tests/commands/test_workflow_command.py:98 (byte-identical copy check)
- `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` — tests/commands/test_workflow_command.py:98
- `plugins/superclaude/skills/sc-workflow-protocol/refs/input-parse.md` — tests/commands/test_workflow_command.py:98
- `plugins/superclaude/skills/sc-workflow-protocol/refs/overlap-routing.md` — tests/commands/test_workflow_command.py:98
- `plugins/superclaude/skills/sc-workflow-protocol/refs/phase-templates.md` — tests/commands/test_workflow_command.py:98
- `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` — tests/commands/test_workflow_command.py:98
- `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` — tests/commands/test_workflow_command.py:98
- `plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` — tests/commands/test_workflow_command.py:98
- `scripts/README.md` — docs/developer-guide/release-procedure.md:22
- `scripts/dependency_baseline.txt` — scripts/verify_deps.py:25
- `scripts/merged_pr_log_orca_automation.md` — tests/merged_pr_log/test_merged_pr_log.py:778
- `scripts/worktree_cleanup_PROVENANCE.md` — tests/worktree_cleanup/test_runner.py:1198
- `scripts/worktree_cleanup_orca_automation.md` — tests/worktree_cleanup/test_automation_definition.py:12

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 5 | KEEP: 45 | .gitignore: 0
- Tests were not run; test references come from reading or searching the code. Tests are collected from `tests/` (pyproject.toml:103).
