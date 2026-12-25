# Batch 62 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md` — usage examples for `/sc:business-panel`. Installed by name (`src/superclaude/cli/install_core.py:18`), but grep `BUSINESS_PANEL_EXAMPLES` over `src/superclaude/**/*.md` finds only its own title: no command, skill or `@` import points an agent at it.
- [ ] `src/superclaude/core/BUSINESS_SYMBOLS.md` — emoji symbol table for business-panel output. Installed by name (`src/superclaude/cli/install_core.py:19`), but grep `BUSINESS_SYMBOLS` over `src/superclaude/**/*.md` finds only its own title: no loader or pointer found.

## Keep (verified legitimate)

- `src/superclaude/commands/auggie-review.md` — code review command (referenced by: tests/skills/test_worker_contract.py:4433; installed by glob, src/superclaude/cli/install_commands.py:196)
- `src/superclaude/commands/brainstorm.md` — multi-agent brainstorm command (referenced by: src/superclaude/core/HOW-WE-WORK.md:53; its `spec:` target .dev/eval-workspaces/sc-brainstorm/SPEC.md exists)
- `src/superclaude/commands/business-panel.md` — business expert panel command (referenced by: tests/commands/test_help_text_fixes.py:15)
- `src/superclaude/commands/cleanup-audit.md` — multi-pass repository audit command (referenced by: tests/skills/test_model_alias_policy.py:400)
- `src/superclaude/commands/cleanup.md` — code cleanup command (referenced by: tests/commands/test_help_text_fixes.py:39)
- `src/superclaude/commands/cli-eval.md` — eval suite create/run command (referenced by: tests/skills/test_issue_worker_agents.py:901)
- `src/superclaude/commands/closeout.md` — settles a merged pull request (referenced by: tests/commands/test_closeout_command.py:11)
- `src/superclaude/commands/coordinator.md` — opens the project coordinator session (referenced by: tests/commands/test_coordinator_command.py:15)
- `src/superclaude/commands/decide.md` — recommends a pick for open decisions (referenced by: src/superclaude/cli/review/decide/eval/decide_arm.py:93)
- `src/superclaude/commands/design.md` — architecture and API design command (referenced by: src/superclaude/core/HOW-WE-WORK.md:64)
- `src/superclaude/commands/document.md` — documentation generation command (referenced by: src/superclaude/core/HOW-WE-WORK.md:42)
- `src/superclaude/commands/explain.md` — code explanation command (referenced by: src/superclaude/core/HOW-WE-WORK.md:15)
- `src/superclaude/commands/git.md` — local git operations command (referenced by: tests/commands/test_git_command.py:13)
- `src/superclaude/commands/graph.md` — code-graph index status and init (referenced by: src/superclaude/core/HOW-WE-WORK.md:303; tests/commands/test_graph_command.py:1)
- `src/superclaude/commands/handoff.md` — session log to handoff document, self-labelled "temporary v0" (referenced by: tests/commands/test_handoff_command.py:11)
- `src/superclaude/commands/help.md` — lists installed commands and skills (referenced by: tests/commands/test_help_command.py:9)
- `src/superclaude/commands/impact.md` — lists dependents of a symbol or diff (referenced by: src/superclaude/core/HOW-WE-WORK.md:304; tests/commands/test_impact_command.py:1)
- `src/superclaude/commands/implement.md` — spec executor command (referenced by: tests/skills/test_implement_commit_option.py:13)
- `src/superclaude/commands/init-lite.md` — read-only context audit command (referenced by: src/superclaude/core/HOW-WE-WORK.md:233)
- `src/superclaude/commands/issue.md` — GitHub issue claim and create (referenced by: tests/commands/test_issue_command.py:12)
- `src/superclaude/commands/iteration-clickup.md` — turns an iteration plan into ClickUp items (referenced by: tests/commands/test_iteration_clickup_command.py:7)
- `src/superclaude/commands/iteration-plan.md` — plans the next team iteration (referenced by: tests/commands/test_iteration_plan_command.py:13)
- `src/superclaude/commands/pm.md` — project manager agent command (referenced by: src/superclaude/core/HOW-WE-WORK.md:308; tests/commands/test_help_text_fixes.py:87)
- `src/superclaude/commands/post-release.md` — docs and install-script sync for a release (referenced by: tests/commands/test_post_release_command.py:11)
- `src/superclaude/commands/pr-submit.md` — opens a pull request and monitors reviews (referenced by: tests/pr_submit/test_static_grep.py:934)
- `src/superclaude/commands/recommend.md` — picks the right command for a goal (referenced by: tests/skills/test_sc_recommend_routing_contract.py:29)
- `src/superclaude/commands/reflect.md` — tiered review of a plan or finished work (referenced by: tests/unit/test_cli_install.py:649; its `supersedes:` target exists under .dev/)
- `src/superclaude/commands/release-pipeline.md` — starts or resumes a full release (referenced by: src/superclaude/core/HOW-WE-WORK.md:237)
- `src/superclaude/commands/release-prep.md` — first phase of a release (referenced by: tests/skills/test_release_prep_ends_at_open_pr.py:15)
- `src/superclaude/commands/release-split.md` — release split analysis (referenced by: src/superclaude/core/HOW-WE-WORK.md:71)
- `src/superclaude/commands/release.md` — publishes a tested candidate (referenced by: tests/commands/test_release_command.py:10)
- `src/superclaude/commands/research.md` — deep web research command (referenced by: src/superclaude/core/HOW-WE-WORK.md:139; tests/commands/test_research_command.py:1)
- `src/superclaude/commands/swarm-wizard.md` — guided launcher for the swarm CLI (referenced by: src/superclaude/core/HOW-WE-WORK.md:153)
- `src/superclaude/commands/sweep.md` — read-only report on Orca runs and sessions (referenced by: src/superclaude/core/HOW-WE-WORK.md:312; tests/commands/test_sweep_command.py:1)
- `src/superclaude/commands/task.md` — unified task execution command (referenced by: tests/skills/test_implement_commit_rules.py:265; skill sc-task-protocol exists)
- `src/superclaude/commands/troubleshoot.md` — tiered debugging command (referenced by: tests/troubleshoot/test_hardening_verdict.py:116)
- `src/superclaude/commands/workflow.md` — implementation plan generator (referenced by: tests/skills/test_workflow_remediation.py:3126)
- `src/superclaude/commands/worktrees.md` — worktree cleanup command (referenced by: tests/commands/test_worktrees_command.py:11)
- `src/superclaude/core/BASH_INSPECTION_POLICY.md` — batching policy, `@`-imported by core/CLAUDE.md line 3 (referenced by: src/superclaude/cli/install_core.py:17; src/superclaude/cli/prompt_policy.py:5)
- `src/superclaude/core/CLAUDE.md` — always-loaded framework context (referenced by: src/superclaude/cli/install_core.py:20; tests/cli/test_bash_inspection_policy.py:32)
- `src/superclaude/core/CODEGRAPH.md` — codegraph usage rules (referenced by: src/superclaude/cli/install_core.py:21; src/superclaude/commands/graph.md:16)
- `src/superclaude/core/HOW-WE-WORK.md` — routing guide (referenced by: src/superclaude/cli/install_core.py:22; src/superclaude/cli/recommend/cache.py:34)
- `src/superclaude/core/ISSUE-BACKLOG.md` — Lite issue template for parked work; near-copy of ISSUE-HANDOFF on purpose, a test compares the two (referenced by: tests/cli/test_issue_body_templates.py:99)
- `src/superclaude/core/ISSUE-FULL.md` — Full issue template (referenced by: src/superclaude/cli/install_core.py:24; src/superclaude/commands/issue.md:21)
- `src/superclaude/core/ISSUE-HANDOFF.md` — Lite issue template for handed-off work (referenced by: tests/cli/test_issue_body_templates.py:100)
- `src/superclaude/core/ISSUE-STANDARD.md` — Standard issue template (referenced by: src/superclaude/cli/install_core.py:26; src/superclaude/cli/sweep/ask_format.py:32)
- `src/superclaude/core/ISSUE-TIERS.md` — rules for choosing an issue template (referenced by: src/superclaude/cli/install_core.py:27; src/superclaude/commands/issue.md:21)
- `src/superclaude/core/PRINCIPLES.md` — engineering principles (referenced by: src/superclaude/cli/install_core.py:28; src/superclaude/core/CLAUDE.md:68)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none) Method note: the first 12 to 25 lines of all 50 files were read. Reference greps covered `src/superclaude`, `tests`, and for the two business files also `docs`, `scripts`, `plugins`, `skills`, `agents`. `.dev/` was not searched. No Python files in this batch, so the wiring check did not apply.

## Summary

- DELETE: 0 | REVIEW: 2 | KEEP: 48 | .gitignore: 0
