# Batch 24 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- [ ] `src/superclaude/cli/vocabulary.py` — Word lists for a removed scanner; 0 imports (pattern `(from|import)\s+[\w.]*\bvocabulary\b`), no dynamic loading; `PROJECT_INDEX.json:93` lists it.

## Need Decision
- [ ] `src/superclaude/cli/swarm/dispatch.py` — [wiring] Optional function `transport_for_slot` defaults to None (line 338); used by `reflect/ensemble.py:43`.
- [ ] `src/superclaude/cli/swarm/preflight.py` — [wiring] Optional function `target_loader` defaults to None (line 1641); used by `reflect/ensemble.py:57`.
- [ ] `src/superclaude/cli/swarm/reduce.py` — [wiring] Lookup table `_MODE_DISPATCH` (line 268), optional `merge_callable` (line 555); used by `reflect/ensemble.py:58`.
- [ ] `src/superclaude/cli/swarm/recipes/__init__.py` — [wiring] `REGISTRY` lookup table of output-reshaping recipes (line 183); used by `lenses/_validate.py:14`.
- [ ] `src/superclaude/cli/swarm/lenses/_validate.py` — [wiring] Optional function `file_resolver` defaults to None (lines 543, 626); used by `swarm/commands.py:23`.
- [ ] `src/superclaude/commands/__init__.py` — Empty Python package marker in the installed commands folder; no references found, but packaging may rely on it.

## Keep (verified legitimate)
- `src/superclaude/cli/swarm/config.py` — `src/superclaude/cli/reflect/ensemble.py:42`
- `src/superclaude/cli/swarm/lenses/__init__.py` — `src/superclaude/cli/swarm/commands.py:47`
- `src/superclaude/cli/swarm/lenses/bare_review.py` — `src/superclaude/cli/swarm/lenses/__init__.py:50`
- `src/superclaude/cli/swarm/lenses/doc_completeness.py` — `src/superclaude/cli/swarm/lenses/__init__.py:51`
- `src/superclaude/cli/swarm/lenses/edge_case_hunt.py` — `src/superclaude/cli/swarm/lenses/__init__.py:54`
- `src/superclaude/cli/swarm/lenses/feasibility_probe.py` — `src/superclaude/cli/swarm/lenses/__init__.py:57`
- `src/superclaude/cli/swarm/lenses/refactor_find.py` — `src/superclaude/cli/swarm/lenses/__init__.py:60`
- `src/superclaude/cli/swarm/lenses/reflect_review.py` — `src/superclaude/cli/swarm/lenses/__init__.py:63`
- `src/superclaude/cli/swarm/lenses/spec_completeness.py` — `src/superclaude/cli/swarm/lenses/__init__.py:64`
- `src/superclaude/cli/swarm/lenses/troubleshoot_hypothesis.py` — `src/superclaude/cli/swarm/lenses/__init__.py:67`
- `src/superclaude/cli/swarm/logging_.py` — `src/superclaude/cli/swarm/dispatch.py:112`
- `src/superclaude/cli/swarm/merge.py` — `src/superclaude/cli/swarm/reduce.py:323`
- `src/superclaude/cli/swarm/models.py` — `src/superclaude/cli/reflect/_diversity.py:5`
- `src/superclaude/cli/swarm/normalize.py` — `src/superclaude/cli/reflect/ensemble.py:56`
- `src/superclaude/cli/swarm/recipes/_primitives.py` — `src/superclaude/cli/swarm/recipes/bare_review_v1.py:69`
- `src/superclaude/cli/swarm/recipes/bare_review_v1.py` — `src/superclaude/cli/swarm/recipes/__init__.py:159`
- `src/superclaude/cli/swarm/recipes/custom.py` — `src/superclaude/cli/swarm/recipes/__init__.py:160`
- `src/superclaude/cli/swarm/recipes/findings_table_v1.py` — `src/superclaude/cli/swarm/recipes/__init__.py:168`
- `src/superclaude/cli/swarm/recipes/hypothesis_table_v1.py` — `src/superclaude/cli/swarm/recipes/__init__.py:173`
- `src/superclaude/cli/swarm/recipes/passthrough.py` — `src/superclaude/cli/swarm/recipes/__init__.py:178`
- `src/superclaude/cli/swarm/recipes/verdict_only_v1.py` — `src/superclaude/cli/swarm/recipes/__init__.py:181`
- `src/superclaude/cli/swarm/schema.py` — `src/superclaude/cli/swarm/commands.py:60`
- `src/superclaude/cli/swarm/state.py` — `src/superclaude/cli/swarm/logging_.py:60`
- `src/superclaude/cli/swarm/tmux.py` — `src/superclaude/cli/swarm/commands.py:1275`
- `src/superclaude/cli/swarm/transports/__init__.py` — `src/superclaude/cli/reflect/ensemble.py:59`
- `src/superclaude/cli/swarm/transports/openai_compat.py` — `src/superclaude/cli/reflect/ensemble.py:60`
- `src/superclaude/cli/swarm/transports/stub.py` — `src/superclaude/cli/reflect/ensemble.py:61`
- `src/superclaude/cli/swarm/tui.py` — `src/superclaude/cli/swarm/commands.py:2004`
- `src/superclaude/cli/sweep/__init__.py` — `src/superclaude/cli/asks/commands.py:16`
- `src/superclaude/cli/sweep/ask_format.py` — `src/superclaude/cli/asks/commands.py:16`
- `src/superclaude/cli/sweep/asks.py` — `src/superclaude/cli/asks/decision_commands.py:40`
- `src/superclaude/cli/sweep/classify.py` — `src/superclaude/cli/coord_watch/observation.py:29`
- `src/superclaude/cli/sweep/commands.py` — `src/superclaude/cli/contract.py:26`
- `src/superclaude/cli/sweep/contract.py` — `src/superclaude/cli/asks/relay.py:31`
- `src/superclaude/cli/sweep/inbox_source.py` — `src/superclaude/cli/sweep/module.py:44`
- `src/superclaude/cli/sweep/ledger.py` — `src/superclaude/cli/asks/commands.py:17`
- `src/superclaude/cli/sweep/models.py` — `src/superclaude/cli/contract.py:27`
- `src/superclaude/cli/sweep/module.py` — `src/superclaude/cli/engine/registry.py:14`
- `src/superclaude/cli/sweep/pr_source.py` — `src/superclaude/cli/sweep/module.py:44`
- `src/superclaude/cli/sweep/probes.py` — `src/superclaude/cli/asks/commands.py:16`
- `src/superclaude/cli/sweep/report.py` — `src/superclaude/cli/asks/decision_ingest.py:90`
- `src/superclaude/cli/sweep/scope.py` — `src/superclaude/cli/asks/relay.py:32`
- `src/superclaude/contracts/__init__.py` — `src/superclaude/cli/observe/sweepfile.py:21`

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 1 | REVIEW: 6 | KEEP: 43 | .gitignore: 0
