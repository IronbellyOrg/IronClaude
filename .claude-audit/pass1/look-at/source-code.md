# Look at: source-code (27 files)

A person decides. Not a removal list.

- `src/superclaude/cli/audit/reachability.py` (batch 18): no import or test found; only mention is docs/memory/solutions_learned.jsonl:2; 37 .dev mentions, possibly unfinished feature
- `src/superclaude/cli/observe/decision_adapter.py` (batch 21): Future dashboard adapter; no production code imports it, only `tests/observe/test_decision_adapter.py:21`.
- `src/superclaude/cli/pipeline/combined_m2_pass.py` (batch 22): planning analysis step; no production caller, only package re-export and tests
- `src/superclaude/cli/pipeline/conflict_detector.py` (batch 22): writer/reader mismatch detector; reached only through analysis steps with no production caller
- `src/superclaude/cli/pipeline/conflict_review.py` (batch 22): file-overlap check; only package re-export (`__init__.py:25`) and tests use it
- `src/superclaude/cli/pipeline/contract_extractor.py` (batch 22): assumption extractor; reached only through analysis steps with no production caller
- `src/superclaude/cli/pipeline/dataflow_graph.py` (batch 22): data-flow graph builder; reached only through analysis steps with no production caller
- `src/superclaude/cli/pipeline/dataflow_pass.py` (batch 22): data-flow analysis step; only package re-export and tests use it
- `src/superclaude/cli/pipeline/deliverables.py` (batch 22): work-item splitter; used only by the uncalled analysis modules, package re-export and tests
- `src/superclaude/cli/pipeline/diagnostic_chain.py` (batch 22): failure analysis; only package re-export (`__init__.py:41`) and tests use it
- `src/superclaude/cli/pipeline/executor.py` (batch 22): step runner; no production caller found, only package re-export (`__init__.py:47`) and tests
- `src/superclaude/cli/pipeline/fmea_classifier.py` (batch 22): silent-failure classifier; used only by analysis steps with no production caller
- `src/superclaude/cli/pipeline/fmea_domains.py` (batch 22): edge-case input lister; used only by the uncalled failure analysis and tests
- `src/superclaude/cli/pipeline/fmea_promotion.py` (batch 22): turns failure findings into tests; used only by the uncalled analysis step
- `src/superclaude/cli/pipeline/gates.py` (batch 22): output checker; production importers are only the uncalled step runner and background checker
- `src/superclaude/cli/pipeline/guard_analyzer.py` (batch 22): conditional-logic detector; used only by analysis steps with no production caller
- `src/superclaude/cli/pipeline/guard_pass.py` (batch 22): conditional-logic analysis step; only package re-export and tests use it
- `src/superclaude/cli/pipeline/guard_resolution.py` (batch 22): conditional-logic follow-up; used only by the uncalled analysis step and tests
- `src/superclaude/cli/pipeline/invariant_pass.py` (batch 22): state-rule analysis step; used only by the uncalled combined step and re-export
- `src/superclaude/cli/pipeline/invariants.py` (batch 22): state-rule records; imported only by analysis modules with no production caller
- `src/superclaude/cli/pipeline/mutation_inventory.py` (batch 22): lists state writes; imported only by analysis modules with no production caller
- `src/superclaude/cli/pipeline/state_detector.py` (batch 22): finds state variables; imported only by analysis modules with no production caller
- `src/superclaude/cli/pipeline/trailing_gate.py` (batch 22): background output checks; used only by the uncalled step runner, package re-export and tests
- `src/superclaude/cli/pipeline/verification_emitter.py` (batch 22): creates check work items; used only by the uncalled analysis step and tests
- `src/superclaude/cli/prompt_policy.py` (batch 22): loads the shell-inspection policy text; only tests/cli/test_bash_inspection_policy.py:8 imports it
- `src/superclaude/hooks/scripts/freshness-file-changed.sh` (batch 02): installed (install_hooks.py:47) but deliberately never registered; kept for a planned v1.5 redesign. Still wanted?
- `src/superclaude/scripts/clean_command_names.py` (batch 25): plugin cleanup script; shipped and pinned (tests/unit/test_cli_install.py:165), but no run path found; identical plugin copy.
