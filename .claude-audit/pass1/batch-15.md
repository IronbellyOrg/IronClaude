# Batch 15 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/troubleshoot/e2e-backtest-scenarios.md` — Prose list of 6 replay scenarios; says the replay suite is "deferred to milestone M5", but `tests/troubleshoot/backtest/test_backtest_e1.py` to `_e5.py` and `test_waiver_regreen.py` now exist. Grep "e2e-backtest-scenarios" in src, tests, docs, scripts, plugins, .github: 0 hits. Stale.

## Keep (verified legitimate)

- `tests/sweep/fixtures/live-20261223/worker-shows.json` — captured worker records of the 2026-12-23 live sweep (referenced by: tests/sweep/test_live_fixture.py:52)
- `tests/sweep/fixtures/live-worker-list-concise.json` — captured Orca worker list reply (referenced by: tests/sweep/test_probes_allowlist.py:1122, tests/run_ledger/test_dating.py:21)
- `tests/sweep/fixtures/live-worker-show-concise.json` — captured short worker-show reply (referenced by: tests/sweep/test_probes_allowlist.py:1143)
- `tests/sweep/fixtures/live-worker-show-full.json` — captured full worker-show reply (referenced by: tests/sweep/test_probes_allowlist.py:1144)
- `tests/sweep/fixtures/synthetic-ask-c1-marker.jsonl` — hand-built transcript with a plain "DECISION NEEDED" ask (referenced by: tests/sweep/test_terminal_ask.py:26, tests/sweep/test_asks.py:798)
- `tests/sweep/fixtures/synthetic-ask-c2-selection.jsonl` — hand-built transcript with a pending selection question (referenced by: tests/sweep/test_terminal_ask.py:27, tests/sweep/test_asks.py:799)
- `tests/sweep/fixtures/synthetic-ask-c3-grey.jsonl` — hand-built transcript with a suggestion only, no ask (referenced by: tests/sweep/test_terminal_ask.py:28, tests/sweep/test_asks.py:800)
- `tests/troubleshoot/backtest/fixtures/catch_rate/all_catch_missing_witness.json` — report fixture that must stay "partial" (referenced by: tests/troubleshoot/backtest/test_catch_rate_schema.py:202)
- `tests/troubleshoot/backtest/fixtures/catch_rate/invalid_bad_status.json` — report with an invalid status value (referenced by: tests/troubleshoot/backtest/test_catch_rate_schema.py:337)
- `tests/troubleshoot/backtest/fixtures/catch_rate/invalid_bad_verdict.json` — report with an invalid verdict value (referenced by: tests/troubleshoot/backtest/test_catch_rate_schema.py:337)
- `tests/troubleshoot/backtest/fixtures/catch_rate/valid_full.json` — valid complete report (referenced by: tests/troubleshoot/backtest/test_catch_rate_schema.py:334)
- `tests/troubleshoot/backtest/fixtures/catch_rate/valid_minimal.json` — valid minimal report (referenced by: tests/troubleshoot/backtest/test_catch_rate_schema.py:333)
- `tests/troubleshoot/backtest/schemas/catch_rate.schema.json` — JSON schema of the catch-rate report (referenced by: tests/troubleshoot/backtest/schemas/__init__.py:19, loaded with importlib.resources)
- `tests/troubleshoot/fixtures/assertions/A1/io/neg.md` — validator fixture, check A1, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19; tests/troubleshoot/test_headline_threshold.py:35)
- `tests/troubleshoot/fixtures/assertions/A1/io/pos.md` — validator fixture, check A1, expects deduced_headline (referenced by: tests/troubleshoot/test_validator_assertions.py:47 and the glob at :19)
- `tests/troubleshoot/fixtures/assertions/A1/nonio/neg.md` — validator fixture, check A1, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19; tests/troubleshoot/test_headline_threshold.py:35)
- `tests/troubleshoot/fixtures/assertions/A1/nonio/pos.md` — validator fixture, check A1, expects deduced_headline (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19; tests/troubleshoot/test_headline_threshold.py:33)
- `tests/troubleshoot/fixtures/assertions/A10/io/neg.md` — validator fixture, check A10, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A10/io/pos.md` — validator fixture, check A10, expects capability_block_unproven (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A10/nonio/neg.md` — validator fixture, check A10, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A10/nonio/pos.md` — validator fixture, check A10, expects capability_block_unproven (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A2/io/neg.md` — validator fixture, check A2, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A2/io/pos.md` — validator fixture, check A2, expects instrumentation_without_falsifier (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A2/nonio/neg.md` — validator fixture, check A2, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A2/nonio/pos.md` — validator fixture, check A2, expects instrumentation_without_falsifier (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A3/io/neg.md` — validator fixture, check A3, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A3/io/pos-late.md` — validator fixture, check A3, expects timestamp_invalid (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A3/io/pos.md` — validator fixture, check A3, expects timestamp_invalid (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A3/nonio/neg.md` — validator fixture, check A3, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A3/nonio/pos-late.md` — validator fixture, check A3, expects timestamp_invalid (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A3/nonio/pos.md` — validator fixture, check A3, expects timestamp_invalid (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A4/io/neg-na.md` — validator fixture, check A4, hardening not applicable, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A4/io/neg.md` — validator fixture, check A4, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A4/io/pos.md` — validator fixture, check A4, expects verdict_not_in_contract (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A4/nonio/neg-na.md` — validator fixture, check A4, verdict not_applicable, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A4/nonio/neg.md` — validator fixture, check A4, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A4/nonio/pos.md` — validator fixture, check A4, expects verdict_not_in_contract (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A5/io/neg.md` — validator fixture, check A5, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A5/io/pos.md` — validator fixture, check A5, expects consensus_on_unobserved (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A5/nonio/neg.md` — validator fixture, check A5, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A5/nonio/pos.md` — validator fixture, check A5, expects consensus_on_unobserved (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A6/io/neg.md` — validator fixture, check A6, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A6/io/pos.md` — validator fixture, check A6, expects reference_value_not_literal (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A6/nonio/neg.md` — validator fixture, check A6, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A6/nonio/pos.md` — validator fixture, check A6, expects reference_value_not_literal (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A7/io/neg-empty-producers.md` — validator fixture, check A7, zero producers, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A7/io/neg.md` — validator fixture, check A7, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)
- `tests/troubleshoot/fixtures/assertions/A7/io/pos.md` — validator fixture, check A7, expects run_site_unresolved (referenced by: tests/troubleshoot/test_validator_assertions.py:41 and the glob at :19)
- `tests/troubleshoot/fixtures/assertions/A7/nonio/neg-empty-producers.md` — validator fixture, check A7, zero producers, expects no flag (referenced by: folder glob at tests/troubleshoot/test_validator_assertions.py:19)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first lines of all 50 files were read. Reference searches covered `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `skills/`, `agents/` and `.github/`; root files such as `Makefile` and `pyproject.toml` were not searched by filename. `.dev/` hits were treated as history only. No test was run.

## Summary

- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
