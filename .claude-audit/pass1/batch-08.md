# Batch 08 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `docs/testing/v6.4.1/post-release-report.md` — release record; only `.dev/` and itself mention it by path; likely keep as history.
- [ ] `docs/testing/v6.5.0/post-release-report.md` — release record; no outside path mention found; status partial; likely keep as history.
- [ ] `plugins/superclaude/modes/MODE_Introspection.md` — identical to source twin; plugin build skips modes; test globs (`test_codegraph_guide.py:232`) still scan the folder.
- [ ] `src/superclaude/skills/sc-adversarial-protocol/refs/agent-specs.md` — shipped, pinned by `test_cli_install.py:178`, but its own SKILL.md never names or loads it.

## Keep (verified legitimate)
- `docs/testing/v6.4.0/user/D07-ccsession.md` — docs/testing/v6.4.0/post-release-manifest.json:2964
- `docs/testing/v6.4.0/user/D08-hooks-freshness-pragmatic.md` — docs/testing/v6.4.0/post-release-manifest.json:2965
- `docs/testing/v6.4.0/user/D09-reflect.md` — docs/testing/v6.4.0/post-release-manifest.json:2966
- `docs/testing/v6.4.0/user/D10-swarm.md` — docs/testing/v6.4.0/post-release-manifest.json:2967
- `docs/testing/v6.4.0/user/D11-eval-harness.md` — docs/testing/v6.4.0/post-release-manifest.json:2968
- `docs/testing/v6.4.0/user/D12-init-lite-ic.md` — docs/testing/v6.4.0/post-release-manifest.json:2969
- `docs/testing/v6.4.0/user/D13-cleanup-audit-swarm-wizard.md` — docs/testing/v6.4.0/post-release-manifest.json:2970
- `docs/testing/v6.4.0/user/D14-review-cli.md` — docs/testing/v6.4.0/post-release-manifest.json:2971
- `docs/testing/v6.4.0/user/D15-spec-panel-stoprule.md` — docs/testing/v6.4.0/post-release-manifest.json:2972
- `docs/testing/v6.4.0/user/D16-git-modular-ops.md` — docs/testing/v6.4.0/post-release-manifest.json:2973
- `docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt` — docs/testing/v6.4.1/post-release-manifest.json:2721
- `docs/testing/v6.4.1/c-e2e-transcript.txt` — docs/getting-started/upgrading.md:42
- `docs/testing/v6.4.1/post-release-manifest.json` — docs/testing/v6.5.0/post-release-manifest.json:14
- `docs/testing/v6.5.0/post-release-manifest.json` — docs/testing/v6.5.0/post-release-report.md:8; baseline for the next post-release run.
- `plugins/superclaude/commands/spec-panel-stoprule.md` — tests/skills/test_spec_panel_stoprule_unattended.py:26
- `plugins/superclaude/commands/spec-panel.md` — tests/skills/test_review_brief_placement.py:15
- `plugins/superclaude/commands/test.md` — docs/testing/release/plugin-drift.md:41 (stale copy, listed in the drift baseline a test checks)
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` — tests/skills/test_spec_panel_stoprule_unattended.py:28
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json` — plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:26
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md` — plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:25
- `src/superclaude/cli/observe/fixtures/sweeps/latest.json` — src/superclaude/cli/observe/collector.py:41; tests/observe/test_sweepfile.py:577
- `src/superclaude/cli/swarm/lenses/templates/spec-completeness-output.md` — src/superclaude/cli/swarm/lenses/spec_completeness.py:24
- `src/superclaude/commands/release-testing.md` — tests/commands/test_release_testing_command.py:12
- `src/superclaude/commands/spec-panel-stoprule.md` — tests/skills/test_spec_panel_stoprule_unattended.py:24
- `src/superclaude/commands/spec-panel.md` — tests/skills/test_review_brief_placement.py:14
- `src/superclaude/commands/test.md` — tests/unit/test_cli_install.py:101
- `src/superclaude/commands/validate-tests.md` — tests/unit/test_cli_install.py:102
- `src/superclaude/examples/release-spec-template.md` — src/superclaude/commands/spec-panel.md:220
- `src/superclaude/modes/MODE_Introspection.md` — tests/unit/test_cli_install.py:139; note docs/developer-guide/technical-architecture.md:329 says modes are never installed.
- `src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md` — src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:211
- `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` — src/superclaude/skills/sc-reflect-protocol/SKILL.md:303
- `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` — src/superclaude/commands/release-testing.md:90
- `src/superclaude/skills/sc-release-testing-protocol/refs/fix.md` — src/superclaude/skills/sc-release-testing-protocol/SKILL.md:26
- `src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md` — src/superclaude/skills/sc-release-testing-protocol/SKILL.md:25
- `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md` — src/superclaude/skills/sc-release-testing-protocol/SKILL.md:23
- `src/superclaude/skills/sc-release-testing-protocol/refs/record.md` — src/superclaude/skills/sc-release-testing-protocol/SKILL.md:28
- `src/superclaude/skills/sc-release-testing-protocol/refs/result.md` — src/superclaude/skills/sc-release-testing-protocol/SKILL.md:27
- `src/superclaude/skills/sc-release-testing-protocol/refs/run.md` — src/superclaude/skills/sc-release-testing-protocol/SKILL.md:24
- `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` — src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:253
- `src/superclaude/skills/sc-release-testing-protocol/templates/evidence.md` — src/superclaude/skills/sc-release-testing-protocol/SKILL.md:34
- `src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md` — src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:28
- `src/superclaude/skills/sc-release-testing-protocol/templates/record.md` — src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:71
- `src/superclaude/skills/sc-release-testing-protocol/templates/result.md` — src/superclaude/skills/sc-release-testing-protocol/SKILL.md:33
- `src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md` — src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:86
- `src/superclaude/skills/sc-release-testing-protocol/templates/waiver.md` — src/superclaude/skills/sc-release-testing-protocol/SKILL.md:35
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` — tests/skills/test_spec_panel_stoprule_unattended.py:25

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 4 | KEEP: 46 | .gitignore: 0
