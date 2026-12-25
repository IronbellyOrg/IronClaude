# Batch 10 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 10

## Shared evidence (applies to every profile below; cited as S1 to S7)

All 25 files are modules of the Python package `src/superclaude/cli/audit/` ("Cleanup-audit v2 module", `src/superclaude/cli/audit/__init__.py:1`). Every file was read in full.

- **S1, no production importer of the package.** Grep `(superclaude\.cli\.audit|cli\.audit\b|from \.+audit[. ]|cli import audit|cli/audit)` over `src/` returned 2 hits, both inside the package itself (`wiring_analyzer.py:29`, `wiring_gate.py:29`). Grep `^\s*(from|import) .*\baudit\b` over `src/` returned only those 2 plus the unrelated `issue_watch/audit.py` module (`issue_watch/cli.py:30`, `issue_watch/cycle.py:27`). Nothing outside the package imports it.
- **S2, no CLI command.** Grep `audit` in `src/superclaude/cli/main.py`: 0 matches. `pyproject.toml:65-71` has only the entry points `superclaude.cli.main:main`, `superclaude.cli.ic:main` and the pytest plugin `superclaude.pytest_plugin`.
- **S3, not called by the cleanup-audit skill.** Grep `superclaude\.cli\.audit|cli/audit|python -m superclaude|superclaude audit|uv run superclaude` in `src/superclaude/{skills/sc-cleanup-audit-protocol/**,commands/cleanup-audit.md,agents/audit-*.md}`: 0 matches. The `/sc:cleanup-audit` command and its agents are prompt-driven and never run this Python.
- **S4, dynamic loading ruled out.** Grep `importlib|pkgutil|__import__|entry_points|iter_modules` over `src/superclaude/cli`: the only string registry is `engine/registry.py:13-17` (sweep, asks, coord_watch); the other loaders load their own package or a file path. None names `audit`. No glob or plugin loader targets this folder.
- **S5, CI/CD.** Grep `audit` in `Makefile`, `pyproject.toml`, `package.json`, `.pre-commit-config.yaml`, `.github/**`: 4 hits, none naming a module of this batch (`pyproject.toml:176` is a lint exclusion for a test fixture; `test.yml:86` and `ci-trial.yml:53` are comments about audit tests). The only automation touching these modules is pytest collecting `tests/audit/test_*.py` (`pyproject.toml:103-104`). I did not verify which pytest selection each workflow runs.
- **S6, docs referrers.** `docs/generated/contributor-knowledge-base/components-guide.md:48-60` and `cli-api-inventory.md:175` name the folder; `docs/reference/complexity-consumer-inventory.md:662-663, 759-761` cite line numbers in `classification.py`, `budget.py`, `budget_caveat.py`, `profile_generator.py` (I checked those five cites against the files: all correct).
- **S7, no successor.** Glob `src/superclaude/cli/audit/*` shows 42 modules and no `_v2`, `_new` or `_enhanced` variant of any batch file. `.dev/` was not searched (history only, per AGENT-CONTEXT).

**Package-level conclusion.** The Pass 1 doubt holds for all 25: each module is reached only by its own tests and by sibling modules that are themselves reached only by tests. No CLI command, entry point, skill script or hook reaches any of them. This is one decision, not 25: either wire the package into a `superclaude` command (or into the cleanup-audit skill), or remove the package subset together with its tests in `tests/audit/` and the doc cites in S6. DELETE is not recommended here because each file has live test importers and no successor, so the evidence standard for DELETE is not met.

## Profiles

### `src/superclaude/cli/audit/already_tracked.py`

| Field | Value |
|-------|-------|
| **What it does** | Builds the "Already Tracked" report section (dict and markdown table) listing findings suppressed by the known-issues registry. |
| **Nature** | source code |
| **References** | Grep `\balready_tracked\b` in `src/`: only self (`already_tracked.py:32`, a dict key). Tests: `tests/audit/test_already_tracked.py:5`. No production importer (S1). |
| **CI/CD usage** | None beyond pytest collection of its test (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removing it breaks `tests/audit/test_already_tracked.py` only. No runtime impact: nothing in the product calls it. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — imported only by its own test; no production path reaches it. Action: decide the package-level question above; evidence that settles it is a caller added in `cli/main.py` or the skill. |
| **Verification notes** | Read all 63 lines; checked its import `.known_issues.MatchResult` exists (`known_issues.py:74`); S1 to S5 and S7. |

### `src/superclaude/cli/audit/anti_lazy.py`

| Field | Value |
|-------|-------|
| **What it does** | Flags a batch whose findings are more than 90% the same action (for example all KEEP) and reports that re-analysis is needed. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_anti_lazy.py:5`, `tests/audit/test_ac_validation.py:569`, `:581`. Grep `\banti_lazy\b` in `src/`: 0 importers. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 2 test files. `reanalysis_triggered` (line 126) is only a boolean: nothing re-runs anything. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only module, unreachable from any command. Same package-level action. |
| **Verification notes** | Read all 128 lines; confirmed `ConsolidatedFinding` exists (`consolidation.py:37`); S1 to S5, S7. |

### `src/superclaude/cli/audit/artifact_emitter.py`

| Field | Value |
|-------|-------|
| **What it does** | Writes the coverage and validation results as JSON files and checks each against a small field-type schema. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_artifact_emitter.py:6`. Grep `\bartifact_emitter\b` in `src/`: 0 importers. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 1 test file. Note: both emit functions write the file even when validation fails (lines 91-96, 116-121), so "schema-validated" in the docstring overstates it. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only, unreachable. Same package-level action. |
| **Verification notes** | Read all 122 lines; checked the 3 sibling imports resolve (`coverage.py:39`, `spot_check.py`, `validation_output.py` exist per Glob); S1 to S5, S7. |

### `src/superclaude/cli/audit/auto_config.py`

| Field | Value |
|-------|-------|
| **What it does** | On a first run with no `.cleanup-audit.json`, derives batch size, depth and token budget from a repository profile and writes that config file. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_auto_config.py:9`, `tests/audit/test_ac_validation.py:452`, `:457`. Grep `\bauto_config\b` in `src/`: 0 importers. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 2 test files. STALE detail: `.cleanup-audit.json` is read by nothing else (grep `cleanup-audit\.json` in the cleanup-audit command and skill: 0 hits), and its `report_mode` values "summary/full/verbose" (line 28) differ from `report_depth.py`'s "summary, standard, detailed" (quoted at `docs/reference/complexity-consumer-inventory.md:764`). |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only; the config file it writes has no reader. Same package-level action. |
| **Verification notes** | Read all 128 lines; grepped the config filename in command and skill; checked `ProfileReport` import target `profiler.py` exists; S1 to S5, S7. |

### `src/superclaude/cli/audit/batch_decomposer.py`

| Field | Value |
|-------|-------|
| **What it does** | Splits a file list into batches that never mix monorepo segments (folders under `packages/`, `apps/` and similar), with a size cap and a token estimate. |
| **Nature** | source code |
| **References** | Sibling: `src/superclaude/cli/audit/dry_run.py:12`. Tests: `tests/audit/test_batch_decomposer.py:5`, `test_benchmark.py:9`, `test_concurrent_isolation.py:12`, `test_ac_validation.py:626`. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). The real audit batches are made by the skill's shell inventory, not by this module (S3). |
| **Risk notes** | Removal breaks `dry_run.py` and 4 test files. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — reached only by tests and by `dry_run.py`, which is itself tests-only. Same package-level action. |
| **Verification notes** | Read all 188 lines; traced the one sibling importer to its own importers (tests only); S1 to S5, S7. |

### `src/superclaude/cli/audit/batch_retry.py`

| Field | Value |
|-------|-------|
| **What it does** | Runs a batch function with up to N attempts, records COMPLETED or FAILED in the checkpoint, and builds a minimal error report when every batch fails. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_batch_retry.py:9`. Grep `\bbatch_retry\b` in `src/`: 0 importers. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 1 test file. Defect: with `max_retries=0` the loop never runs and `execute_batch` returns `None` while typed `BatchResult` (line 135, hidden by `# type: ignore`). Also "max_retries" is the total attempt count, not retries (line 108). |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only, unreachable; no caller supplies the `execute_fn` callable. Same package-level action. |
| **Verification notes** | Read all 213 lines; grepped for any caller of `BatchRetryHandler` via the module-name grep (none outside tests); S1 to S5, S7. |

### `src/superclaude/cli/audit/budget.py`

| Field | Value |
|-------|-------|
| **What it does** | Tracks token use per phase against a total budget, returns warn/degrade/halt at 75/90/100%, and steps through five ordered "skip this capability" levels. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_budget.py:8`, `test_ac_validation.py:327`, `:340`. Docs: `docs/reference/complexity-consumer-inventory.md:663`, `:759`. No sibling importer (grep `^\s*from \.` in the package shows none for `budget`). No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). Unrelated to the sprint/pipeline budget code; no shared symbols. |
| **Risk notes** | Removal breaks 2 test files and 2 doc line cites. Nothing consumes `should_skip()` (line 354): the capabilities it would switch off (duplication matrix, tier C edges, profile fields) never ask it. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only; the degradation switches are consulted by no module. Same package-level action. |
| **Verification notes** | Read all 388 lines; checked sibling imports list for any use of `budget`; verified doc cites at lines 14 and 377; S1 to S5, S7. |

### `src/superclaude/cli/audit/budget_caveat.py`

| Field | Value |
|-------|-------|
| **What it does** | Holds three fixed caveat texts about estimate accuracy and adds them as a `budget_realism_caveat` block to a dry-run or report dict. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_budget_caveat.py:3`, `test_ac_validation.py:612`. Docs: `docs/reference/complexity-consumer-inventory.md:760`. Grep `\bbudget_caveat\b` in `src/`: 0 importers. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). `add_caveat_to_dry_run` and `add_caveat_to_report` (lines 28-61) have identical bodies. |
| **Risk notes** | Removal breaks 2 test files and 1 doc cite. The text hardcodes "500 tokens" and "5s" (lines 20-21), copies of `dry_run.py:41-43`; they would drift silently. The claim "derived from historical audit runs" (line 21) has no supporting data in the code. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only; `dry_run.py` does not even call it. Same package-level action. |
| **Verification notes** | Read all 62 lines; compared constants with `dry_run.py`; S1 to S5, S7. |

### `src/superclaude/cli/audit/checkpoint.py`

| Field | Value |
|-------|-------|
| **What it does** | Saves and loads batch progress to a `progress.json` file, writing through a temporary file so a crash cannot leave a half-written file. |
| **Nature** | source code |
| **References** | Siblings: `batch_retry.py:16`, `resume.py:12`. Tests: `tests/audit/test_checkpoint.py:11`, `test_batch_retry.py:14`, `test_resume.py:5`, `test_concurrent_isolation.py:13`, `test_ac_validation.py:99`, `:123`. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). The skill also speaks of `progress.json` (`src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:76`, `:101`, `:170`; `commands/cleanup-audit.md:132`) but agents write that file themselves; nothing ties its format to this module's schema. |
| **Risk notes** | Removal breaks 2 siblings and 5 test files. Two unconnected definitions of the same file name is a drift risk. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — reached only by tests and two tests-only siblings. Same package-level action; if kept, make the skill's `progress.json` use this schema or rename one. |
| **Verification notes** | Read all 110 lines; traced both sibling importers to tests-only; grepped `progress\.json` in the command and skill; S1 to S5, S7. |

### `src/superclaude/cli/audit/classification.py`

| Field | Value |
|-------|-------|
| **What it does** | Defines the finding classes (two tiers, seven actions, four legacy categories), the mapping between them, and `classify_finding`, which turns "has references / is test / is temporal" into a class with a confidence. |
| **Nature** | source code |
| **References** | Siblings (8, Pass 1 said 9): `consolidation.py:13`, `coverage.py:13`, `dynamic_imports.py:21`, `escalation.py:19`, `filetype_rules.py:23`, `spot_check.py:17`, `tiered_keep.py:19`, `validation.py:15`. Tests: `tests/audit/test_classification.py:10` and 13 other test files. Docs: `complexity-consumer-inventory.md:662`. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Hub of the package: removal breaks 8 modules and most of `tests/audit/`. Defect: the `else` branch at lines 151-154 can never run (the two branches above cover references true and false), so `classify_finding` never returns INVESTIGATE, and `(TIER_2, FLAG)`, MODIFY and REORGANIZE are never produced by it either. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — every importer chain ends in tests; plus dead branch at 151-154. Same package-level action. |
| **Verification notes** | Read all 173 lines; listed every `from .classification` import in the package; walked the branch logic by hand; S1 to S5, S7. |

### `src/superclaude/cli/audit/consolidation.py`

| Field | Value |
|-------|-------|
| **What it does** | Merges findings from several audit phases into one per file path, keeps all evidence, and settles disagreements by taking the highest confidence. |
| **Nature** | source code |
| **References** | Siblings: `anti_lazy.py:13`, `dir_assessment.py:13`, `report_depth.py:18`, `resume.py:13`, `spot_check.py:18`. Tests: `tests/audit/test_consolidation.py:8`, `test_ac_validation.py:18`, plus 6 more. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). The skill's real consolidation is done by the `audit-consolidator` agent in prose, not this code (S3). |
| **Risk notes** | Removal breaks 5 siblings and 8 test files. `ConsolidatedFinding.to_dict` (line 53) raises `ValueError` for an unmapped tier/action pair such as `(TIER_2, DELETE)`. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — reached only through tests-only siblings. Same package-level action. |
| **Verification notes** | Read all 181 lines; traced all 5 sibling importers; checked `map_to_v1` raise path (`classification.py:103-104`); S1 to S5, S7. |

### `src/superclaude/cli/audit/coverage.py`

| Field | Value |
|-------|-------|
| **What it does** | Counts classified files per tier and emits a coverage summary with percentages. |
| **Nature** | source code |
| **References** | Sibling: `artifact_emitter.py:14`. Tests: `tests/audit/test_coverage.py:9`, `test_artifact_emitter.py:11`, `test_benchmark.py:20`, `test_ac_validation.py:74`. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). Not related to pytest-cov; shares only the word. |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 1 sibling and 4 test files. Defect: `TierMetrics.percentage` (lines 24-26) always returns 0.0; the comment says it is "set by CoverageTracker", but a property cannot be set and nothing sets it. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only chain; plus the always-zero property. Same package-level action. |
| **Verification notes** | Read all 95 lines; traced `artifact_emitter` to tests-only; checked the property against `emit()`; S1 to S5, S7. |

### `src/superclaude/cli/audit/dead_code.py`

| Field | Value |
|-------|-------|
| **What it does** | Lists files that export something yet have no import or text reference from any other file, skipping entry points and framework hook files. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_dead_code.py:5`, `test_benchmark.py:21`. Grep `\bdead_code\b` in `src/`: 0 importers outside self. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 2 test files. The hook filter is a loose substring match (lines 38-51, 115): any file or export containing "task", "command", "hook", "plugin" or "admin" is excluded, which would hide most of this repository from the detector. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only. By its own rule this module would list itself as dead: it has exports and no importer except tests. Same package-level action. |
| **Verification notes** | Read all 193 lines; checked imports `DependencyGraph` (`dependency_graph.py:65`) and `FileAnalysis` resolve; S1 to S5, S7. |

### `src/superclaude/cli/audit/dependency_graph.py`

| Field | Value |
|-------|-------|
| **What it does** | Builds a file dependency graph with three confidence levels: parsed imports, plain text mentions of a file's name, and same-folder or test-name guesses. |
| **Nature** | source code |
| **References** | Sibling: `dead_code.py:16`. Tests: `tests/audit/test_dependency_graph.py:5`, `test_dead_code.py:6`, `test_benchmark.py:22`, `test_ac_validation.py:419`, `:437`. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). Overlaps in purpose with the codegraph tool the project uses, but shares no code. |
| **Risk notes** | Removal breaks 1 sibling and 4 test files. Weaknesses: the text-mention test is a bare substring of the file stem (line 166), so a file named `a.py` or `io.py` matches almost everything; `source_path` is an unused parameter there (line 162); edge lookup is quadratic over `graph.edges` (lines 245-250, 269-274). The docstring promise "Tier-C edges never promote to DELETE" (line 10) is enforced nowhere in this file. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — reached only via tests and the tests-only `dead_code.py`. Same package-level action. |
| **Verification notes** | Read all 288 lines; grepped `_find_grep_references\(|source_path` in its test (0 hits, the helper is untested directly); S1 to S5, S7. |

### `src/superclaude/cli/audit/dir_assessment.py`

| Field | Value |
|-------|-------|
| **What it does** | For folders with 50 or more findings, replaces the per-file entries with one summary block (counts per class, average confidence, a risk label, five sample files). |
| **Nature** | source code |
| **References** | Sibling: `report_depth.py:19`. Tests: `tests/audit/test_dir_assessment.py:5`, `test_ac_validation.py:514`, `:523`. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks `report_depth.py` and 2 test files. Style only: `import os` is repeated inside two functions (lines 79, 153). |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — reached only via tests and `report_depth.py`, which S1 shows has no production importer either. Same package-level action. |
| **Verification notes** | Read all 169 lines; confirmed `report_depth.py` is only imported by tests (`test_report_depth.py:10`, `test_benchmark.py:29`, `test_ac_validation.py:370`); S1 to S5, S7. |

### `src/superclaude/cli/audit/docs_audit.py`

| Field | Value |
|-------|-------|
| **What it does** | Checks markdown files for broken relative links and old modification dates, and in "full" mode also for undocumented exported names, docs with no same-named code file, and simple style faults. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_docs_audit.py:7`, `test_full_docs_audit.py:7`, `test_ac_validation.py:473`, `:483`. Grep `\bdocs_audit\b` in `src/`: 0 importers. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 3 test files. False claim in the file: it says the full audit is "Activated by --pass-docs flag" (lines 7, 260, 442). No such flag exists: the flags of `src/superclaude/commands/cleanup-audit.md` are `--pass`, `--batch-size`, `--focus`, `--unattended`, `--report-dir` (grep `--[a-z][a-z-]+` on that file), and grep `pass-docs|pass_docs` in the command and skill returns 0. Also `check_broken_links` ignores its `base_dir` parameter (line 105). |
| **Recommendation** | FLAG — STALE — tests-only, and its docstrings describe a `--pass-docs` flag that does not exist. Action: package-level decision; if kept, correct the three docstrings or add the flag. |
| **Verification notes** | Read all 483 lines; verified the flag claim against the command file and the skill; S1 to S5, S7. |

### `src/superclaude/cli/audit/dry_run.py`

| Field | Value |
|-------|-------|
| **What it does** | Profiles a file list and plans batches without analysing anything, then returns an estimated token count and run time. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_dry_run.py:5`, `test_benchmark.py:27`, `test_ac_validation.py:602`. Grep `\bdry_run\b` in `src/`: the other hits are unrelated `dry_run` parameters (for example `cli/asks/net.py:46`), not imports of this module. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 3 test files. Its docstring says "dry-run mode"; the command has no dry-run flag (same flag list as above). The 5 seconds per batch figure (line 43) is unsupported. |
| **Recommendation** | FLAG — STALE — tests-only; describes a dry-run mode no command offers. Same package-level action. |
| **Verification notes** | Read all 92 lines; checked both imports resolve (`batch_decomposer.py:145`, `profiler.py` exists); separated the many unrelated `dry_run` grep hits from real imports; S1 to S5, S7. |

### `src/superclaude/cli/audit/duplication.py`

| Field | Value |
|-------|-------|
| **What it does** | Scores every pair of files by how much their import and export lists overlap, and recommends "consolidate" above 80% and "investigate" above 60%. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_duplication.py:5`. Grep `\bduplication\b` as an import in the package: none. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 1 test file. It compares all pairs (lines 130-131), so cost grows with the square of the file count; `budget.py`'s first degradation level is meant to skip it, but the two are not connected. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only, unreachable. Same package-level action. |
| **Verification notes** | Read all 151 lines; checked `FileAnalysis` import target exists (`tool_orchestrator.py` per Glob); S1 to S5, S7. |

### `src/superclaude/cli/audit/dynamic_imports.py`

| Field | Value |
|-------|-------|
| **What it does** | Scans file text for dynamic-loading calls (JavaScript `import(x)`, Python `importlib.import_module`, glob) and changes a DELETE into "KEEP, monitor" for affected files. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_dynamic_imports.py:11`. Grep `\bdynamic_imports\b` in `src/`: only self (field and report names). No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 1 test file. Declared stub: `dynamically_loaded_files` (line 68) is never filled; the code says so at lines 173-175 ("In a real system, this would resolve the dynamic import targets"). So only the file that contains the loader is protected, never the files it loads, which is the opposite of the stated policy (lines 11-12). |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only, and the core behaviour (protecting loaded files) is not built. Same package-level action; if kept, implement target resolution or narrow the docstring. |
| **Verification notes** | Read all 178 lines; searched the file for any write to `dynamically_loaded_files` (none); S1 to S5, S7. |

### `src/superclaude/cli/audit/env_matrix.py`

| Field | Value |
|-------|-------|
| **What it does** | Compares environment variable names across `.env` files and code references and reports which names are missing or unused; it handles names only, never values. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_env_matrix.py:5`. Grep `\benv_matrix\b` in `src/`: 0 importers. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 1 test file. Drift logic only looks at the sources named exactly `.env` and `.env.example` (lines 45-46), so `.env.production`, which the docstring names (line 4), never affects a drift result. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only, unreachable. Same package-level action. |
| **Verification notes** | Read all 171 lines; confirmed no value is ever stored (only `split("=")[0]`, line 124); S1 to S5, S7. |

### `src/superclaude/cli/audit/escalation.py`

| Field | Value |
|-------|-------|
| **What it does** | Detects doubtful classifications (low confidence, mixed evidence, or an INVESTIGATE label) and re-classifies them with extra evidence, within a size limit. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_escalation.py:11`, `test_ac_validation.py:541`, `:555`. Grep `\bescalation\b` as an import in the package: none. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). `_estimate_tokens` (line 132) repeats the 4-characters-per-token rule of `batch_decomposer.py:138`. |
| **Risk notes** | Removal breaks 2 test files. The "full-file read" is not real: `file_content` is truncated and measured (lines 170-182) but never inspected; the re-classification uses only word matches on evidence strings (lines 190-193). Any evidence containing "ref", including "no ref", counts as "has references". |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only; content read is cosmetic. Same package-level action. |
| **Verification notes** | Read all 225 lines; followed `file_content` from parameter to end of function; S1 to S5, S7. |

### `src/superclaude/cli/audit/filetype_rules.py`

| Field | Value |
|-------|-------|
| **What it does** | Sorts a path into source, config, docs, test or binary, and checks that a KEEP or DELETE finding carries the kind of evidence that file type needs. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_filetype_rules.py:11`. Grep `\bfiletype_rules\b` in `src/`: 0 importers. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 1 test file. `.svg` is listed as binary (line 87) though it is text. The docs rule has `min_evidence_count=0` (line 187), so it always passes. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only, unreachable. Same package-level action. |
| **Verification notes** | Read all 319 lines; checked the rule table covers all 5 file types (lines 209-215); S1 to S5, S7. |

### `src/superclaude/cli/audit/gitignore_checker.py`

| Field | Value |
|-------|-------|
| **What it does** | Lists files that git tracks although a `.gitignore` pattern matches them. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_gitignore_checker.py:10`, `test_ac_validation.py:298`, `:308`. Grep `\bgitignore_checker\b` in `src/`: 0 importers. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). `git ls-files -ci --exclude-standard` gives the same answer exactly. |
| **Risk notes** | Removal breaks 2 test files. Wrong results on this repository: negation lines (`!path`) are kept as ordinary patterns (lines 55-61) and re-include rules are ignored, so the tracked exceptions this repo relies on (`.claude/settings.json`, the `.claude/cache/` paths) would be reported as faults. Only the root `.gitignore` is read (line 132). |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only; hand-written matcher that mishandles negation. Same package-level action; if kept, replace the matcher with the one git command above. |
| **Verification notes** | Read all 151 lines; walked `_matches_pattern` with a `!` line by hand; S1 to S5, S7. I did not run it against the real `.gitignore`. |

### `src/superclaude/cli/audit/known_issues.py`

| Field | Value |
|-------|-------|
| **What it does** | Loads a JSON list of already-known issues, hides findings that match one (by path pattern and class), and removes entries that are too old or exceed 500. |
| **Nature** | source code |
| **References** | Sibling: `already_tracked.py:15`. Tests: `tests/audit/test_known_issues.py:7`, `test_known_issues_lifecycle.py:7`, `test_already_tracked.py:8`, `test_concurrent_isolation.py:19`, `test_ac_validation.py:636`. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). |
| **Risk notes** | Removal breaks 1 sibling and 5 test files. No registry file path is defined anywhere (the caller must pass one, lines 259, 271) and grep `known-issues|known_issues` in the cleanup-audit command and skill returns 0, so no registry file exists to load. `save_registry` writes without the temp-file safety that `checkpoint.py` uses. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — reached only via tests and the tests-only `already_tracked.py`; no registry file is ever supplied. Same package-level action. |
| **Verification notes** | Read all 279 lines; grepped the registry name in command and skill; confirmed `EvictionEvent` forward reference is safe (`from __future__ import annotations`, line 30); S1 to S5, S7. |

### `src/superclaude/cli/audit/profile_generator.py`

| Field | Value |
|-------|-------|
| **What it does** | Computes eight numbers per file: imports, exports, line count, a branch-count complexity estimate, first-commit date, commit count, how many files import it, and whether a test file with a matching name exists. |
| **Nature** | source code |
| **References** | Tests: `tests/audit/test_profile_generator.py:7`. Docs: `docs/reference/complexity-consumer-inventory.md:761`. Grep `\bprofile_generator\b` in `src/`: 0 importers. No production importer (S1). |
| **CI/CD usage** | None beyond pytest (S5). |
| **Superseded by / duplicates** | No superseding file found (S7). Name clash to note: this "8-field profile" is a code-metrics record, not the 8-field audit profile of the cleanup-audit skill template (`finding-profile.md`); they share no fields. `profiler.py` in the same folder is a different, coarser profiler. |
| **Risk notes** | Removal breaks 1 test file and 1 doc cite. It spawns two `git log --follow` processes per file (lines 113, 142), so a batch of N files costs 2N subprocesses. `test_coverage` is 1.0 or 0.0 from a file-name match (lines 182-211), not measured coverage. The ternary pattern `\?\s*` (line 43) counts any line with a question mark as a branch. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — tests-only, unreachable; name collides with the skill's audit profile. Same package-level action. |
| **Verification notes** | Read all 312 lines; checked imports `validate_phase2` and `ToolOrchestrator` targets exist per Glob; verified doc cite at line 4; S1 to S5, S7. |

## Broken References Found
- [ ] `src/superclaude/cli/audit/docs_audit.py:7` (also `:260`, `:442`) -> `--pass-docs` flag — named as the switch for the full docs audit; no such flag in `src/superclaude/commands/cleanup-audit.md` or the skill.
- [ ] `src/superclaude/cli/audit/auto_config.py:19` -> `.cleanup-audit.json` — config file this module writes; no other code, command or skill reads it.
- [ ] `src/superclaude/cli/audit/dry_run.py:1` -> "dry-run mode" — described as a mode; the command offers no dry-run flag.

## Remaining / Not Audited
- (none)

Limits of this audit: no test was run (read-only, no shell); `.dev/` was not searched; I did not check which pytest selection each CI workflow uses; the sibling modules outside this batch (`resume.py`, `report_depth.py`, `spot_check.py`, `tool_orchestrator.py`, `wiring_*.py`, `reachability.py`) were checked only for who imports them, not audited.

## Summary
- KEEP: 0 | MOVE: 0 | DELETE: 0 | FLAG: 25 | Broken references: 3
