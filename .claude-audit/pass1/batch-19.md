# Batch 19 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `src/superclaude/cli/audit/spot_check.py` - [wiring] `reclassify_fn` callable defaults to None (line 81); imported at artifact_emitter.py:15.
- [ ] `src/superclaude/cli/audit/tool_orchestrator.py` - [wiring] `analyzer` callable alias defaults to None (line 160); imported at dead_code.py:17.
- [ ] `src/superclaude/cli/engine/contract.py` - [wiring] callable check fields default to None (lines 38-41); imported at asks/module.py:50.
- [ ] `src/superclaude/cli/engine/discover.py` - [wiring] `runner` and `report` callables default to None (lines 99-100); imported at workspace.py:32.
- [ ] `src/superclaude/cli/engine/workspace.py` - [wiring] `find` and `log` callables default to None (lines 251-252); imported at engine/cli.py:45.

## Keep (verified legitimate)
- `src/superclaude/cli/audit/report_depth.py` - tests/audit/test_report_depth.py:10 (only tests import it)
- `src/superclaude/cli/audit/report_limitations.py` - tests/audit/test_report_limitations.py:5 (only tests import it)
- `src/superclaude/cli/audit/resume.py` - tests/audit/test_resume.py:13 (only tests import it)
- `src/superclaude/cli/audit/scanner_schema.py` - src/superclaude/cli/audit/profile_generator.py:28
- `src/superclaude/cli/audit/tiered_keep.py` - tests/audit/test_tiered_keep.py:11 (only tests import it)
- `src/superclaude/cli/audit/validation.py` - tests/audit/test_validation.py:9 (only tests import it)
- `src/superclaude/cli/audit/validation_output.py` - src/superclaude/cli/audit/artifact_emitter.py:16
- `src/superclaude/cli/audit/wiring_analyzer.py` - tests/audit/test_wiring_analyzer.py:14 (only tests import it)
- `src/superclaude/cli/audit/wiring_config.py` - src/superclaude/cli/audit/wiring_gate.py:29
- `src/superclaude/cli/audit/wiring_gate.py` - tests/audit/test_wiring_gate.py:23 (only tests import it)
- `src/superclaude/cli/branch_roles.py` - scripts/apply_org_rulesets.py:27
- `src/superclaude/cli/contract.py` - src/superclaude/cli/main.py:600
- `src/superclaude/cli/coord_standing/__init__.py` - src/superclaude/cli/main.py:608
- `src/superclaude/cli/coord_standing/commands.py` - src/superclaude/cli/coord_standing/__init__.py:3
- `src/superclaude/cli/coord_standing/decide.py` - src/superclaude/cli/coord_standing/commands.py:25
- `src/superclaude/cli/coord_standing/evidence.py` - src/superclaude/cli/coord_standing/commands.py:28
- `src/superclaude/cli/coord_standing/owned.py` - src/superclaude/cli/coord_standing/commands.py:26
- `src/superclaude/cli/coord_standing/store.py` - src/superclaude/cli/coord_standing/commands.py:27
- `src/superclaude/cli/coord_standing/waiting.py` - src/superclaude/cli/coord_standing/commands.py:27
- `src/superclaude/cli/coord_watch/__init__.py` - src/superclaude/cli/coord_watch/module.py:47
- `src/superclaude/cli/coord_watch/changes.py` - src/superclaude/cli/coord_watch/module.py:48
- `src/superclaude/cli/coord_watch/module.py` - src/superclaude/cli/engine/registry.py:16 (loaded by import string)
- `src/superclaude/cli/coord_watch/observation.py` - src/superclaude/cli/coord_watch/module.py:49
- `src/superclaude/cli/coord_watch/pending.py` - src/superclaude/cli/coord_watch/module.py:47
- `src/superclaude/cli/coord_watch/policy.py` - src/superclaude/cli/coord_watch/send.py:29
- `src/superclaude/cli/coord_watch/send.py` - src/superclaude/cli/coord_watch/module.py:51
- `src/superclaude/cli/coord_watch/state.py` - src/superclaude/cli/coord_watch/pending.py:33
- `src/superclaude/cli/coord_watch/target.py` - src/superclaude/cli/coord_watch/module.py:52
- `src/superclaude/cli/doctor.py` - src/superclaude/cli/main.py:529
- `src/superclaude/cli/engine/__init__.py` - src/superclaude/cli/asks/module.py:48
- `src/superclaude/cli/engine/allowlist.py` - src/superclaude/cli/asks/module.py:49
- `src/superclaude/cli/engine/cli.py` - src/superclaude/cli/main.py:612
- `src/superclaude/cli/engine/clock.py` - src/superclaude/cli/coord_standing/decide.py:18
- `src/superclaude/cli/engine/orca.py` - src/superclaude/cli/asks/module.py:48
- `src/superclaude/cli/engine/registry.py` - src/superclaude/cli/engine/cli.py:44
- `src/superclaude/cli/engine/schedule.py` - src/superclaude/cli/engine/worker.py:41
- `src/superclaude/cli/engine/state.py` - src/superclaude/cli/coord_watch/state.py:20
- `src/superclaude/cli/engine/worker.py` - src/superclaude/cli/engine/cli.py:44
- `src/superclaude/cli/estimate/__init__.py` - src/superclaude/cli/estimate/cli.py:13
- `src/superclaude/cli/estimate/acquire.py` - src/superclaude/cli/estimate/cli.py:13
- `src/superclaude/cli/estimate/active_time.py` - src/superclaude/cli/estimate/build_dataset.py:18
- `src/superclaude/cli/estimate/adapters.py` - src/superclaude/cli/estimate/active_time.py:35
- `src/superclaude/cli/estimate/build_dataset.py` - src/superclaude/cli/estimate/cli.py:13
- `src/superclaude/cli/estimate/classify_paths.py` - src/superclaude/cli/estimate/rebuild.py:21
- `src/superclaude/cli/estimate/cli.py` - src/superclaude/cli/main.py:625

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 5 | KEEP: 45 | .gitignore: 0
