# Codegraph grounding: TASK-WF-issueSummary-20261210-135541

## Run state

- index_state: fresh (MCP `codegraph_status`: 0 added, 0 modified, 0 removed; 5293 files)
- access: mcp
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1263
- checked_at: 2026-12-10 (status call in Wave 1; the `projectPath` argument was not passed, so the default project answered)
- tokens: none (the status call carried no worktree-mismatch message)

## Resolved symbols

- src/superclaude/cli/asks/relay.py: run_sweep (38-60), single_run (128-132), orca_send (151-179), _scan (182-197), check (200-216), send (219-255); used by commands.py, tests/asks/test_asks.py, tests/paid/test_terminal_asks_real.py, tests/sweep/test_report.py
- src/superclaude/cli/asks/commands.py: relay_command (38-62), registered through asks/__init__.py and cli/main.py
- src/superclaude/cli/sweep/ledger.py: orca_runner (208), _call (228); RUN_ID_RE comes from probes.py:58
- src/superclaude/cli/sweep/probes.py: bind_run (472), BindingError, Budget
- src/superclaude/cli/issue_watch/launch.py: parse_origin (351)

## Dependents

- relay.run_sweep, check, send: tests/asks/test_asks.py (lines 96, 244-280, 304-349, 524-535, 600, 641) call them unchanged
- relay_command: asks/__init__.py, cli/main.py, tests/asks/test_asks.py
- WORKER-CONTRACT.md Run rule: pinned by tests/skills/test_worker_contract.py (run-rule entry, 710-723), tests/skills/test_run_use_procedure.py (second-Run sentence), tests/skills/test_coordinator_startup_contract.py

## Pre-check

- Files named by tasks exist: relay.py, commands.py, WORKER-CONTRACT.md, sweep/ledger.py, sweep/probes.py, issue_watch/launch.py, the three contract tests, tests/asks/test_asks.py, tests/paid/test_terminal_asks_real.py, tests/sweep/test_report.py (tests/asks/test_run_discovery.py is new by design).
- Symbols resolve: run_sweep, single_run, orca_send, check, send, relay_command, orca_runner, bind_run, parse_origin, RUN_ID_RE.
- Dependents of the touched symbols that no task names: tests/issue_watch and tests/paid/harness.py reference the relay only as a command string (`asks relay`); no code dependents beyond those named.
- Open point for the executor: relay.py reaches parse_origin through issue_watch.launch; Task 2 says to confirm there is no import cycle.
- Pre-check count: 5 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed code dependents.
