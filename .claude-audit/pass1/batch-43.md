# Batch 43 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/review/decide/eval/fixtures/runner_fakes.py` — [wiring] Shared test fakes, in use (imported at tests/review/decide/eval/test_runner.py:26). Lines 217 and 224 set `Callable | None = None` hooks as attributes inside `__init__`, not as signature parameters, so the trigger is borderline; Pass 2 should confirm tests set them.

## Keep (verified legitimate)

- `tests/recommend/test_cache.py` — tests the recommend lookup cache (pytest discovery, pyproject.toml:103-104; target src/superclaude/cli/recommend/cache.py exists, imported at line 16)
- `tests/recommend/test_cli_registration.py` — tests that the `recommend` command group is registered (pytest discovery; target src/superclaude/cli/main.py:578)
- `tests/recommend/test_dispatch.py` — tests recommend dispatch and cache round trip (pytest discovery; target src/superclaude/cli/recommend/dispatch.py exists, imported at line 18)
- `tests/recommend/test_eval_pipeline.py` — tests the recommend eval grader, aggregation and finalize (pytest discovery; targets eval_aggregate.py, eval_grader.py, eval_pipeline.py exist under src/superclaude/cli/recommend/)
- `tests/recommend/test_plugin_eval.py` — tests the plugin eval gate (pytest discovery; target src/superclaude/cli/recommend/plugin_eval.py exists, imported at line 15)
- `tests/recommend/test_routing_refresh.py` — static checks of the routing fixture against commands and skills (referenced by: docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:303; fixture tests/recommend/fixtures/routing_refresh_cases.json exists)
- `tests/recommend/test_start_rule_scenarios.py` — static checks of the start rule in the routing guide (pytest discovery; reads src/superclaude/core/HOW-WE-WORK.md and src/superclaude/skills/sc-recommend/SKILL.md, lines 19-20)
- `tests/recommend/test_telemetry.py` — tests the recommend telemetry appender (pytest discovery; target src/superclaude/cli/recommend/telemetry.py exists; fixture `events_path` at tests/recommend/conftest.py:22)
- `tests/release_prep/__init__.py` — empty package marker, needed for `from tests.release_prep.conftest import` (referenced by: tests/release_prep/test_check.py:5)
- `tests/release_prep/conftest.py` — shared stubs that load scripts/release_prep.py (pytest conftest convention; referenced by: tests/release_prep/test_check.py:5)
- `tests/release_prep/test_check.py` — tests the `check` subcommand of scripts/release_prep.py (referenced by: tests/skills/test_release_prep_recovery.py:14)
- `tests/release_prep/test_docs_sync.py` — tests the docs-update state of release prep (referenced by: docs/developer-guide/release-pipeline.md:146)
- `tests/release_prep/test_no_rerun.py` — tests that release prep prints no rerun command (pytest discovery; target scripts/release_prep.py exists; uses `world` and `call` fixtures at tests/release_prep/conftest.py:172,250)
- `tests/release_prep/test_nul_decode.py` — tests non-UTF-8 path handling in scripts/release_prep.py (pytest discovery; imports `rp` from tests/release_prep/conftest.py at line 10)
- `tests/release_prep/test_parity.py` — keeps repeated logic in release_prep.py equal to its sibling copies (referenced by: scripts/release_prep.py:91)
- `tests/release_prep/test_proof_selectors.py` — checks five `-k` selectors each match a test in this folder (pytest discovery; globs sibling `test_*.py` at line 26)
- `tests/release_prep/test_propose.py` — tests the `propose` subcommand of scripts/release_prep.py (referenced by: tests/skills/test_release_prep_runs_post_release.py:14)
- `tests/release_prep/test_script_rules.py` — whole-script rules for release_prep.py (referenced by: docs/developer-guide/release-pipeline.md:95)
- `tests/review/decide/eval/fixtures/synthetic_study.py` — builder of an invented study folder for score tests (referenced by: tests/review/decide/eval/test_score.py:15)
- `tests/review/decide/eval/test_calls.py` — tests call readers and run-state file (pytest discovery; target src/superclaude/cli/review/decide/eval/calls.py exists)
- `tests/review/decide/eval/test_case_audit.py` — tests `eval case-audit` (pytest discovery; target src/superclaude/cli/review/decide/eval/case_audit.py exists)
- `tests/review/decide/eval/test_case_view.py` — tests scoring with a separate case folder (pytest discovery; target src/superclaude/cli/review/decide/eval/case_view.py exists)
- `tests/review/decide/eval/test_cases.py` — tests case schemas and loader (referenced by: src/superclaude/cli/review/decide/eval/cases.py:15)
- `tests/review/decide/eval/test_cli_modes.py` — tests that eval subcommands write owner-only files (pytest discovery; target src/superclaude/cli/review/decide/eval/cli.py exists)
- `tests/review/decide/eval/test_evidence.py` — tests served-model evidence (pytest discovery; target src/superclaude/cli/review/decide/eval/evidence.py exists)
- `tests/review/decide/eval/test_freeze.py` — tests freeze, verify and the manifest (referenced by: tests/review/decide/test_decide_arm.py:26)
- `tests/review/decide/eval/test_harvest.py` — tests harvest and eligibility rules (pytest discovery; target src/superclaude/cli/review/decide/eval/harvest.py exists)
- `tests/review/decide/eval/test_judge.py` — tests judge prompt builder and pins three prompt file hashes (pytest discovery; targets judge.py and eval/data/*-prompt.md exist)
- `tests/review/decide/eval/test_leak.py` — tests leak checks and guards (pytest discovery; target src/superclaude/cli/review/decide/eval/leak.py exists)
- `tests/review/decide/eval/test_probes.py` — tests probe schema and `eval build-probes` (pytest discovery; target src/superclaude/cli/review/decide/eval/probes.py exists)
- `tests/review/decide/eval/test_proxy.py` — tests the per-call proxy with a stub server (pytest discovery; target src/superclaude/cli/review/decide/eval/proxy.py exists)
- `tests/review/decide/eval/test_report.py` — tests the report renderer (pytest discovery; target src/superclaude/cli/review/decide/eval/report.py exists)
- `tests/review/decide/eval/test_runner.py` — tests the supervisor and arm calls (referenced by: tests/review/decide/eval/test_runner_judge.py:29)
- `tests/review/decide/eval/test_runner_judge.py` — tests the judge command and calibration (referenced by: tests/review/decide/eval/test_case_view.py:28)
- `tests/review/decide/eval/test_score.py` — tests score computation (pytest discovery; target src/superclaude/cli/review/decide/eval/score.py exists)
- `tests/review/decide/eval/test_score_guards.py` — tests score-time guards (pytest discovery; target src/superclaude/cli/review/decide/eval/score.py exists)
- `tests/review/decide/eval/test_stats.py` — tests the statistics module (pytest discovery; target src/superclaude/cli/review/decide/eval/stats.py exists)
- `tests/review/decide/test_canary.py` — tests the holdback canary tool (pytest discovery; target src/superclaude/cli/review/decide/eval/canary.py exists)
- `tests/review/decide/test_cards.py` — tests cards, rendering and blind read (pytest discovery; targets pipeline/cards.py, render.py, blindread.py and skills/sc-decide-protocol/templates/card.json exist)
- `tests/review/decide/test_claims.py` — tests the claim check (pytest discovery; target src/superclaude/cli/review/decide/pipeline/claims.py exists)
- `tests/review/decide/test_contract.py` — tests the decide contract module (pytest discovery; target src/superclaude/cli/review/decide/contract.py exists)
- `tests/review/decide/test_contract_amendments.py` — tests contract amendments A1 to A9 (pytest discovery; targets contract.py and src/superclaude/cli/asks/decision_decide.py exist)
- `tests/review/decide/test_decide_arm.py` — tests the `decide` arm kind of the eval (pytest discovery; target src/superclaude/cli/review/decide/eval/decide_arm.py exists)
- `tests/review/decide/test_decide_permissions.py` — tests permission limits of a decide session, skipped without a `claude` command (pytest discovery; targets decide_arm.py, freeze.py, runner_env.py exist)
- `tests/review/decide/test_eval_templates.py` — tests the four decide-eval panel templates (pytest discovery; data files src/superclaude/cli/review/data/review-panel.decide-eval-*.json exist)
- `tests/review/decide/test_finalize.py` — tests `review decide finalize` (pytest discovery; command registered in src/superclaude/cli/review/decide/commands.py:24)
- `tests/review/decide/test_intake.py` — tests `review decide intake` (referenced by: tests/review/decide/test_decide_permissions.py:25)
- `tests/review/decide/test_layers.py` — tests the layer rule of the eval package (referenced by: tests/review/decide/eval/test_case_audit.py:31)
- `tests/review/decide/test_models_writer.py` — tests the decide model-call ledger (pytest discovery; target src/superclaude/cli/review/decide/pipeline/models.py exists)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none) Method note: the first 30 lines of all 50 files were read (`tests/release_prep/__init__.py` is empty). Import targets were checked by file existence, not by running the tests. Wiring grep (`Optional\[Callable|Callable.*\| None\s*=\s*None|_(REGISTRY|DISPATCH|HANDLERS|ROUTER|BUILDERS)`) over the three test folders found only the two runner_fakes.py lines.

## Summary

- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
