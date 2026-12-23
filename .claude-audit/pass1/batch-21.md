# Batch 21 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `src/superclaude/cli/issue_pipeline/claim_status.py` — [wiring] Optional callable parameters default to None (lines 137-138); imported at `issue_pipeline/cli.py:26`.
- [ ] `src/superclaude/cli/issue_pipeline/cli.py` — [wiring] Optional clock function defaults to None (line 774); command group loaded at `cli/main.py:592`.
- [ ] `src/superclaude/cli/issue_watch/github.py` — [wiring] Optional failure handler defaults to None (line 878); imported at `issue_watch/cycle.py:27`.
- [ ] `src/superclaude/cli/issue_watch/record.py` — [wiring] Optional map of migration functions defaults to None (line 494); imported at `issue_watch/cycle.py:27`.
- [ ] `src/superclaude/cli/observe/commands.py` — [wiring] Several optional function fields default to None (lines 152-160); loaded at `cli/main.py:621`.
- [ ] `src/superclaude/cli/observe/decision_adapter.py` — Future dashboard adapter; no production code imports it, only `tests/observe/test_decision_adapter.py:21`.

## Keep (verified legitimate)
- `src/superclaude/cli/install_skill.py` — src/superclaude/cli/main.py:497
- `src/superclaude/cli/install_skills.py` — src/superclaude/cli/main.py:89
- `src/superclaude/cli/install_templates.py` — src/superclaude/cli/main.py:90
- `src/superclaude/cli/install_user_setup.py` — src/superclaude/cli/main.py:95
- `src/superclaude/cli/issue_pipeline/__init__.py` — package marker; src/superclaude/cli/main.py:592
- `src/superclaude/cli/issue_pipeline/approval_line.py` — src/superclaude/cli/issue_pipeline/cli.py:24
- `src/superclaude/cli/issue_pipeline/approval_record.py` — src/superclaude/cli/issue_pipeline/cli.py:25
- `src/superclaude/cli/issue_pipeline/brief.py` — src/superclaude/core/WORKER-CONTRACT.md:471 (coordinator builds worker briefs with it)
- `src/superclaude/cli/issue_pipeline/complete.py` — src/superclaude/cli/issue_pipeline/cli.py:27
- `src/superclaude/cli/issue_pipeline/discover.py` — src/superclaude/cli/issue_pipeline/cli.py:28
- `src/superclaude/cli/issue_pipeline/handoff.py` — src/superclaude/cli/issue_pipeline/cli.py:29
- `src/superclaude/cli/issue_pipeline/plan_hash.py` — src/superclaude/cli/issue_pipeline/cli.py:30
- `src/superclaude/cli/issue_pipeline/reads.py` — src/superclaude/cli/issue_pipeline/cli.py:31
- `src/superclaude/cli/issue_pipeline/release.py` — src/superclaude/cli/issue_pipeline/cli.py:32
- `src/superclaude/cli/issue_pipeline/route_floor.py` — src/superclaude/cli/issue_pipeline/cli.py:33
- `src/superclaude/cli/issue_pipeline/stage_predicates.py` — src/superclaude/cli/issue_pipeline/cli.py:34
- `src/superclaude/cli/issue_pipeline/stage_steps.py` — src/superclaude/cli/issue_pipeline/cli.py:35
- `src/superclaude/cli/issue_watch/__init__.py` — empty package marker; src/superclaude/cli/issue_pipeline/cli.py:19
- `src/superclaude/cli/issue_watch/audit.py` — src/superclaude/cli/issue_watch/cli.py:30
- `src/superclaude/cli/issue_watch/cli.py` — src/superclaude/cli/main.py:588
- `src/superclaude/cli/issue_watch/cycle.py` — src/superclaude/cli/issue_watch/cli.py:30
- `src/superclaude/cli/issue_watch/defaults.py` — src/superclaude/cli/issue_watch/cli.py:30
- `src/superclaude/cli/issue_watch/dispatch.py` — src/superclaude/cli/issue_watch/cli.py:30
- `src/superclaude/cli/issue_watch/first_run.py` — src/superclaude/cli/issue_watch/dispatch.py:47
- `src/superclaude/cli/issue_watch/generate.py` — src/superclaude/cli/issue_watch/cli.py:30
- `src/superclaude/cli/issue_watch/launch.py` — src/superclaude/cli/issue_watch/cycle.py:27
- `src/superclaude/cli/issue_watch/predicates.py` — src/superclaude/cli/issue_watch/cycle.py:27
- `src/superclaude/cli/issue_watch/repo_init.py` — src/superclaude/cli/issue_watch/dispatch.py:45
- `src/superclaude/cli/issue_watch/repos.py` — src/superclaude/cli/issue_watch/dispatch.py:51
- `src/superclaude/cli/issue_watch/runner.py` — src/superclaude/cli/issue_watch/cycle.py:31
- `src/superclaude/cli/main.py` — pyproject.toml:66 (the `superclaude` command entry point)
- `src/superclaude/cli/observe/__init__.py` — package marker; src/superclaude/cli/main.py:621
- `src/superclaude/cli/observe/adapter.py` — src/superclaude/cli/observe/collector.py:16
- `src/superclaude/cli/observe/collector.py` — src/superclaude/cli/observe/commands.py:28
- `src/superclaude/cli/observe/export.py` — src/superclaude/cli/observe/commands.py:29
- `src/superclaude/cli/observe/fixtures/__init__.py` — src/superclaude/cli/observe/parse.py:749 (loaded by package name string)
- `src/superclaude/cli/observe/keys.py` — src/superclaude/cli/observe/commands.py:398 (imported only when needed)
- `src/superclaude/cli/observe/parse.py` — src/superclaude/cli/observe/collector.py:17
- `src/superclaude/cli/observe/questions.py` — src/superclaude/cli/observe/collector.py:28
- `src/superclaude/cli/observe/render.py` — src/superclaude/cli/observe/commands.py:38
- `src/superclaude/cli/observe/sanitize.py` — src/superclaude/cli/observe/adapter.py:22
- `src/superclaude/cli/observe/sweepfile.py` — src/superclaude/cli/observe/collector.py:29
- `src/superclaude/cli/observe/terminal.py` — src/superclaude/cli/observe/commands.py:39
- `src/superclaude/cli/observe/theme.py` — src/superclaude/cli/observe/render.py:32

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 6 | KEEP: 44 | .gitignore: 0
