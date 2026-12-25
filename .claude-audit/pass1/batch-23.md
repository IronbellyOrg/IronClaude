# Batch 23 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/cli/pipeline/validation_text.py` — text helpers (`embed_inputs`, `sanitize_output`) for validation executors; no importer found: grep `validation_text|\bembed_inputs\b|\bsanitize_output\b` in `{src,tests,scripts}/**/*.py` hits only its own definitions; no successor identified.
- [ ] `src/superclaude/cli/recommend/models.py` — `RecommendConfig` path dataclass; no importer found: grep `RecommendConfig|recommend\.models|recommend import models` in `{src,tests,scripts}/**/*.py` hits only its own lines 1 and 20; the commands use their own default paths.
- [ ] `src/superclaude/cli/prompt_policy.py` — loads the packaged `BASH_INSPECTION_POLICY.md` "for generated prompts"; only importer is `tests/cli/test_bash_inspection_policy.py:8`; grep `prompt_policy` in `src/**/*.py` finds no runtime consumer.
- [ ] `src/superclaude/cli/pipeline/process.py` — [wiring] `ClaudeProcess` subprocess wrapper, used (`src/superclaude/cli/reflect/runner.py:31`); lines 97-99 take `on_spawn`/`on_signal`/`on_exit` as `Callable[...] | None = None`; wiring path needs verification.
- [ ] `src/superclaude/cli/pipeline/models.py` — [wiring] shared pipeline dataclasses, used (`src/superclaude/cli/pipeline/gates.py:18`); line 288 `cosmetic_remediator: Optional[CosmeticRemediator] = None` is an injectable callable Protocol (not a literal `Callable`); verify a consumer injects it.
- [ ] `src/superclaude/cli/reflect/ensemble.py` — [wiring] reflect Tier 2 ensemble driver, used (`src/superclaude/cli/reflect/runner.py:36`); lines 300 and 302 take `TransportFactory | None = None` and `AdversarialScoreFn | None = None` (Callable aliases, lines 120-121).

## Keep (verified legitimate)

- `src/superclaude/cli/pipeline/fmea_domains.py` — FMEA input-domain enumerator (referenced by: `src/superclaude/cli/pipeline/combined_m2_pass.py:23`)
- `src/superclaude/cli/pipeline/fmea_promotion.py` — promotes FMEA failure modes to deliverables (referenced by: `src/superclaude/cli/pipeline/__init__.py:54`)
- `src/superclaude/cli/pipeline/frontmatter.py` — single canonical frontmatter parser (referenced by: `src/superclaude/cli/pipeline/gates.py:17`)
- `src/superclaude/cli/pipeline/gates.py` — tiered gate validation (referenced by: `src/superclaude/cli/pipeline/trailing_gate.py:23`)
- `src/superclaude/cli/pipeline/guard_analyzer.py` — guard and sentinel detection (referenced by: `src/superclaude/cli/pipeline/guard_pass.py:19`)
- `src/superclaude/cli/pipeline/guard_pass.py` — guard analysis pass (referenced by: `src/superclaude/cli/pipeline/__init__.py:61`)
- `src/superclaude/cli/pipeline/guard_resolution.py` — guard_test deliverables and release gate rule 2 (referenced by: `src/superclaude/cli/pipeline/guard_pass.py:20`)
- `src/superclaude/cli/pipeline/invariant_pass.py` — invariant registry pass (referenced by: `src/superclaude/cli/pipeline/combined_m2_pass.py:29`)
- `src/superclaude/cli/pipeline/invariants.py` — invariant registry types and predicate check (referenced by: `src/superclaude/cli/pipeline/invariant_pass.py:16`)
- `src/superclaude/cli/pipeline/mutation_inventory.py` — write-path inventory per state variable (referenced by: `src/superclaude/cli/pipeline/invariant_pass.py:18`)
- `src/superclaude/cli/pipeline/state_detector.py` — state variable detection (referenced by: `src/superclaude/cli/pipeline/invariant_pass.py:19`)
- `src/superclaude/cli/pipeline/trailing_gate.py` — async trailing gate runner (referenced by: `src/superclaude/cli/pipeline/executor.py:20`)
- `src/superclaude/cli/pipeline/verification_emitter.py` — emits invariant_check deliverables (referenced by: `src/superclaude/cli/pipeline/invariant_pass.py:20`)
- `src/superclaude/cli/pragmatic_helper.py` — builds and checks the Pragmatic helper output style (referenced by: `Makefile:174`)
- `src/superclaude/cli/recommend/__init__.py` — recommend package, lazy `recommend_group` (referenced by: `src/superclaude/cli/main.py:576`)
- `src/superclaude/cli/recommend/best_model.py` — best-model tier selection (referenced by: `src/superclaude/cli/recommend/eval_pipeline.py:25`)
- `src/superclaude/cli/recommend/cache.py` — lookup-cache reader/writer (referenced by: `src/superclaude/cli/recommend/commands.py:66`)
- `src/superclaude/cli/recommend/commands.py` — Click group for `superclaude recommend` (referenced by: `src/superclaude/cli/recommend/__init__.py:14`)
- `src/superclaude/cli/recommend/dispatch.py` — hot-path dispatch core (referenced by: `src/superclaude/cli/recommend/commands.py:450`)
- `src/superclaude/cli/recommend/eval_aggregate.py` — per-model eval aggregation (referenced by: `src/superclaude/cli/recommend/eval_pipeline.py:27`)
- `src/superclaude/cli/recommend/eval_grader.py` — markdown grader for the eval pipeline (referenced by: `src/superclaude/cli/recommend/eval_pipeline.py:28`)
- `src/superclaude/cli/recommend/eval_pipeline.py` — eval pipeline driver (referenced by: `src/superclaude/cli/recommend/commands.py:267`)
- `src/superclaude/cli/recommend/plugin_eval.py` — plugin precondition check and adoption gate (referenced by: `src/superclaude/cli/recommend/commands.py:361`)
- `src/superclaude/cli/recommend/prompts.py` — classifier and cold-path prompt constants, read as a file by the skill (referenced by: `src/superclaude/skills/sc-recommend/SKILL.md:76`)
- `src/superclaude/cli/recommend/telemetry.py` — telemetry JSONL appender (referenced by: `src/superclaude/cli/recommend/commands.py:179`)
- `src/superclaude/cli/reflect/__init__.py` — reflect package init, loaded by convention (referenced by: `src/superclaude/cli/main.py:584`)
- `src/superclaude/cli/reflect/_diversity.py` — model and vendor diversity helpers (referenced by: `src/superclaude/cli/reflect/fallback.py:30`)
- `src/superclaude/cli/reflect/commands.py` — Click group for `superclaude reflect` (referenced by: `src/superclaude/cli/main.py:584`)
- `src/superclaude/cli/reflect/config.py` — reflect input resolution (referenced by: `src/superclaude/cli/reflect/runner.py:34`)
- `src/superclaude/cli/reflect/contract.py` — contract to verdict map (referenced by: `src/superclaude/cli/reflect/runner.py:35`)
- `src/superclaude/cli/reflect/fallback.py` — Tier 2 fallback ladder (referenced by: `src/superclaude/cli/reflect/ensemble.py:68`)
- `src/superclaude/cli/reflect/models.py` — reflect dataclasses and `Verdict` enum (referenced by: `src/superclaude/cli/reflect/contract.py:22`)
- `src/superclaude/cli/reflect/panel_lint.py` — contract lint for panel-run output directories (referenced by: `scripts/reflect_shadow_exit.py:50`)
- `src/superclaude/cli/reflect/runner.py` — reflect orchestrator and frontmatter write-back (referenced by: `src/superclaude/cli/reflect/commands.py:363`)
- `src/superclaude/cli/review/__init__.py` — `review` Click group, loads `*_cmd` modules by name with importlib (referenced by: `src/superclaude/cli/main.py:617`)
- `src/superclaude/cli/review/card_convert.py` — converts reviewer cards to findings-v2 (referenced by: `src/superclaude/cli/review/cluster_cmd.py:24`)
- `src/superclaude/cli/review/cluster.py` — path-aware clustering of findings (referenced by: `src/superclaude/cli/review/cluster_cmd.py:136`)
- `src/superclaude/cli/review/cluster_cmd.py` — `superclaude review cluster` command (referenced by: `src/superclaude/cli/review/__init__.py:26`, the importlib name list)
- `src/superclaude/cli/review/decide/__init__.py` — decide package init, loaded by convention (referenced by: `src/superclaude/cli/review/decide_cmd.py:5`)
- `src/superclaude/cli/review/decide/commands.py` — `decide` Click group (referenced by: `src/superclaude/cli/review/decide_cmd.py:5`)
- `src/superclaude/cli/review/decide/contract.py` — request/row/reply validation, result.json writer (referenced by: `src/superclaude/cli/review/decide/eval/cases.py:36`)
- `src/superclaude/cli/review/decide/eval/__init__.py` — eval package init, loaded by convention (referenced by: `src/superclaude/cli/review/decide/commands.py:19`)
- `src/superclaude/cli/review/decide/eval/_proc.py` — read-only external command helper (referenced by: `src/superclaude/cli/review/decide/eval/cases.py:37`)
- `src/superclaude/cli/review/decide/eval/calls.py` — call rows and run-state file (referenced by: `src/superclaude/cli/review/decide/eval/evidence.py:45`)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none) Method note: the first 25 lines of all 50 files were read; references were searched in `src/`, `tests/`, `scripts/`, plus `Makefile`, `pyproject.toml`, `plugins/` and `docs/` for the uncertain files; `.dev/` was not searched.

## Summary

- DELETE: 0 | REVIEW: 6 | KEEP: 44 | .gitignore: 0
