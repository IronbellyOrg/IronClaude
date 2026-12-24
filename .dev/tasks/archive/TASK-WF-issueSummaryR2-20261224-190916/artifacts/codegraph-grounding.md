# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-24T06:21:45Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1717
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1717
- access mode: MCP tools
- graph tokens: none

## Resolved symbols

- `resolve_slot` (src/superclaude/cli/review/panel.py:520), `resolve` (src/superclaude/cli/review/panel.py:585)
- `resolve_cmd` (src/superclaude/cli/review/panel_cmd.py:64)
- `resolve_panel` and `DIRECT_SEATS` (src/superclaude/cli/review/decide/pipeline/resolve.py:85, :37)
- `check_resolution` (src/superclaude/cli/review/decide/pipeline/preflight.py)
- `stand_in_tier` (src/superclaude/skills/ccsession-tag/models.py:844)
- `named_fallback`, `_post`, `_forward_tier` (src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:444, :671, :876)
- `packaged_panels`, `select_grader` (src/superclaude/cli/review/grader_select.py:94, :160)

## Dependents

- `resolve_slot`: 15 of 15 shown. Production: `resolve`. The rest are tests in tests/review/test_review_panel.py and tests/review/test_review_panel_exclusion.py.
- `resolve`: 33 of 33 shown. Production: `resolve_panel`, `resolve_cmd`, `shipping_figures`, `select_grader`. The rest are tests under tests/review/.
- `stand_in_tier`: 1 of 1 from the graph (`compact_settings`); Grep also finds `_forward_stand_in` in the proxy (src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:747), which loads the module dynamically.
- `named_fallback`: 1 of 1 (`_post`).
- `_forward_tier`: 2 of 2 (`_post`, `_forward_stand_in`).

## Pre-check

Every file the five tasks name exists (checked with `test -f`). The named symbols are listed above. Dependents no task named: `tests/review/decide/eval/test_runner.py` (the direct-seat refusal case), added to Task 2 before the review.
