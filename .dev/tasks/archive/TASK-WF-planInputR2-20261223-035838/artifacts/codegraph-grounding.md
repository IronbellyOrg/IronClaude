# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-23T03:39:55Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1104
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1104
- access: mcp
- tokens: none

(The one readiness check of this run; this package is the regenerated replacement of TASK-WF-planInput-20261223-033955.)

## Resolved symbols

| Symbol or file | Location |
|---|---|
| `read_issues`, `write_parts`, `index_line`, `clean` | `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:87` to `:160` |
| `build`, `reply_problems` | `scripts/build_shortlist.py:52`, `:110` |
| validator and merger | `scripts/validate_related_issues.py:236`, `scripts/merge_related_issues.py:116` |
| `ClaudeProcess` | `src/superclaude/cli/pipeline/process.py:72` |
| `review panel resolve` | `src/superclaude/cli/review/panel_cmd.py:18` |
| judge agent | `src/superclaude/agents/issue-judge-t2.md:1` |

## Dependents

Every delivery file is new; no existing symbol is edited, so no dependent changes.

## Pre-check

11 tasks checked. The existing files and symbols the plan names are the ones above plus `refs/create.md`, `templates/related-issues.md` and `.dev/issues/1104/worker-research/probe_wordrank.py`, all present. Not checked: live `claude --agents` behaviour and the TypeSafe field names (Task 2 confirms both).
