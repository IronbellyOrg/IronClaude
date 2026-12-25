# Batch 25 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/cli/review/manifest.py` — [wiring] Reflect panel run manifest. `commit: Callable[...] | None = None` at manifest.py:518 needs its wiring path checked. Otherwise KEEP (imported by src/superclaude/cli/review/manifest_cmd.py:16).
- [ ] `src/superclaude/cli/swarm/dispatch.py` — [wiring] Wave 1 swarm dispatcher. `transport_for_slot: Optional[Callable[[int], Transport]] = None` at dispatch.py:338. Otherwise KEEP (imported by src/superclaude/cli/reflect/ensemble.py:43).
- [ ] `src/superclaude/cli/swarm/lenses/_validate.py` — [wiring] Lens validator. `recipe_checker`, `file_resolver` and `strategy_checker` are Optional callable aliases defaulting to None (_validate.py:542-544, 625-627). Otherwise KEEP (imported by src/superclaude/cli/swarm/commands.py:48).
- [ ] `src/superclaude/cli/swarm/preflight.py` — [wiring] Wave 0 preflight gate. `target_loader: Optional[Callable[[str], bytes]] = None` at preflight.py:1641. Otherwise KEEP (imported by src/superclaude/cli/swarm/dispatch.py:114).
- [ ] `src/superclaude/cli/swarm/recipes/__init__.py` — [wiring] Recipe protocol and module-level `REGISTRY` dict at recipes/__init__.py:183 (open to extension at import time). Otherwise KEEP (imported by src/superclaude/cli/swarm/normalize.py:83).
- [ ] `src/superclaude/cli/swarm/reduce.py` — [wiring] Wave 3 reducer. Module-level `_MODE_DISPATCH` dict at reduce.py:268 and `merge_callable: Optional[MergeCallable] = None` at reduce.py:555. Otherwise KEEP (imported by src/superclaude/cli/reflect/ensemble.py:58).

## Keep (verified legitimate)

- `src/superclaude/cli/review/grader_eval/scorecard.py` — builds the grader study scores (referenced by: src/superclaude/cli/review/grader_eval_cmd.py:17)
- `src/superclaude/cli/review/grader_eval/scoring.py` — consistency and quality measures (referenced by: src/superclaude/cli/review/grader_eval/scorecard.py:17)
- `src/superclaude/cli/review/grader_eval/validity.py` — call validity rules of the grader study (referenced by: src/superclaude/cli/review/grader_eval/runner.py:38)
- `src/superclaude/cli/review/grader_eval_cmd.py` — `superclaude review grader-eval` command (referenced by: src/superclaude/cli/review/__init__.py:32, loaded by name with importlib at line 35)
- `src/superclaude/cli/review/grader_select.py` — grader selection with family separation (referenced by: src/superclaude/cli/review/grader_eval_cmd.py:19)
- `src/superclaude/cli/review/ledger.py` — typed finding ledger (referenced by: src/superclaude/cli/review/ledger_cmd.py:11)
- `src/superclaude/cli/review/ledger_cmd.py` — `superclaude review ledger` command (referenced by: src/superclaude/cli/review/__init__.py:22, importlib loader at line 35)
- `src/superclaude/cli/review/manifest_cmd.py` — `superclaude review manifest` command (referenced by: src/superclaude/cli/review/__init__.py:28, importlib loader at line 35)
- `src/superclaude/cli/review/merge_cmd.py` — `superclaude review merge` command (referenced by: src/superclaude/cli/review/__init__.py:21, importlib loader at line 35)
- `src/superclaude/cli/review/panel.py` — reviewer panel template and tier resolution (referenced by: src/superclaude/cli/review/panel_cmd.py:10)
- `src/superclaude/cli/review/panel_cmd.py` — `superclaude review panel` command (referenced by: src/superclaude/cli/review/__init__.py:20, importlib loader at line 35)
- `src/superclaude/cli/review/safety_cmd.py` — `superclaude review safety-scan` command (referenced by: src/superclaude/cli/review/__init__.py:29, importlib loader at line 35)
- `src/superclaude/cli/review/safety_route.py` — safety word scan of row text (referenced by: src/superclaude/cli/review/safety_cmd.py:11)
- `src/superclaude/cli/review/telemetry.py` — review telemetry records and SQLite loader (referenced by: src/superclaude/cli/review/telemetry_cmd.py:10)
- `src/superclaude/cli/review/telemetry_cmd.py` — `superclaude review telemetry` command (referenced by: src/superclaude/cli/review/__init__.py:23, importlib loader at line 35)
- `src/superclaude/cli/review/verify_cmd.py` — `superclaude review verify-citations` command (referenced by: src/superclaude/cli/review/__init__.py:27, importlib loader at line 35)
- `src/superclaude/cli/swarm/__init__.py` — `superclaude swarm` Click group (referenced by: src/superclaude/cli/main.py:572)
- `src/superclaude/cli/swarm/atomic.py` — shared atomic byte write (referenced by: src/superclaude/cli/swarm/normalize.py:81)
- `src/superclaude/cli/swarm/commands.py` — swarm subcommand implementations (referenced by: src/superclaude/cli/swarm/__init__.py:136)
- `src/superclaude/cli/swarm/config.py` — frozen swarm run configuration (referenced by: src/superclaude/cli/reflect/ensemble.py:42)
- `src/superclaude/cli/swarm/lenses/__init__.py` — `LENSES` lens aggregator (referenced by: src/superclaude/cli/swarm/commands.py:47)
- `src/superclaude/cli/swarm/lenses/bare_review.py` — bare-review lens entry (referenced by: src/superclaude/cli/swarm/lenses/__init__.py:50)
- `src/superclaude/cli/swarm/lenses/doc_completeness.py` — doc-completeness lens entry (referenced by: src/superclaude/cli/swarm/lenses/__init__.py:51)
- `src/superclaude/cli/swarm/lenses/edge_case_hunt.py` — edge-case-hunt lens entry (referenced by: src/superclaude/cli/swarm/lenses/__init__.py:54)
- `src/superclaude/cli/swarm/lenses/feasibility_probe.py` — feasibility-probe lens entry (referenced by: src/superclaude/cli/swarm/lenses/__init__.py:57)
- `src/superclaude/cli/swarm/lenses/refactor_find.py` — refactor-find lens entry (referenced by: src/superclaude/cli/swarm/lenses/__init__.py:60)
- `src/superclaude/cli/swarm/lenses/reflect_review.py` — reflect-review lens entry (referenced by: src/superclaude/cli/swarm/lenses/__init__.py:63)
- `src/superclaude/cli/swarm/lenses/spec_completeness.py` — spec-completeness lens entry (referenced by: src/superclaude/cli/swarm/lenses/__init__.py:64)
- `src/superclaude/cli/swarm/lenses/troubleshoot_hypothesis.py` — troubleshoot-hypothesis lens entry (referenced by: src/superclaude/cli/swarm/lenses/__init__.py:67)
- `src/superclaude/cli/swarm/logging_.py` — JSONL and Markdown event logger (referenced by: src/superclaude/cli/swarm/dispatch.py:112)
- `src/superclaude/cli/swarm/merge.py` — mechanical merge of worker sections (referenced by: src/superclaude/cli/swarm/reduce.py:323)
- `src/superclaude/cli/swarm/models.py` — swarm dataclasses (referenced by: src/superclaude/cli/swarm/commands.py:52)
- `src/superclaude/cli/swarm/normalize.py` — Wave 2 normalize dispatcher (referenced by: src/superclaude/cli/reflect/ensemble.py:56)
- `src/superclaude/cli/swarm/recipes/_primitives.py` — shared text helpers for recipes (referenced by: src/superclaude/cli/swarm/recipes/bare_review_v1.py:69)
- `src/superclaude/cli/swarm/recipes/bare_review_v1.py` — bare-review-v1 recipe (referenced by: src/superclaude/cli/swarm/recipes/__init__.py:159)
- `src/superclaude/cli/swarm/recipes/custom.py` — `custom-py:` dynamic recipe loader (referenced by: src/superclaude/cli/swarm/recipes/__init__.py:160)
- `src/superclaude/cli/swarm/recipes/findings_table_v1.py` — findings table recipe (referenced by: src/superclaude/cli/swarm/recipes/__init__.py:168)
- `src/superclaude/cli/swarm/recipes/hypothesis_table_v1.py` — hypothesis table recipe (referenced by: src/superclaude/cli/swarm/recipes/__init__.py:173)
- `src/superclaude/cli/swarm/recipes/passthrough.py` — raw passthrough recipe (referenced by: src/superclaude/cli/swarm/recipes/__init__.py:178)
- `src/superclaude/cli/swarm/recipes/verdict_only_v1.py` — verdict-only recipe (referenced by: src/superclaude/cli/swarm/recipes/__init__.py:181)
- `src/superclaude/cli/swarm/schema.py` — JobSpec JSON Schema and validators (referenced by: src/superclaude/cli/swarm/preflight.py:75)
- `src/superclaude/cli/swarm/state.py` — atomic swarm state persistence (referenced by: src/superclaude/cli/swarm/preflight.py:104)
- `src/superclaude/cli/swarm/tmux.py` — tmux session helpers for detached runs (referenced by: src/superclaude/cli/swarm/commands.py:1276)
- `src/superclaude/cli/swarm/transports/__init__.py` — Transport protocol (referenced by: src/superclaude/cli/swarm/dispatch.py:115)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 22 to 25 lines of all 50 files were read, except `swarm/recipes/__init__.py` (lines 1-25 and 150-219) and `swarm/lenses/__init__.py` (lines 1-80). References were searched with ripgrep over `src/superclaude`, `tests` and `scripts` for the dotted module names (`superclaude.cli.swarm.*`, `superclaude.cli.review ... import <module>`); `docs/`, `plugins/` and `.dev/` were not searched because every file already had an active import. The wiring check used pattern searches for `Optional[Callable`, `Callable ... | None = None`, Optional callable aliases and `*_REGISTRY`/`*_DISPATCH`/`*_HANDLERS`/`*_ROUTER`/`*_BUILDERS` names; a callable parameter typed through an alias with an unusual name could have been missed.

## Summary

- DELETE: 0 | REVIEW: 6 | KEEP: 44 | .gitignore: 0
