# Codegraph grounding

## Run state

index_state: unknown (the status could not measure changes earlier in this session); access: mcp; checked_at: 2026-12-27T09:32Z; graph:stale; this run used Grep and Read.

## Resolved symbols

- `AIRIS_GATEWAY`: src/superclaude/cli/install_mcp.py:27-35
- `check_docker_available`: src/superclaude/cli/install_mcp.py:166-174
- `install_airis_gateway`: src/superclaude/cli/install_mcp.py:266-546
- `check_prerequisites`: src/superclaude/cli/install_mcp.py:553-608 (gateway branch 598-607)
- `list_available_servers`, `_show_mcp_install_choices`, `install_mcp_servers`: src/superclaude/cli/install_mcp.py:1535-1676

## Dependents

- `install_airis_gateway`: called by `install_mcp_servers` (line 1657); tests in tests/cli/test_install_mcp_cli.py and tests/cli/test_mcp_honest_results.py.
- `check_docker_available`: callers at lines 289 and 602 only; monkeypatched in tests/cli/test_mcp_honest_results.py:57.
- `AIRIS_GATEWAY`: used in install_mcp.py and tests/cli/test_mcp_honest_results.py:15.

## Pre-check

Both tasks name existing files and symbols; listed dependents are real; no unnamed dependent found by Grep.
