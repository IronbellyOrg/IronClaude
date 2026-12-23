# Batch 22 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- [ ] `src/superclaude/cli/pipeline/validation_text.py` - no callers; v6.0.0 PROCESS-LOG.md:173 calls it dead code (grep: 0 references outside `.dev/`, pattern: "\bvalidation_text\b")
- [ ] `src/superclaude/cli/recommend/models.py` - unused settings class; recommend/commands.py:25-26,307 defines its own paths (grep: 0 outside references, pattern: "RecommendConfig")

## Need Decision
- [ ] `src/superclaude/cli/pipeline/process.py` - [wiring] used in production (reflect/runner.py:31); optional spawn, signal and exit callbacks default to None
- [ ] `src/superclaude/cli/pipeline/models.py` - [wiring] used (audit/wiring_gate.py:1022); optional output-repair callback at line 288 has no setter in `src/`
- [ ] `src/superclaude/cli/reflect/ensemble.py` - [wiring] used (reflect/runner.py:36); optional transport and scoring functions default to None (lines 300, 302)
- [ ] `src/superclaude/cli/prompt_policy.py` - loads the shell-inspection policy text; only tests/cli/test_bash_inspection_policy.py:8 imports it
- [ ] `src/superclaude/cli/pipeline/executor.py` - step runner; no production caller found, only package re-export (`__init__.py:47`) and tests
- [ ] `src/superclaude/cli/pipeline/trailing_gate.py` - background output checks; used only by the uncalled step runner, package re-export and tests
- [ ] `src/superclaude/cli/pipeline/gates.py` - output checker; production importers are only the uncalled step runner and background checker
- [ ] `src/superclaude/cli/pipeline/diagnostic_chain.py` - failure analysis; only package re-export (`__init__.py:41`) and tests use it
- [ ] `src/superclaude/cli/pipeline/conflict_review.py` - file-overlap check; only package re-export (`__init__.py:25`) and tests use it
- [ ] `src/superclaude/cli/pipeline/combined_m2_pass.py` - planning analysis step; no production caller, only package re-export and tests
- [ ] `src/superclaude/cli/pipeline/conflict_detector.py` - writer/reader mismatch detector; reached only through analysis steps with no production caller
- [ ] `src/superclaude/cli/pipeline/contract_extractor.py` - assumption extractor; reached only through analysis steps with no production caller
- [ ] `src/superclaude/cli/pipeline/dataflow_graph.py` - data-flow graph builder; reached only through analysis steps with no production caller
- [ ] `src/superclaude/cli/pipeline/dataflow_pass.py` - data-flow analysis step; only package re-export and tests use it
- [ ] `src/superclaude/cli/pipeline/deliverables.py` - work-item splitter; used only by the uncalled analysis modules, package re-export and tests
- [ ] `src/superclaude/cli/pipeline/fmea_classifier.py` - silent-failure classifier; used only by analysis steps with no production caller
- [ ] `src/superclaude/cli/pipeline/fmea_domains.py` - edge-case input lister; used only by the uncalled failure analysis and tests
- [ ] `src/superclaude/cli/pipeline/fmea_promotion.py` - turns failure findings into tests; used only by the uncalled analysis step
- [ ] `src/superclaude/cli/pipeline/guard_analyzer.py` - conditional-logic detector; used only by analysis steps with no production caller
- [ ] `src/superclaude/cli/pipeline/guard_pass.py` - conditional-logic analysis step; only package re-export and tests use it
- [ ] `src/superclaude/cli/pipeline/guard_resolution.py` - conditional-logic follow-up; used only by the uncalled analysis step and tests
- [ ] `src/superclaude/cli/pipeline/invariant_pass.py` - state-rule analysis step; used only by the uncalled combined step and re-export
- [ ] `src/superclaude/cli/pipeline/invariants.py` - state-rule records; imported only by analysis modules with no production caller
- [ ] `src/superclaude/cli/pipeline/mutation_inventory.py` - lists state writes; imported only by analysis modules with no production caller
- [ ] `src/superclaude/cli/pipeline/state_detector.py` - finds state variables; imported only by analysis modules with no production caller
- [ ] `src/superclaude/cli/pipeline/verification_emitter.py` - creates check work items; used only by the uncalled analysis step and tests

## Keep (verified legitimate)
- `src/superclaude/cli/observe/view.py` - src/superclaude/cli/observe/commands.py:45
- `src/superclaude/cli/pipeline/__init__.py` - package file, loaded by src/superclaude/cli/reflect/config.py:25
- `src/superclaude/cli/pipeline/frontmatter.py` - src/superclaude/cli/reflect/config.py:25
- `src/superclaude/cli/pragmatic_helper.py` - Makefile:174
- `src/superclaude/cli/recommend/__init__.py` - src/superclaude/cli/main.py:576
- `src/superclaude/cli/recommend/best_model.py` - src/superclaude/cli/recommend/eval_pipeline.py:25
- `src/superclaude/cli/recommend/cache.py` - src/superclaude/cli/recommend/commands.py:66
- `src/superclaude/cli/recommend/commands.py` - src/superclaude/cli/recommend/__init__.py:14
- `src/superclaude/cli/recommend/dispatch.py` - src/superclaude/cli/recommend/commands.py:450
- `src/superclaude/cli/recommend/eval_aggregate.py` - src/superclaude/cli/recommend/eval_pipeline.py:27
- `src/superclaude/cli/recommend/eval_grader.py` - src/superclaude/cli/recommend/eval_pipeline.py:28
- `src/superclaude/cli/recommend/eval_pipeline.py` - src/superclaude/cli/recommend/commands.py:267
- `src/superclaude/cli/recommend/plugin_eval.py` - src/superclaude/cli/recommend/commands.py:361
- `src/superclaude/cli/recommend/prompts.py` - read at run time by src/superclaude/skills/sc-recommend/SKILL.md:76
- `src/superclaude/cli/recommend/telemetry.py` - src/superclaude/cli/recommend/commands.py:179
- `src/superclaude/cli/reflect/__init__.py` - package file, loaded via src/superclaude/cli/main.py:584
- `src/superclaude/cli/reflect/_diversity.py` - src/superclaude/cli/reflect/ensemble.py:63
- `src/superclaude/cli/reflect/commands.py` - src/superclaude/cli/main.py:584
- `src/superclaude/cli/reflect/config.py` - src/superclaude/cli/reflect/__init__.py:18
- `src/superclaude/cli/reflect/contract.py` - src/superclaude/cli/reflect/__init__.py:19
- `src/superclaude/cli/reflect/fallback.py` - src/superclaude/cli/reflect/ensemble.py:68
- `src/superclaude/cli/reflect/models.py` - src/superclaude/cli/reflect/__init__.py:20

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 2 | REVIEW: 26 | KEEP: 22 | .gitignore: 0
- Removing any uncalled pipeline module means editing `pipeline/__init__.py`, its importers and its tests together.
- No tests were run. "No production caller" rests on text searches of the source.
