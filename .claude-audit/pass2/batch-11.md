# Batch 11 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 11

## Shared evidence for the 15 `src/superclaude/cli/audit/` files

These searches were run once and apply to every audit-package profile below. They are cited as E1 to E5.

- **E1 (no production importer of the package).** Grep `cli\.audit\b|cli/audit\b|from \.audit|from \.\.audit|import audit\b` over `src/`, excluding `src/superclaude/cli/audit/`: 2 hits, both `from . import audit` in `src/superclaude/cli/issue_watch/cli.py:30` and `src/superclaude/cli/issue_watch/cycle.py:27`. That is the unrelated module `issue_watch/audit`. Hits on `superclaude.cli.audit`: 0.
- **E2 (no CLI command).** Grep `audit` in `src/superclaude/cli/main.py`: 0 matches. No `audit` Click group is registered.
- **E3 (no automation or packaging reference).** Grep `cli\.audit\b|cli/audit\b` over `scripts/**`, `plugins/**`, `.github/**`, `Makefile`, `pyproject.toml`, `.pre-commit-config.yaml`, `package.json`, `skills/**`, `agents/**`: 0 matches.
- **E4 (no dynamic loading).** Grep `importlib|__import__|pkgutil|import_module` in `src/superclaude/cli/audit/`: hits only in `dynamic_imports.py:8-34`, which are regex strings and comments, not loads. Grep of 15 public symbol names (`WIRING_GATE|run_wiring_analysis|ToolOrchestrator|spot_check_validate|ResumeController|ReachabilityAnalyzer|...`) over `src/` outside the package: 1 hit, prose in `src/superclaude/agents/audit-analyzer.md:132`.
- **E5 (docs mention only).** Grep `cli\.audit|cli/audit` in `docs/`: 16 hits in 4 files (`docs/generated/contributor-knowledge-base/cli-api-inventory.md:175`, `components-guide.md:48`, `docs/reference/complexity-consumer-inventory.md`, `docs/memory/solutions_learned.jsonl:2`). These are inventories, not callers.

Conclusion: the whole package `superclaude.cli.audit` is imported only by its own modules and by `tests/audit/`. No CLI command, entry point, skill script or hook reaches it. The 15 flags below are one decision about the package, not 15 separate ones.

## Profiles

### `src/superclaude/cli/audit/profiler.py`

| Field | Value |
|-------|-------|
| **What it does** | Sorts file paths into a domain (test, docs, infra, frontend, backend) and a risk level (high, medium, low) by matching path fragments. Deterministic, no file reads. |
| **Nature** | source code |
| **References** | Grep `(audit\.\|from \.\|import )profiler\b` over `src,tests,scripts,plugins`: `src/superclaude/cli/audit/auto_config.py:15`, `src/superclaude/cli/audit/dry_run.py:13` (calls `profile_repository` at `dry_run.py:66`), `tests/audit/test_profiler.py:5`, `tests/audit/test_auto_config.py:17`, `tests/audit/test_benchmark.py:28`. No importer outside the package (E1). |
| **CI/CD usage** | None directly (E3). Its tests run with the pytest suite. |
| **Superseded by / duplicates** | No superseding file found (Glob `src/superclaude/cli/audit/*.py`: no `_v2`, `_new` variant). |
| **Risk notes** | Removing it alone breaks `auto_config.py`, `dry_run.py` and 3 test files. Removing the whole package breaks only `tests/audit/`. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — used by two sibling modules, but the package has no production entry (E1, E2); a developer should decide for the package as a whole whether to wire it to a command or remove it with `tests/audit/`. Evidence that settles it: a planned `superclaude audit` command or a statement that the package is retired. |
| **Verification notes** | Read the full file (322 lines); grepped importers; checked `main.py` for a command (E2); checked automation (E3); checked dynamic loading (E4). |

### `src/superclaude/cli/audit/reachability.py`

| Field | Value |
|-------|-------|
| **What it does** | Reads a YAML "wiring manifest", parses Python files into a call graph and reports which declared target functions cannot be reached from declared entry points. Also defines a gate object and a report writer. |
| **Nature** | source code |
| **References** | None found. Grep `reachability\|ReachabilityAnalyzer\|REACHABILITY_GATE\|wiring_manifest` over `src,tests,scripts,plugins,docs`: every code hit is inside the file itself; the other hits are the unrelated `--reachability` flag of `superclaude reflect` and one inventory row (`docs/reference/complexity-consumer-inventory.md:763`). No test imports it (Glob `tests/audit/*.py`: no `test_reachability.py`). |
| **CI/CD usage** | None (E3). No test exercises it. |
| **Superseded by / duplicates** | No superseding file found. Partial overlap in purpose with `wiring_gate.py` (same package), which also checks wiring by AST. Not a copy. |
| **Risk notes** | Nothing imports it, so removal breaks nothing that runs. It imports `superclaude.cli.pipeline.models` at line 700 (`GateCriteria` at `pipeline/models.py:138`, `SemanticCheck` at `:81`, both exist), so it does load. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — 856 lines with zero importers and zero tests; not marked DELETE only because there is no successor file and no proof it is a leftover. Action: confirm with the owner that the "FR-4.2 wiring manifest" feature was dropped, then delete. Evidence that settles it: a wiring manifest YAML anywhere in the repo, or a plan that calls `run_reachability_gate`. |
| **Verification notes** | Read the full file; grepped 4 symbol names across 5 trees; globbed for a test file; confirmed the two imported pipeline classes exist; E1 to E4. |

### `src/superclaude/cli/audit/report_completeness.py`

| Field | Value |
|-------|-------|
| **What it does** | Checks that a report dictionary holds six required section keys and an assessment block for each large directory. |
| **Nature** | source code |
| **References** | `tests/audit/test_report_completeness.py:3`, `tests/audit/test_ac_validation.py:60`. No production or sibling importer (grep in References row of `profiler.py`, plus E1). |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal breaks 2 test files only. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — imported only by its own tests; no CLI command, entry point, skill script or hook reaches it (E1, E2). Decide with the package. |
| **Verification notes** | Read the full file (115 lines); grepped importers; E1 to E4. |

### `src/superclaude/cli/audit/report_depth.py`

| Field | Value |
|-------|-------|
| **What it does** | Renders a consolidated audit result at one of three lengths: summary, standard or detailed. |
| **Nature** | source code |
| **References** | `tests/audit/test_report_depth.py:10`, `tests/audit/test_ac_validation.py:370,376`, `tests/audit/test_benchmark.py:29`. No production or sibling importer. |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal breaks 3 test files only. Imports siblings `consolidation.py` and `dir_assessment.py`, both present. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — imported only by its own tests; no production path reaches it. Decide with the package. |
| **Verification notes** | Read the full file (193 lines); confirmed sibling imports exist by Glob; grepped importers; E1 to E4. |

### `src/superclaude/cli/audit/report_limitations.py`

| Field | Value |
|-------|-------|
| **What it does** | Holds a fixed list of four known weaknesses of the audit and renders them as a dictionary or a Markdown table. |
| **Nature** | source code |
| **References** | `tests/audit/test_report_limitations.py:5` only. |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | No superseding file found. `validation_output.py:22` holds a second, different limitations text (`METHODOLOGY_LIMITATIONS`); not a copy. |
| **Risk notes** | Removal breaks 1 test file. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — imported only by its own test; no production path reaches it. Decide with the package. |
| **Verification notes** | Read the full file (117 lines); grepped importers; E1 to E4. |

### `src/superclaude/cli/audit/resume.py`

| Field | Value |
|-------|-------|
| **What it does** | Works out where an interrupted audit run should continue, from a saved progress record, and merges old and new findings without duplicates. |
| **Nature** | source code |
| **References** | `tests/audit/test_resume.py:13`, `tests/audit/test_ac_validation.py:129`. No production or sibling importer. |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal breaks 2 test files. Depends on siblings `checkpoint.py` and `consolidation.py`, both present. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — imported only by its own tests; nothing ever resumes a run with it. Decide with the package. |
| **Verification notes** | Read the full file (153 lines); grepped `ResumeController` in `src/` outside the package (0, E4); E1 to E3. |

### `src/superclaude/cli/audit/scanner_schema.py`

| Field | Value |
|-------|-------|
| **What it does** | Defines the required fields of a scanner result record in two versions and checks a dictionary against them. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/audit/profile_generator.py:28` (calls `validate_phase2` at `:309`), `tests/audit/test_scanner_schema.py:8`, `tests/audit/test_profile_generator.py:11`, `tests/audit/test_ac_validation.py:391,404`. |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | No superseding file found. Internal repetition: `validate_phase1` (lines 97-115) and `validate_phase2` (lines 132-151) repeat the same loop. |
| **Risk notes** | Removing it alone breaks `profile_generator.py` and 3 test files. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — used by one sibling, but that sibling is also unreached by production (E1). Decide with the package. |
| **Verification notes** | Read the full file (174 lines); grepped importers and the call site; E1 to E4. |

### `src/superclaude/cli/audit/spot_check.py`

| Field | Value |
|-------|-------|
| **What it does** | Takes a 10% sample of consolidated findings, spread across tiers, classifies each again and reports how often the second answer matches the first. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/audit/artifact_emitter.py:15`, `src/superclaude/cli/audit/validation_output.py:11` (both import only the result type `SpotCheckResult`), `tests/audit/test_spot_check.py:13`, `tests/audit/test_ac_validation.py:250`, `tests/audit/test_artifact_emitter.py:12`, `tests/audit/test_validation_output.py:3`. |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | Overlaps `validation.py` in the same folder: `_stratified_sample` (lines 47-76) is the same algorithm as `validation.stratified_sample` (`validation.py:42-86`), and the comparison loops match (`spot_check.py:109-136` against `validation.py:115-138`). Differences: input type, per-tier rates, default seed. Neither supersedes the other by name. |
| **Risk notes** | Removing it alone breaks 2 siblings and 4 test files. |
| **Recommendation** | FLAG — UNWIRED_DECLARATION — the function `spot_check_validate` is called only from tests, so the injectable re-classifier never receives a value in production; in addition the file duplicates `validation.py`. Action: with the package decision, keep one of the two samplers. |
| **Verification notes** | Read the full file (155 lines); grepped `spot_check_validate\(` and `reclassify_fn` over `src,tests,scripts`; compared line by line with `validation.py`; E1 to E4. |
| **Wiring path** | Declaration: `spot_check_validate(reclassify_fn: Callable[[str], ClassificationResult] \| None = None)` at `src/superclaude/cli/audit/spot_check.py:81` → Registration: MISSING in production; tests only at `tests/audit/test_spot_check.py:125` and `:143` → Invocation: `src/superclaude/cli/audit/spot_check.py:114` (falls back to `classify_finding` at `:118` when None). Callers of `spot_check_validate` itself: tests only (`tests/audit/test_spot_check.py:97`, `tests/audit/test_ac_validation.py:258`). |

### `src/superclaude/cli/audit/tiered_keep.py`

| Field | Value |
|-------|-------|
| **What it does** | Requires more reference evidence before a file may be kept when the file is riskier: 1, 2 or 3 references for low, medium or high risk. |
| **Nature** | source code |
| **References** | `tests/audit/test_tiered_keep.py:11` only. Grep `tiered_keep` in `src/` outside the package: 0 (E4). |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal breaks 1 test file. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — imported only by its own test; no production path reaches it. Decide with the package. |
| **Verification notes** | Read the full file (149 lines); grepped importers; E1 to E4. |

### `src/superclaude/cli/audit/tool_orchestrator.py`

| Field | Value |
|-------|-------|
| **What it does** | Runs a per-file static analyzer and remembers results by content hash so an unchanged file is not analyzed twice. Also accepts add-on functions that enrich a result. |
| **Nature** | source code |
| **References** | Siblings: `dead_code.py:17`, `dependency_graph.py:24`, `duplication.py:17`, `profile_generator.py:29` (constructs `ToolOrchestrator()` at `:226`), `wiring_analyzer.py:29`. Tests: `tests/audit/test_tool_orchestrator.py:5`, `test_benchmark.py:30`, `test_concurrent_isolation.py:25`, `test_dead_code.py:11`, `test_dependency_graph.py:11`, `test_duplication.py:9`, `test_wiring_analyzer.py:13`. |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | No superseding file found. Dead branch inside: line 124 repeats the condition of line 121 (`stripped.startswith("import ")`), so the "JS/TS imports" branch can never run. |
| **Risk notes** | Most-imported module of the package: removing it alone breaks 5 siblings and 7 test files. |
| **Recommendation** | FLAG — UNWIRED_DECLARATION — the custom analyzer slot and the add-on list are filled only by tests; the one in-package constructor (`profile_generator.py:226`) passes nothing, so the AST analyzer written for this slot (`wiring_analyzer.py`) is never used. Action: with the package decision, either pass `ast_analyze_file` at `profile_generator.py:226` or drop the slot. Also remove the unreachable branch at line 124. |
| **Verification notes** | Read the full file (223 lines); grepped `ToolOrchestrator\(`, `analyzer=`, `register_plugin\(` over `src,tests,scripts`; E1 to E4. |
| **Wiring path** | Declaration: `ToolOrchestrator.__init__(analyzer: AnalysisTool \| None = None)` at `src/superclaude/cli/audit/tool_orchestrator.py:160` (alias at `:105`) → Registration: MISSING in production (`profile_generator.py:226` calls `ToolOrchestrator()` with no argument); tests only at `tests/audit/test_tool_orchestrator.py:157` → Invocation: `tool_orchestrator.py:200`. Second slot: Declaration `register_plugin` at `:167` → Registration: MISSING in production; tests only at `tests/audit/test_wiring_analyzer.py:128` → Invocation: `tool_orchestrator.py:203`. |

### `src/superclaude/cli/audit/validation.py`

| Field | Value |
|-------|-------|
| **What it does** | Takes a 10% sample of classification results, spread across tiers, runs the classifier again and reports the share of matching answers. |
| **Nature** | source code |
| **References** | `tests/audit/test_validation.py:9`, `tests/audit/test_ac_validation.py:236`. No sibling or production importer. (The `from .validation import` hits in `src/superclaude/pr_submit/contract_setup/` are a different module.) |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | Duplicates `spot_check.py`: same sampling algorithm and same comparison loop (line ranges in the `spot_check.py` profile). `spot_check.py` is the one its siblings use (`artifact_emitter.py:15`, `validation_output.py:11`), so this file is the weaker copy. |
| **Risk notes** | Removal breaks 2 test files. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only module that repeats `spot_check.py`; if the package stays, fold it into `spot_check.py` (Pass 3 consolidation candidate). Evidence that settles it: a caller that needs the `ClassificationResult`-list input and cannot use a `ConsolidationReport`. |
| **Verification notes** | Read the full file (151 lines); compared with `spot_check.py`; grepped `validate_consistency\(` (tests only, `tests/audit/test_validation.py:72-92`); E1 to E4. |

### `src/superclaude/cli/audit/validation_output.py`

| Field | Value |
|-------|-------|
| **What it does** | Formats a spot-check result as a dictionary or as text, always calling the number a "consistency rate" and adding two fixed caution paragraphs. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/audit/artifact_emitter.py:16` (uses the two caution constants at `:113-114`), `tests/audit/test_validation_output.py:4`. The two formatter functions (`format_validation_report`, `render_validation_text`) have no caller outside the test (grep over `src/superclaude/cli/audit`: definitions only). |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it alone breaks `artifact_emitter.py` and 1 test file. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — one sibling uses two constants; the two functions are tests-only; the package has no production entry. Decide with the package. |
| **Verification notes** | Read the full file (116 lines); grepped the four exported names in the package; E1 to E4. |

### `src/superclaude/cli/audit/wiring_analyzer.py`

| Field | Value |
|-------|-------|
| **What it does** | An AST-based (syntax-tree) file analyzer meant to replace the simple line scanner of `tool_orchestrator.py`, plus an add-on that adds cross-file references to a result. |
| **Nature** | source code |
| **References** | `tests/audit/test_wiring_analyzer.py:14` only. Grep `ast_analyze_file\|ast_references_plugin` over `src,tests,scripts`: definitions and docstring in the file itself, plus the test. |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | No superseding file found. Its `_extract_imports` repeats the idea of `wiring_gate._extract_imports` (`wiring_gate.py:384`); not compared line by line. |
| **Risk notes** | Removal breaks 1 test file. |
| **Recommendation** | FLAG — ORPHAN_PROVIDER — it exports two functions built for a slot in `tool_orchestrator.py`, and no code other than its own test passes them in (see the `tool_orchestrator.py` wiring path). Decide with the package. |
| **Verification notes** | Read the full file (236 lines); grepped both exported names; checked the registration site `profile_generator.py:226`; E1 to E4. |

### `src/superclaude/cli/audit/wiring_config.py`

| Field | Value |
|-------|-------|
| **What it does** | Holds the settings of the wiring check (which folders count as providers, which names count as registries, strictness mode) and loads a YAML list of findings to ignore. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/audit/wiring_gate.py:29`, `tests/audit/test_wiring_gate.py:17`, `tests/audit/test_eval_wiring_multifile.py:18`, `tests/audit/test_wiring_integration.py:21`, `tests/audit/test_wiring_analyzer.py:208,238,262,280`. |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it alone breaks `wiring_gate.py` and 4 test files. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — used by one sibling (`wiring_gate.py`), which itself is tests-only. Decide with the package. |
| **Verification notes** | Read the full file (147 lines); grepped `WiringConfig` in `src/` outside the package (0, E4); E1 to E3. |

### `src/superclaude/cli/audit/wiring_gate.py`

| Field | Value |
|-------|-------|
| **What it does** | Scans Python files for three wiring faults (an optional callable nobody passes, a provider file nobody imports, a registry entry that points nowhere), writes a report and defines a pass or fail gate for it. |
| **Nature** | source code |
| **References** | Tests only: `tests/audit/test_wiring_gate.py:23,670,951`, `tests/audit/test_eval_wiring_multifile.py:19`, `tests/audit/test_wiring_integration.py:22`, `tests/audit/test_wiring_analyzer.py:209,239,263,281`. Grep `WIRING_GATE\|run_wiring_analysis\|wiring_gate` over `src/` outside the package: 1 hit, prose at `src/superclaude/agents/audit-analyzer.md:132`. Over `scripts,plugins,.github,docs`: 0 code hits. |
| **CI/CD usage** | None directly (E3). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal breaks 4 test files. The agent file `audit-analyzer.md:132` tells an agent to cross-check against `run_wiring_analysis()` output "if available"; no command produces that output, so the instruction can never apply. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only gate with a false statement in its own header: line 13 says "This module has zero imports from pipeline/*", and line 1022 is `from superclaude.cli.pipeline.models import GateCriteria, SemanticCheck`. Action: with the package decision, correct or remove line 13, and either expose the gate through a command or drop the sentence at `audit-analyzer.md:132`. |
| **Verification notes** | Read lines 1-110 and the outline of all top-level definitions (grep `^(def \|class \|[A-Z_]+ = \|from \|import )`); did not read lines 111-1120 in full. Confirmed line 13 against line 1022; grepped 3 symbol names across 6 trees; E1 to E4. |

### `src/superclaude/cli/engine/contract.py`

| Field | Value |
|-------|-------|
| **What it does** | Defines the shapes a sweep-engine module must have: its description, what it receives for one run, what it returns, and the list of commands it is allowed to run. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/engine/registry.py:11`, `schedule.py:16`, `worker.py:40`, `workspace.py:31`; `Allowlist(` is built at `src/superclaude/cli/asks/module.py:442`, `src/superclaude/cli/coord_watch/module.py:151`, `src/superclaude/cli/sweep/module.py:423`. The engine is a live command: `src/superclaude/cli/main.py:612-614`. |
| **CI/CD usage** | Not named in `Makefile` or `.github/workflows/*.yml` (grep `eval\|engine\|audit`: no line names this module). Its tests (`tests/engine/`) run with the pytest suite. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Core type file of the engine: removal breaks the `superclaude engine` command and the three modules above. |
| **Recommendation** | KEEP — VERIFIED OK — imported by four engine files and three live modules. One thing for a developer to know: the three checker fields are stored but never called by production code (see Wiring path). |
| **Verification notes** | Read the full file (105 lines); grepped `Allowlist\(`, `check_(orca\|git\|gh)=`, `\.check_(orca\|git\|gh)\b` and `\.allowlist\b` over `src` and `tests`; confirmed the command registration in `main.py`. |
| **Wiring path** | Declaration: `Allowlist.check_orca`, `.check_git`, `.check_gh` as `Callable[..., Any] \| None = None` at `src/superclaude/cli/engine/contract.py:38,39,41` → Registration: `src/superclaude/cli/asks/module.py:445-446`, `src/superclaude/cli/coord_watch/module.py:154-155`, `src/superclaude/cli/sweep/module.py:428` → Invocation through the stored field: MISSING in production (grep `\.check_(orca\|git\|gh)\b` and `\.allowlist\b` over `src/superclaude`: 0 attribute reads). Tests call the stored fields (`tests/engine/test_allowlist_asks.py:79-94`, `tests/engine/test_allowlist_watch.py:49-55`, `tests/engine/test_allowlist_gh.py:122`). Production enforces the same rules by calling the checker functions directly, for example `check_gh(argv)` at `src/superclaude/cli/sweep/probes.py:526`. So the field is a tested declaration of the policy, not the enforcement point. |

### `src/superclaude/cli/engine/discover.py`

| Field | Value |
|-------|-------|
| **What it does** | Lists the ready git checkouts of a workspace folder, from a folder scan and from the repos Orca reports, minus the ones named in an exclude file. Reads only. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/engine/workspace.py:32` (called at `:267`), `src/superclaude/cli/engine/cli.py:229` (called at `:234`), `tests/engine/test_discover.py:67` and following, `tests/engine/test_workspace.py:322`. |
| **CI/CD usage** | Not named in `Makefile` or workflows. Tests run with the pytest suite. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal breaks `superclaude engine tick --workspace` and the discovery listing in `engine/cli.py`. |
| **Recommendation** | KEEP — VERIFIED OK — two production callers and a complete wiring path; the unused parameter Pass 1 flagged is deliberate and documented in the code. |
| **Verification notes** | Read the full file (212 lines); grepped `discover\(`, `folder_checkouts\(`, `orca_repos\(` over `src,tests`; checked the docstring at lines 104-106 against the body. |
| **Wiring path** | Declaration: `folder_checkouts(runner: Callable[[list[str]], tuple[int, str]] \| None = None)` at `src/superclaude/cli/engine/discover.py:99` → Registration: `discover.py:211` passes `runner` to every entry of `SOURCES` (`:165`); the value comes from `discover(runner=...)` at `:193`, given by `engine/workspace.py:268` and `engine/cli.py:234` → Invocation inside `folder_checkouts`: MISSING by design (docstring `:105-106`: "The runner and report arguments are the common shape of a source and are not used here"); the same runner is called in the sibling source `orca_repos` at `discover.py:134`. |

### `src/superclaude/cli/engine/workspace.py`

| Field | Value |
|-------|-------|
| **What it does** | Runs one engine tick for each ready project of a workspace, least recently scanned first, inside the time budget of one scheduled run. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/engine/cli.py:46` (called at `:49`), `src/superclaude/cli/engine/cli.py:230` (`_isolated_orca`), `tests/engine/test_workspace.py:141,166,530`. |
| **CI/CD usage** | Not named in `Makefile` or workflows. Tests run with the pytest suite. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal breaks `superclaude engine tick --workspace`. |
| **Recommendation** | KEEP — VERIFIED OK — live caller and both optional callables have a default, a test registration and a call site. |
| **Verification notes** | Read the full file (330 lines); grepped `run_workspace\(`, `find=`, `log=` over `src,tests`; read `engine/cli.py:36-65`. |
| **Wiring path** | `find`: Declaration `run_workspace(find: Callable[..., list[Path]] \| None = None)` at `src/superclaude/cli/engine/workspace.py:251` → Registration: production passes none (`engine/cli.py:49-55`) and the default is built at `workspace.py:266-270`; tests pass one at `tests/engine/test_workspace.py:236` → Invocation `workspace.py:272`. `log`: Declaration `workspace.py:252` → Registration: default `_stderr` at `:262`; tests at `tests/engine/test_workspace.py:591` → Invocation `workspace.py:222` (through `_note_discovery`, called at `:278`) and `:321`. |

### `src/superclaude/cli/eval/capabilities.py`

| Field | Value |
|-------|-------|
| **What it does** | Describes the tools the eval harness needs (for example `claude`, `jq`, `git`, MCP servers), checks whether each is present and builds a report with hard failures and soft skips. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/eval/__init__.py:3`, `src/superclaude/cli/eval/commands.py:50` (built at `:468` and `:1854`), plus 6 test files under `tests/cli/eval/` (for example `test_capability_gates.py`). The harness is a live command: `src/superclaude/cli/main.py:568-570`. |
| **CI/CD usage** | Not named in `Makefile` or workflows. Tests run with the pytest suite. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal breaks `superclaude eval doctor` and `superclaude eval run`. |
| **Recommendation** | KEEP — VERIFIED OK — the optional probe is a documented test hook (comment at lines 287-289) with a default and a call site. Stale wording to note: the docstrings at lines 270-274 and 330-340 still say the real MCP handshake check "must resolve before ... M2"; the check is still "binary on PATH". |
| **Verification notes** | Read lines 262-356; grepped `mcp_probe` over `src` and `mcp_probe=` over `tests`; grepped `CapabilityGates\(` in `src`. Lines 1-261 and 357-end not read in full. |
| **Wiring path** | Declaration: `CapabilityGates.__init__(mcp_probe: Optional[Callable[[str], ProbeResult]] = None)` at `src/superclaude/cli/eval/capabilities.py:281` → Registration: production passes none (`eval/commands.py:468`, `:1854`); tests at `tests/cli/eval/test_capability_gates.py:162,195`, `test_capability_classifications.py:213`, `test_no_mcp_skip.py:158` → Invocation `capabilities.py:344` (falls back to `shutil.which` at `:345`). |

### `src/superclaude/cli/eval/claude_process.py`

| Field | Value |
|-------|-------|
| **What it does** | A wrapper (`ClaudeProcessAdapter`) meant to start the real `claude` program for one eval with its own home folder and working folder, reusing the pipeline's process manager. |
| **Nature** | source code |
| **References** | Import: `src/superclaude/cli/eval/__init__.py:9` (re-export only). Construction: grep `ClaudeProcessAdapter\(` over `src,tests`: 11 hits, all in `tests/cli/eval/test_claude_process_adapter.py`; 0 in `src`. Named in the lint message at `pyproject.toml:214-216` and in comments at `eval/commands.py:1366,1395,1885`. |
| **CI/CD usage** | Not named in `Makefile` or workflows. Its test runs with the pytest suite. |
| **Superseded by / duplicates** | No superseding file found. The live runs use `superclaude.cli.pipeline.process.ClaudeProcess` directly (for example `src/superclaude/cli/reflect/runner.py:645`), not this wrapper. |
| **Risk notes** | Removal breaks the re-export at `eval/__init__.py:9`, one test file and the wording of the lint message in `pyproject.toml`. No command stops working, because no command builds the adapter. |
| **Recommendation** | FLAG — UNWIRED_DECLARATION — production never constructs the adapter: `eval/commands.py:1392-1411` returns a do-nothing executor and its comment says the adapter "lands in M5 / M6". The three hook parameters have no caller at all, test or production. Action: either build the real executor from this adapter in `_resolve_executor_factory`, or record it as planned and not built. Also correct the stale pointer at lines 72-73 ("lines 24-150 of cli/pipeline/process.py"): the class starts at `pipeline/process.py:72` and runs past line 304. |
| **Verification notes** | Read lines 1-215; grepped `ClaudeProcessAdapter\(`, `on_spawn=`, `on_signal=`, `on_exit=` over `src` and `tests`; confirmed the lint rule the docstring cites exists (`pyproject.toml:213-216`); checked `pipeline/process.py` definitions. Lines 216-end read only around 294-306. |
| **Wiring path** | Declaration: `ClaudeProcessAdapter.__init__(on_spawn, on_signal, on_exit: Callable ... \| None = None)` at `src/superclaude/cli/eval/claude_process.py:185-187` → Registration: MISSING (grep `on_spawn=\|on_signal=\|on_exit=` over `src/superclaude/cli/eval` and `tests/cli`: the only adapter-related hits are the pass-through itself at `claude_process.py:304-306`) → Invocation: forwarded at `claude_process.py:304-306` to `ClaudeProcess`, which calls them at `src/superclaude/cli/pipeline/process.py:234`, `:300`, `:315`, `:348`. |

### `src/superclaude/cli/eval/commands.py`

| Field | Value |
|-------|-------|
| **What it does** | The `superclaude eval` commands: `doctor` (checks the machine is ready) and `run` (loads a suite and runs each eval), with reporting and exit codes. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/main.py:568` (registered at `:570`), tests under `tests/cli/eval/` (for example `test_doctor.py`, `test_doctor_version.py`). |
| **CI/CD usage** | Not named in `Makefile` or workflows. Tests run with the pytest suite. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal removes the `superclaude eval` command. |
| **Recommendation** | FLAG — STALE — the file must stay, but three statements in it are wrong or describe unbuilt parts. (1) The header (lines 19-21) says `--check-coverage` is "a deferred marker; the actual FR-G5 coverage gate lands in M4"; the gate is called at line 884 and again at line 1834. (2) The header (lines 13-16) and `_check_ptytest_vendored` (lines 375-389) check for `src/superclaude/cli/eval/pty/__init__.py`, which is absent (Glob `src/superclaude/cli/eval/pty/**`: only `CHECKLIST.md` and `PROVENANCE.md`), so the `vendored.ptytest` row is a soft skip on every install. (3) `eval run` uses a do-nothing executor (lines 1363-1411) and passes an empty list of checks (`expect_callables=()` at line 1478), so a spec that is not skipped returns PASS without starting `claude` and without checking anything; the code warns about this at lines 1891-1895. Action: fix the header text, and have the owner decide whether the real executor and the check resolver get built. |
| **Verification notes** | Read lines 1-112, 858-893, 1355-1485, 1826-1895; grepped `pty`, `check.coverage\|deferred`, `probe\(\)\|probe = ` in the file; globbed the `pty/` folder. The rest of the file (about 1,900 lines) was not read in full. |
| **Wiring path** | `_check_claude_version(probe=None)`: Declaration `src/superclaude/cli/eval/commands.py:136` → Registration `:471` (from `build_doctor_report`), tests at `tests/cli/eval/test_doctor.py:81` → Invocation `:156` (default set at `:150`). `_check_free_ram_for_parallel(probe=None)`: Declaration `:301` → Registration `:477`, tests at `tests/cli/eval/test_doctor.py:482` → Invocation `:331` (default at `:328`). `build_doctor_report(claude_version_probe=None, free_ram_probe=None)`: Declaration `:431`, `:436` → Registration: production passes none (`:865-868`); tests at `tests/cli/eval/test_doctor.py:249`, `:573` → Invocation: forwarded at `:471` and `:477`. All four chains are complete; the production value is always the default. |

### `src/superclaude/cli/eval/coverage.py`

| Field | Value |
|-------|-------|
| **What it does** | Checks that every hook matcher (a tool-name pattern in the Claude settings file) is exercised by at least one eval of the suite, and fails the run when one is not. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/eval/commands.py:62` (called at `:884` and `:1834`), `tests/cli/eval/test_coverage_gate.py`, `tests/cli/eval/test_coverage_gate_integration.py`. |
| **CI/CD usage** | Not named in `Makefile` or workflows. Tests run with the pytest suite. |
| **Superseded by / duplicates** | No superseding file found. Same file name as `src/superclaude/cli/audit/coverage.py`, a different module with a different purpose. |
| **Risk notes** | Removal breaks `eval doctor --check-coverage` and the gate that runs before `eval run`. |
| **Recommendation** | KEEP — VERIFIED OK — two production call sites. The optional filter is never given a value by anyone, so the default always applies; that is an unused extension point, not a fault. |
| **Verification notes** | Grepped `matcher_filter` over `src/superclaude` and `matcher_filter=` over `src` and `tests`; read the call sites `commands.py:884-888` and `:1834-1838`. Did not read `coverage.py` in full (only the lines the greps returned: 19, 71, 131, 193, 267-272, 289-300, 322). |
| **Wiring path** | Declaration: `coverage_gate(matcher_filter: Optional[Callable[[str], bool]] = None)` at `src/superclaude/cli/eval/coverage.py:272` → Registration: MISSING everywhere (grep `matcher_filter=` over `src/superclaude/cli/eval`, `tests/eval`, `tests/cli`: 0); the default `default_matcher_filter` (`:193`) is assigned at `:300` → Invocation `coverage.py:322`. |

### `src/superclaude/cli/eval/expect.py`

| Field | Value |
|-------|-------|
| **What it does** | The check functions an eval can apply to a finished run: exit code, output text, files, settings, duration and rows of a JSON-lines log. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/eval/__init__.py:35`; 7 test files `tests/cli/eval/test_expect_*.py` (for example `test_expect_jsonl.py`, 21 `Expect.` calls). Grep `Expect\.[a-z_]+\(` in `src` outside the file's own docstrings: 1 hit, a docstring at `eval/models.py:599`. |
| **CI/CD usage** | Not named in `Makefile` or workflows. Tests run with the pytest suite. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal breaks the package export and 7 test files. No `superclaude eval run` behaviour changes today, because the run passes no checks (`eval/commands.py:1478`). |
| **Recommendation** | KEEP — VERIFIED OK — the file is sound and well tested. The gap is on the caller side and is reported under `commands.py`: the suite files declare `jsonl` checks (for example `src/superclaude/cli/eval/suites/freshness_blocks_unread_edit.yaml:57`), but nothing turns them into these functions yet (`commands.py:1437-1440`). |
| **Verification notes** | Read lines 296-385; grepped `assert_each\|assert_any` over `src/superclaude` and the keyword forms over `tests`; grepped `Expect\.` call sites in `src` and `tests`. The rest of the file was not read. |
| **Wiring path** | Declaration: `Expect.jsonl(filter, assert_each, assert_any: Optional[Callable[[Mapping[str, Any]], bool]] = None)` at `src/superclaude/cli/eval/expect.py:303-305` → Registration: MISSING in production (no `Expect.jsonl(` call in `src`); tests at `tests/cli/eval/test_expect_jsonl.py:272` (filter), `:303` (assert_each), `:338` (assert_any), `tests/cli/eval/test_expect_primitives.py:205` → Invocation `expect.py:363` (filter), `:385` (assert_each), `:403` (assert_any). |

### `src/superclaude/cli/eval/pty/CHECKLIST.md`

| Field | Value |
|-------|-------|
| **What it does** | A five-step procedure for a quarterly check that a copied third-party library (`ptytest`) in this folder still matches the pinned upstream version, with a table of target dates. |
| **Nature** | doc |
| **References** | `src/superclaude/cli/eval/pty/PROVENANCE.md:49` and `:85`. Grep `pty/CHECKLIST\|CHECKLIST\.md` over `src,tests,scripts,docs,plugins,.github`: no other referrer. |
| **CI/CD usage** | None. The file itself says (lines 115-120) that it is a procedure, not automation. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it leaves two dangling pointers in `PROVENANCE.md`. Keeping it as is tells a reader that a quarterly licence and security review is happening when it is not. |
| **Recommendation** | FLAG — STALE — this document describes things that do not exist. Claims checked: (1) "the vendored `ptytest` fork under `src/superclaude/cli/eval/pty/`" (line 10): FALSE, the folder holds only this file and `PROVENANCE.md`, and `PROVENANCE.md:24-27,40` still reads "TBD" for vendoring date, commit and changes. (2) `src/superclaude/cli/eval/pty/LICENSE` (line 84): FALSE, absent. (3) `tests/cli/eval/test_pty_vendor.py` (line 42): FALSE, absent (Glob `tests/cli/eval/test_pty*.py` returns `test_pty_driver.py`, `test_pty_lifecycle.py`, `test_pty_stream.py`). (4) Top-level `NOTICE` exists (line 89): TRUE, and `NOTICE:12-28` repeats the false claim that the fork and its LICENSE are in this folder. (5) Target dates 2026-08-20 and 2026-11-18 (lines 28-29): both passed with status still "Scheduled"; the review log at `PROVENANCE.md:75` holds only the 2026-05-20 row. Action: the owner decides between landing the copied library (then the checklist becomes true) and retiring `CHECKLIST.md`, `PROVENANCE.md`, the `NOTICE` entry and the `vendored.ptytest` doctor row together. Evidence that settles it: whether `pty_driver.py` is meant to use the copied library or the installed `pexpect` (`pyproject.toml:41`). |
| **Verification notes** | Read the full file (120 lines) and `PROVENANCE.md` (85 lines) and `NOTICE` (59 lines); globbed the `pty/` folder, the three test names and the LICENSE; grepped referrers. Not checked: what `src/superclaude/cli/eval/pty_driver.py` imports, and the bare name `phase-2-tasklist.md` (line 120). |

### `src/superclaude/cli/eval/runner.py`

| Field | Value |
|-------|-------|
| **What it does** | Runs one eval from start to finish: prepares the isolated home folder, starts and observes the run through an executor, applies the checks, cleans up and returns the outcome. Also holds the class that adds timeout, cancellation and one retry. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/eval/commands.py:94` (`EvalRunner(` built at `:1469`), `src/superclaude/cli/eval/__init__.py`, tests such as `tests/cli/eval/test_runner_class.py`, `test_eval_lifecycle.py`, `test_mcp_retry_once.py`. |
| **CI/CD usage** | Not named in `Makefile` or workflows. Tests run with the pytest suite. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal breaks `superclaude eval run`. |
| **Recommendation** | KEEP — VERIFIED OK — live caller; one callable is fully wired and the other is a test-registered option whose branch cannot run in production today. A developer should know: the comment at lines 819-823 says production callers "SHOULD wire a factory", and production passes neither a factory nor a retry policy (`commands.py:1469-1482`), so the retry-once feature is off in the real command. |
| **Verification notes** | Read lines 806-880; grepped `on_teardown_error\|home_factory` over `src/superclaude`, `home_factory=` over `tests`, `retry_policy=\|RetryOncePolicy\(` over `src/superclaude/cli/eval` (0 hits); read the constructor call at `commands.py:1469-1482`. The rest of the file was not read in full. |
| **Wiring path** | `on_teardown_error`: Declaration `run_eval(on_teardown_error: Optional[Callable[[BaseException], None]] = None)` at `src/superclaude/cli/eval/runner.py:192` → Registration `runner.py:950` (an inner function defined at `:933`) → Invocation `runner.py:498` (inside `_safe_teardown`, reached from `:236-364`). `home_factory`: Declaration `EvalRunner.__init__(home_factory: Optional[Callable[[], HomeIsolation]] = None)` at `runner.py:783` → Registration: MISSING in production (`commands.py:1469-1482`); tests at `tests/cli/eval/test_mcp_retry_once.py:251,481,515,545` → Invocation `runner.py:874`, guarded by `retry_policy` at `:870`, which production also never passes. |

## Broken References Found
- [ ] `src/superclaude/cli/eval/pty/CHECKLIST.md:42` -> `tests/cli/eval/test_pty_vendor.py` — named as the test whose failure triggers an early review; the file does not exist
- [ ] `src/superclaude/cli/eval/pty/CHECKLIST.md:84` -> `src/superclaude/cli/eval/pty/LICENSE` — the licence copy to compare against upstream; absent
- [ ] `src/superclaude/cli/eval/pty/CHECKLIST.md:91` -> `.dev/releases/current/cliEval/decisions.md` — the decision record to update; Glob found no such file
- [ ] `NOTICE:21` -> `src/superclaude/cli/eval/pty/LICENSE` — referrer outside this batch, same missing file; the notice says the licence is "retained verbatim" there

Not counted as broken paths, but false or stale statements found (listed in the profiles): `src/superclaude/cli/audit/wiring_gate.py:13` (contradicted by `:1022`), `src/superclaude/cli/eval/commands.py:19-21` (contradicted by `:884`), `src/superclaude/cli/eval/claude_process.py:72-73` (wrong line range).

## Remaining / Not Audited
- (none)

Partial reads, stated for honesty: `wiring_gate.py`, `capabilities.py`, `coverage.py`, `expect.py`, `runner.py`, `claude_process.py` and `commands.py` were read at the lines named in their Verification notes plus targeted searches, not end to end.

## Summary
- KEEP: 7 | MOVE: 0 | DELETE: 0 | FLAG: 18 | Broken references: 4
