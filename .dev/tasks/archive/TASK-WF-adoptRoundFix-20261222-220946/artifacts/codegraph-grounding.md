# Codegraph grounding for TASK-WF-remediationSourc-20261222-212359

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-22T21:22:15Z (the readiness check of the impact run made minutes earlier in this same worktree; only unindexed Markdown and YAML files under `.dev/` were written since)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
- access: mcp; codegraph 1.6.2 equals the pin
- graph tokens: graph:unresolved (call-site budget, rows counted not cited)

## Resolved symbols

- adopt_create: src/superclaude/cli/issue_pipeline/approval_record.py:235
- adopt_mark: src/superclaude/cli/issue_pipeline/approval_record.py:268
- adopt_show: src/superclaude/cli/issue_pipeline/approval_record.py:301
- _adoption_path: src/superclaude/cli/issue_pipeline/approval_record.py:126
- ADOPTION_STATES: src/superclaude/cli/issue_pipeline/approval_record.py:44
- adopt_create_command: src/superclaude/cli/issue_pipeline/cli.py:121
- adopt_mark_command: src/superclaude/cli/issue_pipeline/cli.py:132
- _row_facts: src/superclaude/cli/issue_pipeline/cli.py:707
- _classify: src/superclaude/cli/issue_pipeline/discover.py:150

## Dependents

Production callers confirmed at the call line (full table in the impact run, .dev/troubleshoot/bug-issue1626-adopt-create-round-20261222193242/impact/impact.md):

- adopt_create is called by adopt_create_command (cli.py:123).
- adopt_mark is called by adopt_mark_command (cli.py:137).
- adopt_show is called by _row_facts (cli.py:714) and _classify (discover.py:169).
- _adoption_path is called by adopt_create (approval_record.py:245), adopt_mark (:278), adopt_show (:303) and record_create (:337).
- ADOPTION_STATES is read by _row_is_valid (approval_record.py:192).
- Tests that call the helpers: 24 callers of adopt_create, 12 of adopt_mark, 6 of adopt_show, across test_approval_record, test_approval_concurrency, test_approval_crash, test_start_fault, test_discover, test_pending_list_cli, test_stage_status, test_publish_ok, test_release and tests/hooks/test_launch_level_guard_worker.py.
- A graph row naming other_is_public (src/superclaude/cli/estimate/acquire.py:250) as a dependent of adopt_show was not confirmed by a call site and is not planned.

## Pre-check

- 14 tasks checked. All 17 files the tasks name exist (source files, 7 files under tests/issue_pipeline, 3 files under tests/skills, the contract, claim.md, SKILL.md, issue.md); the three copies of the coordinator-handoff paragraph sit at claim.md:150, SKILL.md:161 and issue.md:100 and begin with the same words.
- Symbols named by the tasks resolve (see Resolved symbols); `settled`, `_rounds` and `--round` are new and are created by the tasks.
- Dependents that no task names: tests/issue_pipeline/test_publish_ok.py, test_release.py (`_approvals`) and tests/hooks/test_launch_level_guard_worker.py (`_approvals_without_row`) call the default `adopt_create` and `adopt_mark`, whose default behaviour for a first start is unchanged; they are covered by the whole-folder runs in the tasks (`tests/issue_pipeline`) and the hook test by the regression gate (`make test`).
- Count: 14 tasks, 0 missing files, 3 unnamed dependent test files (kept working by default behaviour).

## Regeneration note

This package replaces TASK-WF-remediationSourc-20261222-212359 (route regenerate, 13 medium findings). The grounding above was reused: the index state was fresh at 2026-12-22T21:22:15Z and the regeneration touched only plan text, not indexed code. Pre-check for this plan: the 17 files its tasks name exist (checked for the first plan, unchanged); no new file is named.
