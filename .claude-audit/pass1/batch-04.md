# Batch 04 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `PROJECT_INDEX.json` — stale index (says 4.3.5, project is 6.5.0); `src/superclaude/agents/repo-index.md:17` still says to maintain it.
- [ ] `package.json` — old npm wrapper (4.1.7, upstream name); its postinstall runs `bin/install.js`, and `bin/` is missing.
- [ ] `plugins/superclaude/mcp/configs/context7.json` — identical to the `src/` copy; plugin build skips `mcp/`; no test reads this copy.
- [ ] `src/superclaude/cli/review/data/review-panel.decide-eval-small2.json` — named only by `.dev/decide-eval` study files; `tests/review/decide/eval/test_freeze.py:117` copies it by wildcard.
- [ ] `src/superclaude/cli/review/data/review-panel.decide-eval-solo-t3.json` — named only by `.dev/decide-eval` study files; `tests/review/decide/eval/test_freeze.py:117` copies it by wildcard.
- [ ] `src/superclaude/cli/review/data/review-panel.reflect-enterprise.json` — only `tests/review/test_review_reflect_templates.py:17` names it; no skill or code selecting it found.
- [ ] `src/superclaude/cli/review/data/review-panel.reflect-lite.json` — only `tests/review/test_review_reflect_templates.py:18` names it; described as variant arm only.
- [ ] `src/superclaude/cli/review/data/review-panel.reflect-post-x2.json` — only `tests/review/test_review_reflect_templates.py:20` names it; no skill or code selecting it found.
- [ ] `src/superclaude/cli/review/data/review-panel.reflect-post.json` — only `tests/review/test_review_reflect_templates.py:19` names it; no skill or code selecting it found.

## Keep (verified legitimate)
- `tests/skills/fixtures/review_severity_sweep_edits.yaml` — tests/skills/test_review_severity_rule.py:297
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/return-contract.yaml` — golden/README.md:20 (documented reference; no test reads it)
- `tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/return-contract.yaml` — golden/README.md:20 (documented reference; no test reads it)
- `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/return-contract.yaml` — golden/README.md:20 (documented reference; no test reads it)
- `tests/troubleshoot/fixtures/procedures/primitivegrep/decoy.sh` — tests/troubleshoot/test_primitivegrep_targeting.py:16
- `tests/troubleshoot/fixtures/procedures/primitivegrep/sink.sh` — tests/troubleshoot/test_primitivegrep_targeting.py:15
- `tests/troubleshoot/fixtures/procedures/producers/io.sh` — tests/troubleshoot/test_producers_enumeration.py:24
- `update.sh` — docs/getting-started/upgrading.md:113
- `plugins/superclaude/hooks/hooks.json` — tests/hooks/test_launch_level_guard_registration.py:19
- `plugins/superclaude/mcp/configs/morphllm.json` — tests/cli/test_install_mcp_registry.py:54
- `plugins/superclaude/mcp/configs/playwright.json` — tests/docs/test_chrome_devtools_mcp_removed.py:17
- `pyproject.toml` — tests/unit/test_cli_install.py:440 (package build configuration)
- `src/superclaude/cli/eval/schemas/summary.schema.json` — src/superclaude/cli/eval/schemas/__init__.py:27
- `src/superclaude/cli/eval/suites/suite.schema.json` — src/superclaude/cli/eval/suites/__init__.py:12
- `src/superclaude/cli/observe/fixtures/base.json` — src/superclaude/cli/observe/parse.py:751
- `src/superclaude/cli/observe/fixtures/duplicate-out-of-order.json` — src/superclaude/cli/observe/parse.py:758
- `src/superclaude/cli/observe/fixtures/empty.json` — src/superclaude/cli/observe/parse.py:759
- `src/superclaude/cli/observe/fixtures/golden-contradictory.json` — tests/observe/test_golden_contract.py:22
- `src/superclaude/cli/observe/fixtures/golden-missing.json` — tests/observe/test_golden_contract.py:22
- `src/superclaude/cli/observe/fixtures/golden-question-contradictory.json` — tests/observe/test_golden_contract.py:383
- `src/superclaude/cli/observe/fixtures/golden-question-missing.json` — tests/observe/test_golden_contract.py:381
- `src/superclaude/cli/observe/fixtures/golden-question-stale.json` — tests/observe/test_golden_contract.py:382
- `src/superclaude/cli/observe/fixtures/golden-question-success.json` — tests/observe/test_golden_contract.py:380
- `src/superclaude/cli/observe/fixtures/golden-stale.json` — tests/observe/test_golden_contract.py:22
- `src/superclaude/cli/observe/fixtures/golden-success.json` — tests/observe/test_golden_contract.py:22
- `src/superclaude/cli/observe/fixtures/historical.json` — src/superclaude/cli/observe/parse.py:754
- `src/superclaude/cli/observe/fixtures/injection.json` — src/superclaude/cli/observe/parse.py:760
- `src/superclaude/cli/observe/fixtures/long-identifiers.json` — src/superclaude/cli/observe/parse.py:755
- `src/superclaude/cli/observe/fixtures/missing-fields.json` — src/superclaude/cli/observe/parse.py:757
- `src/superclaude/cli/observe/fixtures/question-cap-100.json` — tests/observe/test_question_cap.py:40
- `src/superclaude/cli/observe/fixtures/shared-unmapped.json` — src/superclaude/cli/observe/parse.py:753
- `src/superclaude/cli/observe/fixtures/source-loss.json` — src/superclaude/cli/observe/parse.py:756
- `src/superclaude/cli/observe/fixtures/uneven.json` — src/superclaude/cli/observe/parse.py:752
- `src/superclaude/cli/observe/snapshot.schema.json` — tests/observe/conftest.py:29
- `src/superclaude/cli/review/data/review-default.json` — src/superclaude/cli/review/panel.py:449
- `src/superclaude/cli/review/data/review-panel.classic.json` — src/superclaude/cli/review/panel_cmd.py:97
- `src/superclaude/cli/review/data/review-panel.decide-eval-small3.json` — tests/review/decide/eval/test_freeze.py:55
- `src/superclaude/cli/review/data/review-panel.decide-eval-solo-t1b.json` — tests/review/decide/eval/test_freeze.py:473
- `src/superclaude/cli/review/data/review-panel.live7.json` — docs/reference/review-panel-live7.md:15
- `src/superclaude/cli/review/data/review-panel.reflect-pre-x2.json` — src/superclaude/skills/sc-reflect-protocol/SKILL.md:362
- `src/superclaude/cli/review/data/review-panel.reflect-pre.json` — src/superclaude/skills/sc-reflect-protocol/SKILL.md:340

## Add to .gitignore
- none

## Remaining / Not Audited
- none (observe fixtures and review panel files were checked by their description lines, not a 20-line read)

## Summary
- DELETE: 0 | REVIEW: 9 | KEEP: 41 | .gitignore: 0
