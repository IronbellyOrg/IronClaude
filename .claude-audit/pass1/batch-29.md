# Batch 29 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/asks/test_decision_authority.py` — [wiring] Live test of `superclaude.cli.asks` (target exists), but defines module-level dict `ANNOTATION_BUILDERS` at line 874, which matches the `*_BUILDERS` trigger; needs wiring path check.
- [ ] `tests/audit-trail/__init__.py` — Empty package marker in a hyphenated folder that cannot be imported as a package (tests/audit-trail/test_audit_writer.py:22 says so); part of the self-contained island below.
- [ ] `tests/audit-trail/audit_writer.py` — JSONL audit record writer that lives in tests; only its own conftest.py:14 and test_audit_writer.py:25 load it. Grep "audit_writer|audit_trail" in src/, scripts/, other tests: 0 hits. No product code or other test uses it.
- [ ] `tests/audit-trail/conftest.py` — Provides the `audit_trail` fixture (line 74); grep "audit_trail" in tests/ finds it used only by tests/audit-trail/test_audit_writer.py. Same island: helper, fixture and test serve only each other.
- [ ] `tests/audit-trail/test_audit_writer.py` — Discovered by pytest and listed in tests/ci_support/timings.json:120, but it only tests the in-tests helper audit_writer.py, which nothing else uses. Uncertain whether the island still has a purpose.
- [ ] `tests/audit/fixtures/broken_registry.py` — [wiring] Fixture with `STEP_REGISTRY` and `TASK_DISPATCH` dicts. Grep "broken_registry" in tests/, src/, scripts/: no test opens the file (hits are test method names only, which build their own files in tmp_path). No loader found.
- [ ] `tests/audit/fixtures/consumer.py` — Fixture that imports `.unwired_callable`. Grep "consumer\.py" in tests/audit: only test_wiring_gate.py:273, a file name written under tmp_path. No test reads this file; no loader found.
- [ ] `tests/audit/fixtures/project_with_providers/handlers/__init__.py` — [wiring] Empty marker in a `handlers/` provider folder. In use: the folder is scanned by tests/audit/test_wiring_analyzer.py:211 and tests/audit/test_wiring_gate.py:341.
- [ ] `tests/audit/fixtures/project_with_providers/handlers/orphan_handler.py` — [wiring] In a `handlers/` provider folder. In use as the deliberate orphan: tests/audit/test_wiring_analyzer.py:221 asserts it is flagged.
- [ ] `tests/audit/fixtures/project_with_providers/handlers/used_handler.py` — [wiring] In a `handlers/` provider folder. In use: imported by tests/audit/fixtures/project_with_providers/core/app.py:3 and scanned via tests/audit/test_wiring_analyzer.py:211.
- [ ] `tests/audit/fixtures/syntax_error.py` — Deliberately broken Python. Only reference is the lint exclude at pyproject.toml:176; grep "syntax_error" in tests/audit shows tests use inline strings (test_wiring_analyzer.py:85), not this file. No loader found.
- [ ] `tests/audit/fixtures/unwired_callable.py` — [wiring] Fixture with `Optional[Callable] = None` parameters (lines 9, 21). Only tests/audit/fixtures/consumer.py:3 imports it, and no test opens either file. No loader found.
- [ ] `tests/audit/fixtures/valid_registry.py` — [wiring] Fixture with a `STEP_REGISTRY` dict. Grep "valid_registry" in tests/, src/, scripts/: only test method names (test_wiring_gate.py:394, which uses tmp_path). No test opens the file.

## Keep (verified legitimate)

- `tests/asks/__init__.py` — Empty package marker; needed for `from tests.asks...` imports (referenced by: tests/engine/test_callsite_inventory.py:33).
- `tests/asks/conftest.py` — Shared fixtures (`every_depth`, state home, stand-in marker) for the asks tests (pytest conftest convention; `every_depth` defined at line 37, used by tests/asks/test_decision_decide_build.py:15).
- `tests/asks/test_asks.py` — Tests the ask relay, ledger and precheck (pytest discovery; target src/superclaude/cli/asks/relay.py exists; referenced by: tests/asks/test_run_discovery.py:21, src/superclaude/cli/asks/store.py:217).
- `tests/asks/test_decision_append.py` — Tests the locked ledger append (pytest discovery; target src/superclaude/cli/asks/decision_store.py exists; referenced by: tests/asks/test_decision_classified.py:23).
- `tests/asks/test_decision_classified.py` — Tests the `classified` annotation on ingest (pytest discovery; target src/superclaude/cli/asks/decision_ingest.py exists).
- `tests/asks/test_decision_consumers.py` — Tests the `asks decided` command (pytest discovery; target src/superclaude/cli/asks/commands.py exists; referenced by: tests/asks/test_decision_decide_commands.py:22).
- `tests/asks/test_decision_cursor.py` — Tests recording observed asks and the forward reader (pytest discovery; target decision_ingest.py exists; referenced by: tests/asks/test_decision_classified.py:24).
- `tests/asks/test_decision_decide_build.py` — Tests the Decide request builder (pytest discovery; target src/superclaude/cli/asks/decision_decide.py exists).
- `tests/asks/test_decision_decide_commands.py` — Tests the `asks decide` commands end to end (pytest discovery; target src/superclaude/cli/asks/decide_commands.py exists; referenced by: tests/asks/test_decision_shadow.py:14).
- `tests/asks/test_decision_decide_docs.py` — Pins docs/reference/decision-ledger.md (exists) against the route tokens in decision_decide.py (pytest discovery; target exists).
- `tests/asks/test_decision_decide_record.py` — Tests the optional `decided` fields (pytest discovery; target src/superclaude/cli/asks/decision_record.py exists).
- `tests/asks/test_decision_decide_reply.py` — Tests the coordinator reply texts (pytest discovery; target decision_decide.py exists).
- `tests/asks/test_decision_decide_route.py` — Tests the escalation routing function (pytest discovery; target decision_decide.py exists).
- `tests/asks/test_decision_limits.py` — Tests size limits, file modes and symlink refusal of the append (pytest discovery; target decision_store.py exists).
- `tests/asks/test_decision_matching.py` — Tests matching an owner's words to an open ask (pytest discovery; target src/superclaude/cli/asks/decision_match.py exists; referenced by: tests/asks/test_decision_consumers.py:30).
- `tests/asks/test_decision_rollup.py` — Tests the reader, mirror copy and retire copy of the ledger (pytest discovery; target decision_store.py exists; referenced by: tests/asks/test_decision_decide_commands.py:24).
- `tests/asks/test_decision_shadow.py` — Tests the side-by-side commands (pytest discovery; target src/superclaude/cli/asks/decision_shadow.py exists).
- `tests/asks/test_decision_store.py` — Tests the record format and the fold (pytest discovery; target src/superclaude/cli/asks/decision_fold.py exists; referenced by: tests/asks/test_decision_decide_commands.py:25).
- `tests/asks/test_decision_view.py` — Tests the read model and renderers (pytest discovery; target src/superclaude/cli/asks/decision_view.py exists).
- `tests/asks/test_failclosed_sentinels.py` — Pins the fail-closed paths of `asks relay --check` (pytest discovery; targets asks/commands.py, relay.py, store.py exist).
- `tests/asks/test_module_check.py` — Tests `asks relay --check` through the ask module (pytest discovery; target src/superclaude/cli/asks/net.py exists).
- `tests/asks/test_module_relay.py` — Tests the ask relay as an engine tick module (pytest discovery; target src/superclaude/cli/asks/module.py exists).
- `tests/asks/test_reopen_relay.py` — Tests re-relay of an ask that comes back (pytest discovery; targets asks/relay.py and tests/engine/test_allowlist_asks.py exist).
- `tests/asks/test_run_discovery.py` — Tests project Run discovery for `asks relay` (pytest discovery; target asks/relay.py exists).
- `tests/asks/test_sentinel_pins.py` — Pins constants other files depend on (pytest discovery; referenced by: tests/engine/test_callsite_inventory.py:33; reads tests/paid/harness.py, which exists).
- `tests/asks/test_spec_examples.py` — Validates the example records in docs/reference/decision-ledger.md (pytest discovery; doc and target decision_record.py exist).
- `tests/audit/__init__.py` — Empty package marker for tests/audit (loaded by convention; folder holds live tests such as tests/audit/test_wiring_gate.py).
- `tests/audit/_halt_emitter.py` — Shared halt-emitter helper for the fix-cycle tests (referenced by: tests/audit/test_monotonicity_halt_F_5_5_5.py:50, tests/audit/test_slow_shrink_continues.py:54).
- `tests/audit/fixtures/__init__.py` — One-line package marker for the fixtures folder (loaded by convention; folder used by tests/audit/test_wiring_gate.py:43).
- `tests/audit/fixtures/execution_context/__init__.py` — Empty marker in a fixture folder of .md files that tests read (referenced by: tests/audit/test_evidence_bound_tb_add_8.py:25).
- `tests/audit/fixtures/project_with_providers/core/__init__.py` — Empty marker inside the fixture project the wiring tests scan (referenced by: tests/audit/test_wiring_analyzer.py:211).
- `tests/audit/fixtures/project_with_providers/core/app.py` — Fixture app that imports used_handler, giving the orphan test its contrast (referenced by: tests/audit/test_wiring_analyzer.py:211, folder scan).
- `tests/audit/test_ac_validation.py` — Acceptance tests for audit classification (pytest discovery; targets src/superclaude/cli/audit/classification.py and consolidation.py exist).
- `tests/audit/test_agent_regression.py` — Checks the five audit agent specs (pytest discovery; reads src/superclaude/agents/audit-*.md at line 16; all five exist).
- `tests/audit/test_already_tracked.py` — Tests the ALREADY_TRACKED report section (pytest discovery; targets src/superclaude/cli/audit/already_tracked.py and known_issues.py exist).
- `tests/audit/test_anti_lazy.py` — Tests the anti-lazy distribution guards (pytest discovery; target src/superclaude/cli/audit/anti_lazy.py exists).
- `tests/audit/test_artifact_emitter.py` — Tests the coverage and validation artifact emitters (pytest discovery; targets src/superclaude/cli/audit/artifact_emitter.py, coverage.py, spot_check.py exist).

## Add to .gitignore

(none)

## Remaining / Not Audited

(none) Method note: the first 30 lines of all 50 files were read; 6 are empty `__init__.py` files. No test was run. `.dev/` was not searched.

## Summary

- DELETE: 0 | REVIEW: 13 | KEEP: 37 | .gitignore: 0
