# Codegraph grounding (carried to the repaired package)

## Run state

- index_state: fresh (readiness check of the regeneration run: `codegraph_status` "Changes since index: 0 added, 0 modified, 0 removed" at 2026-12-22T20:36:21Z; own worktree, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1628, access mcp, codegraph 1.6.2; no token)
- Written by Wave 4R for the surgical copy; no new readiness check (one per run).

## Resolved symbols, Dependents and Pre-check

Unchanged from the previous package: `.dev/tasks/archive/TASK-WF-remediationSourc-20261222-203531/artifacts/codegraph-grounding.md` (the previous package keeps its own copy; this surgical repair changed only Task 3 and Task 6 text and no symbol, file or dependent that the plan names).

Added by the repair (read, not graph rows): decision_commands.py:470-477 (cwd and sessionId check), :594-611 (checkout root and `dest = checkout.source_path`), :635-640 (retry skip), docs/reference/decision-ledger.md:122 and :129 (damage wording), merged-requirements.md lines 204, 455, 503, 672 (the old rule).
