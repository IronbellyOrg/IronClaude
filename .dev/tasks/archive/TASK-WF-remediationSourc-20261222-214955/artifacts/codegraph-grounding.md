# Codegraph grounding (sc:workflow run for issue 1622, final package)

This package is the third in a chain: TASK-WF-remediationSourc-20261222-204010 (first plan, regenerated after a first review with four blocking findings), then TASK-WF-remediationSourc-20261222-214210 (regenerated plan, repaired surgically after review 2), then this one. The readiness check is made once per run; the run state below is the one recorded by the first package (checked 2026-12-22T20:40:10Z) and was not repeated. The same artifact of the earlier packages is kept in their archive folders.

## Run state

- index_state: fresh (MCP codegraph_status: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-22T20:40:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1622
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1622
- access: mcp
- tokens: graph:empty for the shell language (codegraph indexes no shell functions); the hook was read with Read and Grep (the permanent floor)

## Resolved symbols

- _l2_exclude_hash: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1570 (indexed); _l2_exclude_state: :1588 (indexed); _l2_write_exclude_baseline: :1627; _l2_with_baseline: :1668; install_l2: :1676
- Hook functions (Grep and Read, shell is not indexed): l2_fhash :553, l2_exclude_state :569, l2_exclude_baseline :590, l2_grafts :360, l2_rule_bytes :386 (rule-file identity record at :418), l2_rule_recheck :607, l2_rule_changes :462 (new-branch walk :476), l2_candidates :646 (new-branch walk :656), l2_paths :744

## Dependents

- Python: _l2_exclude_hash is called by _l2_exclude_state; that by _l2_write_exclude_baseline; that by _l2_with_baseline (rows are leads; call sites not confirmed).
- Hook: l2_fhash only by l2_exclude_state (:574, :583); l2_exclude_state by l2_exclude_baseline (:600); l2_exclude_baseline by l2_paths (:752) and l2_rule_recheck (:619); the other stages only by l2_paths (:746 to :755).
- Tests that pin the hook: tests/cli/test_install_hooks.py:1209-1233, tests/hooks/test_launch_level_pre_push.py:1112-1115 and :1329-1441 and :3119 and :3186, tests/skills/test_issue_l2_install.py:184-196 and :417, tests/hooks/test_launch_level_pre_push_records.py:326 (arguments are ignored), :213-214 and :280-281 (two tests that stream a new branch under a governed actor with the default URL).
- Docs naming version 5: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230, docs/developer-guide/release-pipeline.md:56, docs/developer-guide/branch-protection.md:92, docs/user-guide/freshness-hooks.md:62, docs/designs/sc-issue-launch-level-hook.md (pre-push version near :524; the line near :36 is a guard stamp), CHANGELOG.md:7-13.

## Pre-check

Run 2026-12-22 (read-only; no readiness check repeated).

- Files named by the tasks exist (the v5 fixture is new, Task 1). Symbols and helpers named by the tasks resolve as listed above and in the two earlier reviews' readings.
- Helper that does not exist and that Task 8 adds: a helper that makes a bare repository in the records test file.
- Dependents of touched symbols that no task names: none found; the two records tests that stream a new branch with the default URL are named in Task 8.
- Graph rows are leads; shell symbols are mapped by Grep only (graph:empty).
