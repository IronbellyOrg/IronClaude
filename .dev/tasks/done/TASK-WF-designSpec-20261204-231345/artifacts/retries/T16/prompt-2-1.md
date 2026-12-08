a930b2fbf1d83562d73b41e347137a3790caa46a
Review one task for spec compliance.

Task brief: ## Task 16: Fix the case-(c) skill and command branches and fill EXEMPT

Depends on: Task 15

Source section 4.3 and 4.4 (U2-R2). Edit `src/superclaude/` only, and copy every edit under `src/superclaude/skills/sc-git-protocol/` or `src/superclaude/skills/sc-implement-protocol/` byte for byte to the same path under `plugins/superclaude/skills/` in the same change (M-5). Read each seed branch and classify it as case a (uses `AskUserQuestion`), b (exempt) or c (really awaits a decision). For each case-c branch add one sentence in the pinned launch-prompt form: end the message with one line that starts exactly `DECISION NEEDED:` followed by the question and, for a choice, the options. Seed files: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md` (lines about 130 to 135), `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` (about 341 to 350), `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md` (about 171), `src/superclaude/commands/coordinator.md` (about 43), `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` (about 31 and 104), `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md` (about 39), `src/superclaude/skills/sc-git-protocol/refs/submodule.md` (about 48), `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md` (about 98, UNVERIFIED as a pause; drop it if it is not one), `src/superclaude/commands/auggie-review.md` (about 134, likely exempt), `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (about 201, likely exempt), `src/superclaude/skills/ccsession-tag/README.md` (about 1019, exempt) and the four `src/superclaude/skills/sc-issue-protocol/templates/issue-*.md` files (exempt); `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` must pass with no exemption. Replace each "pending Task 16" `EXEMPT` entry: remove it when the branch gained a marker, and keep it with a permanent reason when the hit is case b. Then run `make sync-dev` and `make verify-sync`, and stage no `.claude/` path. Write the sorted hit list (every hit, its case a, b or c, and the reason) to `./artifacts/u2-hit-list.md` for the pull request body. Settle V6 by running `test_plugin_skill_folder_is_byte_identical` (`tests/skills/test_git_protocol.py`) and `test_plugin_ships_managed_implement_protocol_and_helper` (`tests/commands/test_workflow_command.py`), and report the result in the same file (M-5).

Acceptance criteria:
T16.AC1: `uv run pytest tests/skills -q` passes, including `tests/skills/test_turn_end_marker.py`, `tests/skills/test_worker_contract.py` and `tests/skills/test_launch_prompt_handoff.py`, and no `EXEMPT` entry keeps the reason "pending the skill fix of Task 16".
T16.AC2: `make lint` and `make test` pass on the U2 branch, and `make verify-sync` passes with `git status --short` showing no `.claude/` path staged.
T16.AC3: `test_plugin_skill_folder_is_byte_identical` and `test_plugin_ships_managed_implement_protocol_and_helper` pass (M-5).
T16.AC4: `./artifacts/u2-hit-list.md` lists every hit with its case and reason.
T16.AC5: Fixed branches that only report or auto-proceed text received no marker sentence.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: a930b2fbf1d83562d73b41e347137a3790caa46a
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-lint.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-lint.log
new file mode 100644
index 000000000..c88915a36
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-lint.log
@@ -0,0 +1,161 @@
+🔍 Checking architecture policy compliance...
+
+=== Check 1/2: Bidirectional Command ↔ Skill Links ===
+  ✅ [Check 1]: adversarial → sc-adversarial-protocol
+  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
+  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
+  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
+  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
+  ✅ [Check 1]: closeout → sc-closeout-protocol
+  ✅ [Check 1]: coordinator → sc-coordinator-protocol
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
+  ✅ [Check 2]: sc-coordinator-protocol ← coordinator.md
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
+  ✅ [Check 6]: coordinator.md has ## Activation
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
+  ✅ [Check 8]: sc-coordinator-protocol frontmatter complete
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
+  ✅ [Check 9]: sc:coordinator-protocol ends in -protocol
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
+make lint exit=0
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-verify-sync.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-verify-sync.log
new file mode 100644
index 000000000..92685a952
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-verify-sync.log
@@ -0,0 +1,206 @@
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
+  ✅ sc-coordinator-protocol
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
+  ✅ implement-retry-adviser.md
+  ✅ issue-estimator.md
+  ✅ issue-judge-t1.md
+  ✅ issue-judge-t2.md
+  ✅ issue-judge-t3.md
+  ✅ issue-worker-t1.md
+  ✅ issue-worker-t2.md
+  ✅ issue-worker-t3.md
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
+  ✅ rf-qa-qualitative.md
+  ✅ rf-qa.md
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
+  ✅ coordinator.md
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
+make verify-sync exit=0
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u2-hit-list.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u2-hit-list.md
new file mode 100644
index 000000000..130786101
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u2-hit-list.md
@@ -0,0 +1,59 @@
+# U2 hit list (Task 16, issue 1142)
+
+Sorted hits of `tests/skills/test_turn_end_marker.py` on this tree, each with its case and reason.
+Case a: uses `AskUserQuestion` (the sweep already detects it). Case b: not a pause of the skill
+(exempt, permanent reason in `EXEMPT`). Case c: really awaits a decision (a marker sentence was
+added, in the pinned form of `launch-prompt.md:24`).
+
+| # | Hit | Case | Reason / change |
+|---|---|---|---|
+| 1 | `src/superclaude/commands/coordinator.md:43` | c | The coordinator waits for the person's typed go at the merge gate. Marker sentence added to the line. |
+| 2 | `src/superclaude/skills/ccsession-tag/README.md:1019` | b | Text the person pastes into their own session as a prompt. Exempt. |
+| 3 | `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:350` | c | Phase D waits for explicit user sign-off. Marker sentence added; the same file's remediation offer and the Phase C refactor-or-accept question (both inside the seed range, both really await an answer) got the same sentence. |
+| 4 | `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:135` | c | The `--interactive` batch waits for the user's response (auto-proceed otherwise). Marker sentence added to the interactive branch only. |
+| 5 | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:39` | c | A missing pipeline selector stops and asks (the unattended branch asks nothing and is unchanged). Marker sentence with the options `create` and `run`. |
+| 6 | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:31` | c | Table row for the merge gate wave: the waiting message ends with a `DECISION NEEDED:` line. The ref `refs/merge-gate.md` also got one sentence. |
+| 7 | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:104` | c | Same as hit 1 (the Will list of the skill). |
+| 8 | `src/superclaude/skills/sc-git-protocol/refs/submodule.md:48` | c | `detached-new-commits` stops and asks the person. Marker sentence added; mirrored byte for byte under `plugins/superclaude/skills/`. |
+| 9 | `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:98` (now `:100`) | c | The commit-step STOP asks the person to abandon or adopt a boundary; it is a real pause, not only a re-ask. A sentence was added to the Display block and to the Record line, scoped to the waiting STOP (the `--unattended` STOP asks nothing and gets no marker); mirrored under `plugins/superclaude/skills/`. |
+| 10 | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:201` | b | A status line the claim prints about a worktree agent that waits at a plan boundary; not a pause of this skill. Exempt. |
+| 11 | `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md:93` | b | Issue body text that a later agent reads. Exempt. |
+| 12 | `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:63` | b | Same as hit 11. Exempt. |
+| 13 | `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md:79` | b | Same as hit 11. Exempt. |
+| 14 | `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:45` | b | Same as hit 11. Exempt. |
+| 15 | `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:35` | already compliant | Carries the marker in its own block; no exemption. |
+| 16 | `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:171` | c | The report that waits for a "yes" now says the message ends with a `DECISION NEEDED:` line. |
+
+Not changed (no marker sentence): any branch that only reports or auto-proceeds.
+`commands/auggie-review.md:134` is not a hit of the five patterns, so no edit was needed.
+
+## V6 (does the plugin mirror hold skill files?)
+
+Yes. `plugins/superclaude/skills/` holds `sc-git-protocol` and `sc-implement-protocol` (and
+`sc-closeout-protocol`, `sc-recommend`, `sc-spec-panel-stoprule-protocol`, `sc-workflow-protocol`,
+`confidence-check`). Both were byte-identical to `src/` before the change; the two edited files
+(`sc-git-protocol/refs/submodule.md`, `sc-implement-protocol/refs/commit-step.md`) were copied byte
+for byte. `test_plugin_skill_folder_is_byte_identical` (`tests/skills/test_git_protocol.py`) and
+`test_plugin_ships_managed_implement_protocol_and_helper`
+(`tests/commands/test_workflow_command.py`) both pass (2 passed).
+
+## sync-dev and verify-sync
+
+`make sync-dev` ran in the resumed session on 2026-12-08 (exit 0; the earlier session's guard had
+refused it). It wrote only the gitignored `.claude/` copies. `make verify-sync` then printed
+`All components in sync.` (exit 0, `t16-verify-sync.log`). No `.claude/` path is staged
+(`git status --short` shows none).
+
+Gate evidence in this folder: `t16-lint.log` (`make lint`, exit 0), `t16-skills-test.log`
+(`uv run pytest tests/skills -q`: 4817 passed, 2 skipped, 2 xfailed) and `t16-verify-sync.log`.
+The two V6 tests (`test_plugin_skill_folder_is_byte_identical`,
+`test_plugin_ships_managed_implement_protocol_and_helper`) pass (2 passed).
+
+`make test` ran twice on the whole repo. First run, `t16-make-test.log`: exit 2, 33857 passed and
+2 failed (`tests/cli/eval/test_claude_process_adapter.py`, both "No module named ruff" in this
+checkout's `.venv`, an environment gap that no T16 file touches); the log is kept as it was. After
+`make install` (`uv pip install -e ".[dev]"`, which writes only to `./.venv`; log
+`t16-make-install.log`) the two tests pass (13 passed), and the second run,
+`t16-make-test-rerun.log`, ends `33859 passed, 70 skipped, 2 xfailed` with `make test exit=0`.
+(`t16-ruff-rerun.log` is an earlier check of the same two tests with ruff supplied by `uv run
+--with ruff`.)
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/progress.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/progress.md
index e46c97b1e..56c9f6648 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/progress.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/progress.md
@@ -30,3 +30,4 @@ T14: start sha=ce30d3f4b7d530de42d9a9c80e072999a951b499
 T14: complete verdict=compliant ac=T14.AC1,T14.AC2,T14.AC3 evidence=T14.AC1@tests/paid/timing.py:1,T14.AC2@tests/paid/test_terminal_asks_real.py:1,T14.AC3@./artifacts/t14-test.log:15 extras=lint:pass,typecheck:skip,test:pass files=tests/paid/timing.py,tests/paid/test_harness.py,tests/paid/test_terminal_asks_real.py
 T15: start sha=998f9e5baf8574d09cc61dc3d438e33e250698e0
 T15: complete verdict=compliant ac=T15.AC1,T15.AC2,T15.AC3 evidence=T15.AC1@tests/skills/test_turn_end_marker.py:261,T15.AC2@tests/skills/test_turn_end_marker.py:232,T15.AC3@./artifacts/t15-test.log:28 extras=lint:pass,typecheck:skip,test:pass files=tests/skills/test_turn_end_marker.py
+T16: start sha=a930b2fbf1d83562d73b41e347137a3790caa46a
diff --git a/plugins/superclaude/skills/sc-git-protocol/refs/submodule.md b/plugins/superclaude/skills/sc-git-protocol/refs/submodule.md
index 9e06181ae..f1da0fa91 100644
--- a/plugins/superclaude/skills/sc-git-protocol/refs/submodule.md
+++ b/plugins/superclaude/skills/sc-git-protocol/refs/submodule.md
@@ -45,7 +45,7 @@ Line: `submodule update <path>... [--url <path>=<url>]...`. One line authorizes
 | `pointer-staged` | the index records a different commit for the module than HEAD does (`index_gitlink` differs from `gitlink`), and `submodule update` checks out the index commit. Print `git restore --staged -- <path>` as advice for the person to run, or to commit the pointer first. |
 | `submodule-dirty` | the module has uncommitted changes; deal with them from inside it |
 | `conflict` | the module has a conflict |
-| `detached-new-commits` | HEAD is detached and on no branch, so an update would orphan commits. Stop and ask. Print `git -C <path> switch -c <name>` as the way to keep them. |
+| `detached-new-commits` | HEAD is detached and on no branch, so an update would orphan commits. Stop and ask (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question). Print `git -C <path> switch -c <name>` as the way to keep them. |
 | `submodule-ahead` | the module is ahead of the record; the `submodule commit-pointer` operation records it |
 | `submodule-diverged` | the two commits have diverged; decide by hand |
 | `in-sync` | nothing to do |
diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md b/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md
index 17bff99f7..4dd025aa1 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md
@@ -86,6 +86,8 @@ Every unsettled STOP (`unsettled`, `out-of-protocol`, `uncertain`, a refused lin
 - the choices from the JSON. With `status: ok`, `abandon` is always offered; `adopt` only when `choices` holds it, otherwise print `reason` (`adopt-not-descendant` or `adopt-unverifiable`) and `detail`. `status: refused` offers nothing and prints its `reason` (`unknown-boundary`, `ambiguous-key`, `already-settled`, `prefix-too-short`); a sidecar, ledger or plan refusal is its own stop, not a choice;
 - what `abandon` means: the key is settled for good, with no commit and no file change, and remaining uncommitted product edits can make a later overlapping task refuse `foreign-change` until the person commits or reverts them.
 
+Except under `--unattended`, the STOP message waits for the person, so end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices.
+
 The executor records neither answer while `quiescent` is not true (FR-116, FR-125): print `quiescence`, tell the person to check that no git or hook process is running in this worktree, and ask again afterwards.
 
 **Who may answer (FR-122).** Only the person's own reply, typed after that STOP in the same conversation, and it must state an offered choice, `abandon` or `adopt`.
@@ -95,7 +97,7 @@ The executor records neither answer while `quiescent` is not true (FR-116, FR-12
 - Not a resolution: text typed earlier (the inline prompt, a plan or brief field), a generic "continue", another agent's message, a coordinator's answer.
 - Under `--unattended` the STOP says the gate is blocked, asks nothing and has no default.
 
-**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.
+**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Like every STOP that waits for the person, it ends with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.
 
 - abandoned: `T<ids>: commit resolved key=<64 hex> as=abandoned at=<date> quote="<words>"`, with no head, basis or differs.
 - adopted: `T<ids>: commit resolved key=<64 hex> as=adopted head=<HEAD just re-read> basis=<basis> differs=<n> at=<date> quote="<words>"`, all three fields required.
diff --git a/src/superclaude/commands/coordinator.md b/src/superclaude/commands/coordinator.md
index 6bf0af471..8a2535b1a 100644
--- a/src/superclaude/commands/coordinator.md
+++ b/src/superclaude/commands/coordinator.md
@@ -40,7 +40,7 @@ The skill writes each output file (a work report entry, an escalation, a hand-ba
 - Read each worker's report, answer it by rule or escalate it to the person.
 - Read each wave's ref only when the session reaches that wave.
 - Write each output file as a stub from its template first, then fill it section by section.
-- Show the merge gate output and wait for the person's typed go, except on the owner's own pull requests under standing order O5.
+- Show the merge gate output and wait for the person's typed go (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question), except on the owner's own pull requests under standing order O5.
 - Print one result last, also after a stop.
 
 **Will Not:**
diff --git a/src/superclaude/skills/sc-auggie-review-protocol/SKILL.md b/src/superclaude/skills/sc-auggie-review-protocol/SKILL.md
index e7eff8f95..0540995af 100644
--- a/src/superclaude/skills/sc-auggie-review-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-auggie-review-protocol/SKILL.md
@@ -340,14 +340,14 @@ duration_sec: <N>
    - Review URL (if posted)
 3. **Offer the remediation chain** (only if `--remediation-offer` AND `findings_count.critical + findings_count.high > 0`):
    - Read `refs/remediation-handoff.md` and use the exact prompt template there.
-   - The offer must list the five phases and ask one yes/no question.
+   - The offer must list the five phases and ask one yes/no question; end that message with one line that starts exactly `DECISION NEEDED:` followed by that question.
    - Under `--unattended` (shared rules: `~/.claude/WORKER-CONTRACT.md`) this step is off: the offer is not made and `remediation_offered` is `false`.
 4. If the user accepts, run the same chain for every review `--depth` (see `refs/remediation-handoff.md`):
    - **Phase A**: Invoke `/sc:design <REVIEW.md path> --type architecture --format spec --output <output-dir>/remediation-spec.md`
    - **Phase B**: build `remediation-workflow-source.md` (spec copy + `## References` + any `## Review Feedback` from `remediation-review-notes.md`, list syntax flattened with every line's text kept) and invoke `Skill sc:workflow-protocol` on THAT file (not the bare spec) with `--depth standard --handoff none` (never `--handoff implement`, never `--output`), yielding the tasklist package `.dev/tasks/to-do/<id>/<id>.md`
    - **Phase C**: consume the pre-review `sc:workflow` already ran (`reflect_status` / `reflect_report_path` in its return contract; do not re-run `/sc:reflect --mode pre`)
-   - If the Phase C review flags issues, surface them and ask the user whether to refactor or accept-as-is
-   - **Phase D (execution)**: Wait for explicit user sign-off, then the user runs `/sc:implement <pkg>/<id>.md` — the skill does NOT auto-execute
+   - If the Phase C review flags issues, surface them and ask the user whether to refactor or accept-as-is (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and the two options)
+   - **Phase D (execution)**: Wait for explicit user sign-off (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question), then the user runs `/sc:implement <pkg>/<id>.md` — the skill does NOT auto-execute
    - **Phase E**: After execution completes, invoke `/sc:reflect --mode post --spec <remediation-spec.md> --tasklist <pkg-now>/<id>.md --task-log <pkg-now>/progress.md --diff <baseline_ref>` (`<pkg-now>` = `to-do/<id>` or `done/<id>` after implement archives it) BEFORE the user commits. Block on validation failures, do not proceed to commit suggestion.
 5. Return the structured output contract.
 
diff --git a/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md b/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md
index 4637d747f..0094dd0fa 100644
--- a/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md
@@ -132,7 +132,7 @@ Orchestrate parallel brainstorming via:
      - `quick`: 3-5 questions, single batch, ~50000 tokens
      - `standard`: 6-10 questions, 2 batches (clarify → validate), ~200000 tokens
      - `deep`: 10-20 questions, 3 batches (clarify → validate → adversarial probe), ~500000 tokens
-   - Present batch via chat. Wait for user response if `--interactive`; otherwise auto-proceed using best-available context.
+   - Present batch via chat. Wait for user response if `--interactive` (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and, for a choice, the options); otherwise auto-proceed using best-available context.
    - Apply domain-specific question variations from `refs/socratic-templates.md` §Domain-Questions.
 5. **Synthesize seed brief**: Build `seed-brief.md` with:
 
diff --git a/src/superclaude/skills/sc-cli-eval-protocol/SKILL.md b/src/superclaude/skills/sc-cli-eval-protocol/SKILL.md
index 75d1799a2..ef1e18f10 100644
--- a/src/superclaude/skills/sc-cli-eval-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-cli-eval-protocol/SKILL.md
@@ -36,7 +36,7 @@ adds NO flags to the `superclaude eval` CLI.
 
 ### Required (STOP if missing)
 
-- `$1` ∈ {`create`, `run`} — the pipeline selector. STOP and ask if neither is present.
+- `$1` ∈ {`create`, `run`} — the pipeline selector. STOP and ask if neither is present (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and the options `create` and `run`).
   Under `--unattended` (shared rules: `~/.claude/WORKER-CONTRACT.md`) this question is not asked: a missing `$1` resolves as blocked, with the which-pipeline question in `blocked_question`.
 
 ### Optional
diff --git a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
index 3b05e2c86..a6d14108e 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
@@ -28,7 +28,7 @@ The command (`~/.claude/commands/sc/coordinator.md`) holds the Activation sectio
 | `refs/chain.md` | wave 4 only: the chain of commands handed to the worker |
 | `refs/watch.md` | wave 5 only: answer worker questions by rule or escalate |
 | `refs/pull-request.md` | wave 6 only: open the pull request through the person's session and watch it |
-| `refs/merge-gate.md` | wave 7 only: show the gate output and wait for the person's go |
+| `refs/merge-gate.md` | wave 7 only: show the gate output and wait for the person's go (the waiting message ends with a `DECISION NEEDED:` line) |
 | `refs/closeout.md` | wave 8 only: settle the merged pull request, hand back work that is not done |
 | `refs/return-contract.md` | wave 9, and on any stop of the session: write the report entry and print the result |
 | `templates/entry.md` | wave 9: the stub of the work report entry |
@@ -101,7 +101,7 @@ Every stop below ends the same way, except `E-COORD-NOT-A-PERSON-SESSION` (a wor
 - Read each worker's report, answer it by rule or escalate it to the person.
 - Read each wave's ref only when the session reaches that wave.
 - Write each output file as a stub from its template first, then fill it section by section.
-- Show the merge gate output and wait for the person's typed go, except on the owner's own pull requests under standing order O5.
+- Show the merge gate output and wait for the person's typed go (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question), except on the owner's own pull requests under standing order O5.
 - Print one result last, also after a stop.
 
 ## Will Not Do
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md b/src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md
index a4897a876..175e804a5 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md
@@ -5,4 +5,4 @@ Scaffolding: this file is a placeholder. The wave body is owned by a later child
 Purpose: prepare and check the gate and show its output; on the owner's own pull requests (author ironbelly) the coordinator may merge under standing order O5 once CI is green and every Medium-or-higher reviewer finding is fixed, and on every other pull request it waits for the person's typed go; it holds no other standing permission to merge.
 Commands: `superclaude coordinator merge-gate`, `superclaude coordinator merge` (SPEC FR-26 and SEC-01; verbs not built yet, marked as such).
 Template: none
-Ends when: the gate output has been shown and either the owner's own pull request meets the conditions of standing order O5, or the person's typed go for that one pull request is recorded; any other pull request is never merged without that go.
+Ends when: the gate output has been shown and either the owner's own pull request meets the conditions of standing order O5, or the person's typed go for that one pull request is recorded; any other pull request is never merged without that go. The message that waits for the go ends with one line that starts exactly `DECISION NEEDED:` followed by the question.
diff --git a/src/superclaude/skills/sc-git-protocol/refs/submodule.md b/src/superclaude/skills/sc-git-protocol/refs/submodule.md
index 9e06181ae..f1da0fa91 100644
--- a/src/superclaude/skills/sc-git-protocol/refs/submodule.md
+++ b/src/superclaude/skills/sc-git-protocol/refs/submodule.md
@@ -45,7 +45,7 @@ Line: `submodule update <path>... [--url <path>=<url>]...`. One line authorizes
 | `pointer-staged` | the index records a different commit for the module than HEAD does (`index_gitlink` differs from `gitlink`), and `submodule update` checks out the index commit. Print `git restore --staged -- <path>` as advice for the person to run, or to commit the pointer first. |
 | `submodule-dirty` | the module has uncommitted changes; deal with them from inside it |
 | `conflict` | the module has a conflict |
-| `detached-new-commits` | HEAD is detached and on no branch, so an update would orphan commits. Stop and ask. Print `git -C <path> switch -c <name>` as the way to keep them. |
+| `detached-new-commits` | HEAD is detached and on no branch, so an update would orphan commits. Stop and ask (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question). Print `git -C <path> switch -c <name>` as the way to keep them. |
 | `submodule-ahead` | the module is ahead of the record; the `submodule commit-pointer` operation records it |
 | `submodule-diverged` | the two commits have diverged; decide by hand |
 | `in-sync` | nothing to do |
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md b/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
index 17bff99f7..4dd025aa1 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
@@ -86,6 +86,8 @@ Every unsettled STOP (`unsettled`, `out-of-protocol`, `uncertain`, a refused lin
 - the choices from the JSON. With `status: ok`, `abandon` is always offered; `adopt` only when `choices` holds it, otherwise print `reason` (`adopt-not-descendant` or `adopt-unverifiable`) and `detail`. `status: refused` offers nothing and prints its `reason` (`unknown-boundary`, `ambiguous-key`, `already-settled`, `prefix-too-short`); a sidecar, ledger or plan refusal is its own stop, not a choice;
 - what `abandon` means: the key is settled for good, with no commit and no file change, and remaining uncommitted product edits can make a later overlapping task refuse `foreign-change` until the person commits or reverts them.
 
+Except under `--unattended`, the STOP message waits for the person, so end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices.
+
 The executor records neither answer while `quiescent` is not true (FR-116, FR-125): print `quiescence`, tell the person to check that no git or hook process is running in this worktree, and ask again afterwards.
 
 **Who may answer (FR-122).** Only the person's own reply, typed after that STOP in the same conversation, and it must state an offered choice, `abandon` or `adopt`.
@@ -95,7 +97,7 @@ The executor records neither answer while `quiescent` is not true (FR-116, FR-12
 - Not a resolution: text typed earlier (the inline prompt, a plan or brief field), a generic "continue", another agent's message, a coordinator's answer.
 - Under `--unattended` the STOP says the gate is blocked, asks nothing and has no default.
 
-**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.
+**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Like every STOP that waits for the person, it ends with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.
 
 - abandoned: `T<ids>: commit resolved key=<64 hex> as=abandoned at=<date> quote="<words>"`, with no head, basis or differs.
 - adopted: `T<ids>: commit resolved key=<64 hex> as=adopted head=<HEAD just re-read> basis=<basis> differs=<n> at=<date> quote="<words>"`, all three fields required.
diff --git a/src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md b/src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md
index d516359ed..e5620bc63 100644
--- a/src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md
+++ b/src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md
@@ -168,7 +168,7 @@ Pick the line(s) that apply:
 - Tier 1, high confidence: "Apply the fix manually, or re-run with `/sc:troubleshoot --fix <args>` to generate a plan."
 - Tier 1, low confidence (but `--no-escalate`): "Re-run without `--no-escalate` (or with `--depth deep`) to enable Tier 2 fan-out."
 - Tier 2 without `--fix`: "Re-run with `--fix` added to your previous invocation to enter the remediation chain."
-- Tier 2 with `--fix`, awaiting user accept: "Reply **yes** to proceed to the remediation chain (`sc:workflow` plan route), or apply the fix manually."
+- Tier 2 with `--fix`, awaiting user accept: "Reply **yes** to proceed to the remediation chain (`sc:workflow` plan route), or apply the fix manually." The message that shows it ends with one line that starts exactly `DECISION NEEDED:` followed by that question.
 - Tier 3 plan route completed (post-`/sc:implement`): "Run `/sc:reflect --mode post --spec <REPORT.md> --tasklist <pkg-now>/<id>.md --task-log <pkg-now>/progress.md --diff <baseline_ref>` before committing (`<pkg-now>` = the workflow package under `.dev/tasks/to-do/` or, once `/sc:implement` archived it, `.dev/tasks/done/`)."
 
 ## TFEP Consumer
diff --git a/tests/skills/test_turn_end_marker.py b/tests/skills/test_turn_end_marker.py
index bc1c07d7e..2929ddbf9 100644
--- a/tests/skills/test_turn_end_marker.py
+++ b/tests/skills/test_turn_end_marker.py
@@ -46,66 +46,30 @@ PENDING = "pending the skill fix of Task 16"
 # window. A line number would break on every edit, so the text is the key. An empty reason and an
 # entry that no longer matches any hit both fail the test.
 EXEMPT: dict[tuple[str, str], str] = {
-    (
-        "src/superclaude/commands/coordinator.md",
-        "- Show the merge gate output and wait for the person's typed go, except on the owner's own pull requests under standing order O5.",
-    ): PENDING,
     (
         "src/superclaude/skills/ccsession-tag/README.md",
         "> Do not change any file outside `~/.claude/`. Stop and ask me if a step fails.",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-auggie-review-protocol/SKILL.md",
-        "- **Phase D (execution)**: Wait for explicit user sign-off, then the user runs `/sc:implement <pkg>/<id>.md` — the skill does NOT auto-execute",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-brainstorm-protocol/SKILL.md",
-        "- Present batch via chat. Wait for user response if `--interactive`; otherwise auto-proceed using best-available context.",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-cli-eval-protocol/SKILL.md",
-        "- `$1` ∈ {`create`, `run`} — the pipeline selector. STOP and ask if neither is present.",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-coordinator-protocol/SKILL.md",
-        "| `refs/merge-gate.md` | wave 7 only: show the gate output and wait for the person's go |",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-coordinator-protocol/SKILL.md",
-        "- Show the merge gate output and wait for the person's typed go, except on the owner's own pull requests under standing order O5.",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-git-protocol/refs/submodule.md",
-        "| `detached-new-commits` | HEAD is detached and on no branch, so an update would orphan commits. Stop and ask. Print `git -C <path> switch -c <name>` as the way to keep them. |",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-implement-protocol/refs/commit-step.md",
-        "**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.",
-    ): PENDING,
+    ): "case b: text the person pastes into their own session as a prompt, not a pause of a skill",
     (
         "src/superclaude/skills/sc-issue-protocol/refs/claim.md",
         '- `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand: the Full Submit go is the owner\'s Pipeline value plus an approval in the `Approved` field for that issue, only the governed agent that the coordinator starts from the handoff carries it, and a hand launch has no such go). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `worktree` with the stage `plan`: "The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement." For `full`: "It runs every step of its chain and stops after the last step (after implementation when the chain reaches Implement; a Research or Debug chain is a single step)." For `full` with `--submit`: "It commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."',
-    ): PENDING,
+    ): "case b: the status line the claim prints about a worktree agent that waits at the plan boundary, not a pause of this skill",
     (
         "src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md",
         "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
-    ): PENDING,
+    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
     (
         "src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md",
         "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
-    ): PENDING,
+    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
     (
         "src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md",
         "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
-    ): PENDING,
+    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
     (
         "src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md",
         "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
-    ): PENDING,
-    (
-        "src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md",
-        '- Tier 2 with `--fix`, awaiting user accept: "Reply **yes** to proceed to the remediation chain (`sc:workflow` plan route), or apply the fix manually."',
-    ): PENDING,
+    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
 }
 
 _ITEM = re.compile(r"^\s*([-*+]|\d+[.)])\s")

Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): the edited files are installed markdown primitives under src/superclaude/ (commands/coordinator.md, skills/sc-coordinator-protocol/{SKILL.md,refs/merge-gate.md}, skills/sc-auggie-review-protocol/SKILL.md, skills/sc-brainstorm-protocol/SKILL.md, skills/sc-cli-eval-protocol/SKILL.md, skills/sc-troubleshoot-protocol/refs/report-template.md, skills/sc-git-protocol/refs/submodule.md, skills/sc-implement-protocol/refs/commit-step.md); the last two are mirrored byte for byte under plugins/superclaude/skills/. Test files that pin their text: tests/skills, tests/commands. No file under src/superclaude/cli/ changed.
Gate logs on disk (read them yourself; they are not in the diff above): .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-lint.log, .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-verify-sync.log (both small, diffed above), .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-skills-test.log (uv run pytest tests/skills -q), .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-make-test.log (first whole-repo make test run) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-make-test-rerun.log (second whole-repo make test run, after make install into the checkout's .venv; setup log t16-make-install.log). Run on 2026-12-08 after make sync-dev.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u2-hit-list.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u2-hit-list.md
index 8a9d46f69..130786101 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u2-hit-list.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u2-hit-list.md
@@ -15,7 +15,7 @@ added, in the pinned form of `launch-prompt.md:24`).
 | 6 | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:31` | c | Table row for the merge gate wave: the waiting message ends with a `DECISION NEEDED:` line. The ref `refs/merge-gate.md` also got one sentence. |
 | 7 | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:104` | c | Same as hit 1 (the Will list of the skill). |
 | 8 | `src/superclaude/skills/sc-git-protocol/refs/submodule.md:48` | c | `detached-new-commits` stops and asks the person. Marker sentence added; mirrored byte for byte under `plugins/superclaude/skills/`. |
-| 9 | `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:98` (now `:100`) | c | The commit-step STOP asks the person to abandon or adopt a boundary; it is a real pause, not only a re-ask. A sentence was added to the Display block and to the Record line; mirrored under `plugins/superclaude/skills/`. |
+| 9 | `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:98` (now `:100`) | c | The commit-step STOP asks the person to abandon or adopt a boundary; it is a real pause, not only a re-ask. A sentence was added to the Display block and to the Record line, scoped to the waiting STOP (the `--unattended` STOP asks nothing and gets no marker); mirrored under `plugins/superclaude/skills/`. |
 | 10 | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:201` | b | A status line the claim prints about a worktree agent that waits at a plan boundary; not a pause of this skill. Exempt. |
 | 11 | `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md:93` | b | Issue body text that a later agent reads. Exempt. |
 | 12 | `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:63` | b | Same as hit 11. Exempt. |
@@ -39,9 +39,21 @@ for byte. `test_plugin_skill_folder_is_byte_identical` (`tests/skills/test_git_p
 
 ## sync-dev and verify-sync
 
-`make sync-dev` was refused by the launch-level guard of this session (it writes `.claude/hooks`
-and settings-adjacent files), so it was not run and `.claude/` was not changed. `make verify-sync`
-runs and reports 186 `MISSING` entries under `.claude/` (skills, agents, commands, templates that
-were never synced into this worktree), none of them a content difference of the edited files; it
-fails for that reason, which this change did not cause and cannot fix without `make sync-dev`.
-No `.claude/` path is staged.
+`make sync-dev` ran in the resumed session on 2026-12-08 (exit 0; the earlier session's guard had
+refused it). It wrote only the gitignored `.claude/` copies. `make verify-sync` then printed
+`All components in sync.` (exit 0, `t16-verify-sync.log`). No `.claude/` path is staged
+(`git status --short` shows none).
+
+Gate evidence in this folder: `t16-lint.log` (`make lint`, exit 0), `t16-skills-test.log`
+(`uv run pytest tests/skills -q`: 4817 passed, 2 skipped, 2 xfailed) and `t16-verify-sync.log`.
+The two V6 tests (`test_plugin_skill_folder_is_byte_identical`,
+`test_plugin_ships_managed_implement_protocol_and_helper`) pass (2 passed).
+
+`make test` ran twice on the whole repo. First run, `t16-make-test.log`: exit 2, 33857 passed and
+2 failed (`tests/cli/eval/test_claude_process_adapter.py`, both "No module named ruff" in this
+checkout's `.venv`, an environment gap that no T16 file touches); the log is kept as it was. After
+`make install` (`uv pip install -e ".[dev]"`, which writes only to `./.venv`; log
+`t16-make-install.log`) the two tests pass (13 passed), and the second run,
+`t16-make-test-rerun.log`, ends `33859 passed, 70 skipped, 2 xfailed` with `make test exit=0`.
+(`t16-ruff-rerun.log` is an earlier check of the same two tests with ruff supplied by `uv run
+--with ruff`.)
diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md b/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md
index 026241cea..4dd025aa1 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md
@@ -86,7 +86,7 @@ Every unsettled STOP (`unsettled`, `out-of-protocol`, `uncertain`, a refused lin
 - the choices from the JSON. With `status: ok`, `abandon` is always offered; `adopt` only when `choices` holds it, otherwise print `reason` (`adopt-not-descendant` or `adopt-unverifiable`) and `detail`. `status: refused` offers nothing and prints its `reason` (`unknown-boundary`, `ambiguous-key`, `already-settled`, `prefix-too-short`); a sidecar, ledger or plan refusal is its own stop, not a choice;
 - what `abandon` means: the key is settled for good, with no commit and no file change, and remaining uncommitted product edits can make a later overlapping task refuse `foreign-change` until the person commits or reverts them.
 
-The STOP message waits for the person, so end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices.
+Except under `--unattended`, the STOP message waits for the person, so end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices.
 
 The executor records neither answer while `quiescent` is not true (FR-116, FR-125): print `quiescence`, tell the person to check that no git or hook process is running in this worktree, and ask again afterwards.
 
@@ -97,7 +97,7 @@ The executor records neither answer while `quiescent` is not true (FR-116, FR-12
 - Not a resolution: text typed earlier (the inline prompt, a plan or brief field), a generic "continue", another agent's message, a coordinator's answer.
 - Under `--unattended` the STOP says the gate is blocked, asks nothing and has no default.
 
-**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Like every STOP, it ends with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.
+**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Like every STOP that waits for the person, it ends with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.
 
 - abandoned: `T<ids>: commit resolved key=<64 hex> as=abandoned at=<date> quote="<words>"`, with no head, basis or differs.
 - adopted: `T<ids>: commit resolved key=<64 hex> as=adopted head=<HEAD just re-read> basis=<basis> differs=<n> at=<date> quote="<words>"`, all three fields required.
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md b/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
index 026241cea..4dd025aa1 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
@@ -86,7 +86,7 @@ Every unsettled STOP (`unsettled`, `out-of-protocol`, `uncertain`, a refused lin
 - the choices from the JSON. With `status: ok`, `abandon` is always offered; `adopt` only when `choices` holds it, otherwise print `reason` (`adopt-not-descendant` or `adopt-unverifiable`) and `detail`. `status: refused` offers nothing and prints its `reason` (`unknown-boundary`, `ambiguous-key`, `already-settled`, `prefix-too-short`); a sidecar, ledger or plan refusal is its own stop, not a choice;
 - what `abandon` means: the key is settled for good, with no commit and no file change, and remaining uncommitted product edits can make a later overlapping task refuse `foreign-change` until the person commits or reverts them.
 
-The STOP message waits for the person, so end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices.
+Except under `--unattended`, the STOP message waits for the person, so end that message with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices.
 
 The executor records neither answer while `quiescent` is not true (FR-116, FR-125): print `quiescence`, tell the person to check that no git or hook process is running in this worktree, and ask again afterwards.
 
@@ -97,7 +97,7 @@ The executor records neither answer while `quiescent` is not true (FR-116, FR-12
 - Not a resolution: text typed earlier (the inline prompt, a plan or brief field), a generic "continue", another agent's message, a coordinator's answer.
 - Under `--unattended` the STOP says the gate is blocked, asks nothing and has no default.
 
-**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Like every STOP, it ends with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.
+**Record (FR-120, FR-123).** Just before recording, re-read HEAD and run `resolve-check` again. If `head`, `basis`, `differs` or `choices` differ from what was displayed, or `quiescent` is not true, record nothing, redisplay the STOP and ask again. Like every STOP that waits for the person, it ends with one line that starts exactly `DECISION NEEDED:` followed by the question and the offered choices. Otherwise append exactly one line to `commits.md` that matches one of the two `resolved` regexes above, then run reconcile again, release the ordinary pins (Pins above) and continue only if every other gate passes.
 
 - abandoned: `T<ids>: commit resolved key=<64 hex> as=abandoned at=<date> quote="<words>"`, with no head, basis or differs.
 - adopted: `T<ids>: commit resolved key=<64 hex> as=adopted head=<HEAD just re-read> basis=<basis> differs=<n> at=<date> quote="<words>"`, all three fields required.

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T16.AC2 at=.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u2-hit-list.md:302 anchor="Then run `make sync-dev` and `make verify-sync`" chk=amiss:y,false:n,harm:n,constraint:y family=ac2-make-gates fix=run make sync-dev and make verify-sync in a session the guard allows; keep non-empty make lint and make test logs first=A1 origin=new: make verify-sync not made to pass (sync-dev refused by the launch-level guard), the make test log was empty when read (a rerun was in progress), no make lint log
F1.2 sev=blocking trigger=B4 ac=T16.AC5 at=src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:98 anchor="Fixed branches that only report or auto-proceed text received no marker sentence" chk=amiss:n,false:y,harm:n,constraint:y family=marker-on-nonwaiting-branch fix=scope the added sentences with except under --unattended and recopy to plugins first=A1 origin=new: the added marker sentences reached the --unattended STOP that only reports
Saved-probe re-check hit locations (may be empty): 
src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:89
src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:98
src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:100
plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md:89
plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md:98
plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md:100
src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:144
src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:336
src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:343
src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:344
src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:349
src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:350
src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:39
src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:40
src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:60
src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:86
src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:96
src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:116
src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:139
src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:154
src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:162
src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:219
src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:93
src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:107
src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:109
src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:135
src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:192
src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:284
src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:287
src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:358
(family ac2-make-gates has no probe command: re-check the make gates from the logs named in the context block)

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
