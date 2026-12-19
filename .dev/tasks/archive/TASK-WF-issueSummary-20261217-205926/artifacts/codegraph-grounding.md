# Codegraph grounding: TASK-WF-issueSummary-20261217-205926

## Run state

- index_state: fresh (MCP `codegraph_status`: 0 added, 0 modified, 0 removed; 5312 files indexed)
- checked_at: 2026-12-17T21:00:10Z (the auto-init that was running at 20:59:42Z ended before the check)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1444
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1444
- access: mcp
- tokens: none (`SUPERCLAUDE_CODEGRAPH_PRIMITIVES` is unset)
- note: codegraph does not index JSON or Markdown, so the picker data, tier document, README and installation doc were located with Grep and Read (the floor), not with a graph lookup.

## Resolved symbols

| Name | Where (read this run) | Result |
|---|---|---|
| `load` | `src/superclaude/skills/ccsession-tag/models.py:233-244` | Read; picks the candidate with the highest `_version_key(version)`, so the bundled `version` string must sort above `2026-12-10.1` |
| `_version_key` | `models.py:227-230` | Read; numeric runs compare as numbers |
| `_all_tiers` | `models.py:655-678` | Read; Tier 0 members come from workspace slots `T0Model01` and `T0Model02`, not from the picker data |
| `model_window` | `models.py:720-745` | Read; a model in a tier slot gets the slot window; a model in no tier gets 1000000 when it is in `picker.one_million_context`, else 200000 |
| `gateway_alias` | `models.py:336-338` | Read; `gpt-6.3-astra` becomes `claude-gw-gpt-6.3-astra` (dots kept) |
| `assign_aliases` | `models.py:361-378` | Read |
| `compact_settings` | `models.py:681-717` | Read |
| picker consumers | `local-gateway-alias-proxy.py:228,245-246,303,340,371` | Grep; reads `picker.show`, `one_million_context`, `display_overrides` from the loaded data, with no model name written in code |
| Astra literals in `src/` | `ccsession-models.json:133,156,167`, `MODEL-TIERS.md`, `README.md:624,860`, `user_settings_defaults.json:18` | Grep; no other source file names `gpt-6-astra` |

## Dependents

| Symbol or file | Dependents (confirmed by Grep and Read) | Resolution |
|---|---|---|
| `ccsession-models.json` picker lists | `models.py` (`load`, `validate`, `model_window`), `local-gateway-alias-proxy.py` (`curation`), tests `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py`, `tests/review/test_review_panel_live7.py:121-130` (reads other models only) | def-line / Read |
| `model_window` | `models.py:main` (one caller, by codegraph; shown 1/1) | def-line |
| `user_settings_defaults.json` | `src/superclaude/cli/install_user_setup.py:232,420`; `tests/cli/test_install_user_setup.py:115,672` (read the file, hold no Astra literal) | Grep |
| `docs/getting-started/installation.md:631` | documents the same effort defaults | Read |
| `tests/unit/test_ccsession_tiers.py` | `TIER_BLOCK` (line 46), `MODEL_ORDER` (3470), `ACCESS_BLOCK` (3062, built from `TIER_BLOCK`) feed every launch and shim test | Read |

## Pre-check

Checked read-only after the plan was written (codegraph index fresh; Grep, Glob and Read for the files codegraph does not index):

- All files named by tasks exist: `ccsession-models.json`, `MODEL-TIERS.md`, `README.md`, `user_settings_defaults.json`, `installation.md`, `tests/unit/test_ccsession_tag.py`, `tests/unit/test_ccsession_tiers.py`, `tests/cli/test_install_user_setup.py`, `tests/unit/test_cli_install.py`, `tests/review/test_review_panel_live7.py`, `tests/skills/test_model_alias_policy.py`.
- All symbols named by tasks resolve: `load`, `_version_key`, `validate`, `model_window`, `resolve_tiers`, `gateway_alias` in `models.py`; `curation` at `local-gateway-alias-proxy.py:218`; helpers `_launch` (456), `_compact` (537), `_model_arg` (543) in `test_ccsession_tiers.py`.
- Dependents of the touched data that no task edits: none found. `tests/review/test_review_panel_live7.py` and `tests/cli/test_install_user_setup.py` read the data but hold no Astra literal, and Task 7 and Task 5 run them.
- Count: 9 tasks checked, 0 unresolved names, 0 unnamed dependents.
