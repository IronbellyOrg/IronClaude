# Batch 26 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/cli/vocabulary.py` — word lists for a scaffold-word scanner; its docstring names `obligation_scanner.py`, which no longer exists under `src/superclaude/`. Grep `cli\.vocabulary|from \.+vocabulary import|import vocabulary` and `SCAFFOLD_TERMS|DISCHARGE_TERMS` in src, tests, scripts, docs, plugins: 0 outside itself. No successor found.
- [ ] `src/superclaude/execution/reflection.py` — "think three times" confidence engine; imported only by `src/superclaude/execution/__init__.py:23`. Grep `ReflectionEngine|reflect_before_execution|execution\.reflection` in src, tests, scripts, docs, plugins: 0 hits outside the `execution/` folder. No test.
- [ ] `src/superclaude/execution/self_correction.py` — "learn from failures" engine; imported only by `src/superclaude/execution/__init__.py:24`. Grep `SelfCorrectionEngine|learn_from_failure|execution\.self_correction` in src, tests, scripts, docs, plugins: 0 hits outside the `execution/` folder. No test.

## Keep (verified legitimate)

- `src/superclaude/cli/swarm/transports/openai_compat.py` — HTTP transport for the swarm's OpenAI-style model proxy (referenced by: src/superclaude/cli/reflect/ensemble.py:60)
- `src/superclaude/cli/swarm/transports/stub.py` — network-free fixture transport for tests and dry runs (referenced by: src/superclaude/cli/reflect/ensemble.py:61)
- `src/superclaude/cli/swarm/tui.py` — optional terminal dashboard for `swarm run --tui` (referenced by: src/superclaude/cli/swarm/commands.py:2005)
- `src/superclaude/cli/sweep/__init__.py` — sweep package, lazily exposes the `sweep` command group (referenced by: src/superclaude/cli/main.py:596)
- `src/superclaude/cli/sweep/ask_format.py` — single definition of the "DECISION NEEDED" ask block (referenced by: src/superclaude/cli/asks/relay.py:30)
- `src/superclaude/cli/sweep/asks.py` — finds open questions in worker transcripts (referenced by: src/superclaude/cli/sweep/probes.py:37)
- `src/superclaude/cli/sweep/classify.py` — pure classifier of sweep rows (referenced by: src/superclaude/cli/coord_watch/observation.py:29)
- `src/superclaude/cli/sweep/commands.py` — Click command shell of `superclaude sweep` (referenced by: src/superclaude/cli/sweep/__init__.py:6)
- `src/superclaude/cli/sweep/contract.py` — names the sweep JSON fields the ask relay reads (referenced by: src/superclaude/cli/asks/relay.py:32)
- `src/superclaude/cli/sweep/inbox_source.py` — read-only coordinator inbox source for the sweep (referenced by: src/superclaude/cli/sweep/module.py:45)
- `src/superclaude/cli/sweep/ledger.py` — ledger of which Orca Runs to sweep, plus `sweep ledger` command (referenced by: src/superclaude/cli/asks/module.py:59)
- `src/superclaude/cli/sweep/models.py` — frozen data types of the sweep (referenced by: src/superclaude/cli/contract.py:27)
- `src/superclaude/cli/sweep/module.py` — the sweep as an engine module (referenced by: src/superclaude/cli/engine/registry.py:14, a string-based module registry, and src/superclaude/cli/sweep/commands.py:711)
- `src/superclaude/cli/sweep/pr_source.py` — open pull request source for the sweep (referenced by: src/superclaude/cli/sweep/module.py:45)
- `src/superclaude/cli/sweep/probes.py` — the sweep's read side, the only module that starts processes (referenced by: src/superclaude/cli/contract.py:25)
- `src/superclaude/cli/sweep/report.py` — Markdown and JSON renderer of the sweep (referenced by: src/superclaude/cli/asks/decision_view.py:40)
- `src/superclaude/cli/sweep/scope.py` — decides which folders belong to the swept project (referenced by: src/superclaude/cli/asks/relay.py:33)
- `src/superclaude/commands/__init__.py` — empty package marker of the commands folder; the install file list pins it (referenced by: tests/unit/test_cli_install.py:97)
- `src/superclaude/contracts/__init__.py` — shared constants, single source of truth for the architecture lint (referenced by: src/superclaude/tools/arch_lint.py:56, Makefile:521)
- `src/superclaude/contracts/progress.py` — pure producer of the progress contract (referenced by: src/superclaude/cli/sweep/probes.py:35)
- `src/superclaude/core/__init__.py` — empty package marker of the core folder; the install file list pins it (referenced by: tests/unit/test_cli_install.py:108)
- `src/superclaude/examples/__init__.py` — empty package marker of the examples folder; the install file list pins it (referenced by: tests/unit/test_cli_install.py:113)
- `src/superclaude/execution/__init__.py` — package of `execution.parallel`; importing it also loads the two unused engines listed above, and its `intelligent_execute` has 0 callers (referenced by: src/superclaude/cli/swarm/dispatch.py:116)
- `src/superclaude/execution/parallel.py` — thread-pool executor the swarm dispatcher runs on (referenced by: src/superclaude/cli/swarm/dispatch.py:116)
- `src/superclaude/hooks/__init__.py` — empty package marker of the hooks folder; the install file list pins it (referenced by: tests/unit/test_cli_install.py:118)
- `src/superclaude/mcp/__init__.py` — empty package marker of the MCP docs folder; the install file list pins it (referenced by: tests/unit/test_cli_install.py:131)
- `src/superclaude/mcp/configs/__init__.py` — empty package marker of the MCP configs folder; the install file list pins it (referenced by: tests/unit/test_cli_install.py:131)
- `src/superclaude/modes/__init__.py` — empty package marker of the modes folder; the install file list pins it (referenced by: tests/unit/test_cli_install.py:140)
- `src/superclaude/pm_agent/__init__.py` — package of the PM agent helpers behind the pytest plugin (referenced by: src/superclaude/__init__.py:12)
- `src/superclaude/pm_agent/confidence.py` — pre-work confidence checker (referenced by: src/superclaude/pytest_plugin.py:14)
- `src/superclaude/pm_agent/reflexion.py` — error-learning helper (referenced by: src/superclaude/pytest_plugin.py:15)
- `src/superclaude/pm_agent/self_check.py` — post-work self-check helper (referenced by: src/superclaude/pytest_plugin.py:16)
- `src/superclaude/pm_agent/token_budget.py` — token budget helper for the pytest fixture (referenced by: src/superclaude/pytest_plugin.py:17)
- `src/superclaude/pr_submit/__init__.py` — package and re-exports of the pull request monitor core (referenced by: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:98)
- `src/superclaude/pr_submit/ci.py` — classifies CI check results for the monitor (referenced by: tests/pr_submit/test_ci_classify.py:7, src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:274)
- `src/superclaude/pr_submit/classifier.py` — classifies review state (polling, clean, findings, declined) (referenced by: src/superclaude/pr_submit/detection.py:22)
- `src/superclaude/pr_submit/conflicts.py` — pure merge-conflict planning core (referenced by: src/superclaude/pr_submit/recovery.py:35)
- `src/superclaude/pr_submit/contract_setup/__init__.py` — lazy facade of the detection-contract setup helpers (referenced by: src/superclaude/cli/reflect/commands.py:105)
- `src/superclaude/pr_submit/contract_setup/candidate.py` — derives a candidate detection contract (referenced by: src/superclaude/pr_submit/contract_setup/lockgate.py:11)
- `src/superclaude/pr_submit/contract_setup/diagnosis.py` — read-only readiness diagnosis (referenced by: src/superclaude/pr_submit/contract_setup/__init__.py:69)
- `src/superclaude/pr_submit/contract_setup/evidence.py` — loads captured pull request evidence from disk (referenced by: src/superclaude/pr_submit/contract_setup/candidate.py:11)
- `src/superclaude/pr_submit/contract_setup/lockgate.py` — the 12 safe-lock checks (referenced by: src/superclaude/pr_submit/contract_setup/writer.py:16)
- `src/superclaude/pr_submit/contract_setup/questions.py` — table of setup questions (referenced by: src/superclaude/pr_submit/contract_setup/candidate.py:12)
- `src/superclaude/pr_submit/contract_setup/states.py` — the nine readiness states (referenced by: src/superclaude/pr_submit/contract_setup/diagnosis.py:21)
- `src/superclaude/pr_submit/contract_setup/validation.py` — validates a candidate contract against evidence (referenced by: src/superclaude/pr_submit/contract_setup/lockgate.py:13)
- `src/superclaude/pr_submit/contract_setup/writer.py` — writes the setup report and local lock (referenced by: src/superclaude/cli/reflect/commands.py:112)
- `src/superclaude/pr_submit/detection.py` — loads the detection contract and exposes the review poll (referenced by: src/superclaude/pr_submit/contract_setup/candidate.py:9)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 30 lines of all 50 files were read; 7 of them are empty `__init__.py` files. The wiring check found no trigger in any Python file of the batch: grep for an optional callable parameter defaulting to None and for module-level `*_REGISTRY`, `*_DISPATCH`, `*_HANDLERS`, `*_ROUTER`, `*_BUILDERS` dictionaries gave 0 real matches (`NOTE_DUPLICATE_DISPATCH` in `sweep/classify.py:85` is a string, not a dictionary), and no file sits in a provider folder. `.dev/` was not searched.

## Summary

- DELETE: 0 | REVIEW: 3 | KEEP: 47 | .gitignore: 0
