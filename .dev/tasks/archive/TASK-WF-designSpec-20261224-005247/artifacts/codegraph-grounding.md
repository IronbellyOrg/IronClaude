# Codegraph grounding, TASK-WF-designSpec-20261224-005247

## Run state

- index_state: fresh
- checked_at: 2026-12-24T00:52:52Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1716
- projectPath: default project (the worktree root)
- access: MCP `codegraph_status`, `codegraph_callers`; other lookups by Grep and Read
- changes since index: 0 added, 0 modified, 0 removed

## Resolved symbols

Paths: proxy = `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`; models = `src/superclaude/skills/ccsession-tag/models.py`; name test = `tests/skills/test_model_alias_policy.py`.

| Symbol | Line |
|---|---|
| proxy `curation` | 218-252 |
| proxy `named_fallback` | 443-466 |
| proxy `Handler._post` | 677-725 |
| proxy `Handler._proxy` | 764-775 |
| proxy `Handler._forward_tier` | 841-1039 |
| proxy `Handler._stream` | 1041-1071 |
| models `gateway_alias`, `canonical_claude_name` | 336, 346 |
| models `unavailable`, `resolve_tiers`, `_all_tiers` | 635, 645, 655 |
| models `compact_settings`, `model_window`, `main` | 681, 720, 907 |
| name test `_MODEL_HELPERS`, `_REVIEW_TIERS`, `REFUSED_EFFORTS` | 64, 65, 96 |
| name test `_gateway_id_allowed`, `_effort_allowed`, `_model_allowed` | 99, 145, 159 |
| tests `TIER_BLOCK`, `shim`, `_ask`, `AGENT` | 40, 992, 1034, 3669 (`tests/unit/test_ccsession_tiers.py`) |

## Dependents

- `curation`: `transform_models`, `pretty`, `named_fallback`, `_forward_tier`, `_handle_health` (codegraph callers).
- `named_fallback`: `_post` only.
- `_stream`: `_forward_tier`, `_proxy`.
- `compact_settings`, `model_window`: `main`; launcher `ccsession` lines 1547 and 1592; tests in `tests/unit/test_ccsession_tiers.py`.
- `_model_allowed`: also imported by `tests/skills/test_decide_v0_primitive.py`.
- `TIER ...; answered` lines: `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:621`.
- `docs/reference/model-aliases.md`: read by the name test (line 395) and `tests/skills/test_implement_launch_alias.py:27`.

## Pre-check

Done before the review, by Read, Grep and codegraph callers. Files named by the nine tasks exist; the symbols and line numbers above resolve; every dependent listed here is named in a task or covered by "existing tests pass unedited". `best_slot`, `stand_in_tier`, `model_family` and `model_version` do not exist yet (no match by Grep). No `claude-gw-claude-`, `claude-gw-anthropic-`, `claude-gw-current-` or `claude-gw-t<digit>` text exists outside `.dev/` and `claudedocs/`. No copy of the proxy or `models.py` exists under `plugins/`.
