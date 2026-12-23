# Wiring signal only (44 files)

Flagged because the code has an optional hook or a lookup table. This is a note for pass 2, not a
cleanup recommendation; almost all of these files are in use.

- `scripts/merged_pr_log.py` (batch 17): [wiring] optional callable defaulting to None (line 626); tested at `tests/merged_pr_log/test_merged_pr_log.py:24`.
- `scripts/worktree_cleanup.py` (batch 17): [wiring] optional callables defaulting to None (lines 1779, 4265, 4793, 4795); used by `src/superclaude/commands/worktrees.md:56`.
- `src/superclaude/cli/asks/relay.py` (batch 18): [wiring] line 547 has `ready: Callable[[], bool] | None = None`; actively imported (commands.py:20); verify wiring
- `src/superclaude/cli/audit/spot_check.py` (batch 19): [wiring] `reclassify_fn` callable defaults to None (line 81); imported at artifact_emitter.py:15.
- `src/superclaude/cli/audit/tool_orchestrator.py` (batch 19): [wiring] `analyzer` callable alias defaults to None (line 160); imported at dead_code.py:17.
- `src/superclaude/cli/engine/contract.py` (batch 19): [wiring] callable check fields default to None (lines 38-41); imported at asks/module.py:50.
- `src/superclaude/cli/engine/discover.py` (batch 19): [wiring] `runner` and `report` callables default to None (lines 99-100); imported at workspace.py:32.
- `src/superclaude/cli/engine/workspace.py` (batch 19): [wiring] `find` and `log` callables default to None (lines 251-252); imported at engine/cli.py:45.
- `src/superclaude/cli/eval/capabilities.py` (batch 20): [wiring] optional function input defaults to None (line 281); imported at `eval/__init__.py:3`
- `src/superclaude/cli/eval/claude_process.py` (batch 20): [wiring] optional callback inputs default to None (lines 185-187); imported at `eval/__init__.py:9`
- `src/superclaude/cli/eval/commands.py` (batch 20): [wiring] optional check functions default to None (lines 136, 301, 431, 436); imported at `eval/__init__.py:13`
- `src/superclaude/cli/eval/coverage.py` (batch 20): [wiring] optional filter function defaults to None (line 272); imported at `eval/commands.py:62`
- `src/superclaude/cli/eval/expect.py` (batch 20): [wiring] optional check functions default to None (lines 303-305); imported at `eval/__init__.py:35`
- `src/superclaude/cli/eval/runner.py` (batch 20): [wiring] optional callbacks default to None (lines 192, 783); imported at `eval/commands.py:94`
- `src/superclaude/cli/eval/signal_handler.py` (batch 20): [wiring] optional signal callback defaults to None (line 170); imported at `eval/__init__.py:116`
- `src/superclaude/cli/issue_pipeline/claim_status.py` (batch 21): [wiring] Optional callable parameters default to None (lines 137-138); imported at `issue_pipeline/cli.py:26`.
- `src/superclaude/cli/issue_pipeline/cli.py` (batch 21): [wiring] Optional clock function defaults to None (line 774); command group loaded at `cli/main.py:592`.
- `src/superclaude/cli/issue_watch/github.py` (batch 21): [wiring] Optional failure handler defaults to None (line 878); imported at `issue_watch/cycle.py:27`.
- `src/superclaude/cli/issue_watch/record.py` (batch 21): [wiring] Optional map of migration functions defaults to None (line 494); imported at `issue_watch/cycle.py:27`.
- `src/superclaude/cli/observe/commands.py` (batch 21): [wiring] Several optional function fields default to None (lines 152-160); loaded at `cli/main.py:621`.
- `src/superclaude/cli/pipeline/models.py` (batch 22): [wiring] used (audit/wiring_gate.py:1022); optional output-repair callback at line 288 has no setter in `src/`
- `src/superclaude/cli/pipeline/process.py` (batch 22): [wiring] used in production (reflect/runner.py:31); optional spawn, signal and exit callbacks default to None
- `src/superclaude/cli/reflect/ensemble.py` (batch 22): [wiring] used (reflect/runner.py:36); optional transport and scoring functions default to None (lines 300, 302)
- `src/superclaude/cli/review/manifest.py` (batch 23): [wiring] Live, but `publish_files` takes optional `commit` callable defaulting to None; CLI (`manifest_cmd.py:260`) passes none.
- `src/superclaude/cli/swarm/dispatch.py` (batch 24): [wiring] Optional function `transport_for_slot` defaults to None (line 338); used by `reflect/ensemble.py:43`.
- `src/superclaude/cli/swarm/lenses/_validate.py` (batch 24): [wiring] Optional function `file_resolver` defaults to None (lines 543, 626); used by `swarm/commands.py:23`.
- `src/superclaude/cli/swarm/preflight.py` (batch 24): [wiring] Optional function `target_loader` defaults to None (line 1641); used by `reflect/ensemble.py:57`.
- `src/superclaude/cli/swarm/recipes/__init__.py` (batch 24): [wiring] `REGISTRY` lookup table of output-reshaping recipes (line 183); used by `lenses/_validate.py:14`.
- `src/superclaude/cli/swarm/reduce.py` (batch 24): [wiring] Lookup table `_MODE_DISPATCH` (line 268), optional `merge_callable` (line 555); used by `reflect/ensemble.py:58`.
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py` (batch 26): [wiring] `Callable | None = None` at lines 128, 139; live driver (SKILL.md:15), verify wiring only.
- `tests/asks/test_decision_authority.py` (batch 27): [wiring] live pytest file (`pyproject.toml:103`); flagged only for module-level `BUILDERS` dictionaries at lines 303, 874.
- `tests/audit/fixtures/broken_registry.py` (batch 28): [wiring] Sample handler lookup tables; no code reading it found, since wiring tests write their own temporary files.
- `tests/audit/fixtures/project_with_providers/handlers/__init__.py` (batch 28): [wiring] In `handlers/`; part of the sample project analysed at `tests/audit/test_wiring_gate.py:341`.
- `tests/audit/fixtures/project_with_providers/handlers/orphan_handler.py` (batch 28): [wiring] In `handlers/`; deliberately unimported sample, needed by `tests/audit/test_wiring_gate.py:348`.
- `tests/audit/fixtures/project_with_providers/handlers/used_handler.py` (batch 28): [wiring] In `handlers/`; imported by `core/app.py:3` and checked at `tests/audit/test_wiring_gate.py:359`.
- `tests/audit/fixtures/unwired_callable.py` (batch 28): [wiring] Optional callback defaulting to None; only `consumer.py:3` imports it, no test reading it found.
- `tests/audit/fixtures/valid_registry.py` (batch 28): [wiring] Sample handler lookup table; no code reading it found.
- `tests/cli/eval/test_eval_lifecycle.py` (batch 30): [wiring] Test helper has `Callable | None = None` parameters (lines 236-237). Live pytest file; likely keep.
- `tests/cli/eval/test_mcp_retry_once.py` (batch 31): [wiring] live pytest test; test helper has optional callable defaulting to None (line 237).
- `tests/cli/eval/test_pty_lifecycle.py` (batch 31): [wiring] live pytest test; test helper has optional callable defaulting to None (line 308).
- `tests/cli/eval/test_runner_class.py` (batch 31): [wiring] live pytest test; test helper has optional callable defaulting to None (line 194).
- `tests/cli/eval/test_signal_handling.py` (batch 31): [wiring] live pytest test; test helper has optional callable defaulting to None (line 389).
- `tests/issue_watch/conftest.py` (batch 37): [wiring] Shared test fakes, in use; constructor takes optional callables defaulting to None (lines 274-280). No deletion case.
- `tests/skills/api_error_coordinator_sim.py` (batch 43): [wiring] `run` has `on_sweep` callable defaulting None (line 712); test helper imported by test_api_error_detection_run.py:22.
