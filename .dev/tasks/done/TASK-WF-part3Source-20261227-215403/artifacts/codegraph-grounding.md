# Codegraph grounding

## Run state
index_state: fresh (status reported 0 added, 0 modified, 0 removed; indexed 2026-12-27T21:51:40Z)
access: mcp
checked_at: 2026-12-27T21:54Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1764
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1764

## Resolved symbols
Read directly: `run` (commands.py:344, flag at 299-308, resolve handler 376-440), `ReflectRunner._uses_ensemble_route`, `_audit_once`, `_apply_remediation`, `run` loop (runner.py).

## Dependents
- `config.fix`: `runner.py` preview and loop, `commands.py` inner tmux command. All keep working; unreachable from the command line after the refusal.
- Tests that set `fix=True` build the config directly (test_fix_loop.py, test_preview_matches_process.py, test_cli_smoke.py:258), not through the command.
- No generator under `src/superclaude/skills/` or `templates/` emits `reflect run ... --fix` (Grep). Older task files under `.dev/tasks/` do; they will now stop with exit 2.

## Pre-check
Both tasks: named files exist. 2 tasks, 0 missing files, 0 unnamed dependents.
