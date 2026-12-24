# Codegraph grounding, TASK-WF-designSpec-20261224-011432

## Run state

This plan is the regeneration of `TASK-WF-designSpec-20261224-005247` in the same run; the readiness check is not repeated.

- index_state: fresh
- checked_at: 2026-12-24T00:52:52Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1716
- projectPath: default project (the worktree root)
- access: MCP `codegraph_status`, `codegraph_callers`; other lookups by Grep and Read
- no file under `src/`, `tests/` or `docs/reference/` has changed since the check

## Resolved symbols

Paths: proxy = `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`; models = `src/superclaude/skills/ccsession-tag/models.py`; name test = `tests/skills/test_model_alias_policy.py`.

| Symbol | Line |
|---|---|
| proxy `curation`, `named_fallback` | 218, 443 |
| proxy `_post`, `_proxy`, `_forward_tier`, `_stream` | 677, 764, 841, 1041 |
| models `gateway_alias`, `canonical_claude_name`, `unavailable` | 336, 346, 635 |
| models `compact_settings`, `model_window`, `main` | 681, 720, 907 |
| name test `_gateway_id_allowed`, `_effort_allowed` | 99, 145 |
| tests `TIER_BLOCK`, `shim`, `_ask`, `RULES_BLOCK`, `AGENT` | 40, 992, 1034, 3513, 3669 (`tests/unit/test_ccsession_tiers.py`) |

## Dependents

- `curation`: `transform_models`, `pretty`, `named_fallback`, `_forward_tier`, `_handle_health`.
- `named_fallback`: `_post` only.
- `_stream`: `_forward_tier`, `_proxy`.
- `compact_settings`, `model_window`: `main`; launcher `ccsession` lines 1547 and 1592; the tiers tests.
- `_model_allowed`: also imported by `tests/skills/test_decide_v0_primitive.py`.
- `TIER ...; answered` lines: `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:621`.
- `docs/reference/model-aliases.md`: read by the name test and `tests/skills/test_implement_launch_alias.py:27`.

## Pre-check

Files named by the nine tasks exist and the line numbers above are those read this run. `best_slot`, `stand_in_tier`, `model_family` and `model_version` do not exist yet.
