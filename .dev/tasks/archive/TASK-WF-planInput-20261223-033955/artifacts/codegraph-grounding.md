# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-23T03:39:55Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1104
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1104
- access: mcp
- tokens: none

## Resolved symbols

| Symbol or file | Location | Read by |
|---|---|---|
| `read_issues` | `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:87` | codegraph_node |
| `clean` / `index_line` / `write_parts` | `fetch_candidates.py:129`, `:142`, `:151` | codegraph_node |
| `build_shortlist.py` (`--out`, `reply_problems`, `build`) | `scripts/build_shortlist.py:52`, `:110`, `:148` | Grep |
| `validate_related_issues.py` (`--file --group --description`, `problems_of`) | `scripts/validate_related_issues.py:84`, `:236` | Grep |
| `merge_related_issues.py` (`--shortlist --out`, `merge`) | `scripts/merge_related_issues.py:116`, `:188` | Grep |
| `issue-judge-t2` agent text, tools and model pin | `src/superclaude/agents/issue-judge-t2.md:1` | Read |
| `ClaudeProcess` (`reviewer_profile`, `build_command`, `start`) | `src/superclaude/cli/pipeline/process.py:72`, `:134`, `:185` | codegraph_node |
| `review panel resolve` | `src/superclaude/cli/review/panel_cmd.py:18` | codegraph_node |

## Dependents

The plan changes no existing symbol: every delivery file is new. The symbols above are called, not edited, so their callers are not affected. `ClaudeProcess` is used by 15 files (codegraph file note), which is why the plan calls it unchanged.
