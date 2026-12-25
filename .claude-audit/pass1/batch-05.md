# Batch 05 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/mcp/configs/airis-agent.json` — MCP server template whose own `_notice` says DEPRECATED. No code reads it (grep `mcp/configs|configs/` in `src/**/*.py`: 0 loader hits); only the installed-file list at tests/unit/test_cli_install.py:132. Absent from the plugin mirror.
- [ ] `src/superclaude/mcp/configs/mindbase.json` — MCP server template whose own `_notice` says DEPRECATED. No code loader found (same grep, 0 hits); only listed at tests/unit/test_cli_install.py:133. Absent from the plugin mirror.
- [ ] `src/superclaude/mcp/configs/auggie.json` — MCP server template for auggie. No code loader found (`install_mcp.py` uses its own `MCP_SERVERS` registry); only listed at tests/unit/test_cli_install.py:132. Sibling `tavily.json` was removed as an orphan (tests/cli/test_install_mcp_tavily.py:46).
- [ ] `src/superclaude/mcp/configs/context7.json` — MCP server template for context7. No code loader found; only the file lists at tests/unit/test_cli_install.py:132 and :394. Also present in the plugin mirror; same orphan precedent as `tavily.json`.
- [ ] `src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json` — eval cases for the auggie-review skill. Its own skill never names it (grep `evals` in the skill folder outside `evals/`: 0), it hardcodes the stale path `/config/workspace/IronClaude`, and tests/identity/test_no_typed_names.py:25 calls it "fixture, old default".
- [ ] `commands/sc-spec-panel.md` — legacy root copy of the spec-panel command with a corrupted title (`/sc:sc:sc:spec-panel`). No test or script names it; docs/designs/spec-panel-review-loop.md:156 calls it "legacy". Root `.claude-plugin/plugin.json` may load root `commands/` by convention. Successor: `src/superclaude/commands/spec-panel.md`.
- [ ] `commands/sc-test.md` — legacy root copy of the test command with a corrupted title (`/sc:sc:sc:test`). Grep `sc-test\.md` in the live tree: 0 hits outside itself. Root `.claude-plugin/plugin.json` may load root `commands/` by convention. Successor: `src/superclaude/commands/test.md`.
- [ ] `docs/designs/prd-spec-flag.md` — design for `superclaude prd run --spec`, dated 2026-06-04. It names `src/superclaude/cli/prd/`, which does not exist (glob `src/superclaude/cli/**/*prd*`: 0; grep `prd run` in `src/**/*.py`: 0). Only inbound link: docs/designs/sc-issue-command.md:452.
- [ ] `docs/designs/spec-panel-review-loop.md` — design for the spec-panel review loop (issue 346). Its status line says "Design only (nothing implemented)", but `src/superclaude/commands/spec-panel.md` already has `## Review Loop` and `--re-review` (4 matches). No inbound links outside itself.
- [ ] `docs/memory/reflect/deviation-patterns-fix-flaky-parallel-thread-test.md` — reflect memory file with one entry dated 2026-11-08. Files of this kind are read and rewritten by `/sc:reflect` by slug (docs/developer-guide/session-memory.md:94, 90-day retention), but nothing names this slug (grep: 0), so it may be stale.

## Keep (verified legitimate)

- `src/superclaude/cli/review/data/review-panel.reflect-post.json` — reflect post-review panel template (loaded by name at src/superclaude/cli/review/panel.py:435; pinned by tests/review/test_review_reflect_templates.py:19)
- `src/superclaude/cli/review/data/review-panel.reflect-pre-x2.json` — reflect pre-review doubled panel (loaded by name at src/superclaude/cli/review/panel.py:435; pinned by tests/review/test_review_reflect_templates.py:16)
- `src/superclaude/cli/review/data/review-panel.reflect-pre.json` — reflect pre-review panel (referenced by: tests/cli/reflect/test_shadow_exit_script.py:26, `--template @reflect-pre`)
- `src/superclaude/cli/review/data/review-panel.wonsol.json` — default review panel (referenced by: src/superclaude/cli/review/data/review-default.json:1; tests/review/test_review_panel.py:371)
- `src/superclaude/cli/review/data/review-tiers.default.json` — packaged model tier file (referenced by: src/superclaude/cli/review/panel.py:495)
- `src/superclaude/cli/user_settings_defaults.json` — installer defaults for user settings (referenced by: src/superclaude/cli/install_user_setup.py:232)
- `src/superclaude/contracts/progress.schema.json` — schema for progress ledgers (referenced by: src/superclaude/contracts/progress.py:846)
- `src/superclaude/hooks/hooks.json` — hook registrations (referenced by: src/superclaude/cli/eval/hook_adapter.py:17; Makefile:382)
- `src/superclaude/mcp/configs/morphllm.json` — morphllm MCP template (referenced by: tests/cli/test_install_mcp_registry.py:46)
- `src/superclaude/mcp/configs/playwright.json` — playwright MCP template (referenced by: tests/docs/test_chrome_devtools_mcp_removed.py:15)
- `src/superclaude/skills/ccsession-tag/ccsession-models.json` — published ccsession model data (referenced by: tests/cli/eval/test_panel_slots.py:5; tests/unit/test_cli_install.py:172)
- `src/superclaude/skills/ccsession-tag/ccsession.env.example` — seed template for ccsession settings (referenced by: src/superclaude/cli/install_ccsession.py:18)
- `src/superclaude/skills/sc-decide-protocol/panels/decide-deep-opus.json` — decide panel (referenced by: src/superclaude/cli/review/decide/pipeline/resolve.py:34)
- `src/superclaude/skills/sc-decide-protocol/panels/decide-deep.json` — decide panel (referenced by: src/superclaude/cli/review/decide/pipeline/resolve.py:33)
- `src/superclaude/skills/sc-decide-protocol/panels/decide-quick-duo.json` — decide panel (referenced by: src/superclaude/cli/review/decide/pipeline/resolve.py:30)
- `src/superclaude/skills/sc-decide-protocol/panels/decide-quick-t3.json` — decide panel (referenced by: src/superclaude/cli/review/decide/pipeline/resolve.py:28)
- `src/superclaude/skills/sc-decide-protocol/panels/decide-quick-t4.json` — decide panel (referenced by: src/superclaude/cli/review/decide/pipeline/resolve.py:29)
- `src/superclaude/skills/sc-decide-protocol/panels/decide-quick-trio.json` — decide panel (referenced by: src/superclaude/cli/review/decide/pipeline/resolve.py:31)
- `src/superclaude/skills/sc-decide-protocol/panels/decide-standard.json` — decide panel (referenced by: src/superclaude/cli/review/decide/pipeline/resolve.py:32; tests/review/test_decide_panels.py:182)
- `src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json` — golden record of panel resolutions (referenced by: tests/review/test_decide_panels.py:33)
- `src/superclaude/skills/sc-decide-protocol/templates/card.json` — decide card schema (referenced by: src/superclaude/cli/review/decide/pipeline/cards.py:111)
- `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` — shipped estimate reference table (referenced by: src/superclaude/cli/estimate/estimate_table.py:39)
- `src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json` — error code table (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:21)
- `src/superclaude/skills/sc-iteration-plan-protocol/data/handoff-routes.json` — handoff routes by type (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py:22)
- `src/superclaude/skills/sc-iteration-plan-protocol/data/qa-reads.json` — list of live review reads (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py:16)
- `src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json` — allowed GitHub write calls (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:27)
- `src/superclaude/skills/sc-iteration-plan-protocol/data/thresholds.json` — planning thresholds (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:29)
- `src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json` — table schemas (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py:16)
- `src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json` — word lists and ruling kinds (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:61)
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/team.example.json` — example team file (referenced by: tests/skills/iteration_plan/test_config.py:66; docs/user-guide/commands.md:581)
- `src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json` — manifest template (referenced by: tests/skills/test_post_release_manifest.py:35; src/superclaude/skills/sc-post-release-protocol/SKILL.md:73)
- `docs/designs/issue-watcher-live-test.md` — partial live-test record still to be completed (referenced by: src/superclaude/cli/issue_watch/launch.py:139; tests/issue_watch/test_auto_retry_gate.py:23)
- `docs/designs/sc-release-testing.md` — design of the release-testing command (referenced by: tests/skills/test_release_testing_step_files.py:841; docs/developer-guide/release-pipeline.md:122)
- `docs/designs/spec-panel-stoprule.md` — design of the stop-rule variant (referenced by: docs/user-guide/commands.md:1530; docs/designs/spec-panel-review-loop.md:159)
- `docs/developer-guide/orca-run-use-test-result.md` — result record of the manual Orca test (referenced by: tests/skills/test_run_use_procedure.py:17)
- `docs/developer-guide/orca-run-use-test.md` — manual Orca test procedure (referenced by: tests/skills/test_run_use_procedure.py:16)
- `docs/developer-guide/paid-tests.md` — guide to the paid test suite (referenced by: docs/developer-guide/README.md:72; docs/developer-guide/test-suite-and-ci.md:30)
- `docs/developer-guide/test-suite-and-ci.md` — test layout and CI guide (referenced by: tests/docs/test_test_suite_and_ci_page.py:13; scripts/ci_selection.py:1330)
- `docs/developer-guide/testing-debugging.md` — install verification and troubleshooting guide (referenced by: docs/developer-guide/README.md:21; .github/workflows/README.md:167)
- `docs/reference/complexity-test-set-counts.md` — counts of the complexity test set (referenced by: docs/reference/README.md:26; docs/reference/complexity-test-set-design.md:4)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none)

## Summary

- DELETE: 0 | REVIEW: 10 | KEEP: 40 | .gitignore: 0

Not checked: whether root `.claude-plugin/plugin.json` really loads root `commands/` (I saw only that the file exists), and what the file lists at tests/unit/test_cli_install.py:128-135 and :391-397 assert. No Python files were in this batch, so no wiring check applied.
