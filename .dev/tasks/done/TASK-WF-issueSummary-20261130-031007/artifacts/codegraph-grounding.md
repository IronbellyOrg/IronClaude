# Workflow codegraph grounding

## Run state
- index_state: fresh
- access: mcp
- checked_at: 2026-11-30T03:11:39Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-926
- CLI version: 1.6.2; no init/index process observed; primitive switch unset.
- MCP status: 0 added, 0 modified, 0 removed. Markdown/config grounding uses direct Read/Grep because the graph does not index Markdown. No executable definition is planned to change.

## Resolved symbols
- `models.py:load`, `_read`, `_version_key`: source confirms highest version wins and equal-version cache precedes bundled data; no behavior change needed.
- `ccsession-models.json`: direct Read confirms qwen/glm profiles, picker lists/display overrides and stable tier environment slots.
- `review-tiers.default.json`: direct Read confirms tiers 2/2b/3, names/classes and the merged gateway note.
- `tests/review/test_review_panel_reflect_profile.py`: direct Read confirms `load_tiers`, `sha256_json`, `resolve` and imported `review_panel_golden.golden_panel` are the existing golden path.
- Current versus historical documentation was read in MODEL-TIERS.md, README.md, review-panel-live7.md and the retry reference; the inventory in source.md names each preserved historical surface.

## Dependents
- Profile/picker consumers: `test_profiles_launch_expected_models_and_windows`, `test_shim_curates_models_and_preserves_wire_aliases`, `test_numeric_versions_win_and_rollbacks_keep_the_cache` in tests/unit/test_ccsession_tag.py; tier/window/named-fallback suite in tests/unit/test_ccsession_tiers.py.
- Packaged review consumers: tests/review/test_review_panel.py, test_review_panel_live7.py and test_review_panel_reflect_profile.py. The last owns the packaged golden; frozen fixtures have their separate golden and remain unchanged.
- Agent model policy consumes packaged tier IDs dynamically in tests/skills/test_model_alias_policy.py; new aliases currently occur in negative examples and must become accepted maintained IDs.
- Adjacent synthetic launch-alias tests are regression consumers, not an authority to rewrite their history. No production symbol definition/signature is modified, so there is no new caller migration.
- Current human-facing consumers are MODEL-TIERS.md, README.md, review-panel-live7.md and the canonical/plugin retry explanation, all explicitly named by Task 2.

## Pre-check
- schema-min: PASS; source snapshot byte-identical to issue-summary.md.
- Two phases, two tasks; all 14 named existing delivery/test paths present, 0 missing.
- Five dependent groups are explicitly covered: profile/picker, cache precedence, tiers/failover, review/golden and agent-model policy. Current references and mirror are named. No changed executable symbols or unnamed caller migrations are proposed.
- New task-owned evidence paths are explicitly package-relative and do not need to exist before execution. Frozen/historical inputs are explicitly excluded from mutation.
- Phase 1 goal/input/output/checkpoint: replace the configured pair using source.md and current data; deliver data/tests/live golden; Task 1 criteria are the checkpoint.
- Phase 2 goal/input/output/checkpoint: align current references and shared evidence from source.md and the gateway observations; deliver docs/evidence; depends on Phase 1, with Task 2 criteria as its checkpoint.
- Pre-check is advisory; the separate required reflect check follows this record.
