# Batch 14 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `tests/sweep/fixtures/captured-worktree-current.json` — captured Orca reply; only reference is tests/sweep/fixtures/SOURCES.md:34; grep found no test loading it.
- [ ] `tests/sweep/fixtures/captured-worktree-list.json` — captured Orca reply; only references are tests/sweep/fixtures/SOURCES.md:12 and :33; no test loads it.
- [ ] `tests/troubleshoot/e2e-backtest-scenarios.md` — manual scenarios, replay suite deferred (line 6); no references outside .dev; unchecked whether superseded.

## Keep (verified legitimate)
- `tests/sweep/fixtures/captured-task-list-unknown-run.json` — tests/sweep/test_cli_contract.py:350
- `tests/sweep/fixtures/captured-task-list.json` — tests/sweep/test_cli_contract.py:868
- `tests/sweep/fixtures/captured-worker-list-concise.json` — tests/sweep/test_cli_contract.py:2268
- `tests/sweep/fixtures/captured-worker-list-unknown-run.json` — tests/sweep/test_cli_contract.py:349
- `tests/sweep/fixtures/captured-worker-list.json` — tests/sweep/test_cli_contract.py:844
- `tests/sweep/fixtures/captured-worker-show-1.json` — tests/sweep/test_cli_contract.py:1317
- `tests/sweep/fixtures/captured-worker-show-2.json` — tests/sweep/test_cli_contract.py:859 (name built at run time)
- `tests/sweep/fixtures/captured-worker-show-3.json` — tests/sweep/test_cli_contract.py:859 (name built at run time)
- `tests/sweep/fixtures/captured-worker-show-4.json` — tests/sweep/test_cli_contract.py:859 (name built at run time)
- `tests/sweep/fixtures/captured-worker-show-5.json` — tests/sweep/test_cli_contract.py:859 (name built at run time)
- `tests/sweep/fixtures/captured-worker-show-running.json` — tests/sweep/test_cli_contract.py:1287
- `tests/sweep/fixtures/captured-worktree-ps.json` — tests/sweep/test_probes_allowlist.py:409
- `tests/sweep/fixtures/live-20261223/record-times.json` — tests/sweep/test_live_fixture.py:53
- `tests/sweep/fixtures/live-20261223/worker-shows.json` — tests/sweep/test_live_fixture.py:52
- `tests/sweep/fixtures/live-worker-list-concise.json` — tests/sweep/test_probes_allowlist.py:1122
- `tests/sweep/fixtures/live-worker-show-concise.json` — tests/sweep/test_probes_allowlist.py:1143
- `tests/sweep/fixtures/live-worker-show-full.json` — tests/sweep/test_probes_allowlist.py:1144
- `tests/sweep/fixtures/synthetic-ask-c1-marker.jsonl` — tests/sweep/test_asks.py:798
- `tests/sweep/fixtures/synthetic-ask-c2-selection.jsonl` — tests/sweep/test_asks.py:799
- `tests/sweep/fixtures/synthetic-ask-c3-grey.jsonl` — tests/sweep/test_asks.py:800
- `tests/troubleshoot/backtest/fixtures/catch_rate/all_catch_missing_witness.json` — tests/troubleshoot/backtest/test_catch_rate_schema.py:202
- `tests/troubleshoot/backtest/fixtures/catch_rate/invalid_bad_status.json` — tests/troubleshoot/backtest/test_catch_rate_schema.py:337
- `tests/troubleshoot/backtest/fixtures/catch_rate/invalid_bad_verdict.json` — tests/troubleshoot/backtest/test_catch_rate_schema.py:337
- `tests/troubleshoot/backtest/fixtures/catch_rate/valid_full.json` — tests/troubleshoot/backtest/test_catch_rate_schema.py:334
- `tests/troubleshoot/backtest/fixtures/catch_rate/valid_minimal.json` — tests/troubleshoot/backtest/test_catch_rate_schema.py:333
- `tests/troubleshoot/backtest/schemas/catch_rate.schema.json` — tests/troubleshoot/backtest/schemas/__init__.py:19
- `tests/troubleshoot/fixtures/assertions/A1/io/neg.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A1/io/pos.md` — tests/troubleshoot/test_validator_assertions.py:47
- `tests/troubleshoot/fixtures/assertions/A1/nonio/neg.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A1/nonio/pos.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A10/io/neg.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A10/io/pos.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A10/nonio/neg.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A10/nonio/pos.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A2/io/neg.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A2/io/pos.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A2/nonio/neg.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A2/nonio/pos.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A3/io/neg.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A3/io/pos-late.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A3/io/pos.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A3/nonio/neg.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A3/nonio/pos-late.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A3/nonio/pos.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A4/io/neg-na.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A4/io/neg.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)
- `tests/troubleshoot/fixtures/assertions/A4/io/pos.md` — tests/troubleshoot/test_validator_assertions.py:19 (glob)

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 3 | KEEP: 47 | .gitignore: 0
