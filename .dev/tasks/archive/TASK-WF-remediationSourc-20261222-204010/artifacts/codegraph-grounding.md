# Codegraph grounding (sc:workflow run for issue 1622)

## Run state

- index_state: fresh (MCP codegraph_status: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-22T20:40:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1622
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1622
- access: mcp
- tokens: graph:empty for the shell language (codegraph indexes no shell functions); the hook was read with Read and Grep (the permanent floor)

## Resolved symbols

- _l2_exclude_hash: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1570 (indexed)
- _l2_exclude_state: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1588 (indexed)
- _l2_write_exclude_baseline: orca_worktree.py:1627; _l2_with_baseline: orca_worktree.py:1668 (indexed callers of the two above)
- l2_fhash: src/superclaude/hooks/scripts/launch-level-pre-push.sh:553 (Grep and Read)
- l2_exclude_state: launch-level-pre-push.sh:569 (Grep and Read)
- l2_exclude_baseline: launch-level-pre-push.sh:590 (Read)
- l2_grafts: launch-level-pre-push.sh:360 (Read)
- l2_rule_bytes: launch-level-pre-push.sh:386; the rule-file identity record is at :418 (Read)
- l2_rule_recheck: launch-level-pre-push.sh:607 (Read)
- l2_rule_changes: launch-level-pre-push.sh:462, new-branch walk at :476 (Read)
- l2_candidates: launch-level-pre-push.sh:646, new-branch walk at :656 (Read)
- l2_paths: launch-level-pre-push.sh:744 (the stage order, Read)

## Dependents

- Python: _l2_exclude_hash is called by _l2_exclude_state; _l2_exclude_state by _l2_write_exclude_baseline; that by _l2_with_baseline (codegraph_callers and codegraph_impact; call sites not confirmed, rows are leads). The install path is install_l2 at orca_worktree.py:1676 (from the report, Read before editing).
- Hook: l2_fhash is called only by l2_exclude_state (:574, :583); l2_exclude_state only by l2_exclude_baseline (:600); l2_exclude_baseline by l2_paths (:752) and l2_rule_recheck (:619); l2_grafts, l2_rule_changes, l2_candidates and l2_rule_recheck only by l2_paths (:746 to :755).
- Tests that pin the hook: tests/cli/test_install_hooks.py:1209-1233 (version line and digest, source and plugin copy), tests/hooks/test_launch_level_pre_push.py:1112-1115 (reads those pins), :1329-1441 (v4 fixture and digest), :3119 and :3186 (v4 stale-hook tests), tests/skills/test_issue_l2_install.py:184-196 and :417 (version line), tests/hooks/test_launch_level_pre_push_records.py:326 (arguments are ignored).
- Docs naming version 5: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230, docs/developer-guide/release-pipeline.md:56, docs/developer-guide/branch-protection.md:92, docs/designs/sc-issue-launch-level-hook.md (long lines near :36 and :524), CHANGELOG.md:7-13.

## Pre-check

Run 2026-12-22, after the gate passed (read-only, grep and Read; no readiness check repeated).

- Files named by the tasks exist: the hook and its plugin mirror, orca_worktree.py, the four test files, the v4 fixture, CHANGELOG.md and the four docs (verified by the earlier Reads and `ls`); the v5 fixture is new (Task 1).
- Symbols named by the tasks resolve: l2_fhash :553, l2_exclude_state :569, l2_exclude_baseline :590, l2_grafts :360, l2_rule_bytes :386, l2_rule_recheck :607, l2_rule_changes :462, l2_candidates :646, l2_paths :744; _l2_exclude_hash :1570, _l2_exclude_state :1588; test helpers `git_stub` :2377, `install_fake_git` :1422, `seed_rules` :1336, `prepare_leak` :1376, `publish_feature` :1543, `commit_file` :1556, `governed_full_submit` :1357, `place_hook` :3096, `l2_state` :3090, `rm_command` :3103, `Hook.run` (records file :87).
- A correction made at this step: Task 8 first named a class `HookRunner` that does not exist; the class is `Hook` with `run(records, args=("origin", "https://example.invalid/r.git"), cwd=None)`. The default URL is a network name, so Task 8 now requires every new-branch stream run by a test to pass a local bare repository path instead.
- Dependents of touched symbols that no task names: none found. Tests that call the hook on a recorded new-branch stream with the default `Hook.run` arguments are not enumerated here; Task 8 tells the executor to find and fix them by running the whole hook test files.
- Graph rows are leads; shell symbols are mapped by Grep only (graph:empty).
