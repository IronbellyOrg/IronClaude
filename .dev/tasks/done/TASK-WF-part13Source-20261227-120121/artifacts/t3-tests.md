argv: uv run pytest tests/hooks tests/identity tests/skills tests/cli/test_verify_sync_hooks.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=260 of=563 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-120121/t3-tests-20261227T133835Z-eddbc030.log sha256=eddbc03034d7a2d7b9abf1ec075ac678d72a60a35c2bfec70a3b343b6b6def34 bytes=35053 lines=563 redactions=0
@@ raw 293-549 sha256=a647d05366211200a62de6871e767dd4b22791580566e2458effbc8a33d8b13b
=================================== FAILURES ===================================
________________________ test_V1_clean_tree_exits_zero _________________________
tests/cli/test_verify_sync_hooks.py:158: in test_V1_clean_tree_exits_zero
    assert result.returncode == 0, result.stdout + result.stderr
E   AssertionError: 🔍 Verifying src/superclaude/ ↔ .claude/ sync...
E     
E     === Skills ===
E       ✅ ccsession-tag
E       ✅ confidence-check
E       ✅ sc-adversarial-protocol
E       ✅ sc-auggie-review-protocol
E       ✅ sc-bare-review
E       ✅ sc-brainstorm-protocol
E       ✅ sc-cleanup-audit-protocol
E       ✅ sc-cli-eval-protocol
E       ✅ sc-closeout-protocol
E       ⚠️  DIFFERS: sc-coordinator-protocol
E           Only in .claude/skills/sc-coordinator-protocol/templates: entry.md
E       ✅ sc-crash-recovery
E       ✅ sc-decide-protocol
E       ✅ sc-git-protocol
E       ✅ sc-graph-protocol
E       ✅ sc-handoff-protocol
E       ✅ sc-impact-protocol
E       ✅ sc-implement-protocol
E       ✅ sc-init-lite-protocol
E       ✅ sc-issue-protocol
E       ✅ sc-iteration-clickup-protocol
E       ✅ sc-iteration-plan-protocol
E       ✅ sc-pm-protocol
E       ✅ sc-post-release-protocol
E       ✅ sc-pr-submit-protocol
E       ✅ sc-recommend
E       ✅ sc-reflect-protocol
E       ✅ sc-release-pipeline-protocol
E       ✅ sc-release-prep-protocol
E       ✅ sc-release-protocol
E       ✅ sc-release-split-protocol
E       ✅ sc-release-testing-protocol
E       ✅ sc-spec-panel-stoprule-protocol
E       ✅ sc-swarm-wizard-protocol
E       ✅ sc-sweep-protocol
E       ✅ sc-task-protocol
E       ✅ sc-troubleshoot-protocol
E       ✅ sc-validate-tests-protocol
E       ✅ sc-workflow-protocol
E     
E     === Agents ===
E       ✅ audit-analyzer.md
E       ✅ audit-comparator.md
E       ✅ audit-consolidator.md
E       ✅ audit-scanner.md
E       ✅ audit-validator.md
E       ✅ auggie-reviewer.md
E       ✅ backend-architect.md
E       ✅ confidence-calibrator.md
E       ✅ debate-orchestrator.md
E       ✅ decide-collector.md
E       ✅ decide-grader.md
E       ✅ decide-reader.md
E       ✅ decide-seat-claude-sonnet-5-6.md
E       ✅ decide-seat-glm-5-4.md
E       ✅ decide-seat-gpt-6-1-sol.md
E       ✅ decide-seat-gpt-6-1-terra.md
E       ✅ decide-seat-gpt-6-luna.md
E       ✅ decide-seat-grok-4-7.md
E       ✅ decide-seat-muse-ember-1-1.md
E       ✅ decide-seat-muse-wonder-1-0.md
E       ✅ decide-seat-muse-wonder-full-1-0.md
E       ✅ decide-seat-qwen4-max.md
E       ✅ deep-research-agent.md
E       ✅ deep-research.md
E       ✅ devops-architect.md
E       ✅ eval-docs-loader.md
E       ✅ eval-run-reporter.md
E       ✅ eval-suite-author.md
E       ✅ evidence-validator.md
E       ✅ finding-grader.md
E       ✅ handoff-claude-haiku.md
E       ✅ handoff-gpt-6-1-sol.md
E       ✅ handoff-gpt-6-1-terra.md
E       ✅ handoff-gpt-6-luna.md
E       ✅ handoff-grok-4-7.md
E       ✅ handoff-muse-ember-1-1.md
E       ✅ handoff-muse-spark-1-3.md
E       ✅ handoff-muse-wonder-1-0.md
E       ✅ handoff-qwen4-max.md
E       ✅ implement-retry-adviser.md
E       ✅ issue-allowed-files.md
E       ✅ issue-estimator.md
E       ✅ issue-judge-t2.md
E       ✅ issue-worker-t1.md
E       ✅ issue-worker-t2.md
E       ✅ issue-worker-t3.md
E       ✅ iterplan-worker.md
E       ✅ merge-executor.md
E       ✅ performance-engineer.md
E       ✅ pm-agent.md
E       ✅ python-expert.md
E       ✅ quality-engineer.md
E       ✅ refactoring-expert.md
E       ✅ reflect-reviewer.md
E       ✅ repo-index.md
E       ✅ requirements-analyst.md
E       ✅ reuse-auditor.md
E       ✅ rf-qa-qualitative.md
E       ✅ rf-qa.md
E       ✅ root-cause-analyst.md
E       ✅ security-engineer.md
E       ✅ self-review.md
E       ✅ socratic-mentor.md
E       ✅ system-architect.md
E       ✅ technical-writer.md
E       ✅ troubleshoot-analyst.md
E       ✅ workflow-reviser.md
E     
E     === Commands ===
E       ✅ adversarial.md
E       ✅ agent.md
E       ✅ analyze.md
E       ✅ auggie-review.md
E       ✅ brainstorm.md
E       ✅ business-panel.md
E       ✅ cleanup-audit.md
E       ✅ cleanup.md
E       ✅ cli-eval.md
E       ✅ closeout.md
E       ✅ coordinator.md
E       ✅ decide.md
E       ✅ design.md
E       ✅ document.md
E       ✅ explain.md
E       ✅ git.md
E       ✅ graph.md
E       ✅ handoff.md
E       ✅ help.md
E       ✅ impact.md
E       ✅ implement.md
E       ✅ init-lite.md
E       ✅ issue.md
E       ✅ iteration-clickup.md
E       ✅ iteration-plan.md
E       ✅ pm.md
E       ✅ post-release.md
E       ✅ pr-submit.md
E       ✅ recommend.md
E       ✅ reflect.md
E       ✅ release-pipeline.md
E       ✅ release-prep.md
E       ✅ release-split.md
E       ✅ release-testing.md
E       ✅ release.md
E       ✅ research.md
E       ✅ spec-panel-stoprule.md
E       ✅ spec-panel.md
E       ✅ swarm-wizard.md
E       ✅ sweep.md
E       ✅ task.md
E       ✅ test.md
E       ✅ troubleshoot.md
E       ✅ validate-tests.md
E       ✅ workflow.md
E       ✅ worktrees.md
E     
E     === Hooks ===
E       ✅ ask-format-check.sh
E       ✅ auggie-flag-clear.sh
E       ✅ block-bare-python.sh
E       ✅ block-detached-background.sh
E       ✅ codegraph-session-start.sh
E       ✅ estimate-agent-guard.sh
E       ✅ freshness-file-changed.sh
E       ✅ freshness-post-read.sh
E       ✅ freshness-pre-edit.sh
E       ✅ freshness-session-start.sh
E       ✅ freshness-subagent-start.sh
E       ✅ freshness-subagent-stop.sh
E       ✅ freshness-user-prompt.sh
E       ✅ launch-job-identity.sh
E       ✅ launch-level-guard.sh
E       ✅ launch-level-pre-push.sh
E       ✅ reject-workspace-writes.sh
E       ✅ require-orca-worktree-agent.sh
E       ✅ run-ledger-record.sh
E       ✅ sc-recommend-phase0.sh
E       ✅ worker-stop-guard.sh
E       ✅ pragmatic-subagent.js
E     
E     === Templates ===
E       ✅ workflow/05_prd_template.md
E       ✅ workflow/03_project_plan_template.md
E       ✅ workflow/03_component_authoring_template.md
E       ✅ workflow/00_mdtm_template_simple_task.md
E       ✅ workflow/01_mdtm_template_generic_task__gfdoc.md
E       ✅ workflow/06_architecture_proposal_template.md
E       ✅ workflow/02_mdtm_template_complex_task.md
E       ✅ workflow/04_feature_brief_template.md
E       ✅ workflow/changelog_template.md
E       ✅ workflow/01_mdtm_template_generic_task.md
E       ✅ workflow/99_mdtm_template_generic_task_old.md
E       ✅ documents/prd_template.md
E       ✅ documents/operational_guide_template.md
E       ✅ documents/GFxAI_Master_Documentation_Template.md
E       ✅ documents/tdd_template.md
E       ✅ documents/agent_template_analysis.md
E       ✅ documents/supplemental-doc-creation-checklist.md
E       ✅ documents/agent_template_qa.md
E       ✅ documents/roadmap_template.md
E       ✅ documents/agent_template_worker.md
E       ✅ documents/release-spec-template.md
E       ✅ documents/supplemental_doc_template.md
E       ✅ documents/technical_reference_template.md
E       ✅ documents/readme_template.md
E       ✅ modularization-template-review/qa-fix-summary_template.md
E       ✅ modularization-template-review/qa-task-research-alignment_report_template.md
E       ✅ modularization-template-review/analyst-synthesis-review_report_template.md
E       ✅ modularization-template-review/research-notes_template.md
E       ✅ modularization-template-review/synthetic-dnsp-finding.contract
E       ✅ modularization-template-review/INDEX.md
E       ✅ modularization-template-review/qa-task-validation-structure_report_template.md
E       ✅ modularization-template-review/qa-cross-source-contradictions_template.md
E       ✅ modularization-template-review/track-scope-map_template.md
E       ✅ modularization-template-review/claim-evidence-matrix_template.md
E       ✅ modularization-template-review/qa-inventory_report_template.md
E       ✅ modularization-template-review/analyst-coverage-matrix_template.md
E       ✅ modularization-template-review/codebase-research_template.md
E       ✅ modularization-template-review/analyst-completeness_report_template.md
E       ✅ modularization-template-review/analyst-gap-analysis_template.md
E       ✅ modularization-template-review/qa-lens_report_template.md
E       ✅ modularization-template-review/qa-consolidated-findings_template.md
E       ✅ modularization-template-review/qa-task-validation-b2_report_template.md
E       ✅ modularization-template-review/qa-research-gap_report_template.md
E       ✅ modularization-template-review/qa-research-evidence_report_template.md
E       ✅ modularization-template-review/qa-qualitative-operational_report_template.md
E       ✅ modularization-template-review/qa-qualitative-sufficiency_report_template.md
E       ✅ modularization-template-review/analyst-cross-validation_report_template.md
E       ✅ modularization-template-review/qa-acceptance-methodology-audit_template.md
E       ✅ modularization-template-review/pipeline-complete_report_template.md
E       ✅ modularization-template-review/qa-source-fidelity_template.md
E       ✅ modularization-template-review/qa-research-depth_report_template.md
E       ✅ modularization-template-review/web-research_template.md
E     
E     === Output styles ===
E       ✅ pragmatic-helper.md
E       ✅ pragmatic.md
E     
E     === Installer Registration ===
E       ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
E     
E     === Hooks Cross-Consistency ===
E       ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
E     
E     ❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/. A file deleted or renamed in src/ must be removed from .claude/ by hand.
E     make: *** [Makefile:174: verify-sync] Error 1
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['make', 'verify-sync'], returncode=2, stdout="🔍 Verifying src/superclaude/ ↔ .claude/ sync...\n...or renamed in src/ must be removed from .claude/ by hand.\n", stderr='make: *** [Makefile:174: verify-sync] Error 1\n').returncode
@@ raw 561-563 sha256=42c274549cb98992854b9b3f9474db603f48400b8e472d8c5e5672b30d86cea4
=========================== short test summary info ============================
FAILED tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero - A...
1 failed, 18636 passed, 26 skipped, 3 xfailed, 3 warnings in 2525.83s (0:42:05)
