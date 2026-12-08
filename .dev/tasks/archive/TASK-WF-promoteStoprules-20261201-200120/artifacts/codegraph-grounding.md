# Codegraph grounding (TASK-WF-promoteStoprules-20261201-200120)

## Run state

- index_state: stale (codegraph_status reported 80+ files "indexing in progress" and 11,510 pending references from an interrupted run)
- checked_at: 2026-12-01 (UTC, session start +2 min)
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-877
- access: none used; token `graph:stale`; Grep, Glob and Read were the floor

## Resolved symbols

The plan changes files, not symbols: all targets are paths from the findings manifest. Read directly:
- `tests/recommend/test_routing_refresh.py` line 37 `_POST_REFRESH_ADDITIONS`, lines 661-662 (`shipped - _POST_REFRESH_ADDITIONS == active - _POST_REFRESH_REMOVALS`).
- `docs/designs/spec-panel-review-loop.md` line 158 (the bullet after which row 1 adds its pointer).
- `tests/skills/test_spec_panel_stoprule.py` (archive) lines 14-15 imports, 54-61 position constants, 167, 193-201 (no-unattended and drift tests).

## Dependents

- `tests/recommend/test_routing_refresh.py`: compares every `src/superclaude/commands/*.md` stem with the frozen command record, so a new command `spec-panel-stoprule` fails it unless `_POST_REFRESH_ADDITIONS` gains it (row 9).
- `tests/commands/test_routing_plugin_parity.py`:41-47 checks only five README-listed commands; the stoprule mirror rows add no entry there.
- `tests/core/test_how_we_work_routing_table.py`:338 scans `src/superclaude` and `plugins/superclaude`; its effect on a new command is learned by running it (no row of the manifest may change to satisfy it; a failure goes to `.dev/issues/877/blocker.md`).
- `src/superclaude/cli/install_skills.py`:40-57 `_has_corresponding_command`: returns false for `sc-spec-panel-stoprule-protocol` (findings, skill-name check), so the skill installs.
- The archived tests import `superclaude.cli.install_skills` and `tests.skills.test_review_severity_rule` (`CANONICAL_CAP_TEXT` line 237, `AT_CAP_CLAUSES` lines 238-241); both exist on `origin/integration`.
- `plugins/superclaude/` is a hand-maintained partial mirror (tests/commands/test_closeout_command.py:130).
- Issues #734 and #878 were OPEN at this check (`gh issue view`).

## Pre-check

Filled in after the plan is written (below).
