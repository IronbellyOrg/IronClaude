# Batch 59 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` — src/superclaude/cli/issue_pipeline/brief.py:41
- `src/superclaude/cli/review/decide/eval/data/chair-prompt.md` — src/superclaude/cli/review/decide/eval/judge.py:62
- `src/superclaude/cli/review/decide/eval/data/judge-prompt.md` — src/superclaude/cli/review/decide/eval/judge.py:127
- `src/superclaude/cli/review/decide/eval/data/leak-audit-prompt.md` — src/superclaude/cli/review/decide/eval/judge.py:47
- `src/superclaude/cli/review/decide/eval/data/limits-text-n15.md` — src/superclaude/cli/review/decide/eval/report.py:63 (filename built at run time)
- `src/superclaude/cli/review/decide/eval/data/limits-text-n16.md` — src/superclaude/cli/review/decide/eval/report.py:63 (filename built at run time)
- `src/superclaude/cli/review/decide/eval/data/limits-text.md` — src/superclaude/cli/review/decide/eval/report.py:39
- `src/superclaude/cli/swarm/lenses/templates/bare-review-output.md` — src/superclaude/cli/swarm/lenses/bare_review.py:35
- `src/superclaude/cli/swarm/lenses/templates/doc-completeness-output.md` — src/superclaude/cli/swarm/lenses/doc_completeness.py:24
- `src/superclaude/cli/swarm/lenses/templates/edge-case-hunt-output.md` — src/superclaude/cli/swarm/lenses/edge_case_hunt.py:25
- `src/superclaude/cli/swarm/lenses/templates/feasibility-probe-output.md` — src/superclaude/cli/swarm/lenses/feasibility_probe.py:24
- `src/superclaude/cli/swarm/lenses/templates/refactor-find-output.md` — src/superclaude/cli/swarm/lenses/refactor_find.py:25
- `src/superclaude/cli/swarm/lenses/templates/reflect-review-output.md` — src/superclaude/cli/swarm/lenses/reflect_review.py:29
- `src/superclaude/cli/swarm/lenses/templates/troubleshoot-hypothesis-output.md` — src/superclaude/cli/swarm/lenses/troubleshoot_hypothesis.py:27
- `src/superclaude/commands/README.md` — tests/skills/test_release_testing_e2e_install.py:65
- `src/superclaude/commands/adversarial.md` — src/superclaude/core/HOW-WE-WORK.md:148
- `src/superclaude/commands/agent.md` — tests/unit/test_cli_install.py:503
- `src/superclaude/commands/analyze.md` — tests/unit/test_cli_install.py:673
- `src/superclaude/commands/auggie-review.md` — tests/commands/test_auggie_review_revagent.py:14
- `src/superclaude/commands/brainstorm.md` — src/superclaude/cli/issue_pipeline/route_floor.py:39
- `src/superclaude/commands/business-panel.md` — tests/commands/test_help_text_fixes.py:15
- `src/superclaude/commands/cleanup-audit.md` — tests/skills/test_model_alias_policy.py:361
- `src/superclaude/commands/cleanup.md` — tests/commands/test_help_text_fixes.py:39
- `src/superclaude/commands/cli-eval.md` — tests/skills/test_issue_worker_agents.py:901
- `src/superclaude/commands/closeout.md` — tests/commands/test_closeout_command.py:11
- `src/superclaude/commands/coordinator.md` — tests/commands/test_coordinator_command.py:15
- `src/superclaude/commands/decide.md` — tests/skills/test_decide_v0_primitive.py:13
- `src/superclaude/commands/design.md` — tests/recommend/test_routing_refresh.py:610
- `src/superclaude/commands/document.md` — tests/skills/test_codegraph_adoption.py:255
- `src/superclaude/commands/explain.md` — tests/recommend/test_routing_refresh.py:323
- `src/superclaude/commands/git.md` — tests/commands/test_git_command.py:13
- `src/superclaude/commands/graph.md` — tests/commands/test_graph_command.py:17
- `src/superclaude/commands/handoff.md` — tests/commands/test_handoff_command.py:11
- `src/superclaude/commands/help.md` — tests/commands/test_help_command.py:9
- `src/superclaude/commands/impact.md` — tests/commands/test_impact_command.py:18
- `src/superclaude/commands/implement.md` — tests/skills/test_implement_commit_rules.py:32
- `src/superclaude/commands/init-lite.md` — tests/skills/test_worker_contract.py:2555
- `src/superclaude/commands/issue.md` — tests/commands/test_issue_command.py:12
- `src/superclaude/commands/iteration-clickup.md` — tests/commands/test_iteration_clickup_command.py:7
- `src/superclaude/commands/iteration-plan.md` — tests/commands/test_iteration_plan_command.py:13
- `src/superclaude/commands/pm.md` — tests/commands/test_help_text_fixes.py:87
- `src/superclaude/commands/post-release.md` — tests/commands/test_post_release_command.py:11
- `src/superclaude/commands/pr-submit.md` — tests/pr_submit/test_static_grep.py:934
- `src/superclaude/commands/recommend.md` — tests/skills/test_sc_recommend_routing_contract.py:29
- `src/superclaude/commands/reflect.md` — tests/cli/reflect/test_remediation_route_table.py:16
- `src/superclaude/commands/release-pipeline.md` — CLAUDE.md:153
- `src/superclaude/commands/release-prep.md` — tests/skills/test_release_prep_ends_at_open_pr.py:15
- `src/superclaude/commands/release-split.md` — tests/recommend/test_routing_refresh.py:423
- `src/superclaude/commands/release.md` — tests/commands/test_release_command.py:10
- `src/superclaude/commands/research.md` — tests/commands/test_research_command.py:12

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
