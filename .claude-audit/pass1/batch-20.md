# Batch 20 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `src/superclaude/cli/eval/capabilities.py` - [wiring] optional function input defaults to None (line 281); imported at `eval/__init__.py:3`
- [ ] `src/superclaude/cli/eval/claude_process.py` - [wiring] optional callback inputs default to None (lines 185-187); imported at `eval/__init__.py:9`
- [ ] `src/superclaude/cli/eval/commands.py` - [wiring] optional check functions default to None (lines 136, 301, 431, 436); imported at `eval/__init__.py:13`
- [ ] `src/superclaude/cli/eval/coverage.py` - [wiring] optional filter function defaults to None (line 272); imported at `eval/commands.py:62`
- [ ] `src/superclaude/cli/eval/expect.py` - [wiring] optional check functions default to None (lines 303-305); imported at `eval/__init__.py:35`
- [ ] `src/superclaude/cli/eval/runner.py` - [wiring] optional callbacks default to None (lines 192, 783); imported at `eval/commands.py:94`
- [ ] `src/superclaude/cli/eval/signal_handler.py` - [wiring] optional signal callback defaults to None (line 170); imported at `eval/__init__.py:116`

## Keep (verified legitimate)
- `src/superclaude/cli/estimate/collect.py` - `src/superclaude/cli/estimate/cli.py:16`
- `src/superclaude/cli/estimate/estimate_table.py` - `src/superclaude/cli/estimate/cli.py:17`
- `src/superclaude/cli/estimate/rebuild.py` - `src/superclaude/cli/estimate/cli.py:18`
- `src/superclaude/cli/estimate/records.py` - `src/superclaude/cli/estimate/active_time.py:35`
- `src/superclaude/cli/estimate/survey.py` - `src/superclaude/cli/estimate/cli.py:19`
- `src/superclaude/cli/estimate/table.py` - `src/superclaude/cli/estimate/cli.py:20`
- `src/superclaude/cli/estimate/transcripts.py` - `src/superclaude/cli/estimate/cli.py:21`
- `src/superclaude/cli/estimate/visibility.py` - `src/superclaude/cli/estimate/cli.py:22`
- `src/superclaude/cli/eval/__init__.py` - package marker; `src/superclaude/cli/eval/config.py:29`
- `src/superclaude/cli/eval/artifact_layout.py` - `src/superclaude/cli/eval/commands.py:45`
- `src/superclaude/cli/eval/config.py` - `src/superclaude/cli/eval/__init__.py:27`
- `src/superclaude/cli/eval/disk_budget.py` - `src/superclaude/cli/eval/commands.py:67`
- `src/superclaude/cli/eval/exit_codes.py` - `src/superclaude/cli/eval/config.py:29`
- `src/superclaude/cli/eval/hook_adapter.py` - `src/superclaude/cli/eval/runner.py:52`
- `src/superclaude/cli/eval/isolation.py` - `src/superclaude/cli/eval/__init__.py:43`
- `src/superclaude/cli/eval/loader.py` - `src/superclaude/cli/eval/__init__.py:49`
- `src/superclaude/cli/eval/models.py` - `src/superclaude/cli/eval/__init__.py:65`
- `src/superclaude/cli/eval/orchestrator.py` - `src/superclaude/cli/eval/commands.py:92`
- `src/superclaude/cli/eval/pty_driver.py` - `src/superclaude/cli/eval/__init__.py:81`
- `src/superclaude/cli/eval/pty_stream.py` - `src/superclaude/cli/eval/__init__.py:89`
- `src/superclaude/cli/eval/reporter.py` - `src/superclaude/cli/eval/__init__.py:95`
- `src/superclaude/cli/eval/retry.py` - `src/superclaude/cli/eval/runner.py:61`
- `src/superclaude/cli/eval/run_report.py` - `src/superclaude/cli/eval/__init__.py:100`
- `src/superclaude/cli/eval/schemas/__init__.py` - `tests/cli/eval/test_reporter_contract.py:66`
- `src/superclaude/cli/eval/suites/__init__.py` - `src/superclaude/cli/eval/commands.py:100`
- `src/superclaude/cli/evidence/__init__.py` - package marker; `tests/evidence/test_capture.py:14`
- `src/superclaude/cli/evidence/cli.py` - `src/superclaude/cli/main.py:629`
- `src/superclaude/cli/evidence/secrets.py` - `src/superclaude/cli/evidence/cli.py:25`
- `src/superclaude/cli/evidence/spool.py` - `src/superclaude/cli/evidence/cli.py:26`
- `src/superclaude/cli/evidence/summarize.py` - `src/superclaude/cli/evidence/cli.py:27`
- `src/superclaude/cli/ic.py` - `pyproject.toml:67` (installed `ic` command)
- `src/superclaude/cli/init_lite.py` - `src/superclaude/cli/main.py:580`
- `src/superclaude/cli/install_agents.py` - `src/superclaude/cli/main.py:380`
- `src/superclaude/cli/install_ccsession.py` - `src/superclaude/cli/main.py:76`
- `src/superclaude/cli/install_codegraph.py` - `src/superclaude/cli/install_mcp.py:23`
- `src/superclaude/cli/install_commands.py` - `src/superclaude/cli/main.py:382`
- `src/superclaude/cli/install_core.py` - `src/superclaude/cli/main.py:383`
- `src/superclaude/cli/install_hooks.py` - `src/superclaude/cli/main.py:87`
- `src/superclaude/cli/install_keep.py` - `src/superclaude/cli/install_agents.py:11`
- `src/superclaude/cli/install_mcp.py` - `src/superclaude/cli/main.py:341`
- `src/superclaude/cli/install_retired_data.py` - `src/superclaude/cli/install_retired_files.py:34` (generated file)
- `src/superclaude/cli/install_retired_files.py` - `src/superclaude/cli/main.py:288`
- `src/superclaude/cli/install_retired_mcp.py` - `src/superclaude/cli/main.py:273`

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 7 | KEEP: 43 | .gitignore: 0
