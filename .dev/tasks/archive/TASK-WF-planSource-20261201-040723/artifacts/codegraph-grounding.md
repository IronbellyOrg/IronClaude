# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-01T04:08Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-923
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-923
- access mode: MCP (`codegraph_status`: 4476 files, 0 changes since index)
- graph tokens: none

## Resolved symbols

- `src/superclaude/cli/review/panel.py`: `_PANEL_KEYS` (:37), `_SLOT_KEYS` (:46, `slot_id`, `tier`, `count`, `strategy`, `seed`), `_REFLECT_MAX_REVIEWERS` (:73, value 3), `validate_panel` (:160), `resolve` (:585). Read directly before citing.
- `src/superclaude/cli/review/panel_cmd.py`: `resolve_cmd`, `validate_cmd` (CLI `superclaude review panel resolve`).
- `scripts/merged_pr_log.py` and `tests/merged_pr_log/test_merged_pr_log.py`: the convention for a script under `scripts/` and its test (importlib load of the script file).
- `docs/reference/README.md`: the index table the two new docs are added to.
- New files (nothing to resolve): `scripts/complexity_facts.py`, `tests/complexity_facts/`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`.

## Dependents

- `validate_panel`: callers are `panel_cmd.py` (`resolve_cmd`, `validate_cmd`), `load_panel` and tests under `tests/review/`. The plan changes none of them; it only cites the schema.
- No existing symbol is modified by this plan.

## Pre-check

Checked 2026-12-01 with Read, Grep and codegraph (index fresh):

- Exist: `scripts/merged_pr_log.py`, `tests/merged_pr_log/test_merged_pr_log.py`, `docs/reference/README.md`, `src/superclaude/cli/review/panel.py` (`_PANEL_KEYS` :37, `_SLOT_KEYS` :46, `_REFLECT_MAX_REVIEWERS` :73, `validate_panel` :160, `resolve` :585), `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (rubric, lines 66 to 72), `refs/labels.md` (Complexity field section), `docs/docs-product/ops/jev-litellm-gateway-operational-guide.md` (line 288 is the precision-gate line).
- New files named by tasks do not exist yet, as intended.
- Dependents of the touched symbols: none touched; the plan only reads `validate_panel` and the schema.
- Unnamed dependents: none.
