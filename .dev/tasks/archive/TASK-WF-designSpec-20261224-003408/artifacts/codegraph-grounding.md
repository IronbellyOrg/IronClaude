# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-24T00:34:41Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1716
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1716
- access: mcp

## Resolved symbols

Short path `T` = `src/superclaude/skills/ccsession-tag`.

- `T/local-gateway-alias-proxy.py`: `curation` 218, `named_fallback` 443, `_handle_health` 648, `_post` 677, `_forward_tier` 841, `_stream` 1041
- `T/models.py`: `gateway_alias` 336, `is_native_model` 341, `tier_env` 459, `_all_tiers` 655, `compact_settings` 681, `model_window` 720, `main` 907
- `tests/skills/test_model_alias_policy.py`: `_MODEL_HELPERS` 64, `_REVIEW_TIERS` 65, `REFUSED_EFFORTS` 96, `_gateway_id_allowed` 99, `_model_allowed` 159
- `tests/unit/test_ccsession_tiers.py`: `_defaults` 152, `shim` 991, `_ask` 1034, `AGENT` 3669

## Dependents

- `curation` is used by `transform_models`, `pretty`, `named_fallback`, `_forward_tier`, `_handle_health`
- `_post` is registered by `do_POST`; `_forward_tier` is called by `_post`
- `_stream` is called by `_forward_tier` and `_proxy`
- `compact_settings` and `model_window` are called by `models.py:main`; the launcher calls them at `T/ccsession:1547` and `:1592`
- `_model_allowed` is used inside the name test and imported by `tests/skills/test_decide_v0_primitive.py:11`
- `_gateway_id_allowed` is used by `_model_allowed` and `test_named_id_authority_uses_curated_tiers_and_launcher_spelling`
- `TIER` log lines are read by `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:621`, tested by `tests/skills/test_allowed_files_eval.py`
- `REQUEST alias=` and `RESPONSE` lines are read by `src/superclaude/cli/review/decide/eval/evidence.py:56-57`

## Pre-check

(filled in before the review)
