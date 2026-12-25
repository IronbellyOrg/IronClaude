# Batch 32 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/cli/eval/test_eval_lifecycle.py` — [wiring] Live test of `superclaude.cli.eval.runner` lifecycle (imports at :34-41); helper signature has `Callable | None = None` params at :236-237; wiring path needs verification.
- [ ] `tests/cli/eval/test_mcp_retry_once.py` — [wiring] Live test of `superclaude.cli.eval.retry` retry-once policy (imports at :33-47); helper has `home_factory: Callable[[], FakeHome] | None = None` at :237; wiring path needs verification.
- [ ] `tests/cli/eval/test_pty_lifecycle.py` — [wiring] Live integration test of PtyDriver plus EvalRunner (imports at :44-51); helper has `deploy_hooks: Callable[[Path], None] | None = None` at :308; wiring path needs verification.
- [ ] `tests/cli/eval/test_runner_class.py` — [wiring] Live test of `EvalRunner` class (imports at :29-35); helper has `deploy_hooks: Callable[[Path], None] | None = None` at :194; wiring path needs verification.
- [ ] `tests/cli/eval/test_panel_slots.py` — Sits in the eval folder but tests `superclaude.cli.review.panel` (:27) against a `.dev/designs/` spec (:30); its `policy_violations` (:87) is a stand-in for a `superclaude lab` validator absent from `src/superclaude/cli` (grep `superclaude lab`: 0).

## Keep (verified legitimate)

- `tests/cli/eval/test_defense_in_depth.py` — attack-matrix tests for per-eval home isolation; imports `superclaude.cli.eval` at :49 (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_describe.py` — tests `superclaude eval describe`; target `cli/eval/commands.py` exists (referenced by: docs/eval/validation-commands.md:17)
- `tests/cli/eval/test_disk_budget.py` — tests the disk-budget poller; target `cli/eval/disk_budget.py` exists (referenced by: src/superclaude/cli/eval/disk_budget.py:18)
- `tests/cli/eval/test_doctor.py` — tests `superclaude eval doctor`; targets `capabilities.py`, `commands.py` exist (referenced by: docs/eval/validation-commands.md:17)
- `tests/cli/eval/test_doctor_version.py` — tests minimum claude version check; targets `commands.py`, `config.py` exist (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_eval_context.py` — tests `EvalContext` dataclass in `cli/eval/models.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_eval_group.py` — tests the `eval` Click group and its registration in `cli/main.py` (referenced by: docs/eval/validation-commands.md:50)
- `tests/cli/eval/test_eval_id_regex.py` — tests `validate_eval_id` in `cli/eval/loader.py` (referenced by: src/superclaude/cli/eval/loader.py:82)
- `tests/cli/eval/test_eval_outcome.py` — tests `EvalOutcome` dataclass in `cli/eval/models.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_eval_result.py` — tests `EvalResult` dataclass in `cli/eval/models.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_eval_run.py` — tests `eval run` flags end to end; note: unused constant at :104-113 points to a missing `.dev/releases/current/cliEval/artifacts/D-0072/spec.md` (referenced by: docs/eval/runtime.md:64)
- `tests/cli/eval/test_exit_codes.py` — process-level exit code tests; note: skip guards for "not yet landed" helpers are stale, helpers exist at commands.py:576-1487 (referenced by: src/superclaude/cli/eval/commands.py:570)
- `tests/cli/eval/test_expect_duration.py` — tests `Expect.duration` in `cli/eval/expect.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_expect_exit_code.py` — tests `Expect.exit_code` in `cli/eval/expect.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_expect_failure.py` — tests `ExpectFailure` dataclass in `cli/eval/models.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_expect_file.py` — tests `Expect.file` in `cli/eval/expect.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_expect_jsonl.py` — tests `Expect.jsonl` in `cli/eval/expect.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_expect_primitives.py` — tests the 7 `Expect` primitives in `cli/eval/expect.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_expect_result.py` — tests `ExpectResult` dataclass in `cli/eval/models.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_expect_settings_json.py` — tests `Expect.settings_json` in `cli/eval/expect.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_expect_stdio.py` — tests `Expect.stderr` and `Expect.stdout` in `cli/eval/expect.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_hard_guard_real_home.py` — tests refusal to use the real `~/.claude/` (referenced by: src/superclaude/cli/eval/isolation.py:592)
- `tests/cli/eval/test_home_isolation.py` — integrated `HomeIsolation` contract tests; imports `superclaude.cli.eval` at :50 (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_home_isolation_extend.py` — per-method `HomeIsolation` tests; imports `superclaude.cli.eval` at :38 (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_hook_adapter.py` — tests `cli/eval/hook_adapter.py` wrapping `install_hooks` (cli/install_hooks.py:162) (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_isolation_dataclass.py` — tests the frozen `HomeIsolation` record; imports `superclaude.cli.eval` at :27 (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_list.py` — tests `superclaude eval list`; targets `commands.py`, `loader.py` exist (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_no_mcp_skip.py` — tests `--no-mcp` skip behaviour against `suites/real.yaml` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_no_pty_exclusion.py` — tests `--no-pty` skip set; targets `commands.py`, `loader.py`, `suites` exist (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_no_shared_state.py` — 3x15 trial isolation test over `orchestrator.py` and `isolation.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_orchestrator.py` — tests `RunOrchestrator` scheduling in `cli/eval/orchestrator.py` (referenced by: docs/user-guide/eval-pipeline.md:419)
- `tests/cli/eval/test_parallel_15.py` — 15-way parallel isolation test over `orchestrator.py` and `isolation.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_path_containment.py` — tests the containment guard; imports `superclaude.cli.eval` at :37 (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_path_traversal.py` — path-traversal rejection tests for eval ids; imports `superclaude.cli.eval` at :46 (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_perf_home_setup.py` — home setup timing benchmark; imports `superclaude.cli.eval` at :72 (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_perf_resource_bounds.py` — peak memory benchmark at 15 parallel; targets `commands.py`, `orchestrator.py` exist (referenced by: docs/eval/runtime.md:168)
- `tests/cli/eval/test_pty_driver.py` — tests `cli/eval/pty_driver.py` (referenced by: src/superclaude/cli/eval/pty_driver.py:35)
- `tests/cli/eval/test_pty_stream.py` — tests `cli/eval/pty_stream.py` (referenced by: src/superclaude/cli/eval/pty/PROVENANCE.md:68)
- `tests/cli/eval/test_reporter.py` — tests `Reporter` in `cli/eval/reporter.py` and `run_report.py` (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_reporter_contract.py` — reporter contract tests; targets `reporter.py`, `run_report.py`, `schemas` exist (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_retention_policy.py` — pins `docs/eval/retention.md` to the disk-budget advice constant; note: stale "not yet landed" skip guard at :84-108 (referenced by: src/superclaude/cli/eval/disk_budget.py:135)
- `tests/cli/eval/test_retry_policy.py` — tests the no-retry default of `EvalRunner`; pins `docs/eval/retry.md` at :402 (referenced by: docs/eval/retry.md:196)
- `tests/cli/eval/test_run_report.py` — tests `cli/eval/run_report.py` and its schema (referenced by: pytest discovery, pyproject.toml:103-104)
- `tests/cli/eval/test_run_summary.py` — tests `RunSummary` dataclass in `cli/eval/models.py` (referenced by: docs/eval/runtime.md:87)
- `tests/cli/eval/test_schema_id_rejection.py` — schema and eval-id rejection matrix; imports `superclaude.cli.eval` at :72 (referenced by: pytest discovery, pyproject.toml:103-104)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none) Method note: the first 22-30 lines of all 50 files were read; import targets were checked by grep of `^\s*(from|import) superclaude` in `tests/cli/eval` against a file listing of `src/superclaude/cli/eval/`; no test was run.

## Summary

- DELETE: 0 | REVIEW: 5 | KEEP: 45 | .gitignore: 0
