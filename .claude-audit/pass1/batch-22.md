# Batch 22 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/cli/issue_watch/github.py` — [wiring] builds every `gh` call of the issue watcher; `on_fail: Callable[[Reply], Read] | None = None` at line 878 needs wiring check. Otherwise used (src/superclaude/cli/issue_watch/cycle.py:27).
- [ ] `src/superclaude/cli/observe/commands.py` — [wiring] `superclaude observe` command; injectable `runner`, `discover`, `size`, `screen_factory` fields default to None (lines 152-160). Otherwise used (src/superclaude/cli/main.py:621).
- [ ] `src/superclaude/cli/observe/decision_adapter.py` — dashboard adapter for the decision ledger; no importer in `src/` (grep `decision_adapter`: only tests/observe/test_decision_adapter.py:21 and docs). Its docstring says the answer path is not released.
- [ ] `src/superclaude/cli/pipeline/combined_m2_pass.py` — invariant plus failure-mode pass; `run_combined_m2_pass` has 0 callers outside `cli/pipeline` in src, scripts, plugins. Only re-exported (pipeline/__init__.py:23) and tested (tests/pipeline/test_combined_m2_pass.py:13).
- [ ] `src/superclaude/cli/pipeline/conflict_detector.py` — writer/reader conflict detector; `detect_conflicts` called only by pipeline/dataflow_pass.py:22, which itself has no production caller. Re-exported at pipeline/__init__.py:24, tested.
- [ ] `src/superclaude/cli/pipeline/conflict_review.py` — file-overlap check for remediation; `review_conflicts` and `detect_file_overlap` have 0 callers outside the file in src. Only pipeline/__init__.py:25 and tests/pipeline/test_conflict_review.py:10.
- [ ] `src/superclaude/cli/pipeline/contract_extractor.py` — implicit contract extractor; used only by conflict_detector.py:21 and dataflow_pass.py:23, a chain with no production caller. Re-exported at pipeline/__init__.py:31, tested.
- [ ] `src/superclaude/cli/pipeline/dataflow_graph.py` — data flow graph builder; used only by contract_extractor.py:21 and dataflow_pass.py:27, a chain with no production caller. Re-exported at pipeline/__init__.py:32, tested.
- [ ] `src/superclaude/cli/pipeline/dataflow_pass.py` — data flow tracing pass; `run_dataflow_tracing_pass` has 0 callers outside its own file in src, scripts, plugins. Only pipeline/__init__.py:39 and tests/pipeline/test_dataflow_pass.py:11.
- [ ] `src/superclaude/cli/pipeline/deliverables.py` — behavioral detection and decomposition; `decompose_deliverables` has 0 production callers; `is_behavioral` is used only by pipeline/fmea_domains.py:17. Re-exported at pipeline/__init__.py:40.
- [ ] `src/superclaude/cli/pipeline/diagnostic_chain.py` — failure diagnosis chain; `run_diagnostic_chain` has 0 callers outside the file in src. Only pipeline/__init__.py:41 and tests/pipeline/test_diagnostic_chain.py:10.
- [ ] `src/superclaude/cli/pipeline/executor.py` — generic step sequencer with injected callbacks; grep `execute_pipeline` in src/superclaude finds no caller outside `cli/pipeline`. Only pipeline/__init__.py:47 and tests/pipeline/test_executor.py:7.
- [ ] `src/superclaude/cli/pipeline/fmea_classifier.py` — failure-mode classifier; used only by combined_m2_pass.py:18 and fmea_promotion.py:17, a chain with no production caller. Re-exported at pipeline/__init__.py:48, tested.

## Keep (verified legitimate)

- `src/superclaude/cli/issue_pipeline/handoff.py` — handoff record model and reader (referenced by: src/superclaude/cli/issue_pipeline/cli.py:29)
- `src/superclaude/cli/issue_pipeline/plan_hash.py` — SHA-256 over plan files (referenced by: src/superclaude/cli/issue_pipeline/approval_line.py:18)
- `src/superclaude/cli/issue_pipeline/reads.py` — GitHub comment reads as booleans and ids (referenced by: src/superclaude/cli/issue_pipeline/cli.py:31)
- `src/superclaude/cli/issue_pipeline/release.py` — releases a bound worker from the launch guard (referenced by: src/superclaude/cli/issue_pipeline/cli.py:32)
- `src/superclaude/cli/issue_pipeline/route_floor.py` — pure rules judging next-steps.md (referenced by: src/superclaude/cli/issue_pipeline/cli.py:33)
- `src/superclaude/cli/issue_pipeline/stage_predicates.py` — plan-stage approval predicates (referenced by: src/superclaude/cli/issue_pipeline/reads.py:45)
- `src/superclaude/cli/issue_pipeline/stage_steps.py` — stage-claim check of next-steps.md (referenced by: src/superclaude/cli/issue_pipeline/discover.py:37)
- `src/superclaude/cli/issue_watch/__init__.py` — empty package marker, loaded by convention (package imported at: src/superclaude/cli/main.py:588)
- `src/superclaude/cli/issue_watch/audit.py` — audit log writer and reason table (referenced by: src/superclaude/cli/issue_watch/cycle.py:27)
- `src/superclaude/cli/issue_watch/cli.py` — `superclaude issue-watch` command group (referenced by: src/superclaude/cli/main.py:588)
- `src/superclaude/cli/issue_watch/cycle.py` — one poll cycle of the watcher (referenced by: src/superclaude/cli/issue_watch/cli.py:30)
- `src/superclaude/cli/issue_watch/defaults.py` — central watcher defaults file reader (referenced by: src/superclaude/cli/issue_watch/dispatch.py:46)
- `src/superclaude/cli/issue_watch/dispatch.py` — sweep over every Orca repository (referenced by: src/superclaude/cli/issue_watch/cli.py:30)
- `src/superclaude/cli/issue_watch/first_run.py` — first-run checks of a generated config (referenced by: src/superclaude/cli/issue_watch/dispatch.py:47)
- `src/superclaude/cli/issue_watch/generate.py` — generates a repository's watcher config (referenced by: src/superclaude/cli/issue_watch/dispatch.py:48)
- `src/superclaude/cli/issue_watch/launch.py` — finds Orca and launches a claim session (referenced by: src/superclaude/cli/issue_watch/cycle.py:28)
- `src/superclaude/cli/issue_watch/predicates.py` — pure watcher predicates (referenced by: src/superclaude/cli/issue_watch/github.py:22)
- `src/superclaude/cli/issue_watch/record.py` — dispatch record store (referenced by: src/superclaude/cli/issue_pipeline/approval_record.py:33)
- `src/superclaude/cli/issue_watch/repo_init.py` — creates the trigger label, checks the Approved field (referenced by: src/superclaude/cli/issue_watch/dispatch.py:45)
- `src/superclaude/cli/issue_watch/repos.py` — lists usable Orca repositories (referenced by: src/superclaude/cli/issue_watch/dispatch.py:51)
- `src/superclaude/cli/issue_watch/runner.py` — the one subprocess runner of the watcher (referenced by: src/superclaude/cli/issue_watch/cycle.py:31)
- `src/superclaude/cli/main.py` — CLI entry point (referenced by: pyproject.toml:66, `superclaude = "superclaude.cli.main:main"`)
- `src/superclaude/cli/observe/__init__.py` — package marker with docstring, loaded by convention (package imported at: src/superclaude/cli/main.py:621)
- `src/superclaude/cli/observe/adapter.py` — read-only edge to the Orca CLI (referenced by: src/superclaude/cli/observe/collector.py:16)
- `src/superclaude/cli/observe/collector.py` — polling loop publishing cycle results (referenced by: src/superclaude/cli/observe/commands.py:28)
- `src/superclaude/cli/observe/export.py` — text record and JSON snapshot export (referenced by: src/superclaude/cli/observe/commands.py:29)
- `src/superclaude/cli/observe/fixtures/__init__.py` — package marker for fixture JSON (loaded by `resources.files(FIXTURE_PACKAGE)`: src/superclaude/cli/observe/parse.py:807, name set at parse.py:749)
- `src/superclaude/cli/observe/keys.py` — POSIX key reader (referenced by: src/superclaude/cli/observe/commands.py:398, lazy import)
- `src/superclaude/cli/observe/parse.py` — worker-list page parsing and merge (referenced by: src/superclaude/cli/observe/collector.py:17)
- `src/superclaude/cli/observe/questions.py` — question retention store (referenced by: src/superclaude/cli/observe/collector.py:28)
- `src/superclaude/cli/observe/render.py` — screen renderer (referenced by: src/superclaude/cli/observe/commands.py:38)
- `src/superclaude/cli/observe/sanitize.py` — text sanitizer for untrusted text (referenced by: src/superclaude/cli/observe/adapter.py:22)
- `src/superclaude/cli/observe/sweepfile.py` — reader of the sweep's JSON file (referenced by: src/superclaude/cli/observe/collector.py:29)
- `src/superclaude/cli/observe/terminal.py` — terminal policy, colour and width (referenced by: src/superclaude/cli/observe/render.py:24)
- `src/superclaude/cli/observe/theme.py` — colour role tables (referenced by: src/superclaude/cli/observe/render.py:32)
- `src/superclaude/cli/observe/view.py` — view model (referenced by: src/superclaude/cli/observe/export.py:18)
- `src/superclaude/cli/pipeline/__init__.py` — package init re-exporting the pipeline API; runs on every `superclaude.cli.pipeline.*` import (referenced by: src/superclaude/cli/reflect/runner.py:31)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 30 lines of all 50 files were read; `issue_watch/__init__.py` is empty. Reference greps covered `src/`, `tests/`, `scripts/`, `plugins/`; `docs/` only for `decision_adapter`; `.dev/` was not searched.
- Method note: `src/superclaude/cli/issue_watch/record.py:494` has `migrations: Mapping[int, Callable[[dict], dict]] | None = None`; this is a mapping of callables, not a callable parameter, so it was not flagged as wiring.
- Method note: the ten `cli/pipeline` modules under Need Decision cannot be removed alone, because `pipeline/__init__.py` imports each of them and that file runs for every live import of `superclaude.cli.pipeline.models`, `.process` and `.frontmatter`.

## Summary

- DELETE: 0 | REVIEW: 13 | KEEP: 37 | .gitignore: 0
