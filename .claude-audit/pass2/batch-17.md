# Batch 17 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 17

Search scope used for every "live tree" grep below: `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `.github/`, `Makefile`, `pyproject.toml`, `package.json`, `.pre-commit-config.yaml`. `.dev/` hits are treated as history only. No shell was available, so no test was executed: every "would run" statement is from reading the code and the pytest settings (`testpaths = ["tests"]`, `python_files = ["test_*.py"]`).

## Profiles

### `tests/audit/fixtures/project_with_providers/handlers/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty package marker that makes `handlers/` a Python package inside a small fake project. The fake project is scanned by the wiring-gate tests to find a provider module nobody imports. |
| **Nature** | data (test fixture, package marker) |
| **References** | Folder is opened by `tests/audit/test_wiring_analyzer.py:211`, `:241`, `:265`, `:283` and `tests/audit/test_wiring_gate.py:341`, `:352` (grep `project_with_providers` in `tests/`, 6 hits). The file itself is excluded from analysis by `exclude_patterns=["__init__.py"]` (`test_wiring_gate.py:344`). |
| **CI/CD usage** | Indirect only: the two test files run in the normal pytest job (`Makefile:14-16`, `.github/workflows/test.yml`). No direct mention in `Makefile`, `pyproject.toml` or `.github/` (grep `tests/audit`, 1 hit, unrelated line `pyproject.toml:176`). |
| **Superseded by / duplicates** | No superseding file found. Sibling `core/__init__.py` plays the same role for the other folder. |
| **Risk notes** | Removing it changes the shape of the fake project the orphan-module tests scan; whether the analyzer needs the marker was not executed, so removal is untested risk. |
| **Recommendation** | KEEP — VERIFIED OK — part of a fixture project that two live test files scan. |
| **Verification notes** | Read the file (empty). Grepped `project_with_providers` across the live tree. Read `test_wiring_gate.py:338-359` and `test_wiring_analyzer.py:201-232`. Checked CI config for direct mentions. |
| **Wiring path** | Declaration: provider folder `handlers/` (this marker) → Registration: `WiringConfig(provider_dir_names=frozenset({"handlers"}))` at `tests/audit/test_wiring_gate.py:342-345` → Invocation: `analyze_orphan_modules(config, fixture_dir)` at `tests/audit/test_wiring_gate.py:346`. No injectable callable or registry in the file itself. |

### `tests/audit/fixtures/project_with_providers/handlers/orphan_handler.py`

| Field | Value |
|-------|-------|
| **What it does** | A five-line module with one function, `handle_orphan`, that nothing imports on purpose. It is the "must be flagged" case for the orphan-module check. |
| **Nature** | data (test fixture) |
| **References** | Asserted by name at `tests/audit/test_wiring_gate.py:348` and `tests/audit/test_wiring_analyzer.py:221`, `:225`, `:232` (grep `orphan_handler` in `tests/`). |
| **CI/CD usage** | Indirect, through the pytest job. No direct mention in `Makefile`, `pyproject.toml`, `.github/`. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Deleting it makes `test_detects_orphan_module` (`test_wiring_gate.py:339`) and `test_dual_evidence_prevents_false_positive` (`test_wiring_analyzer.py:204`) fail. |
| **Recommendation** | KEEP — VERIFIED OK — a deliberate orphan; being unimported is its purpose, so the wiring type ORPHAN_PROVIDER does not apply. |
| **Verification notes** | Read the file. Read both asserting tests. Confirmed `core/app.py:3` imports only `used_handler`. |
| **Wiring path** | Declaration: `handle_orphan()` at `orphan_handler.py:4` → Registration: MISSING by design (no importer; `core/app.py:3` imports only `used_handler`) → Invocation: MISSING by design. The test asserts this gap is detected (`test_wiring_gate.py:348`). |

### `tests/audit/fixtures/project_with_providers/handlers/used_handler.py`

| Field | Value |
|-------|-------|
| **What it does** | A five-line module with one function, `handle_request`, that the fake app imports. It is the "must not be flagged" contrast case. |
| **Nature** | data (test fixture) |
| **References** | Imported by `tests/audit/fixtures/project_with_providers/core/app.py:3`; asserted not flagged at `tests/audit/test_wiring_gate.py:359`. |
| **CI/CD usage** | Indirect, through the pytest job. No direct mention in automation files. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Deleting it weakens `test_imported_module_not_flagged` to a vacuous pass and breaks the import in `core/app.py:3`. |
| **Recommendation** | KEEP — VERIFIED OK — imported by the fixture app and named in a live assertion. |
| **Verification notes** | Read the file and `core/app.py`. Read `test_wiring_gate.py:350-359`. Grepped `used_handler` in `tests/`. |
| **Wiring path** | Declaration: `handle_request()` at `used_handler.py:4` → Registration: `from handlers.used_handler import handle_request` at `core/app.py:3` → Invocation: `handle_request()` at `core/app.py:7`. Complete. |

### `tests/audit/fixtures/syntax_error.py`

| Field | Value |
|-------|-------|
| **What it does** | Four lines of deliberately broken Python (an unclosed parenthesis). It was meant as input for "the analyzer survives a syntax error" tests. |
| **Nature** | data (test fixture, unused) |
| **References** | One live reference, a lint exclusion: `pyproject.toml:176`. No test opens it: grep `syntax_error` in `tests/audit/*.py` gives only test method names (`test_wiring_analyzer.py:84`, `:92`, `:190`), and those tests pass inline strings (`test_wiring_analyzer.py:85`, `:93`, `:195`). Grep `syntax_error\.py` across the live tree: 1 hit (the pyproject line). |
| **CI/CD usage** | None as input. It is only excluded from ruff at `pyproject.toml:176`. |
| **Superseded by / duplicates** | Superseded in practice by the inline string `"def broken("` at `tests/audit/test_wiring_analyzer.py:85` and `:195`. |
| **Risk notes** | No test depends on it. If deleted, the `pyproject.toml:176` exclusion line must go too, or it becomes a dangling entry. Not picked up by pytest (name does not match `test_*.py`). |
| **Recommendation** | FLAG — STALE — unused fixture; a developer should either delete it together with `pyproject.toml:176`, or point `test_syntax_error_returns_empty_analysis` at it. Evidence that would settle it: one run of `uv run pytest tests/audit -q` after removal. Not DELETE because the comment at `pyproject.toml:176` claims it serves "graceful-degradation tests" and I could not run the suite. |
| **Verification notes** | Read the file. Grepped `syntax_error` in `tests/audit`, `fixtures` and `__file__` in `tests/audit/test_wiring_*.py` (only `project_with_providers` is opened). Checked for folder loaders (`glob`, `iterdir`, `rglob`) over `tests/audit/fixtures`: none found. Checked `pyproject.toml`. |

### `tests/audit/fixtures/unwired_callable.py`

| Field | Value |
|-------|-------|
| **What it does** | Defines two small classes with optional callback parameters: `Processor` (callback never supplied) and `WiredProcessor` (callback supplied by the sibling `consumer.py`). It was meant as input for the "callback nobody provides" check. |
| **Nature** | data (test fixture, unused) |
| **References** | Imported only by `tests/audit/fixtures/consumer.py:3`. No test opens either file: grep `unwired_callable\.py|fixtures/consumer` across the live tree gives 0 loading hits; the live tests build their own files under `tmp_path` (for example `tests/audit/test_wiring_gate.py:327`). |
| **CI/CD usage** | None. No mention in `Makefile`, `pyproject.toml`, `.github/`. |
| **Superseded by / duplicates** | Superseded in practice by the `tmp_path` sources written inside `tests/audit/test_wiring_gate.py` and `tests/audit/test_eval_wiring_multifile.py:189-212`. |
| **Risk notes** | No test reads it. It must be removed together with `consumer.py`, whose only purpose is to import it (`consumer.py` is in another batch). |
| **Recommendation** | FLAG — UNWIRED_DECLARATION (test fixture, so low impact) — an unused fixture pair; delete `unwired_callable.py` and `consumer.py` together, or load them from a test. Evidence that would settle it: `uv run pytest tests/audit -q` green after removal. |
| **Verification notes** | Read the file and `consumer.py`. Grepped the file name and the bare module name across the live tree. Checked every `fixtures` path used in `tests/audit/test_wiring_*.py`. Looked for a folder loader: none. |
| **Wiring path** | `Processor`: Declaration `on_complete: Optional[Callable] = None` at `unwired_callable.py:9` → Registration: MISSING (by design) → Invocation: `self.on_complete()` at `unwired_callable.py:15`. `WiredProcessor`: Declaration `callback: Optional[Callable] = None` at `unwired_callable.py:21` → Registration: `WiredProcessor(callback=lambda: ...)` at `consumer.py:7` → Invocation: MISSING (the callback is stored at `:22` and never called). The whole file is itself never loaded by any test. |

### `tests/audit/fixtures/valid_registry.py`

| Field | Value |
|-------|-------|
| **What it does** | Defines two tiny functions and a lookup table `STEP_REGISTRY` that maps names to them, plus one explicit empty entry. It was meant as the "all entries valid" case for the registry check. |
| **Nature** | data (test fixture, unused) |
| **References** | None that load it. Grep `valid_registry` across the live tree: only the test method name at `tests/audit/test_wiring_gate.py:394`, and that test writes its own `reg.py` under `tmp_path` (`:396-410`). |
| **CI/CD usage** | None. No mention in automation files. |
| **Superseded by / duplicates** | Duplicated by the inline source at `tests/audit/test_wiring_gate.py:397-409` (same two handlers and a `None` entry; the table name differs: `STEP_DISPATCH` there, `STEP_REGISTRY` here). |
| **Risk notes** | No test reads it; removal has no known effect. Its sibling `broken_registry.py` (another batch) is in the same state. |
| **Recommendation** | FLAG — STALE — unused duplicate of an inline test source; delete it with `broken_registry.py`, or load both from the registry tests. Evidence that would settle it: `uv run pytest tests/audit -q` green after removal. |
| **Verification notes** | Read the file. Grepped `valid_registry` and `STEP_REGISTRY` usage in `tests/audit`. Read `test_wiring_gate.py:374-413`. Looked for a folder loader: none. |
| **Wiring path** | Declaration: `STEP_REGISTRY = {...}` at `valid_registry.py:12` → Registration: `"a": handler_a` (`:13`, defined `:4`), `"b": handler_b` (`:14`, defined `:8`), `"null": None` (`:15`) → Invocation: MISSING (nothing reads `STEP_REGISTRY`, and no test loads the file). |

### `tests/audit/test_evidence_bound_tb_add_8.py`

| Field | Value |
|-------|-------|
| **What it does** | Defines a small text checker, `tb_add_8`, written inside the test file, and runs it on three sample task files to confirm that a bare file path fails and a `file:line` citation or a justified absence passes. It models rule TB-Add-8 of the rf-qa review agent. |
| **Nature** | test |
| **References** | Imported by `tests/audit/test_invariant_preservation_NFR_6_through_10.py:81-86` (takes `tb_add_8` and the three fixture paths). Named in three fixture files (`fixtures/execution_context/evidence_bound_*.md:30-31`). Timing entry at `tests/ci_support/timings.json:260`. |
| **CI/CD usage** | Runs in the normal pytest job; listed in `tests/ci_support/timings.json:260`. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Deleting it breaks the import at `test_invariant_preservation_NFR_6_through_10.py:81`. The test never reads shipped code or a shipped agent file, so it cannot fail when the real rule changes. |
| **Recommendation** | FLAG — BROKEN REFS — the docstring cites `src/superclaude/skills/task-builder/SKILL.md:1073` and `:1826` (lines 12-13), a folder that no longer exists, and `rf-qa.md:310` (lines 11, 122) while the rule now sits at `src/superclaude/agents/rf-qa.md:368`. Action: fix the three citations; decide whether a self-contained model test is still wanted now that the task-builder skill is gone (`src/superclaude/rules/core/ib_agent_core.md:460`). The rule itself still ships, so the test is not dead. |
| **Verification notes** | Read all 290 lines. Glob `src/superclaude/skills/task-builder*/**`: 0 files. Grep `TB-Add-8` in `src/`: found at `src/superclaude/agents/rf-qa.md:368`. Confirmed the three fixture files exist. Confirmed the importer at line 81. |

### `tests/audit/test_execution_context_full.py`

| Field | Value |
|-------|-------|
| **What it does** | Reads one sample task file and checks that its `## Execution Context` block has three labelled bullets in a fixed order and sits between the front matter and the first task. |
| **Nature** | test |
| **References** | Named in `tests/audit/fixtures/execution_context/fully_populated.md:27`; timing entry `tests/ci_support/timings.json:264`. No importer. |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. `_extract_header_range` is copied in three sibling tests (this file `:23`, `test_execution_context_minimal_buildrequest.py:24`, `test_execution_context_no_file_paths.py:32`). |
| **Risk notes** | Removal loses nothing that guards shipped code: the only input is the test's own fixture, so the test can only fail if someone edits that fixture. |
| **Recommendation** | FLAG — STALE — fixture-only test whose producer (the task-builder skill) was removed in 6.1.0 (`src/superclaude/rules/core/ib_agent_core.md:460`). The block format is still referenced by a shipped rule (`src/superclaude/agents/rf-qa.md:351-352`). Action: the owner decides between deleting this group of fixture-only tests and rewriting them to read the shipped rule text. Evidence that would settle it: whether any current command still writes an `## Execution Context` block. |
| **Verification notes** | Read all 78 lines. Confirmed the fixture exists. Grep `Execution Context` in `src/`: only agent rule text (`rf-qa.md:351-373`, `rf-qa-qualitative.md:84`), no generator. Confirmed no shipped file is read by the test. |

### `tests/audit/test_execution_context_minimal_buildrequest.py`

| Field | Value |
|-------|-------|
| **What it does** | Reads one sample task file and checks that the reduced form of the `## Execution Context` block has only the `References` bullet. |
| **Nature** | test |
| **References** | Named in `tests/audit/fixtures/execution_context/minimal_buildrequest.md:26`; timing entry `tests/ci_support/timings.json:268`. No importer. |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. Helper duplicated as noted for the previous file. |
| **Risk notes** | Same as the previous file: it only checks its own fixture. One small code smell: the list filter at lines 74-80 mixes `and` and `or` without brackets, though the result is the intended one for this fixture. |
| **Recommendation** | FLAG — STALE — fixture-only test of a removed producer; same owner decision as `test_execution_context_full.py`. |
| **Verification notes** | Read all 88 lines. Confirmed the fixture exists. Confirmed no shipped file is read. Checked for a generator of the block in `src/`: none found. |

### `tests/audit/test_execution_context_no_file_paths.py`

| Field | Value |
|-------|-------|
| **What it does** | Runs one search pattern over the header block of three sample task files: two clean ones must give zero hits and one deliberately leaky one must give at least one. It repeats the check with the real `grep` program as a second opinion. |
| **Nature** | test |
| **References** | Timing entry `tests/ci_support/timings.json:272`. No importer; no other live mention (grep `test_execution_context_`). |
| **CI/CD usage** | Runs in the normal pytest job. Needs the `grep` binary on the runner (`subprocess.run(["grep", ...])` at lines 56-62). |
| **Superseded by / duplicates** | Overlaps `tests/audit/test_hidden_input_guard.py:188-215`, which applies the same pattern (`src/|/.*:[0-9]+`) to the same leak fixture. |
| **Risk notes** | Fixture-only; removal loses no guard on shipped code. |
| **Recommendation** | FLAG — STALE — fixture-only test of a removed producer and partly duplicated by `test_hidden_input_guard.py`; same owner decision as the two files above. |
| **Verification notes** | Read all 110 lines. Confirmed the three fixtures exist. Compared the pattern with `test_hidden_input_guard.py:61`. Confirmed no shipped file is read. |

### `tests/audit/test_hidden_input_guard.py`

| Field | Value |
|-------|-------|
| **What it does** | Compares two sample task files and checks that their header block and task section are byte-identical, that the header holds no file paths, and that a third sample inventory has at least 10 rows of 3 types. |
| **Nature** | test |
| **References** | Timing entry `tests/ci_support/timings.json:292`. No importer. |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. Partly overlaps `test_execution_context_no_file_paths.py` (see above). |
| **Risk notes** | Its own docstring (lines 11-13) says the one layer that read shipped rule files was removed because the task-builder agent and skill no longer ship. What remains compares fixtures with fixtures. `TestTwoReadsByteEqual` (lines 223-236) reads the same file twice and compares, which cannot fail in practice. `REPO_ROOT` (line 50) is unused. |
| **Recommendation** | FLAG — STALE — after the removal of its rule-file layer the test no longer guards any shipped file. Action: owner decides to delete it with its three fixtures in `fixtures/hidden_input_guard/`, or to restore a check against a shipped file. |
| **Verification notes** | Read all 270 lines. Confirmed all four fixtures exist. Grepped `REPO_ROOT` use in the file: defined only. Confirmed the task-builder skill folder is gone. |

### `tests/audit/test_inherited_verdict_freshness_inv_002.py`

| Field | Value |
|-------|-------|
| **What it does** | Writes two versions of a fake review report into a temporary folder, rebuilds a prompt from each with helper functions defined in the test itself, and checks the second prompt carries the second report's verdict. |
| **Nature** | test |
| **References** | Timing entry `tests/ci_support/timings.json:296`. No importer. |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Everything under test is defined inside the test file (`extract_items_reviewed_span`, `assemble_spawn_prompt`, `emit_inv002_log`), so it cannot detect a change in shipped behaviour. The section headed "Static SKILL.md procedure checks" (lines 276-279) is empty. `REPO_ROOT` (line 38) and `FIX_CYCLE_HEADER` / `INV002_LOG_TOKEN` (lines 41-44) are unused. Two tests (`test_contradiction_signature_synthesisable`, `test_no_op_signature_allowed`, lines 456-476) assert on constants written in the test. |
| **Recommendation** | FLAG — STALE — models a procedure of the removed task-builder skill (`SKILL.md §A.10.5`, cited at lines 4-5, 96, 125, 151, 160). The phrase "Inherited Structural Verdict" still appears in shipped agent text (`src/superclaude/agents/rf-qa-qualitative.md`, 11 hits for the pattern group), so the concept survives on the consumer side. Action: owner decides to delete, or to replace the self-contained model with a check against that agent file. |
| **Verification notes** | Read all 492 lines. Glob for the task-builder skill: 0 files. Grep `Inherited Structural Verdict|INV-002` in `src/`: hits in `rf-qa-qualitative.md` and `rf-qa.md`, no orchestrator. Checked unused names in the file. |

### `tests/audit/test_monotonicity_halt_F_5_5_5.py`

| Field | Value |
|-------|-------|
| **What it does** | Feeds two rounds with the same five failing items into a small loop simulator and checks it stops with the exact message `[HALT-MONOTONICITY] |F|=5` before a third round. |
| **Nature** | test |
| **References** | Named in `tests/audit/_halt_emitter.py:6`; timing entry `tests/ci_support/timings.json:312`. |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. Shares the simulator with `test_regression_halt_pass1_fail2.py`, `test_slow_shrink_continues.py:54` and `test_synthetic_dnsp_dedup_not_regression.py:70`. |
| **Risk notes** | The simulator, `tests/audit/_halt_emitter.py`, lives under `tests/` and is imported by tests only; no production path (command, entry point, skill script, hook) reaches it. Docstring point 5 (lines 25-26) promises a check of the shipped contract table, but the section "Static schema / source guards" (lines 81-83) is empty and `REPO_ROOT` (line 43) is never used. |
| **Recommendation** | FLAG — STALE — tests a test-only model of the removed task-builder `SKILL.md §A.9` rule, and its promised check against shipped text is missing. The halt string does still appear in shipped agent and template text (grep `HALT-MONOTONICITY` group: `src/superclaude/agents/rf-qa.md`, `rf-qa-qualitative.md`, three templates). Action: either add the missing check against one of those files, or retire the four tests that share `_halt_emitter.py` together. |
| **Verification notes** | Read all 262 lines and `_halt_emitter.py` (193 lines). Grepped `_halt_emitter` across the live tree: 4 test importers, 0 in `src/`. Grepped the halt string in `src/`. Checked `REPO_ROOT` use. |

### `tests/audit/test_regression_halt_pass1_fail2.py`

| Field | Value |
|-------|-------|
| **What it does** | Feeds the same loop simulator two cases where an item that passed in round 1 fails in round 2, and checks the "regression" stop message fires first, with the exact wording, before the other stop rule is consulted. |
| **Nature** | test |
| **References** | Named in `tests/audit/_halt_emitter.py:7`; timing entry `tests/ci_support/timings.json:332`. |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Same as the previous file: tests-only simulator; docstring point 5 (lines 33-35) promises a shipped-text check that is not there (empty section at lines 133-135; `REPO_ROOT` line 53 and `REGRESSION_HALT_TEMPLATE` lines 71-74 are unused). |
| **Recommendation** | FLAG — STALE — same finding and same action as `test_monotonicity_halt_F_5_5_5.py`; decide both together with `_halt_emitter.py`. |
| **Verification notes** | Read all 383 lines. Confirmed the import target `tests/audit/_halt_emitter.py` exists and exports `CycleState`, `HaltLog`, `run_fix_cycle`. Checked unused names. Grepped the regression message in `src/`. |

### `tests/cli/eval/test_eval_lifecycle.py`

| Field | Value |
|-------|-------|
| **What it does** | Tests `run_eval`, the function that runs one evaluation through its seven steps (set up a temporary home, install hooks, start, send input, observe, check, clean up), including what happens when each step fails. |
| **Nature** | test |
| **References** | Timing entry `tests/ci_support/timings.json:544`. Imports `superclaude.cli.eval.runner`, `.config`, `.models`, `.hook_adapter` (lines 34-41), all present. |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. Its fake home and recording executor are near-copies of those in `test_runner_class.py:47-110`. |
| **Risk notes** | Removal drops the only direct tests of `run_eval` step ordering and failure handling (`src/superclaude/cli/eval/runner.py:179`). |
| **Recommendation** | KEEP — VERIFIED OK — live test of live code; both optional hooks in its helper are supplied by tests and consumed by the code. |
| **Verification notes** | Listed imports, definitions and call sites by grep. Confirmed `run_eval` at `runner.py:179` with `deploy_hooks` (`:191`) and `on_teardown_error` (`:192`). Confirmed call sites pass both. |
| **Wiring path** | `deploy_hooks`: Declaration `tests/cli/eval/test_eval_lifecycle.py:236` → Registration `:281`, `:348` (default no-op at `:251`) → Invocation `src/superclaude/cli/eval/runner.py:245`. `on_teardown_error`: Declaration `test_eval_lifecycle.py:237` → Registration `:609` → Invocation `runner.py:498`. In production `on_teardown_error` is supplied at `runner.py:950`. Complete. |

### `tests/cli/eval/test_mcp_retry_once.py`

| Field | Value |
|-------|-------|
| **What it does** | Tests the rule that an evaluation tagged as depending on an outside tool server is retried exactly once after a failure, both as a stand-alone rule and through the runner class. |
| **Nature** | test |
| **References** | Cited by `docs/eval/retry.md:198`; timing entry `tests/ci_support/timings.json:624`. Imports `superclaude.cli.eval.retry` and `.runner` (lines 40-47), both present. |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal drops the retry tests and leaves `docs/eval/retry.md:198` pointing at nothing. |
| **Recommendation** | KEEP — VERIFIED OK for the test. Side finding for the source file, not this test: the `home_factory` option of the runner class is supplied only by this test, never by production code (see wiring path). |
| **Verification notes** | Listed imports, classes and call sites by grep. Grepped `home_factory=` in `src/superclaude/cli/eval/*.py`: 0 call sites. Read the one production construction at `src/superclaude/cli/eval/commands.py:1469-1482`: it passes neither `home_factory` nor a retry policy. |
| **Wiring path** | Test helper: Declaration `home_factory: Callable[[], FakeHome] \| None = None` at `tests/cli/eval/test_mcp_retry_once.py:237` → Registration `:481`, `:515`, `:545` (`:612` passes `None` on purpose) → Invocation `src/superclaude/cli/eval/runner.py:874`. Source side: Declaration `runner.py:783` → Registration in production: MISSING (`commands.py:1469-1482` does not pass it) → Invocation `runner.py:873-874`. UNWIRED_DECLARATION on the source side: retry-with-a-fresh-home works only in tests. |

### `tests/cli/eval/test_panel_slots.py`

| Field | Value |
|-------|-------|
| **What it does** | Reads a design document under `.dev/designs/` and checks that its example reviewer panel and its table of model order still match two shipped data files, and that no forbidden model class appears in the panel. |
| **Nature** | test |
| **References** | Timing entry `tests/ci_support/timings.json:644`. Imports `_is_fable` and `validate_reflect_profile` from `superclaude.cli.review.panel` (line 27; defined at `src/superclaude/cli/review/panel.py:76`, `:80`). Reads `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md` (line 30, exists; headings found at `:164`, `:196`, `:645`, `:651`), `src/superclaude/cli/review/data/review-tiers.default.json` and `src/superclaude/skills/ccsession-tag/ccsession-models.json` (both exist). |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. Its own docstring (lines 13-16) says `policy_violations` is a stand-in to be replaced by a `superclaude lab` validator from issue 487; grep `superclaude lab|name="lab"` in `src/superclaude`: 0 hits, so that validator does not exist yet. |
| **Risk notes** | The test depends on a file under `.dev/`, a folder this audit treats as archive; moving or archiving that design document breaks five tests. Nothing in the test touches `superclaude.cli.eval`. |
| **Recommendation** | MOVE — MISPLACED — target `tests/cli/review/test_panel_slots.py` (the code under test is `superclaude.cli.review.panel`, not the eval package; note `tests/cli/review/` does not exist yet, so the alternative is `tests/cli/reflect/`, which already holds `test_panel_engine.py`). References to update: `tests/ci_support/timings.json:644`, and line 29 (`parents[3]` stays correct at the same depth). Also flag for the owner: a test in the suite should not depend on a `.dev/` design file. |
| **Verification notes** | Read all 211 lines. Confirmed the three input files and the four headings exist. Confirmed both imported functions exist. Grepped for the `lab` command. Globbed `tests/cli/review/*` (empty) and `tests/**/test_panel*.py`. |

### `tests/cli/eval/test_pty_lifecycle.py`

| Field | Value |
|-------|-------|
| **What it does** | Integration test that starts real child programs through the pseudo-terminal driver and the runner class: a prompt stub, a hanging stub that must be killed on timeout, and (when installed) the real `claude --help`. It also checks the eval package does not import the Anthropic library. |
| **Nature** | test |
| **References** | Timing entry `tests/ci_support/timings.json:672`. Imports `PtyDriver` from `superclaude.cli.eval` and the runner (lines 44-51), present. |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal drops the only end-to-end test of the pseudo-terminal driver with real child processes. |
| **Recommendation** | KEEP — VERIFIED OK — live test of live code. Minor: the helper's `deploy_hooks` option is never passed by any caller in this file. |
| **Verification notes** | Listed imports, definitions and call sites by grep. Grepped `deploy_hooks=` in the file: only the forwarding line `:321`. Confirmed `EvalRunner.__init__` takes `deploy_hooks` at `runner.py:776`. |
| **Wiring path** | Declaration `deploy_hooks: Callable[[Path], None] \| None = None` at `tests/cli/eval/test_pty_lifecycle.py:308` → Registration: MISSING (calls at `:360`, `:405`, `:471`, `:514` do not pass it; the default no-op at `:321` is always used) → Invocation `src/superclaude/cli/eval/runner.py:924-926` via `run_eval` `runner.py:245`. Unused test-helper option, harmless. |

### `tests/cli/eval/test_runner_class.py`

| Field | Value |
|-------|-------|
| **What it does** | Tests the runner class around `run_eval`: the result it returns, the line-by-line event log it writes, and the timeout that stops a hung observation. |
| **Nature** | test |
| **References** | Timing entries `tests/ci_support/timings.json:704` and `:4392`. Imports `superclaude.cli.eval.runner`, `.config`, `.models` (lines 29-35), present. |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. Fakes are near-copies of those in `test_eval_lifecycle.py`. |
| **Risk notes** | Removal drops the event-log and timeout tests of `EvalRunner` (`src/superclaude/cli/eval/runner.py:776`). |
| **Recommendation** | KEEP — VERIFIED OK — live test of live code. Minor: the helper's `deploy_hooks` option is never passed by any caller in this file. |
| **Verification notes** | Listed imports, definitions and call sites by grep. Grepped `deploy_hooks=` in the file: only `:208`. Confirmed the import target exists. |
| **Wiring path** | Declaration `deploy_hooks: Callable[[Path], None] \| None = None` at `tests/cli/eval/test_runner_class.py:194` → Registration: MISSING (ten `make_runner(` calls, `:242` to `:499`, none passes it; default no-op at `:208`) → Invocation `src/superclaude/cli/eval/runner.py:924-926`. Unused test-helper option, harmless. |

### `tests/cli/eval/test_signal_handling.py`

| Field | Value |
|-------|-------|
| **What it does** | Tests the cancel flag and the Ctrl-C / terminate handler of the eval runner, and that a cancelled or timed-out run asks the child process to stop. |
| **Nature** | test |
| **References** | Timing entry `tests/ci_support/timings.json:732`. Imports `superclaude.cli.eval.signal_handler` (lines 52-58) and the runner, present. |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal drops the cancellation tests. |
| **Recommendation** | KEEP — VERIFIED OK — live test of live code. Minor: the helper's `deploy_hooks` option is never passed by any caller in this file. |
| **Verification notes** | Listed imports, classes and call sites by grep. Grepped `deploy_hooks=` in the file: only `:403`. Pass 1 already confirmed `CancellationToken` and `SignalHandlerInstaller` at `signal_handler.py:56`, `:136`; I did not re-open that file. |
| **Wiring path** | Declaration `deploy_hooks: Optional[Callable[[Path], None]] = None` at `tests/cli/eval/test_signal_handling.py:389` → Registration: MISSING (six `_make_runner(` calls, `:435` to `:624`, none passes it; default no-op at `:403`) → Invocation `src/superclaude/cli/eval/runner.py:924-926`. Unused test-helper option, harmless. |

### `tests/cli/eval/test_validation_commands.py`

| Field | Value |
|-------|-------|
| **What it does** | Checks that the document `docs/eval/validation-commands.md` still names four release-check commands in order, mentions four log file names, and has seven required headings. It does not run the commands. |
| **Nature** | test |
| **References** | Named in `docs/eval/validation-commands.md:202`; timing entry `tests/ci_support/timings.json:760`. |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | The test only checks that strings are present, so it passes while the document is wrong. `EVIDENCE_ROOT` (lines 27-29) is defined and never used, so the four log files are never checked for existence. Document claims checked against the code: (1) the four log files under `.dev/releases/current/cliEval/evidence/T06.11/` (doc lines 45, 63, 81, 101): FALSE, the folder `.dev/releases/current/cliEval/` has no files; (2) `.dev/releases/current/cliEval/artifacts/D-0114/spec.md` (doc line 129): FALSE, missing; (3) `make dev` (doc line 175): FALSE, the `Makefile` has no `dev` target (grep `^dev:|make dev`: 0 hits; the target is `install`, `Makefile:6`); (4) `_new_run_id` at `commands.py:1326` and `_default_output_dir` at `:1339` (doc lines 139-140): functions exist, lines drifted to `:1324` and `:1337`; (5) `src/superclaude/cli/eval/pty/` lacks `__init__.py` (doc line 157): TRUE, the folder holds only `CHECKLIST.md` and `PROVENANCE.md`; (6) `tests/cli/eval/test_describe.py` and `test_doctor.py` exist: TRUE. |
| **Recommendation** | FLAG — BROKEN REFS — the test is live but guards a document whose four evidence links and one artifact link are dead and whose setup command does not exist. Action: fix the document (remove or restore the evidence links, replace `make dev` with `make install`), then either use `EVIDENCE_ROOT` in an existence check or delete the unused constant. |
| **Verification notes** | Read the test (154 lines) and the document (223 lines). Globbed the evidence folder and the artifact path. Grepped the `Makefile` for the `dev` target. Grepped both helper functions in `commands.py`. Globbed `src/superclaude/cli/eval/pty/*`. |

### `tests/cli/test_mcp_project_config.py`

| Field | Value |
|-------|-------|
| **What it does** | Guards that the repository's own tool-server configuration file, `.mcp.json`, does not register a local `auggie` server. If the file is absent the test returns at once. |
| **Nature** | test |
| **References** | Timing entry `tests/ci_support/timings.json:1052`. No other live mention (grep `test_mcp_project_config`). |
| **CI/CD usage** | Runs in the normal pytest job. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | `.mcp.json` does not exist at the repository root (glob: 0 files; no `.gitignore` entry for it either), so the test returns at lines 16-17 and currently asserts nothing. It is a tripwire that only becomes active if someone adds the file. Removal has no effect today. |
| **Recommendation** | KEEP — VERIFIED OK — a cheap forward guard (25 lines) for a rule that still holds (codebase search goes through the central proxy, per the docstring and issue 454). Suggest one small change for honesty: use `pytest.skip` instead of a silent `return`, so the report shows the check did not run. |
| **Verification notes** | Read all 26 lines. Globbed `.mcp.json` at the root: absent. Grepped `mcp\.json` in `.gitignore`, `Makefile`, `pyproject.toml`, `.github/`, `tests/**/*.py`: no creator of the file found. Confirmed the path depth `parents[2]` resolves to the repository root. |

### `tests/issue_pipeline/fixtures/recorded/OWNER-INPUT.md`

| Field | Value |
|-------|-------|
| **What it does** | A one-line record, `ISSUE: 452`, of which GitHub issue the owner named as the source for the recorded replies stored beside it. |
| **Nature** | data (provenance note for recorded fixtures) |
| **References** | Cited by the sibling `tests/issue_pipeline/fixtures/recorded/README.md:3` ("the one issue the owner named in `OWNER-INPUT.md`"). No test opens it: grep `OWNER-INPUT|OWNER_INPUT` in `tests/**/*.py`: 0 hits; `tests/issue_pipeline/test_reads.py:16` opens the folder but reads the JSON files only. |
| **CI/CD usage** | None. No mention in automation files. |
| **Superseded by / duplicates** | The same fact is restated in `README.md:3`. No superseding file found. |
| **Risk notes** | Removing it leaves `README.md:3` pointing at a missing file. No test impact. |
| **Recommendation** | KEEP — VERIFIED OK — a documented provenance record for three recorded fixture files that a live test reads; it costs one line and its only referrer explains it. |
| **Verification notes** | Read the file and the sibling `README.md` (17 lines). Grepped the name across the live tree. Checked `test_reads.py:16` for a folder loader that might read every file: it does not. `.dev/` history (`scout.md:2064`, `:2293`) shows it survived two later refactors. |

### `tests/issue_watch/conftest.py`

| Field | Value |
|-------|-------|
| **What it does** | Shared test doubles for the issue-watch tests: a fake clock, a fake command runner, stores that crash or fail on demand, a fake launcher, a builder for the watcher's dependencies, and a scripted fake GitHub. |
| **Nature** | test (pytest shared-fixture file, loaded by convention and by direct import) |
| **References** | Imported by `tests/issue_watch/test_audit.py:37`, `test_cli.py:41`, `:54`, `test_cli_e2e.py:27`, `test_concurrency.py:30`, `test_crash_injection.py:27`, `test_cycle.py:33`, `:59`. Imports `superclaude.cli.issue_watch` modules (lines 18-27). |
| **CI/CD usage** | Loaded by pytest for every test under `tests/issue_watch/` in the normal job. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removal breaks the whole `tests/issue_watch/` suite. |
| **Recommendation** | KEEP — VERIFIED OK — every optional callable in it is both supplied by a test and called. |
| **Verification notes** | Listed imports and definitions by grep; read lines 255-379 in full. Grepped call sites of `FakeLauncher(`, `make_deps(`, `GhWorld(`, `on_call=`, `which=`, `retry_outcomes=` across `tests/issue_watch/`. Did not read the remaining ~1,100 lines line by line. |
| **Wiring path** | `FakeLauncher.outcomes` (callable form): Declaration `conftest.py:274` → Registration `conftest.py:534`, `tests/issue_watch/test_cycle.py:5556` → Invocation `conftest.py:323`. `FakeLauncher.on_call`: Declaration `:277` → Registration `test_cycle.py:4171`, `test_concurrency.py:111` → Invocation `conftest.py:319`. `FakeLauncher.retry_outcomes`: Declaration `:278-280` → Registration `test_cycle.py:8549`, `test_crash_injection.py:419` → Invocation `conftest.py:349` (callable form) or `:352` (list form). `make_deps.which`: Declaration `:519` → Registration `conftest.py:823`, `test_concurrency.py:120` → Invocation: passed into the dependency bundle at `:538` and called by `launch.find_orca(..., which=self.which)` at `:877`. `GhWorld.which`: Declaration `:704` → Registration `test_cycle.py:4538`, `:5802` → Invocation `:823`, `:877`. Complete. |

### `tests/pr_submit/fixtures/rereview-then-decline.json`

| Field | Value |
|-------|-------|
| **What it does** | A six-line scenario description: findings, then the reviewer declines the second review, so the fallback reviewer should run and the round counter should stay at 0. |
| **Nature** | data (test fixture, unused) |
| **References** | No loader. Grep `rereview-then-decline` across the live tree: 1 hit, a docstring that says it "reuses the scenario shape" (`tests/pr_submit/test_loop_guard.py:190`) while building its inputs inline (`:192-209`). The fixture folder is read only by explicit name (`tests/pr_submit/conftest.py:29-33`, `:80`; `test_codex_reviews.py:650` lists two names); no `glob` or `iterdir` over `fixtures/` in `tests/pr_submit/*.py`. |
| **CI/CD usage** | None. No mention in automation files. |
| **Superseded by / duplicates** | Superseded in practice by the inline scenario at `tests/pr_submit/test_auggie_fallback.py:75-87`, which uses the same inputs (`max_rounds=2`, `rereview_outcome=["declined"]`) and asserts the same expected values (`fallback_engaged is True`, `round_counter == 0`). |
| **Risk notes** | No test reads it; removal has no known effect. It was planned in a design note (`.dev/brainstorms/20260610-234750-pr-review-auto-remediation/merged-spec-v1.1-addendum.md:338`, history only). |
| **Recommendation** | FLAG — STALE — unused fixture duplicated by an inline test. Action: delete it, or make `test_t1113_decline_at_s5_retrigger_poll_routes_to_fallback` load it with `load_fixture("rereview-then-decline.json")`. Evidence that would settle it: `uv run pytest tests/pr_submit -q` green after removal. Not DELETE because I could not run the suite and Pass 1 found about 30 such "planned to be loaded" fixtures that deserve one common decision. |
| **Verification notes** | Read the file. Grepped the name across the live tree. Grepped `load_fixture(`, `FIXTURES_DIR`, `.glob(`, `iterdir(` in `tests/pr_submit/*.py`. Read `test_loop_guard.py:175-219`, `test_auggie_fallback.py:66-91` and `test_codex_reviews.py:647-654`. |

## Broken References Found

- [ ] `tests/audit/test_evidence_bound_tb_add_8.py:12` -> `src/superclaude/skills/task-builder/SKILL.md` — docstring cites line 1073 of a removed skill file
- [ ] `tests/audit/test_evidence_bound_tb_add_8.py:13` -> `src/superclaude/skills/task-builder/SKILL.md` — docstring cites line 1826 of the same removed file
- [ ] `tests/audit/test_evidence_bound_tb_add_8.py:11` -> `src/superclaude/agents/rf-qa.md:310` — file exists, but the rule is now at line 368
- [ ] `docs/eval/validation-commands.md:45` -> `.dev/releases/current/cliEval/evidence/T06.11/01-targeted-pytest.log` — linked evidence log missing
- [ ] `docs/eval/validation-commands.md:63` -> `.dev/releases/current/cliEval/evidence/T06.11/02-make-verify-sync.log` — linked evidence log missing
- [ ] `docs/eval/validation-commands.md:81` -> `.dev/releases/current/cliEval/evidence/T06.11/03-eval-doctor.log` — linked evidence log missing
- [ ] `docs/eval/validation-commands.md:101` -> `.dev/releases/current/cliEval/evidence/T06.11/04-eval-run-E1.log` — linked evidence log missing
- [ ] `docs/eval/validation-commands.md:129` -> `.dev/releases/current/cliEval/artifacts/D-0114/spec.md` — linked artifact missing
- [ ] `docs/eval/validation-commands.md:175` -> `make dev` — no such target in `Makefile` (the target is `install`)
- [ ] `tests/cli/eval/test_validation_commands.py:27` -> `.dev/releases/current/cliEval/evidence/T06.11` — constant points at a missing folder and is never used
- [ ] `tests/cli/eval/test_panel_slots.py:13` -> `superclaude lab` — docstring names a validator command that does not exist in `src/superclaude`

## Remaining / Not Audited

- (none)

Limits of this audit: no test was run (no shell); `tests/issue_watch/conftest.py` and the five large eval test files were profiled from their imports, definitions and call sites plus targeted reads, not read line by line; `src/superclaude/cli/eval/signal_handler.py` was not re-opened (Pass 1 line numbers taken as given and said so).

## Summary
- KEEP: 10 | MOVE: 1 | DELETE: 0 | FLAG: 14 | Broken references: 11
