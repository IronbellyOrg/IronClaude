# Batch 34 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/contracts/__init__.py` - empty package marker for test_arch_lint.py, collected via pyproject.toml:103
- `tests/contracts/test_arch_lint.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1140
- `tests/coord_watch/__init__.py` - package marker; needed by relative import at tests/coord_watch/test_observation.py:42
- `tests/coord_watch/dry_seed.py` - imported by tests/coord_watch/test_observation.py:42
- `tests/coord_watch/test_changes.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1144
- `tests/coord_watch/test_module.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1148
- `tests/coord_watch/test_observation.py` - pytest-discovered (pyproject.toml:103); src/superclaude/cli/coord_watch/observation.py:54
- `tests/coord_watch/test_pending.py` - pytest-discovered (pyproject.toml:103); imported at tests/coord_watch/test_send.py:155
- `tests/coord_watch/test_send.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1160
- `tests/coord_watch/test_state.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1164
- `tests/coord_watch/test_target.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1168
- `tests/core/test_approved_plan_rule_copies.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1172
- `tests/core/test_claude_md_routing_block.py` - pytest-discovered (pyproject.toml:103); tests/recommend/fixtures/routing_refresh_cases.json:402
- `tests/core/test_claude_md_worktree_rule.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1180
- `tests/core/test_codegraph_guide.py` - pytest-discovered (pyproject.toml:103); docs/developer-guide/codegraph-integration.md:83
- `tests/core/test_default_branch_agreement.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1188
- `tests/core/test_how_we_work_post_release_route.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1192
- `tests/core/test_how_we_work_routing_table.py` - pytest-discovered (pyproject.toml:103); tests/recommend/fixtures/routing_refresh_cases.json:400
- `tests/core/test_how_we_work_worktree_policy.py` - pytest-discovered (pyproject.toml:103); docs/designs/issue-closeout-coordinator-route.md:104
- `tests/core/test_orca_session_launch_guidance.py` - pytest-discovered (pyproject.toml:103); docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:81
- `tests/core/test_pr_template_headings.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1208
- `tests/core/test_pr_template_launch_contexts.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1212
- `tests/core/test_project_claude_md_absolute_rules.py` - pytest-discovered (pyproject.toml:103); docs/developer-guide/technical-architecture.md:359
- `tests/core/test_research_config.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1220
- `tests/core/test_research_routing_rule.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1224
- `tests/core/test_start_rule_block.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1228
- `tests/docs/test_branch_protection_rulesets.py` - pytest-discovered (pyproject.toml:103); docs/developer-guide/branch-protection.md:289
- `tests/docs/test_chrome_devtools_mcp_removed.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1236
- `tests/docs/test_onboarding_deck.py` - pytest-discovered (pyproject.toml:103); CHANGELOG.md:620
- `tests/docs/test_post_release_docs.py` - pytest-discovered (pyproject.toml:103); docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:930
- `tests/docs/test_private_repo_protection_decision.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1248
- `tests/docs/test_release_procedure.py` - pytest-discovered (pyproject.toml:103); docs/developer-guide/release-pipeline.md:149
- `tests/docs/test_retired_docs_absent.py` - pytest-discovered (pyproject.toml:103); docs/designs/peer-coordinator-checks.md:234
- `tests/docs/test_tavily_doc_alignment.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1260
- `tests/docs/test_test_suite_and_ci_page.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1264
- `tests/docs/test_watcher_docs_wording.py` - pytest-discovered (pyproject.toml:103); docs/designs/issue-watcher-chain-map.md:334
- `tests/docs/test_watcher_runbook_unified.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1272
- `tests/engine/__init__.py` - package marker; needed by relative import at tests/engine/test_cli.py:30
- `tests/engine/callsites.py` - imported by tests/engine/test_callsite_static.py:19
- `tests/engine/fake_modules.py` - imported by tests/engine/test_cli.py:30
- `tests/engine/test_allowlist_asks.py` - pytest-discovered (pyproject.toml:103); referenced at tests/asks/test_reopen_relay.py:15
- `tests/engine/test_allowlist_gh.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1280
- `tests/engine/test_allowlist_inbox.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1284
- `tests/engine/test_allowlist_isolation.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1288
- `tests/engine/test_allowlist_sweep.py` - pytest-discovered (pyproject.toml:103); docs/developer-guide/sweep-engine.md:110
- `tests/engine/test_allowlist_watch.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1296
- `tests/engine/test_callsite_inventory.py` - pytest-discovered (pyproject.toml:103); imported at tests/engine/test_callsite_static.py:20
- `tests/engine/test_callsite_static.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1304
- `tests/engine/test_cli.py` - pytest-discovered (pyproject.toml:103); tests/coord_watch/test_module.py:5
- `tests/engine/test_clock_identity.py` - pytest-discovered (pyproject.toml:103); tests/ci_support/timings.json:1312

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
