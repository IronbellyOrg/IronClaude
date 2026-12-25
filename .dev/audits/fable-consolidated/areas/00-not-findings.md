# Statements that are not findings

71 statements of the audits say that nothing was found, or are notes the audit itself marks as 'not a recommendation'. They are listed here once so that every statement of the three audits has a place; they belong to no work area and no issue.

## Audit 3: 'nothing found' lines of the file-to-file comparison

- **C-1156** · Pass 3, Group 02: Scripts · No CONSOLIDATE: no pair in this group is a live duplicate that should be merged. The `c-e2e-run.sh` copies are frozen records already replaced by one script.
- **C-1157** · Pass 3, Group 02: Scripts · Scripts with no caller in Makefile, CI, pre-commit, commands, skills or tests: `githubhttps.sh` and `cleanup.sh` (tracked), `swarm_env_readiness.sh` (docs only), `run_swarm_real_e2e.sh` (a docstring only), `ab_test_workflows.py` and `analyze_workflow_metrics.py` (tracked).
- **C-1159** · Pass 3, Group 02: Scripts · Shipped commands and skills that need a repo-root script the installer does not ship: `/sc:worktrees` (`src/superclaude/commands/worktrees.md:49,56`), `/sc:release-prep` (`release-prep.md:44`, `sc-release-prep-protocol/SKILL.md:25,58`), `release.sh:443`, `common.sh:235`, and `run-test.sh:187` for `docs/testing/release/e2e-install.sh`. Each one checks for the file and stops with a clear message, so this is a stated limit ("runs only inside an IronClaude checkout"), not a defect. None uses a `src/superclaude/...` path, so repo rule 3 is not broken.
- **C-1160** · Pass 3, Group 02: Scripts · No repo-rule violation found in the group's files.
- **C-1246** · Pass 3, Group 09: Installer modules, small CLI modules, configs and static data · CONSOLIDATE: none. MOVE: none. DELETE: none new (`src/superclaude/__version__.py` is already tracked as DELETE in Pass 1).
- **C-1255** · Pass 3, Group 10: Large CLI packages · Already tracked in Pass 1/2, not re-flagged: all of `cli/audit/` (40 rows), 13 `cli/pipeline/` rows, `observe/decision_adapter.py`, `review/decide/eval/canary.py`, `review/decide/pipeline/sensitivity.py`.
- **C-1256** · Pass 3, Group 10: Large CLI packages · DELETE: none. CONSOLIDATE (whole files): none. MOVE: none.
- **C-1330** · Pass 3, Group 07: Templates and examples · **DELETE**: none. Every candidate is pinned by an active test list (`tests/unit/test_cli_install.py:113, 199-202, 299-340`).
- **C-1331** · Pass 3, Group 07: Templates and examples · **MOVE**: none.
- **C-1342** · Pass 3, Group 13: Skills · **DELETE / CONSOLIDATE / MOVE**: none. No pair met the evidence bar; the one identical pair has live readers on both sides.
- **C-1343** · Pass 3, Group 13: Skills · `sc-init-lite-protocol/SKILL.md:59,79` `refs/README.md` is a file the skill creates under `.dev/superclaude/project-guidance/`.
- **C-1344** · Pass 3, Group 13: Skills · `sc-reflect-protocol/SKILL.md:1296` `evals/evals.json` describes an eval workspace layout under `.dev/`.
- **C-1345** · Pass 3, Group 13: Skills · `sc-recommend/SKILL.md:44` `refs/HOW-WE-WORK.md` is one step of an ordered fallback list and exists in the plugin copy.
- **C-1354** · Pass 3, Group 14: Agents and commands · MOVE: none.
- **C-1355** · Pass 3, Group 14: Agents and commands · DELETE: none. Every file has an active referrer or is loaded by name.
- **C-1405** · Pass 3, Group 08: Hooks · Already tracked in Pass 1/2, not re-flagged: `src/superclaude/hooks/README.md`, `src/superclaude/hooks/scripts/freshness-file-changed.sh`, `plugins/superclaude/hooks/scripts/freshness-file-changed.sh`, `plugins/superclaude/hooks/__init__.py`.
- **C-1406** · Pass 3, Group 08: Hooks · No DELETE, CONSOLIDATE or MOVE. The plugin copies cannot be deleted one by one: 7 are pinned by tests and the count `hook_scripts=15` is pinned at `plugin-drift.md:78`.
- **C-1451** · Pass 3, Group 04: Root `agents/`, `commands/`, `skills/` against `src/superclaude/` and `plugins/superclaude/` · **42 files already tracked in Pass 2 as FLAG, stale copy** (`pass2/index.tsv` lines 6-46 and 224). Not re-flagged. This report adds only the three-way numbers and the single retirement plan.
- **C-1452** · Pass 3, Group 04: Root `agents/`, `commands/`, `skills/` against `src/superclaude/` and `plugins/superclaude/` · CONSOLIDATE: none. The root copies hold nothing the source lacks, apart from three agents the project removed on purpose and two readme files whose instructions are false.
- **C-1453** · Pass 3, Group 04: Root `agents/`, `commands/`, `skills/` against `src/superclaude/` and `plugins/superclaude/` · DELETE: none. Zero-reference proof is not possible while the plugin loading convention stays open.
- **C-1454** · Pass 3, Group 04: Root `agents/`, `commands/`, `skills/` against `src/superclaude/` and `plugins/superclaude/` · MOVE: none.
- **C-1512** · Pass 3, Group 05: `docs/testing/` release records · No DELETE, CONSOLIDATE or MOVE. The copies are records kept by a written (if thin) policy; merging them would destroy what they record.
- **C-1513** · Pass 3, Group 05: `docs/testing/` release records · Already tracked in Pass 1/2, not re-flagged: stale counts and line numbers in the `master-51f0c9a1` and `v6.4.0` guides; `v5.0.0` guides D04, D10, D11, D13 describing removed commands; `v5.0.0/impact-validation/leandro.md` and `william.md` as misplaced task briefs; the banner request for `v5.0.0/README.md`; absolute worktree paths in the `audit.log` and report headers; the red `v6.4.1` transcript.
- **C-1530** · Pass 3, Group 06: Documentation outside `docs/testing/` · DELETE: none new. `docs/Templates/__init__.py` is already tracked in Pass 1.
- **C-1531** · Pass 3, Group 06: Documentation outside `docs/testing/` · Already tracked in Pass 1/2 and not re-flagged: `docs/agents/pm-agent-guide.md`; `docs/designs/prd-spec-flag.md`, `spec-panel-review-loop.md`, `surgical-remediation.md`; `docs/dev/migration-skill.md`; `docs/developer-guide/git-standards-protocols.md`; all 7 files of `docs/generated/`; both `docs/guides/RELEASE-GUIDE-*` files; `docs/mcp/mcp-optional-design.md`; the `docs/memory` data files and reflect notes; `docs/reference/pm-agent-autonomous-reflection.md`; `docs/releases/v6.3.0.md`; `docs/swarm/post-release-metrics.md`.
- **C-1589** · Pass 3, Group 12: Tests · **DELETE**: none. **CONSOLIDATE**: none (no pair of whole test files is close enough to merge).
- **C-1590** · Pass 3, Group 12: Tests · Unread fixture families: already tracked in Pass 1/2, not re-flagged. Family count from `pass1/classification.tsv`: 26 fixture or record files in 7 families (swarm golden contracts 3, pr_submit 5, sweep 7, audit 5 loose plus 3 in `project_with_providers`, run_ledger 1, issue_pipeline 1, review/grader_eval 8 records of which Pass 2 kept 7).

## Audit 1: wiring notes (the audit marks them 'not a recommendation')

- **C-0335** · `scripts/merged_pr_log.py` · [wiring] optional callable defaulting to None (line 626); tested at `tests/merged_pr_log/test_merged_pr_log.py:24`.
- **C-0336** · `scripts/worktree_cleanup.py` · [wiring] optional callables defaulting to None (lines 1779, 4265, 4793, 4795); used by `src/superclaude/commands/worktrees.md:56`.
- **C-0337** · `src/superclaude/cli/asks/relay.py` · [wiring] line 547 has `ready: Callable[[], bool] | None = None`; actively imported (commands.py:20); verify wiring
- **C-0338** · `src/superclaude/cli/audit/spot_check.py` · [wiring] `reclassify_fn` callable defaults to None (line 81); imported at artifact_emitter.py:15.
- **C-0339** · `src/superclaude/cli/audit/tool_orchestrator.py` · [wiring] `analyzer` callable alias defaults to None (line 160); imported at dead_code.py:17.
- **C-0340** · `src/superclaude/cli/engine/contract.py` · [wiring] callable check fields default to None (lines 38-41); imported at asks/module.py:50.
- **C-0341** · `src/superclaude/cli/engine/discover.py` · [wiring] `runner` and `report` callables default to None (lines 99-100); imported at workspace.py:32.
- **C-0342** · `src/superclaude/cli/engine/workspace.py` · [wiring] `find` and `log` callables default to None (lines 251-252); imported at engine/cli.py:45.
- **C-0343** · `src/superclaude/cli/eval/capabilities.py` · [wiring] optional function input defaults to None (line 281); imported at `eval/__init__.py:3`
- **C-0344** · `src/superclaude/cli/eval/claude_process.py` · [wiring] optional callback inputs default to None (lines 185-187); imported at `eval/__init__.py:9`
- **C-0345** · `src/superclaude/cli/eval/commands.py` · [wiring] optional check functions default to None (lines 136, 301, 431, 436); imported at `eval/__init__.py:13`
- **C-0346** · `src/superclaude/cli/eval/coverage.py` · [wiring] optional filter function defaults to None (line 272); imported at `eval/commands.py:62`
- **C-0347** · `src/superclaude/cli/eval/expect.py` · [wiring] optional check functions default to None (lines 303-305); imported at `eval/__init__.py:35`
- **C-0348** · `src/superclaude/cli/eval/runner.py` · [wiring] optional callbacks default to None (lines 192, 783); imported at `eval/commands.py:94`
- **C-0349** · `src/superclaude/cli/eval/signal_handler.py` · [wiring] optional signal callback defaults to None (line 170); imported at `eval/__init__.py:116`
- **C-0350** · `src/superclaude/cli/issue_pipeline/claim_status.py` · [wiring] Optional callable parameters default to None (lines 137-138); imported at `issue_pipeline/cli.py:26`.
- **C-0351** · `src/superclaude/cli/issue_pipeline/cli.py` · [wiring] Optional clock function defaults to None (line 774); command group loaded at `cli/main.py:592`.
- **C-0352** · `src/superclaude/cli/issue_watch/github.py` · [wiring] Optional failure handler defaults to None (line 878); imported at `issue_watch/cycle.py:27`.
- **C-0353** · `src/superclaude/cli/issue_watch/record.py` · [wiring] Optional map of migration functions defaults to None (line 494); imported at `issue_watch/cycle.py:27`.
- **C-0354** · `src/superclaude/cli/observe/commands.py` · [wiring] Several optional function fields default to None (lines 152-160); loaded at `cli/main.py:621`.
- **C-0355** · `src/superclaude/cli/pipeline/models.py` · [wiring] used (audit/wiring_gate.py:1022); optional output-repair callback at line 288 has no setter in `src/`
- **C-0356** · `src/superclaude/cli/pipeline/process.py` · [wiring] used in production (reflect/runner.py:31); optional spawn, signal and exit callbacks default to None
- **C-0357** · `src/superclaude/cli/reflect/ensemble.py` · [wiring] used (reflect/runner.py:36); optional transport and scoring functions default to None (lines 300, 302)
- **C-0358** · `src/superclaude/cli/review/manifest.py` · [wiring] Live, but `publish_files` takes optional `commit` callable defaulting to None; CLI (`manifest_cmd.py:260`) passes none.
- **C-0359** · `src/superclaude/cli/swarm/dispatch.py` · [wiring] Optional function `transport_for_slot` defaults to None (line 338); used by `reflect/ensemble.py:43`.
- **C-0360** · `src/superclaude/cli/swarm/lenses/_validate.py` · [wiring] Optional function `file_resolver` defaults to None (lines 543, 626); used by `swarm/commands.py:23`.
- **C-0361** · `src/superclaude/cli/swarm/preflight.py` · [wiring] Optional function `target_loader` defaults to None (line 1641); used by `reflect/ensemble.py:57`.
- **C-0362** · `src/superclaude/cli/swarm/recipes/__init__.py` · [wiring] `REGISTRY` lookup table of output-reshaping recipes (line 183); used by `lenses/_validate.py:14`.
- **C-0363** · `src/superclaude/cli/swarm/reduce.py` · [wiring] Lookup table `_MODE_DISPATCH` (line 268), optional `merge_callable` (line 555); used by `reflect/ensemble.py:58`.
- **C-0364** · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py` · [wiring] `Callable | None = None` at lines 128, 139; live driver (SKILL.md:15), verify wiring only.
- **C-0365** · `tests/asks/test_decision_authority.py` · [wiring] live pytest file (`pyproject.toml:103`); flagged only for module-level `BUILDERS` dictionaries at lines 303, 874.
- **C-0366** · `tests/audit/fixtures/broken_registry.py` · [wiring] Sample handler lookup tables; no code reading it found, since wiring tests write their own temporary files.
- **C-0367** · `tests/audit/fixtures/project_with_providers/handlers/__init__.py` · [wiring] In `handlers/`; part of the sample project analysed at `tests/audit/test_wiring_gate.py:341`.
- **C-0368** · `tests/audit/fixtures/project_with_providers/handlers/orphan_handler.py` · [wiring] In `handlers/`; deliberately unimported sample, needed by `tests/audit/test_wiring_gate.py:348`.
- **C-0369** · `tests/audit/fixtures/project_with_providers/handlers/used_handler.py` · [wiring] In `handlers/`; imported by `core/app.py:3` and checked at `tests/audit/test_wiring_gate.py:359`.
- **C-0370** · `tests/audit/fixtures/unwired_callable.py` · [wiring] Optional callback defaulting to None; only `consumer.py:3` imports it, no test reading it found.
- **C-0371** · `tests/audit/fixtures/valid_registry.py` · [wiring] Sample handler lookup table; no code reading it found.
- **C-0372** · `tests/cli/eval/test_eval_lifecycle.py` · [wiring] Test helper has `Callable | None = None` parameters (lines 236-237). Live pytest file; likely keep.
- **C-0373** · `tests/cli/eval/test_mcp_retry_once.py` · [wiring] live pytest test; test helper has optional callable defaulting to None (line 237).
- **C-0374** · `tests/cli/eval/test_pty_lifecycle.py` · [wiring] live pytest test; test helper has optional callable defaulting to None (line 308).
- **C-0375** · `tests/cli/eval/test_runner_class.py` · [wiring] live pytest test; test helper has optional callable defaulting to None (line 194).
- **C-0376** · `tests/cli/eval/test_signal_handling.py` · [wiring] live pytest test; test helper has optional callable defaulting to None (line 389).
- **C-0377** · `tests/issue_watch/conftest.py` · [wiring] Shared test fakes, in use; constructor takes optional callables defaulting to None (lines 274-280). No deletion case.
- **C-0378** · `tests/skills/api_error_coordinator_sim.py` · [wiring] `run` has `on_sweep` callable defaulting None (line 712); test helper imported by test_api_error_detection_run.py:22.
