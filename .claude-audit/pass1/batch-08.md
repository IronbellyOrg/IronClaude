# Batch 08 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md` — hand-test guide pinned to 6.4.0 (pyproject is 6.5.0); format dropped (docs/testing/v6.4.0/README.md:5); listed only at README.md:15 and the same-folder manifest; grep "v6\.4\.0/(user|sysop)" outside that folder: 0
- [ ] `docs/testing/v6.4.0/sysop/E14-estimate.md` — hand-test guide pinned to 6.4.0, discontinued format, kept "as history" (docs/testing/v6.4.0/README.md:5,15); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/sysop/E15-release-prep.md` — hand-test guide pinned to 6.4.0, discontinued format, kept "as history" (docs/testing/v6.4.0/README.md:5,15); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/sysop/E16-release-testing.md` — hand-test guide pinned to 6.4.0, discontinued format, kept "as history" (docs/testing/v6.4.0/README.md:5,15); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/sysop/E17-release.md` — hand-test guide pinned to 6.4.0, discontinued format, kept "as history" (docs/testing/v6.4.0/README.md:5,15); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/sysop/E18-staging-parity.md` — hand-test guide pinned to 6.4.0, discontinued format, kept "as history" (docs/testing/v6.4.0/README.md:5,15); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/sysop/E19-implement-unattended.md` — hand-test guide pinned to 6.4.0, discontinued format, kept "as history" (docs/testing/v6.4.0/README.md:5,15); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/sysop/E20-post-release-resolve.md` — hand-test guide pinned to 6.4.0, discontinued format, kept "as history" (docs/testing/v6.4.0/README.md:5,15); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide; format dropped (docs/testing/v6.4.0/README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D02-mcp-servers.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide; format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D03-codegraph-graph-impact.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide; format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D04-routing-help-recommend.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide; format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D05-plan-implement-troubleshoot.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide; format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D06-pr-submit.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide; format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D07-ccsession.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide; format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D08-hooks-freshness-pragmatic.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide; format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D09-reflect.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide (line 3); format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D10-swarm.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide (line 3); format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D11-eval-harness.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide (line 3); format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D12-init-lite-ic.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide (line 3); format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D13-cleanup-audit-swarm-wizard.md` — user hand-test guide pinned to 6.4.0; supersedes the master-51f0c9a1 guide (line 3); format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D14-review-cli.md` — user hand-test guide pinned to 6.4.0, new at that tag (line 3), no successor guide; format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D15-spec-panel-stoprule.md` — user hand-test guide pinned to 6.4.0, new at that tag, session part UNVERIFIED (line 3); format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.0/user/D16-git-modular-ops.md` — user hand-test guide pinned to 6.4.0, new at that tag, session steps UNVERIFIED (line 3); format dropped (README.md:5,14); no reference outside its own folder (same grep, 0)
- [ ] `docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt` — transcript of the failed first 6.4.1 install run; near-duplicate of the green transcript; cited only by its own record (docs/testing/v6.4.1/post-release-report.md:92,113; post-release-manifest.json:2721)
- [ ] `plugins/superclaude/modes/MODE_Introspection.md` — plugin copy of a mode file; modes are not installed or loaded (docs/developer-guide/technical-architecture.md:242) and the plugin build's folder list omits `modes` (docs/developer-guide/plugin-mirror.md:11); no reader found
- [ ] `src/superclaude/commands/validate-tests.md` — shipped command, "kept on purpose" (CHANGELOG.md:447), but its default target `tests/sc-task/` does not exist (glob: 0 files; src/superclaude/core/HOW-WE-WORK.md:241 says the same)
- [ ] `src/superclaude/examples/release-spec-template.md` — spec template; same-named twin at src/superclaude/templates/documents/release-spec-template.md (not compared); `examples/` is not installed, yet src/superclaude/commands/spec-panel.md:220 reads it by `src/` path
- [ ] `src/superclaude/modes/MODE_Introspection.md` — mode file shipped in the package, but not installed and read by no command or skill (docs/developer-guide/technical-architecture.md:242); only named in a package file list (tests/unit/test_cli_install.py:139)

## Keep (verified legitimate)

- `docs/testing/v6.4.1/c-e2e-transcript.txt` — green 6.4.1 install-run transcript cited as evidence by user docs (referenced by: docs/getting-started/upgrading.md:42, :124, :241)
- `docs/testing/v6.4.1/post-release-manifest.json` — 6.4.1 release record, baseline of the 6.5.0 run (referenced by: docs/testing/v6.5.0/post-release-manifest.json:14; found by rglob at src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:529)
- `docs/testing/v6.4.1/post-release-report.md` — report paired with the 6.4.1 manifest (referenced by: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:856, record file set)
- `docs/testing/v6.5.0/post-release-manifest.json` — record of the current version 6.5.0, the baseline the next post-release run diffs against (found by rglob at src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:529)
- `docs/testing/v6.5.0/post-release-report.md` — report paired with the 6.5.0 manifest (referenced by: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:856, record file set)
- `plugins/superclaude/commands/spec-panel-stoprule.md` — plugin copy of the command (plugin commands folder is the fallback source at src/superclaude/cli/install_commands.py:154; covered by tests/skills/test_release_testing_baselines.py:5)
- `plugins/superclaude/commands/spec-panel.md` — plugin copy, known drift from source (referenced by: docs/testing/release/plugin-drift.md:39; src/superclaude/cli/install_commands.py:154)
- `plugins/superclaude/commands/test.md` — plugin copy, known drift from source (referenced by: docs/testing/release/plugin-drift.md:41; src/superclaude/cli/install_commands.py:154)
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` — plugin copy of the stoprule skill (referenced by: docs/developer-guide/plugin-mirror.md:24; activated by plugins/superclaude/commands/spec-panel-stoprule.md:14)
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json` — grader canary cases read by the skill's script (referenced by: plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1949)
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md` — frozen grading rubric (referenced by: plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md:88; scripts/stoprule.py:1944)
- `src/superclaude/cli/observe/fixtures/sweeps/latest.json` — default sweep fixture of the observe collector (referenced by: src/superclaude/cli/observe/collector.py:41 and :121; file name at sweepfile.py:34)
- `src/superclaude/cli/swarm/lenses/templates/spec-completeness-output.md` — output template of the spec-completeness lens (referenced by: src/superclaude/cli/swarm/lenses/spec_completeness.py:24; tests/swarm/test_per_lens_templates.py:79)
- `src/superclaude/commands/release-testing.md` — `/sc:release-testing` command, installed by the commands glob (referenced by: tests/commands/test_release_testing_command.py:12; src/superclaude/core/HOW-WE-WORK.md:240)
- `src/superclaude/commands/spec-panel-stoprule.md` — `/sc:spec-panel-stoprule` command, installed by the commands glob (referenced by: tests/recommend/test_routing_refresh.py:39)
- `src/superclaude/commands/spec-panel.md` — `/sc:spec-panel` command, installed by the commands glob (referenced by: src/superclaude/core/HOW-WE-WORK.md:59)
- `src/superclaude/commands/test.md` — `/sc:test` command, installed by the commands glob (referenced by: src/superclaude/core/HOW-WE-WORK.md:128)
- `src/superclaude/skills/sc-adversarial-protocol/refs/agent-specs.md` — agent spec format reference (referenced by: src/superclaude/skills/sc-adversarial-protocol/SKILL.md:488)
- `src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md` — persona and model rotation reference (referenced by: src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:211)
- `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` — reviewer brief and rotation rules (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:307 and :1833)
- `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` — skill behind `/sc:release-testing` (referenced by: tests/commands/test_release_testing_command.py:13)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none)

## Summary

- DELETE: 0 | REVIEW: 29 | KEEP: 21 | .gitignore: 0

Not checked: I did not compare plugin files with their source twins or the two `release-spec-template.md` copies byte for byte, did not search `.dev/`, and read the 16 user guides only by their title, anchor and supersedes lines. No Python file is in this batch, so the wiring check found nothing to flag.
