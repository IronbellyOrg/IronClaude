1a3ea3223cb66aa379bfbbc8e4ab3d5722a01b4b
Review one task for spec compliance.

Task brief: 
Depends on: Task 2

Read each line, then change only the word that the move makes false and keep every other word. The eight lines are: `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md` lines 68 ("`audit-scanner` (Sonnet), ... `audit-analyzer` (Sonnet), ... `audit-comparator` (Sonnet)"), 95 ("audit-scanner (Sonnet, Pass 1)" and the four others on that line) and 114 ("Uses Sonnet agents"); `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md` lines 77, 78 and 79 ("Sonnet agents" on each of the three pass lines); `src/superclaude/commands/cleanup-audit.md` lines 46 ("Pass 1 (Sonnet surface scan ...", "Pass 2 (Sonnet structural audit", "Pass 3 (Sonnet cross-cutting comparison") and 56 ("Uses Sonnet agents"). Use wording that stays true when the model changes, for example "the audit agents" or "(model set in the agent file)", the same way in all three files, and write no picker id and no model name. Run `make sync-dev` after the edits.

Acceptance criteria:
- T3.AC1: `grep -rn "Sonnet" src/superclaude/skills/sc-cleanup-audit-protocol src/superclaude/commands/cleanup-audit.md` prints nothing, and `git diff` for the three files shows only the lines named above changed.
- T3.AC2: `test_cleanup_audit_docs_match_the_audit_scanner_pin` and `test_tier_ids_appear_only_in_allowed_paths` in `tests/skills/test_model_alias_policy.py` pass.
- T3.AC3: The tests that read the three files pass: those found with `grep -rl --include='*.py' -e "sc-cleanup-audit-protocol" -e "cleanup-audit.md" tests` plus `tests/skills/test_model_alias_policy.py`, run with the settings of the Constraints, with the result in `./artifacts/t3-tests.log`; the search output lists only `.py` files.
- T3.AC4: No sentence in the three files still contradicts the audit agents' model line: each edited line reads correctly on its own.
- T3.AC5: `make verify-sync` passes after `make sync-dev`, so the ignored `.claude/` copies of the three files equal their sources.
Global constraints: 
- Edit only: `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`, `src/superclaude/commands/cleanup-audit.md`, `tests/skills/test_model_alias_policy.py`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, and `.dev/issues/916/` for evidence. The only other copies of these texts are the gitignored `.claude/` mirror (refreshed by `make sync-dev`) and an installed copy under `.venv/`, which is never edited; Task 1 records a search of `plugins/superclaude` for the three texts before any edit.
- Do not touch any file under `src/superclaude/agents/` or `plugins/superclaude/`, any `model:`, `effort:`, `tools:` or `permissionMode:` line, or `src/superclaude/skills/sc-reflect-protocol/SKILL.md`.
- No picker id (for example `claude-gw-tier1b`) and no undated native model id (for example `claude-sonnet-5-5`) is written into the cleanup-audit files or the developer guide. For the cleanup-audit files `test_tier_ids_appear_only_in_allowed_paths` enforces this (they sit under `src/superclaude/skills` and `src/superclaude/commands`). It does not scan `docs/`, so for the developer guide Task 4 carries its own search.
- This branch is `clayphi/issue-916-docs`, local only. Nothing is pushed, no pull request is opened and nothing is merged until pull request 1020 is merged; the branch `clayphi/issue-916-tiers` is not modified.
- This plan's run does not commit. `/sc:implement` archives the package after the last task and does not commit unless `--commit-tasks` is typed (the repository copy of the skill has that flag, the installed copy in the user's home folder does not). The agent commits afterwards on `clayphi/issue-916-docs`, staging `.dev/tasks`, the six edited files and `.dev/issues/916` and nothing under `.claude/` except `.claude/settings.json`, and pushes nothing.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run --with ruff==0.15.20 pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason that has nothing to do with this change, and `.venv` has no `ruff` module for tests that call `python -m ruff`. `pyproject.toml` pins `ruff==0.15.20` because format output changes between versions; the `ruff` on the path is a different version, so every ruff command of this plan is `uv run --with ruff==0.15.20 ruff ...`.
- A search for covering tests always carries `--include='*.py'`, so a `.json` fixture or a `.pyc` file is never passed to pytest (pytest exits with code 4 on a path it cannot collect).
- Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` writes there and `make verify-sync` must pass.
Start sha: 1a3ea3223cb66aa379bfbbc8e4ab3d5722a01b4b
Diff against the start snapshot: diff --git a/src/superclaude/commands/cleanup-audit.md b/src/superclaude/commands/cleanup-audit.md
index c3f373bfd..6c470bf9a 100644
--- a/src/superclaude/commands/cleanup-audit.md
+++ b/src/superclaude/commands/cleanup-audit.md
@@ -43,7 +43,7 @@ personas: [analyzer, architect, devops, qa, refactorer]
 
 ## Behavioral Summary
 
-Spawns parallel subagents in 3 escalating passes: Pass 1 (Sonnet surface scan classifying files as DELETE/REVIEW/KEEP), Pass 2 (Sonnet structural audit producing mandatory 8-field per-file profiles), Pass 3 (Sonnet cross-cutting comparison producing duplication matrices with overlap percentages). Each pass uses evidence-gated classification requiring grep proof for every recommendation. Quality validated via spot-check sampling (10%). Reports written to `.claude-audit/`. Incremental checkpointing enables resume-from-checkpoint on session interruption.
+Spawns parallel subagents in 3 escalating passes: Pass 1 (surface scan classifying files as DELETE/REVIEW/KEEP), Pass 2 (structural audit producing mandatory 8-field per-file profiles), Pass 3 (cross-cutting comparison producing duplication matrices with overlap percentages). Each pass uses evidence-gated classification requiring grep proof for every recommendation. Quality validated via spot-check sampling (10%). Reports written to `.claude-audit/`. Incremental checkpointing enables resume-from-checkpoint on session interruption.
 
 ## Examples
 
@@ -53,7 +53,7 @@ Spawns parallel subagents in 3 escalating passes: Pass 1 (Sonnet surface scan cl
 /sc:cleanup-audit
 ```
 
-Runs Pass 1 surface scan on the entire repository. Uses Sonnet agents to classify every file as DELETE/REVIEW/KEEP. Produces per-batch reports and a consolidated summary at `.claude-audit/pass1-summary.md`.
+Runs Pass 1 surface scan on the entire repository. Uses audit agents to classify every file as DELETE/REVIEW/KEEP. Produces per-batch reports and a consolidated summary at `.claude-audit/pass1-summary.md`.
 
 ### Structural Audit of Source Directory
 
diff --git a/src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md b/src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md
index ed2cdcf3b..bbd66651b 100644
--- a/src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md
@@ -65,7 +65,7 @@ argument-hint: "[target-path] [--pass surface|structural|cross-cutting|all] [--b
    the form `EXCLUDE: <regex>` are added to the exclusion set. The default
    exclusions cannot be removed — they are a floor, not a ceiling.
 2. **Configure**: Parse `$ARGUMENTS` for pass selection and focus area. Load pass-specific rules from `rules/` supporting files. Create TodoWrite tasks for each batch. Initialize output directory at `.claude-audit/`.
-3. **Orchestrate**: Spawn parallel subagents via Task tool in waves of 7-8 concurrent agents. Pass 1 uses `audit-scanner` (Sonnet), Pass 2 uses `audit-analyzer` (Sonnet), Pass 3 uses `audit-comparator` (Sonnet). Each agent writes batch reports incrementally to disk. Track progress via TodoWrite.
+3. **Orchestrate**: Spawn parallel subagents via Task tool in waves of 7-8 concurrent agents. Pass 1 uses `audit-scanner`, Pass 2 uses `audit-analyzer`, Pass 3 uses `audit-comparator`; each agent's model is set in its agent file. Each agent writes batch reports incrementally to disk. Track progress via TodoWrite.
 4. **Validate**: Spawn `audit-validator` for 10% spot-check sampling (5 findings per 50 files). Verify grep claims match actual results. Enforce quality gates: all batch reports must have required sections and mandatory per-file profiles. Failed reports trigger regeneration.
 5. **Report**: Spawn `audit-consolidator` to merge batch reports into pass summaries. For `--pass all`, produce final report with executive summary, prioritized action items, cross-cutting findings, and discovered issues registry. Apply ultrathink synthesis for cross-pass pattern extraction. The final report of `--pass all` is `.claude-audit/final-report.md`.
 
@@ -92,7 +92,7 @@ Key behaviors:
 - **Bash(git/wc/find/du)**: Controlled shell access for orchestrator only — `git ls-files` for inventory, `wc` for counting, `find` for scope calculation, `du` for size metrics
 - **Write**: Report generation restricted to `.claude-audit/` output directory — batch reports, pass summaries, final report, progress tracking files. Except under `--unattended`: `<report-dir>/return-contract.yaml` is also written (see the Unattended mode section of the command file).
 - **TodoWrite**: Progress tracking with per-batch tasks — create tasks during Configure, update during Orchestrate, verify completion during Validate
-- **Task**: Subagent delegation with 5 specialized agent types — audit-scanner (Sonnet, Pass 1), audit-analyzer (Sonnet, Pass 2), audit-comparator (Sonnet, Pass 3), audit-consolidator (Sonnet, reports), audit-validator (Sonnet, spot-check)
+- **Task**: Subagent delegation with 5 specialized agent types — audit-scanner (Pass 1), audit-analyzer (Pass 2), audit-comparator (Pass 3), audit-consolidator (reports), audit-validator (spot-check); each agent's model is set in its agent file
 
 ## Key Patterns
 
@@ -111,7 +111,7 @@ Key behaviors:
 /sc:cleanup-audit
 ```
 
-Runs Pass 1 surface scan on the entire repository. Uses Sonnet agents to classify every file as DELETE/REVIEW/KEEP. Produces per-batch reports and a consolidated summary at `.claude-audit/pass1-summary.md`.
+Runs Pass 1 surface scan on the entire repository. Uses audit agents to classify every file as DELETE/REVIEW/KEEP. Produces per-batch reports and a consolidated summary at `.claude-audit/pass1-summary.md`.
 
 ### Structural Audit of Source Directory
 
diff --git a/src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md b/src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md
index 6c4a23565..4fd31c512 100644
--- a/src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md
+++ b/src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md
@@ -74,9 +74,9 @@ Numbered list of all systemic issues found across all passes:
 
 ### Passes Executed
 
-- **Pass 1 (Surface Scan)**: {file count} files, {batch count} batches, Sonnet agents
-- **Pass 2 (Structural Audit)**: {file count} files, {batch count} batches, Sonnet agents
-- **Pass 3 (Cross-Cutting Sweep)**: {file count} files, {batch count} batches, Sonnet agents
+- **Pass 1 (Surface Scan)**: {file count} files, {batch count} batches, audit agents
+- **Pass 2 (Structural Audit)**: {file count} files, {batch count} batches, audit agents
+- **Pass 3 (Cross-Cutting Sweep)**: {file count} files, {batch count} batches, audit agents
 
 ### Quality Assurance
 
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-grep.log b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-grep.log
new file mode 100644
index 000000000..3298d1716
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-grep.log
@@ -0,0 +1,2 @@
+command: grep -rn "Sonnet" src/superclaude/skills/sc-cleanup-audit-protocol src/superclaude/commands/cleanup-audit.md
+matches: 0
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-search.txt b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-search.txt
new file mode 100644
index 000000000..d6a0c403b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-search.txt
@@ -0,0 +1,6 @@
+search: grep -rl --include='*.py' -e sc-cleanup-audit-protocol -e cleanup-audit.md tests
+tests/unit/test_cli_install.py
+tests/skills/test_model_alias_policy.py
+tests/skills/test_worker_contract.py
+tests/skills/test_codegraph_adoption.py
+tests/skills/test_repo_inventory_nongit.py
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-tests.log b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-tests.log
new file mode 100644
index 000000000..01e918104
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-tests.log
@@ -0,0 +1,12 @@
+........................................................................ [ 55%]
+........................................................................ [ 61%]
+........................................................................ [ 67%]
+........................................................................ [ 73%]
+........................................................................ [ 79%]
+........................................................................ [ 85%]
+........................................................................ [ 92%]
+                                                                         [ 92%]
+tests/unit/test_cli_install.py ......................................... [ 95%]
+.....................................................                    [100%]
+
+============================ 1183 passed in 10.04s =============================
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-guard.log b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-guard.log
new file mode 100644
index 000000000..8c009686d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-guard.log
@@ -0,0 +1,3 @@
+tests/skills/test_model_alias_policy.py ..                               [100%]
+
+============================== 2 passed in 1.87s ===============================
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-verify-sync.log b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-verify-sync.log
new file mode 100644
index 000000000..0ba0a1151
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t3-verify-sync.log
@@ -0,0 +1,208 @@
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
+  ✅ frontend-architect.md
+  ✅ implement-retry-adviser.md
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
+make verify-sync rc=0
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
