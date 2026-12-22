# Codegraph grounding (written by the plan run)

## Run state

- index_state: fresh
- checked_at: 2026-12-21T19:13:00Z (one readiness check this session; the status call also reported unresolved references from an interrupted index run, so caller rows are leads and counts are floors)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1342
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1342
- access: mcp
- tokens: graph:stale (missing edges from an interrupted index run)

## Resolved symbols

- scripts/worktree_cleanup.py: classify_status (1313), walk_worktree (1397), gather_facts (1428), scan_processes (1537), processes_inside (1587), collect_issues (1894), IssueFacts.open_issues (1853), _rule5 (2185), first_secret (2469), check_save_paths (2548), expand_nested (2587), archive_worktree (3790), remove_worktree (4206), resolve_selector (4836), _one_worktree (5146), Runner._check_xargs (793-810), Runner.register_saved (414), ArchiveResult (2395), parse_args (4579).
- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py: prepare_worker_settings (561), SETTINGS_REL (552).
- tests: tests/worktree_cleanup/test_safety.py (Spy 54-59), test_rules.py, test_facts.py, test_removal.py (stub 502), test_verbs.py (stub 630), test_archive.py; tests/skills/test_closeout_protocol.py:6018-6021; tests/commands/test_worktrees_command.py; tests/hooks/test_launch_job_identity.py:575-581.

## Dependents

From the impact warning (impact/impact.md in the troubleshoot folder named in source.md):

- classify_status: gather_facts. walk_worktree: gather_facts.
- processes_inside: _one_worktree, _rule6, remove_worktree.
- archive_worktree: _one_worktree, remove_worktree.
- gather_facts: assess, remove_worktree, and two test stubs that replace it (tests/worktree_cleanup/test_verbs.py:610, tests/worktree_cleanup/test_removal.py:496).
- resolve_selector: _one_worktree.
- _rule5: reached through the rule tuple in decide; pinned by exact-text tests.

## Pre-check

Advisory, written after the gate (Glob and Grep floor, no new readiness check):

- Files named by the tasks exist: scripts/worktree_cleanup.py, the nine test files (tests/worktree_cleanup/test_safety.py, test_pipeline.py, test_verbs.py, test_removal.py, test_rules.py, test_facts.py, test_archive.py, test_runner.py; tests/skills/test_closeout_protocol.py, tests/skills/test_issue_orca_worktree.py; tests/commands/test_worktrees_command.py; tests/hooks/test_launch_job_identity.py), src/superclaude/commands/worktrees.md, docs/user-guide/commands.md and the claim writer orca_worktree.py.
- Files the tasks create do not exist yet, as intended: tests/worktree_cleanup/test_claimed_state.py and tests/worktree_cleanup/test_save_limit.py.
- Symbols resolve at the named lines: _manifest 3747, _folder_identity 3639, Runner.register_saved 414, Runner._check_xargs 793, ArchiveResult 2395, _assess_all 4820, _apply_removal 4974, failed_after_restore 4386 (a nested function in remove_worktree), table_row 2293, SECRET_NAME_RE 2366, make_fake_proc (tests/worktree_cleanup/conftest.py 255).
- Correction for the implementer: one_line (line 3751) is a nested function inside _manifest, not a module-level helper; Task 12 reuses its logic inside _manifest.
- Dependents of the touched symbols are the ones listed under Dependents; the two test stubs that replace gather_facts are named in Task 2. Dependents named by no task: none found. The sixteen tasks name every production caller of the changed signatures (gather_facts: assess and remove_worktree; archive_worktree: _one_worktree and remove_worktree; processes_inside: three callers, unchanged signature).
- Count: 16 tasks checked, 0 unresolved files, 1 correction.
