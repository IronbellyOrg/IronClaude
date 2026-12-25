# Batch 51 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/troubleshoot/backtest/conftest.py` — pytest loads it by convention, but its only two fixtures (`replay_scratch_root`, `catch_rate_output_dir`) have no user: grep `replay_scratch_root|catch_rate_output_dir` over tests/, src/, scripts/, docs/ gives 2 hits, both the definitions (lines 21, 41).

## Keep (verified legitimate)

- `tests/swarm/test_worker_state_event.py` — tests the swarm worker result, state and event records (pytest `tests/**/test_*.py`; target `src/superclaude/cli/swarm/models.py:1026`, imported at line 75; run by `.github/workflows/test.yml:201`)
- `tests/swarm/test_workerspec.py` — tests the swarm worker settings record (pytest discovery; imports `superclaude.cli.swarm.models` at line 26, target `src/superclaude/cli/swarm/models.py:154`)
- `tests/sweep/__init__.py` — empty package marker, needed for cross-test imports (referenced by: `tests/sweep/test_ledger_input.py:18`, `tests/sweep/test_quiet_publication.py:22`)
- `tests/sweep/conftest.py` — shared sweep fixtures and the no-subprocess guard (pytest conftest convention; fixtures used at `tests/sweep/test_module_stages.py:30`)
- `tests/sweep/test_asks.py` — tests reading open questions from a transcript tail (pytest discovery; target `src/superclaude/cli/sweep/asks.py`, imported at line 19)
- `tests/sweep/test_classify.py` — tests the sweep row classifier (pytest discovery; target `src/superclaude/cli/sweep/classify.py`, imported at line 28)
- `tests/sweep/test_cli_contract.py` — tests the `superclaude sweep run` command contract; also a helper source (referenced by: `tests/sweep/test_ledger_input.py:18`, `tests/sweep/test_read_order.py:17`)
- `tests/sweep/test_cli_registration.py` — tests that the sweep command group is registered (pytest discovery; imports `superclaude.cli.main` at line 26)
- `tests/sweep/test_coordinator_prefix.py` — tests that injected coordinator text is not a person's reply (pytest discovery; target `src/superclaude/cli/sweep/asks.py`, imported at line 10)
- `tests/sweep/test_git_config_hole.py` — tests that the sweep's git status runs no configured program (pytest discovery; target `src/superclaude/cli/sweep/probes.py`, imported at line 17)
- `tests/sweep/test_inbox_source.py` — tests the coordinator inbox source of the sweep (pytest discovery; target `src/superclaude/cli/sweep/inbox_source.py`, imported at line 28)
- `tests/sweep/test_ledger_input.py` — tests Run ids taken from the Run ledger (pytest discovery; target `src/superclaude/cli/sweep/ledger.py`, imported at line 16)
- `tests/sweep/test_live_fixture.py` — replays a recorded live sweep through the real code (pytest discovery; target `src/superclaude/cli/sweep/classify.py`; fixture folder `tests/sweep/fixtures/live-20261223/` exists)
- `tests/sweep/test_module_stages.py` — tests the sweep stages; also supplies the `world` fixture (referenced by: `tests/sweep/test_quiet_publication.py:22`, `tests/sweep/test_watch_contract.py:21`)
- `tests/sweep/test_pr_source.py` — tests the open pull request source of the sweep (pytest discovery; target `src/superclaude/cli/sweep/pr_source.py`, imported at line 25)
- `tests/sweep/test_probes_allowlist.py` — tests the sweep's read side and allowed commands (pytest discovery; target `src/superclaude/cli/sweep/probes.py`). `LIVE_DISPATCH` at line 1107 is a string, not a registry.
- `tests/sweep/test_project_folder.py` — tests that a transcript is kept by its own folder (pytest discovery; target `src/superclaude/cli/sweep/scope.py`, imported at line 18)
- `tests/sweep/test_project_scope.py` — two-project tests of the sweep project filter (pytest discovery; imports `superclaude.cli.sweep` at line 22 and `tests.sweep.test_cli_contract` at line 24)
- `tests/sweep/test_quiet_publication.py` — tests that a quiet tick publishes no new report (pytest discovery; target `src/superclaude/cli/sweep/contract.py`, imported at line 19)
- `tests/sweep/test_read_order.py` — tests which Runs a sweep reads first under a time budget (pytest discovery; target `src/superclaude/cli/sweep/commands.py`, imported at line 16)
- `tests/sweep/test_readonly.py` — tests the sweep's read-only guarantees (pytest discovery; target `src/superclaude/cli/sweep/probes.py`, imported at line 26)
- `tests/sweep/test_relay_contract.py` — tests the sweep JSON fields the asks relay reads (pytest discovery; targets `src/superclaude/cli/sweep/contract.py` and `src/superclaude/cli/asks/relay.py`, both exist)
- `tests/sweep/test_report.py` — tests the sweep report renderer (pytest discovery; target `src/superclaude/cli/sweep/report.py`, imported at line 30)
- `tests/sweep/test_scope.py` — unit tests of the project scope (pytest discovery; target `src/superclaude/cli/sweep/scope.py`, imported at line 9)
- `tests/sweep/test_terminal_ask.py` — three end-to-end cases for questions at a terminal (pytest discovery; reads `tests/sweep/fixtures/synthetic-ask-c1-marker.jsonl` and siblings, all present)
- `tests/sweep/test_transcript_backward.py` — tests reading a large transcript backward in chunks (pytest discovery; target `src/superclaude/cli/sweep/probes.py`, imported at line 16)
- `tests/sweep/test_trim_tracked.py` — tests that the history trim keeps reports git tracks (pytest discovery; target `src/superclaude/cli/sweep/commands.py`, imported at line 14)
- `tests/sweep/test_trim_tracked_real_git.py` — the same trim case with real git (pytest discovery; imports `superclaude.cli.sweep` at line 20, `.test_cli_contract` at line 22)
- `tests/sweep/test_turn_end.py` — tests detection of a turn that ended with nothing pending (pytest discovery; target `src/superclaude/cli/sweep/probes.py`, imported at line 11)
- `tests/sweep/test_watch_contract.py` — tests the sweep JSON fields the change watcher reads (pytest discovery; target `src/superclaude/cli/sweep/contract.py`, imported at line 19)
- `tests/test_precommit_evidence_exclusions.py` — tests the pre-commit exclusions for named evidence files (pytest discovery; the pinned paths are in `.pre-commit-config.yaml:15` and `:22-24`)
- `tests/test_progress.py` — tests the progress contract schema and producer (pytest discovery; targets `src/superclaude/contracts/progress.py` and `progress.schema.json`, both exist)
- `tests/troubleshoot/__init__.py` — package marker (comment only) for `tests.troubleshoot` imports (referenced by: `tests/troubleshoot/test_counter_key.py:7`)
- `tests/troubleshoot/_assertions.py` — shared assertion helper for the troubleshoot tests (referenced by: `tests/troubleshoot/test_calibrator_assertions.py:9`, `tests/troubleshoot/test_validator_assertions.py:9`)
- `tests/troubleshoot/_procedures.py` — shared procedure helper for the troubleshoot tests (referenced by: `tests/troubleshoot/_assertions.py:13`, `tests/troubleshoot/test_counter_key.py:7`)
- `tests/troubleshoot/backtest/__init__.py` — package marker (docstring only) for the backtest harness (referenced by: `tests/troubleshoot/backtest/test_backtest_e1.py:15`)
- `tests/troubleshoot/backtest/_impl_guard.py` — skip guard keyed on the troubleshoot skill's reference files (referenced by: `tests/troubleshoot/backtest/test_backtest_e1.py:15`, `test_catch_rate_aggregation.py:27`)
- `tests/troubleshoot/backtest/catch_rate.py` — catch-rate report model (referenced by: `tests/troubleshoot/backtest/catch_rate_report.py:25`, `test_backtest_status_separation.py:13`)
- `tests/troubleshoot/backtest/catch_rate_report.py` — catch-rate report writer (referenced by: `tests/troubleshoot/backtest/test_catch_rate_aggregation.py:35`)
- `tests/troubleshoot/backtest/git_replay.py` — helper that checks out old commits for replay (referenced by: `tests/troubleshoot/backtest/replay_executor.py:37`, `test_backtest_e1.py:17`)
- `tests/troubleshoot/backtest/replay_executor.py` — driver that runs the old code for replay (referenced by: `tests/troubleshoot/backtest/test_backtest_e1.py:22`, `test_backtest_e5.py:29`). No wiring trigger: no `Callable | None = None` parameter.
- `tests/troubleshoot/backtest/schemas/__init__.py` — loader of `catch_rate.schema.json`, which sits beside it (referenced by: `tests/troubleshoot/backtest/test_catch_rate_schema.py:32`)
- `tests/troubleshoot/backtest/test_backtest_e1.py` — replay test for escape E1 (pytest discovery; helpers imported at lines 15-22 exist; `runtime-entrypoint-verification.md` exists)
- `tests/troubleshoot/backtest/test_backtest_e2.py` — replay test for escape E2 (pytest discovery; helpers imported at lines 24-31 exist; `unmask-and-sweep.md` exists)
- `tests/troubleshoot/backtest/test_backtest_e3.py` — replay test for escape E3 (pytest discovery; helpers imported at lines 21-28 exist; `unmask-and-sweep.md` exists)
- `tests/troubleshoot/backtest/test_backtest_e4.py` — replay test for escape E4 (pytest discovery; helpers imported at lines 28-35 exist; `contract-enumeration.md` exists)
- `tests/troubleshoot/backtest/test_backtest_e5.py` — replay test for escape E5 (pytest discovery; helpers imported at lines 21-29 exist; `effective-input-proof.md` exists)
- `tests/troubleshoot/backtest/test_backtest_status_separation.py` — tests that signoff stays advisory until the backtest is complete (pytest discovery; imports `catch_rate` at line 13)
- `tests/troubleshoot/backtest/test_catch_rate_aggregation.py` — builds the catch-rate report from the five escapes (pytest discovery; imports `catch_rate`, `catch_rate_report`, `git_replay` at lines 27-36)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none) Method note: the first 30 lines of all 50 files were read (`tests/sweep/__init__.py` is empty). Wiring check: grep `Optional\[Callable|Callable \| None|_(REGISTRY|DISPATCH|HANDLERS|ROUTER|BUILDERS)` over the batch found no trigger. No test was run, and `.dev/` was not searched.

## Summary

- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
