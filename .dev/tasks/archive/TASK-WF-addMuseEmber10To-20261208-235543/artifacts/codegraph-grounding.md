# Codegraph grounding (workflow run for this package)

## Run state

- index_state: fresh
- checked_at: 2026-12-08T23:55:43Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/model-tiers-v5-ember-tier4
- projectPath passed on every call: the worktree_root above
- access: mcp (codegraph_status and the lookup tools are listed)
- SUPERCLAUDE_CODEGRAPH_PRIMITIVES: unset
- status answer: 5295 files indexed, "Changes since index: 0 added, 0 modified, 0 removed"
- graph tokens recorded: graph:truncated (the caller rows below are shorter than the real set: Grep found calls the graph did not list)

## Resolved symbols

- model_window (src/superclaude/skills/ccsession-tag/models.py:720): graph caller row `main` (models.py:907, a definition line). Grep call sites: models.py:961 (inside `model-resolve`), tests/unit/test_ccsession_tiers.py:283-285, :288, :307, :663, :1634, :2756-2757. Task 5 adds a test that calls it.
- tier_access (models.py): graph caller rows `main` (:907), `resolve_tiers` (:645), `in_my_tiers` (:893), all definition lines. It builds every tier, which is why a missing T4Model04 slot stops all tier launches (models.py:666-669).
- named_fallback (src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:443): graph caller row `_post` (proxy:677, a definition line). Named requests take the requested model's own window (proxy:465); a tier walk skips a model with a smaller window (proxy:867-869).
- main (models.py:907): the command dispatcher; `tier-resolve` (:919), `model-resolve` (:948), `tiers` (:997) and `status` (:1073) are the commands the proof uses.

## Dependents

Files that read src/superclaude/skills/ccsession-tag/ccsession-models.json or src/superclaude/cli/review/data/review-tiers.default.json (Grep, 29 files; the ones that matter for this change):

- tests/unit/test_ccsession_tiers.py (pins T4Model fixtures, the tier4 slot list, the show-all list, MODEL_ORDER and the display-name list)
- tests/unit/test_ccsession_tag.py (gateway payload and picker list; Ember is absent from its payload, so it passes unchanged)
- tests/unit/test_cli_install.py (only lists the file name in an install manifest)
- tests/skills/test_model_alias_policy.py (NAMED_IDS built from review-tier rows; lines 455 and 561 pin Ember as "in no tier")
- tests/skills/test_issue_worker_agents.py and tests/skills/test_issue_judge_agents.py (only hold the JSON path in a constant)
- tests/review/test_review_panel_live7.py (tier4 list and length check), tests/review/test_review_panel_reflect_profile.py (sha256 of the packaged tier file, golden fixture), tests/review/test_review_panel.py, test_review_panel_exclusion.py, test_review_cli.py, test_review_loop_end_to_end.py
- src/superclaude/skills/ccsession-tag/ccsession, local-gateway-alias-proxy.py, models.py, README.md, MODEL-TIERS.md
- src/superclaude/cli/review/panel.py and panel_cmd.py (read the review tier file)
- docs/reference/review-panel-live7.md, docs/reference/model-aliases.md

## Pre-check

Checked 2026-12-09T00:05Z with Bash test -e, Grep and the index (index_state fresh); advisory, the plan was not edited by this step.

- Files: all 24 paths the plan names exist (models, JSON, proxy, ccsession, README, MODEL-TIERS, the review tier file, the nine named tests, the four fixtures, three docs, CHANGELOG.md, and /etc/aidev02/aienv.d/defaults.sh).
- Symbols: resolve_tiers, model_window, tier_access, _NAME, _version_key in models.py; sha256_json and resolve in src/superclaude/cli/review/panel.py all resolve (one definition each, two for `def resolve` which includes a helper).
- Tests and helpers: test_named_model_chooses_only_allowed_tiers, test_shim_lists_each_model_by_provider_for_role_holders, test_forced_in_window_shim_port_is_skipped, TIER_BLOCK, MODEL_ORDER, COOLING, _ask and _defaults exist in tests/unit/test_ccsession_tiers.py; NAMED_IDS exists in tests/skills/test_model_alias_policy.py; Makefile has lint, sync-dev and verify-sync.
- Dependents no task edits but the plan runs: tests/review/test_review_cli.py, test_review_loop_end_to_end.py, test_review_panel.py, test_review_panel_exclusion.py, test_review_reflect_templates.py (all under tests/review, run by Task 8 and Task 13); tests/audit/test_full_docs_audit.py, tests/commands/test_worktrees_command.py, tests/estimate/test_classify_paths.py, tests/pr_submit/test_conflict_sync_protocol.py and tests/unit/test_cli_install.py name MODEL-TIERS or CHANGELOG (found again and run by Task 26).
- Dependents of the touched symbols that no task names: none found (graph caller rows for model_window and tier_access are short, graph:truncated; Grep found the same call sites).
