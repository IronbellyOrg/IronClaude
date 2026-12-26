# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-25T23:11:44Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1903
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1903
- access mode: MCP tools (codegraph_status, codegraph_callers)
- note: this package replaces TASK-WF-remediationSourc-20261225-231144 in the same session (the source gained what the coordinator asked for); the one readiness check of the session is reused and no tracked file changed in between.

## Resolved symbols

- tests/skills/test_issue_research_runner.py: 1746 lines. `sys` imported at line 13, `Path` at line 15, `ROOT` defined at line 20, fixture `default_config_dir` at lines 35-38 (read), last test `test_finishing_counts_what_the_arms_wrote` starts at line 1717 (read), file ends at line 1746.
- tests/skills/test_issue_research_jev.py line 24: imports `default_config_dir` by name (read).

## Dependents

- `default_config_dir`: codegraph_callers shows 1 of 1: tests/skills/test_issue_research_jev.py (file, via import). The import site at line 24 was read; it uses the fixture as an always-on fixture and passes no argument, so the changed body needs no change there.
- New test `test_no_runner_test_leaves_a_copy_of_models_behind`: no dependents (new symbol).
- tests/unit/test_ccsession_tag.py line 35 and tests/unit/test_ccsession_tiers.py line 36 import `models` by bare name when pytest collects them (Grep, read). In any run that collects them, the real module is therefore already registered before the first runner test, and the fixture puts that real module back.

## Pre-check

- 4 tasks checked. Files named: tests/skills/test_issue_research_runner.py (exists), tests/skills/test_issue_research_jev.py (exists), tests/unit/test_ccsession_tag.py (exists), tests/unit/test_ccsession_tiers.py (exists), .dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/ (exists). Symbols: default_config_dir, sys, Path, ROOT and test_finishing_counts_what_the_arms_wrote all resolve at the lines named.
- Dependents of touched symbols that no task names: 0 (the one dependent, the jev test file, is named in Tasks 2 and 3).
