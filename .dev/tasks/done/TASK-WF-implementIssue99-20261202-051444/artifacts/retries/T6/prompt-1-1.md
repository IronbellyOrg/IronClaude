fd560ba3576ea5645aa99650343685f9c49c90f3
Review one task for spec compliance.

Task brief: ## Task 6: Run the G-A checks and prove the diff holds only the allowed file

Depends on: Task 5

Run the G-A sequence from the repository root, in this order, writing the combined output to `./artifacts/t6-ga-run.log`: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, and `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` (must print at least 38). The pytest selection already collects the contract-version test from issue 997. Compare any failure with the merged baseline in `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` (no failures); a failure that is demonstrably unrelated is recorded and escalated, not repaired. Then run `git status --porcelain` and `git diff --stat origin/integration` and save them in `./artifacts/t6-scope.md`, together with a short pull-request evidence paragraph (commit, check results, scope) the owner can paste into the pull request body.

Acceptance criteria:
- `./artifacts/t6-ga-run.log` shows exit 0 for sync-dev, verify-sync and lint, a pytest run with zero failures and zero errors (or each failure listed as unrelated with evidence), and a verdict-function count of at least 38.
- `./artifacts/t6-scope.md` shows `docs/reference/review-panel-callers.md` as the only changed product file; changes under `.dev/` (the task package and issue folder) are the only other paths, and `.claude/` has nothing staged.
Global constraints:

- Scope: `docs/reference/review-panel-callers.md` is the only product file created or changed. Do not edit code, skills, prompts, commands, tests, the finding model or default engines, and do not create a second file under `docs/`.
- Facts come from the issue summary at `.dev/issues/998/issue-summary.md` and its analysis at `.dev/issues/998/analysis/analyze-review.md`, but every cited path, symbol and line is re-read from the checkout before it is written. The checkout equals `origin/integration` at `1148b90fab69851192de71e8073d09910b3e5d26`; the document names that commit and a date.
- The historical issue 487 cross-compare is not in the repository, so the exact four ledger meanings it meant are Not known yet. Document concrete formats only and never claim they are the historical four, and never invent a mapping between formats.
- The target length is about 300 lines. Keep section and symbol names beside every line range because line numbers drift.
- Outward actions are not part of this plan: no commit, no push, no pull request. The fork pull request follows the issue's approval rules and `/sc:pr-submit --monitor 3` after the owner approves.
- An unrelated failing G-A gate is recorded and escalated; it is never repaired by editing another file.
Start sha: fd560ba3576ea5645aa99650343685f9c49c90f3
Diff against the start snapshot (git diff fd560ba3576ea5645aa99650343685f9c49c90f3 <current tree>; read files on disk in /home/coder/workspaces/worktrees/IronClaude/issue-998 for full context):
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t6-ga-run.log b/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t6-ga-run.log
new file mode 100644
index 000000000..9a50c48bb
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t6-ga-run.log
@@ -0,0 +1,496 @@
+### make sync-dev
+🔄 Syncing src/superclaude/ → .claude/ for local development...
+✅ Sync complete.
+   Skills:    29 directories
+   Agents:    54 files
+   Commands:  37 files
+   Hooks:     20 files
+   Templates: 52 files
+rc=0
+### make verify-sync
+🔍 Verifying src/superclaude/ ↔ .claude/ sync...
+
+=== Skills ===
+  ✅ ccsession-tag
+  ✅ confidence-check
+  ✅ sc-adversarial-protocol
+  ✅ sc-auggie-review-protocol
+  ✅ sc-bare-review
+  ✅ sc-brainstorm-protocol
+  ✅ sc-cleanup-audit-protocol
+  ✅ sc-cli-eval-protocol
+  ✅ sc-closeout-protocol
+  ✅ sc-crash-recovery
+  ✅ sc-git-protocol
+  ✅ sc-graph-protocol
+  ✅ sc-impact-protocol
+  ✅ sc-implement-protocol
+  ✅ sc-init-lite-protocol
+  ✅ sc-issue-protocol
+  ✅ sc-pm-protocol
+  ✅ sc-post-release-protocol
+  ✅ sc-pr-submit-protocol
+  ✅ sc-recommend
+  ✅ sc-reflect-protocol
+  ✅ sc-release-split-protocol
+  ✅ sc-spec-panel-stoprule-protocol
+  ✅ sc-swarm-wizard-protocol
+  ✅ sc-sweep-protocol
+  ✅ sc-task-protocol
+  ✅ sc-troubleshoot-protocol
+  ✅ sc-validate-tests-protocol
+  ✅ sc-workflow-protocol
+
+=== Agents ===
+  ✅ audit-analyzer.md
+  ✅ audit-comparator.md
+  ✅ audit-consolidator.md
+  ✅ audit-scanner.md
+  ✅ audit-validator.md
+  ✅ auggie-reviewer.md
+  ✅ backend-architect.md
+  ✅ business-panel-experts.md
+  ✅ confidence-calibrator.md
+  ✅ debate-orchestrator.md
+  ✅ deep-research-agent.md
+  ✅ deep-research.md
+  ✅ devops-architect.md
+  ✅ eval-docs-loader.md
+  ✅ eval-run-reporter.md
+  ✅ eval-suite-author.md
+  ✅ evidence-validator.md
+  ✅ finding-grader.md
+  ✅ frontend-architect.md
+  ✅ implement-retry-adviser.md
+  ✅ issue-estimator.md
+  ✅ issue-judge-t1.md
+  ✅ issue-judge-t2.md
+  ✅ issue-judge-t3.md
+  ✅ issue-worker-t1.md
+  ✅ issue-worker-t2.md
+  ✅ issue-worker-t3.md
+  ✅ learning-guide.md
+  ✅ merge-executor.md
+  ✅ performance-engineer.md
+  ✅ pm-agent.md
+  ✅ python-expert.md
+  ✅ quality-engineer.md
+  ✅ refactoring-expert.md
+  ✅ reflect-reviewer.md
+  ✅ repo-index.md
+  ✅ requirements-analyst.md
+  ✅ reuse-auditor.md
+  ✅ rf-analyst.md
+  ✅ rf-assembler.md
+  ✅ rf-qa-qualitative.md
+  ✅ rf-qa.md
+  ✅ rf-task-builder.md
+  ✅ rf-task-executor.md
+  ✅ rf-task-researcher.md
+  ✅ rf-team-lead.md
+  ✅ root-cause-analyst.md
+  ✅ security-engineer.md
+  ✅ self-review.md
+  ✅ socratic-mentor.md
+  ✅ system-architect.md
+  ✅ technical-writer.md
+  ✅ troubleshoot-analyst.md
+  ✅ workflow-reviser.md
+
+=== Commands ===
+  ✅ adversarial.md
+  ✅ agent.md
+  ✅ analyze.md
+  ✅ auggie-review.md
+  ✅ brainstorm.md
+  ✅ business-panel.md
+  ✅ cleanup-audit.md
+  ✅ cleanup.md
+  ✅ cli-eval.md
+  ✅ closeout.md
+  ✅ design.md
+  ✅ document.md
+  ✅ explain.md
+  ✅ git.md
+  ✅ graph.md
+  ✅ help.md
+  ✅ impact.md
+  ✅ implement.md
+  ✅ init-lite.md
+  ✅ issue.md
+  ✅ pm.md
+  ✅ post-release.md
+  ✅ pr-submit.md
+  ✅ recommend.md
+  ✅ reflect.md
+  ✅ release-split.md
+  ✅ research.md
+  ✅ spec-panel-stoprule.md
+  ✅ spec-panel.md
+  ✅ swarm-wizard.md
+  ✅ sweep.md
+  ✅ task.md
+  ✅ test.md
+  ✅ troubleshoot.md
+  ✅ validate-tests.md
+  ✅ workflow.md
+  ✅ worktrees.md
+
+=== Hooks ===
+  ✅ auggie-flag-clear.sh
+  ✅ block-bare-python.sh
+  ✅ codegraph-session-start.sh
+  ✅ estimate-agent-guard.sh
+  ✅ freshness-file-changed.sh
+  ✅ freshness-post-read.sh
+  ✅ freshness-pre-edit.sh
+  ✅ freshness-session-start.sh
+  ✅ freshness-subagent-start.sh
+  ✅ freshness-subagent-stop.sh
+  ✅ freshness-user-prompt.sh
+  ✅ launch-job-identity.sh
+  ✅ launch-level-guard.sh
+  ✅ launch-level-pre-push.sh
+  ✅ reject-workspace-writes.sh
+  ✅ require-orca-worktree-agent.sh
+  ✅ run-ledger-record.sh
+  ✅ sc-recommend-phase0.sh
+  ✅ worker-stop-guard.sh
+  ✅ pragmatic-subagent.js
+
+=== Templates ===
+  ✅ workflow/05_prd_template.md
+  ✅ workflow/03_project_plan_template.md
+  ✅ workflow/03_component_authoring_template.md
+  ✅ workflow/00_mdtm_template_simple_task.md
+  ✅ workflow/01_mdtm_template_generic_task__gfdoc.md
+  ✅ workflow/06_architecture_proposal_template.md
+  ✅ workflow/02_mdtm_template_complex_task.md
+  ✅ workflow/04_feature_brief_template.md
+  ✅ workflow/changelog_template.md
+  ✅ workflow/01_mdtm_template_generic_task.md
+  ✅ workflow/99_mdtm_template_generic_task_old.md
+  ✅ documents/prd_template.md
+  ✅ documents/operational_guide_template.md
+  ✅ documents/GFxAI_Master_Documentation_Template.md
+  ✅ documents/tdd_template.md
+  ✅ documents/agent_template_analysis.md
+  ✅ documents/supplemental-doc-creation-checklist.md
+  ✅ documents/agent_template_qa.md
+  ✅ documents/skill_template.md
+  ✅ documents/roadmap_template.md
+  ✅ documents/agent_template_worker.md
+  ✅ documents/release-spec-template.md
+  ✅ documents/supplemental_doc_template.md
+  ✅ documents/technical_reference_template.md
+  ✅ documents/readme_template.md
+  ✅ modularization-template-review/qa-fix-summary_template.md
+  ✅ modularization-template-review/qa-task-research-alignment_report_template.md
+  ✅ modularization-template-review/analyst-synthesis-review_report_template.md
+  ✅ modularization-template-review/research-notes_template.md
+  ✅ modularization-template-review/synthetic-dnsp-finding.contract
+  ✅ modularization-template-review/INDEX.md
+  ✅ modularization-template-review/qa-task-validation-structure_report_template.md
+  ✅ modularization-template-review/qa-cross-source-contradictions_template.md
+  ✅ modularization-template-review/track-scope-map_template.md
+  ✅ modularization-template-review/claim-evidence-matrix_template.md
+  ✅ modularization-template-review/qa-inventory_report_template.md
+  ✅ modularization-template-review/analyst-coverage-matrix_template.md
+  ✅ modularization-template-review/codebase-research_template.md
+  ✅ modularization-template-review/analyst-completeness_report_template.md
+  ✅ modularization-template-review/analyst-gap-analysis_template.md
+  ✅ modularization-template-review/qa-lens_report_template.md
+  ✅ modularization-template-review/qa-consolidated-findings_template.md
+  ✅ modularization-template-review/qa-task-validation-b2_report_template.md
+  ✅ modularization-template-review/qa-research-gap_report_template.md
+  ✅ modularization-template-review/qa-research-evidence_report_template.md
+  ✅ modularization-template-review/qa-qualitative-operational_report_template.md
+  ✅ modularization-template-review/qa-qualitative-sufficiency_report_template.md
+  ✅ modularization-template-review/analyst-cross-validation_report_template.md
+  ✅ modularization-template-review/qa-acceptance-methodology-audit_template.md
+  ✅ modularization-template-review/pipeline-complete_report_template.md
+  ✅ modularization-template-review/qa-source-fidelity_template.md
+  ✅ modularization-template-review/qa-research-depth_report_template.md
+  ✅ modularization-template-review/web-research_template.md
+
+=== Installer Registration ===
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+rc=0
+### make lint
+🔍 Checking architecture policy compliance...
+
+=== Check 1/2: Bidirectional Command ↔ Skill Links ===
+  ✅ [Check 1]: adversarial → sc-adversarial-protocol
+  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
+  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
+  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
+  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
+  ✅ [Check 1]: closeout → sc-closeout-protocol
+  ✅ [Check 1]: git → sc-git-protocol
+  ✅ [Check 1]: graph → sc-graph-protocol
+  ✅ [Check 1]: impact → sc-impact-protocol
+  ✅ [Check 1]: implement → sc-implement-protocol
+  ✅ [Check 1]: init-lite → sc-init-lite-protocol
+  ✅ [Check 1]: issue → sc-issue-protocol
+  ✅ [Check 1]: pm → sc-pm-protocol
+  ✅ [Check 1]: post-release → sc-post-release-protocol
+  ✅ [Check 1]: pr-submit → sc-pr-submit-protocol
+  ✅ [Check 1]: recommend → sc-recommend (utility skill; no -protocol suffix)
+  ✅ [Check 1]: reflect → sc-reflect-protocol
+  ✅ [Check 1]: release-split → sc-release-split-protocol
+  ✅ [Check 1]: spec-panel-stoprule → sc-spec-panel-stoprule-protocol
+  ✅ [Check 1]: swarm-wizard → sc-swarm-wizard-protocol
+  ✅ [Check 1]: sweep → sc-sweep-protocol
+  ✅ [Check 1]: task → sc-task-protocol
+  ✅ [Check 1]: troubleshoot → sc-troubleshoot-protocol
+  ✅ [Check 1]: validate-tests → sc-validate-tests-protocol
+  ✅ [Check 1]: workflow → sc-workflow-protocol
+  ✅ [Check 2]: sc-adversarial-protocol ← adversarial.md
+  ✅ [Check 2]: sc-auggie-review-protocol ← auggie-review.md
+  ✅ [Check 2]: sc-brainstorm-protocol ← brainstorm.md
+  ✅ [Check 2]: sc-cleanup-audit-protocol ← cleanup-audit.md
+  ✅ [Check 2]: sc-cli-eval-protocol ← cli-eval.md
+  ✅ [Check 2]: sc-closeout-protocol ← closeout.md
+  ✅ [Check 2]: sc-git-protocol ← git.md
+  ✅ [Check 2]: sc-graph-protocol ← graph.md
+  ✅ [Check 2]: sc-impact-protocol ← impact.md
+  ✅ [Check 2]: sc-implement-protocol ← implement.md
+  ✅ [Check 2]: sc-init-lite-protocol ← init-lite.md
+  ✅ [Check 2]: sc-issue-protocol ← issue.md
+  ✅ [Check 2]: sc-pm-protocol ← pm.md
+  ✅ [Check 2]: sc-post-release-protocol ← post-release.md
+  ✅ [Check 2]: sc-pr-submit-protocol ← pr-submit.md
+  ✅ [Check 2]: sc-reflect-protocol ← reflect.md
+  ✅ [Check 2]: sc-release-split-protocol ← release-split.md
+  ✅ [Check 2]: sc-spec-panel-stoprule-protocol ← spec-panel-stoprule.md
+  ✅ [Check 2]: sc-swarm-wizard-protocol ← swarm-wizard.md
+  ✅ [Check 2]: sc-sweep-protocol ← sweep.md
+  ✅ [Check 2]: sc-task-protocol ← task.md
+  ✅ [Check 2]: sc-troubleshoot-protocol ← troubleshoot.md
+  ✅ [Check 2]: sc-validate-tests-protocol ← validate-tests.md
+  ✅ [Check 2]: sc-workflow-protocol ← workflow.md
+
+=== Check 3/4: Command Size Limits ===
+  ⚠️  WARN [Check 3]: brainstorm.md (214 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: reflect.md (315 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: spec-panel-stoprule.md (481 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: spec-panel.md (488 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: troubleshoot.md (226 lines, warn threshold 200)
+
+=== Check 6: Activation Section Present (for paired commands) ===
+  ✅ [Check 6]: adversarial.md has ## Activation
+  ✅ [Check 6]: auggie-review.md has ## Activation
+  ✅ [Check 6]: brainstorm.md has ## Activation
+  ✅ [Check 6]: cleanup-audit.md has ## Activation
+  ✅ [Check 6]: cli-eval.md has ## Activation
+  ✅ [Check 6]: closeout.md has ## Activation
+  ✅ [Check 6]: git.md has ## Activation
+  ✅ [Check 6]: graph.md has ## Activation
+  ✅ [Check 6]: impact.md has ## Activation
+  ✅ [Check 6]: implement.md has ## Activation
+  ✅ [Check 6]: init-lite.md has ## Activation
+  ✅ [Check 6]: issue.md has ## Activation
+  ✅ [Check 6]: pm.md has ## Activation
+  ✅ [Check 6]: post-release.md has ## Activation
+  ✅ [Check 6]: pr-submit.md has ## Activation
+  ✅ [Check 6]: reflect.md has ## Activation
+  ✅ [Check 6]: release-split.md has ## Activation
+  ✅ [Check 6]: spec-panel-stoprule.md has ## Activation
+  ✅ [Check 6]: swarm-wizard.md has ## Activation
+  ✅ [Check 6]: sweep.md has ## Activation
+  ✅ [Check 6]: task.md has ## Activation
+  ✅ [Check 6]: troubleshoot.md has ## Activation
+  ✅ [Check 6]: validate-tests.md has ## Activation
+  ✅ [Check 6]: workflow.md has ## Activation
+
+=== Check 8: Skill Frontmatter Completeness ===
+  ✅ [Check 8]: sc-adversarial-protocol frontmatter complete
+  ✅ [Check 8]: sc-auggie-review-protocol frontmatter complete
+  ✅ [Check 8]: sc-brainstorm-protocol frontmatter complete
+  ✅ [Check 8]: sc-cleanup-audit-protocol frontmatter complete
+  ✅ [Check 8]: sc-cli-eval-protocol frontmatter complete
+  ✅ [Check 8]: sc-closeout-protocol frontmatter complete
+  ✅ [Check 8]: sc-git-protocol frontmatter complete
+  ✅ [Check 8]: sc-graph-protocol frontmatter complete
+  ✅ [Check 8]: sc-impact-protocol frontmatter complete
+  ✅ [Check 8]: sc-implement-protocol frontmatter complete
+  ✅ [Check 8]: sc-init-lite-protocol frontmatter complete
+  ✅ [Check 8]: sc-issue-protocol frontmatter complete
+  ✅ [Check 8]: sc-pm-protocol frontmatter complete
+  ✅ [Check 8]: sc-post-release-protocol frontmatter complete
+  ✅ [Check 8]: sc-pr-submit-protocol frontmatter complete
+  ✅ [Check 8]: sc-reflect-protocol frontmatter complete
+  ✅ [Check 8]: sc-release-split-protocol frontmatter complete
+  ✅ [Check 8]: sc-spec-panel-stoprule-protocol frontmatter complete
+  ✅ [Check 8]: sc-swarm-wizard-protocol frontmatter complete
+  ✅ [Check 8]: sc-sweep-protocol frontmatter complete
+  ✅ [Check 8]: sc-task-protocol frontmatter complete
+  ✅ [Check 8]: sc-troubleshoot-protocol frontmatter complete
+  ✅ [Check 8]: sc-validate-tests-protocol frontmatter complete
+  ✅ [Check 8]: sc-workflow-protocol frontmatter complete
+
+=== Check 9: Protocol Naming Consistency ===
+  ✅ [Check 9]: sc:adversarial-protocol ends in -protocol
+  ✅ [Check 9]: sc:auggie-review-protocol ends in -protocol
+  ✅ [Check 9]: sc:brainstorm-protocol ends in -protocol
+  ✅ [Check 9]: sc:cleanup-audit-protocol ends in -protocol
+  ✅ [Check 9]: sc:cli-eval-protocol ends in -protocol
+  ✅ [Check 9]: sc:closeout-protocol ends in -protocol
+  ✅ [Check 9]: sc:git-protocol ends in -protocol
+  ✅ [Check 9]: sc:graph-protocol ends in -protocol
+  ✅ [Check 9]: sc:impact-protocol ends in -protocol
+  ✅ [Check 9]: sc:implement-protocol ends in -protocol
+  ✅ [Check 9]: sc:init-lite-protocol ends in -protocol
+  ✅ [Check 9]: sc:issue-protocol ends in -protocol
+  ✅ [Check 9]: sc:pm-protocol ends in -protocol
+  ✅ [Check 9]: sc:post-release-protocol ends in -protocol
+  ✅ [Check 9]: sc:pr-submit-protocol ends in -protocol
+  ✅ [Check 9]: sc:reflect-protocol ends in -protocol
+  ✅ [Check 9]: sc:release-split-protocol ends in -protocol
+  ✅ [Check 9]: sc-spec-panel-stoprule-protocol ends in -protocol
+  ✅ [Check 9]: sc:swarm-wizard-protocol ends in -protocol
+  ✅ [Check 9]: sc:sweep-protocol ends in -protocol
+  ✅ [Check 9]: sc:task-protocol ends in -protocol
+  ✅ [Check 9]: sc:troubleshoot-protocol ends in -protocol
+  ✅ [Check 9]: sc:validate-tests-protocol ends in -protocol
+  ✅ [Check 9]: sc:workflow-protocol ends in -protocol
+
+=== Check 10: Workspace Suffix Blocklist ===
+  ✅ [Check 10]: no *-workspace directories under .claude/skills/
+
+=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
+  ✅ [Check 11]: no contract-constant duplications
+
+=== Checks 5/7: NEEDS DESIGN (skipped) ===
+  ℹ️  Check 5 (inline protocol detection) — pending design
+  ℹ️  Check 7 (activation references correct skill) — pending design
+
+=== Summary ===
+  Errors:   0
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+uv run ruff check .
+All checks passed!
+rc=0
+### pytest
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-998
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 1327 items
+
+tests/review/test_reflect_cluster_pairs.py ............................. [  2%]
+..s                                                                      [  2%]
+tests/review/test_reflect_consumer_inventory.py ..............           [  3%]
+tests/review/test_reflect_stage0a_replay.py .................            [  4%]
+tests/review/test_review_card_convert.py ............................... [  7%]
+........................................................................ [ 12%]
+................                                                         [ 13%]
+tests/review/test_review_cli.py ..............                           [ 14%]
+tests/review/test_review_cluster.py .................................... [ 17%]
+........................................................................ [ 22%]
+.....                                                                    [ 23%]
+tests/review/test_review_cluster_cmd.py ...............                  [ 24%]
+tests/review/test_review_default_template.py .........                   [ 25%]
+tests/review/test_review_findings.py .......................             [ 26%]
+tests/review/test_review_findings_v2.py ................................ [ 29%]
+............................................................             [ 33%]
+tests/review/test_review_fixcheck.py ................                    [ 34%]
+tests/review/test_review_ledger.py ........................              [ 36%]
+tests/review/test_review_manifest.py ................................... [ 39%]
+.....                                                                    [ 39%]
+tests/review/test_review_panel.py ...................................... [ 42%]
+...                                                                      [ 42%]
+tests/review/test_review_panel_exclusion.py ............................ [ 44%]
+....                                                                     [ 45%]
+tests/review/test_review_panel_live7.py ...............                  [ 46%]
+tests/review/test_review_panel_reflect_profile.py .................      [ 47%]
+tests/review/test_review_reflect_templates.py .....................      [ 49%]
+tests/review/test_review_rules_text.py .....                             [ 49%]
+tests/review/test_review_safety_cmd.py ........                          [ 50%]
+tests/review/test_review_safety_route.py ..........................      [ 52%]
+tests/review/test_review_telemetry.py ..........                         [ 52%]
+tests/review/test_review_verify_citations.py ........                    [ 53%]
+tests/cli/reflect/test_base_precedence.py ......                         [ 54%]
+tests/cli/reflect/test_classify_fix.py ...........                       [ 54%]
+tests/cli/reflect/test_claudeprocess_reflect_children_restricted.py .... [ 55%]
+.                                                                        [ 55%]
+tests/cli/reflect/test_cli_smoke.py ............                         [ 56%]
+tests/cli/reflect/test_contract_fallback_metadata.py ........            [ 56%]
+tests/cli/reflect/test_contract_status_cli.py ........                   [ 57%]
+tests/cli/reflect/test_docs_cli_parity.py ..                             [ 57%]
+tests/cli/reflect/test_ensemble_fallback_engage.py ...                   [ 57%]
+tests/cli/reflect/test_ensemble_fallback_stub.py ............            [ 58%]
+tests/cli/reflect/test_ensemble_stub_integration.py ...............      [ 59%]
+tests/cli/reflect/test_ensemble_unit.py ..........................       [ 61%]
+tests/cli/reflect/test_fallback_classify.py ......                       [ 62%]
+tests/cli/reflect/test_fallback_config.py .....                          [ 62%]
+tests/cli/reflect/test_fallback_plan.py .............                    [ 63%]
+tests/cli/reflect/test_fallback_select.py ..........                     [ 64%]
+tests/cli/reflect/test_fallback_slot_factory.py ..                       [ 64%]
+tests/cli/reflect/test_fix_loop.py .............                         [ 65%]
+tests/cli/reflect/test_grader_yaml_root.py .                             [ 65%]
+tests/cli/reflect/test_isolate_reviewers_cli.py .......                  [ 66%]
+tests/cli/reflect/test_marker_suppression.py ......                      [ 66%]
+tests/cli/reflect/test_no_nesting_guard.py .....                         [ 66%]
+tests/cli/reflect/test_panel_contract_lint.py .......................... [ 68%]
+................                                                         [ 70%]
+tests/cli/reflect/test_preflight_phase_complete.py ........              [ 70%]
+tests/cli/reflect/test_promote_plumbing.py .........                     [ 71%]
+tests/cli/reflect/test_remediation_route_table.py ..........             [ 72%]
+tests/cli/reflect/test_remediation_source_template.py .....              [ 72%]
+tests/cli/reflect/test_reviewer_brief_constraints.py ...                 [ 72%]
+tests/cli/reflect/test_reviewer_finding_parity.py .....                  [ 73%]
+tests/cli/reflect/test_reviewer_isolation_gate.py ....                   [ 73%]
+tests/cli/reflect/test_reviewer_readonly_tools.py .....                  [ 73%]
+tests/cli/reflect/test_reviewer_swarm_target_grounding.py ..             [ 73%]
+tests/cli/reflect/test_runner_e2e.py ..........                          [ 74%]
+tests/cli/reflect/test_shadow_exit_script.py ....................        [ 76%]
+tests/cli/reflect/test_shadow_skill_contract.py ...........              [ 76%]
+tests/cli/reflect/test_verdict_mapping.py .............................. [ 79%]
+........                                                                 [ 79%]
+tests/cli/reflect/test_verdict_replay_script.py .............            [ 80%]
+tests/cli/reflect/test_verify_denylist_git_mutations.py ...              [ 81%]
+tests/cli/reflect/test_writeback.py ....                                 [ 81%]
+tests/skills/test_spec_panel_review_loop.py ............................ [ 83%]
+................                                                         [ 84%]
+tests/commands/test_workflow_command.py .......................          [ 86%]
+tests/skills/test_model_alias_policy.py ................................ [ 88%]
+........................................................................ [ 94%]
+........................................................................ [ 99%]
+.....                                                                    [100%]
+
+=============================== warnings summary ===============================
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_runs_without_tasklist
+  /home/coder/workspaces/worktrees/IronClaude/issue-998/tests/cli/reflect/test_contract_status_cli.py:90: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_does_not_launch_reflect_audit_machinery
+  /home/coder/workspaces/worktrees/IronClaude/issue-998/tests/cli/reflect/test_contract_status_cli.py:109: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_does_not_write_lock_by_default
+  /home/coder/workspaces/worktrees/IronClaude/issue-998/tests/cli/reflect/test_contract_status_cli.py:133: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_output_is_metadata_only
+  /home/coder/workspaces/worktrees/IronClaude/issue-998/tests/cli/reflect/test_contract_status_cli.py:157: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem():
+
+tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_output_redacts_raw_payload_body
+  /home/coder/workspaces/worktrees/IronClaude/issue-998/tests/cli/reflect/test_contract_status_cli.py:259: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
+    with cli_runner.isolated_filesystem() as fs:
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================= 1326 passed, 1 skipped, 5 warnings in 53.79s =================
+rc=0
+### grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py
+38
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t6-scope.md b/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t6-scope.md
new file mode 100644
index 000000000..5bc4e90a9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/artifacts/t6-scope.md
@@ -0,0 +1,28 @@
+# T6 scope proof and pull-request evidence
+
+Checked 2026-12-02 on branch ironbelly/issue-998, based on origin/integration at 1148b90fab69851192de71e8073d09910b3e5d26.
+
+## git status --porcelain (after staging `.dev/tasks` and the document)
+
+- `A  docs/reference/review-panel-callers.md` (the only product file)
+- 29 `A` entries under `.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/` (plan, source, contract, ledger `progress.md`, artifacts and review files)
+- `?? .dev/issues/998/` and `?? .dev/reflect/pre-implementIssue99-20261202051631/` stay unstaged by design (`.dev/issues/` is never committed)
+- Nothing under `.claude/` appears, staged or unstaged
+
+## git diff --cached --stat origin/integration
+
+30 files changed, 1522 insertions(+): 1 file under `docs/` (`docs/reference/review-panel-callers.md`, 83 lines) and 29 under `.dev/tasks/`. No code, skill, prompt, command, test or hook file is changed.
+
+## G-A results (`./artifacts/t6-ga-run.log`)
+
+| Check | Result |
+|---|---|
+| `make sync-dev` | rc=0 |
+| `make verify-sync` | rc=0, "All components in sync." |
+| `make lint` | rc=0, "All checks passed!" |
+| `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q` | 1326 passed, 1 skipped, 5 warnings, rc=0 (baseline in the merged RP-1 record: 1325 passed, 1 skipped; the extra pass is the contract-version test from issue 997) |
+| `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` | 38 (needs at least 38) |
+
+## Paste-ready pull-request evidence
+
+Adds `docs/reference/review-panel-callers.md` (RP-2, issue 998): the caller map for spec-panel, reflect shadow, workflow and cli-eval with checked file and line references, the entry layer of `src/superclaude/cli/review/`, the other helper routes, a glossary of four concrete "ledger" formats (the historical issue 487 set is Not known yet), the retired cli-portify and tasklist surfaces, and the two absent optional modules `lint_cmd` and `estimate_cmd`. Checked against origin/integration at 1148b90fab69851192de71e8073d09910b3e5d26 on 2026-12-02. G-A: sync-dev, verify-sync and lint clean; pytest 1326 passed, 1 skipped; verdict-function count 38. Scope: one product file, plus the `.dev/tasks` package; no code, skill, prompt or test change. Pull requests 951 and 953 were still open at the check.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.

Codegraph context: index_state: fresh, checked_at: 2026-12-02T05:30:49Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-998, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-998. call codegraph only when index_state: fresh, never to widen scope. Q2b: docs-only change, no symbol dependents (Grep/Read floor).
