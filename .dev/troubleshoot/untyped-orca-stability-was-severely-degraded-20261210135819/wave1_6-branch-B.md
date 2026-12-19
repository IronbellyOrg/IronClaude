# Wave 1.6 Branch B (log-config inspection), returned by troubleshoot-analyst, persisted on receipt

degraded: false. Query target: src/superclaude/cli/asks/.

- No log configuration exists for this path: pyproject.toml:70-71 has only the console entry point; `--verbose` exists only on `superclaude doctor` (src/superclaude/cli/main.py:503-509); no LOG_LEVEL / SUPERCLAUDE_DEBUG.
- Orca automation config (src/superclaude/cli/asks/net.py:18-20): trigger */5, precheck `superclaude asks relay --check`, timeout 120 s; Orca stores the exit code (observed stdout empty).
- State files, not logs: ~/.local/state/superclaude/asks.json (store.py:32-42), run-ledger.json (sweep/ledger.py:388-391, lock wait 10 s).
- Sweep writes JSON to stdout and stage-tagged errors to stderr (sweep/commands.py:612-622), captured and swallowed by run_sweep.

Reachability: relay.py:208, :216, :53, :45, :212 filtered_out (never reach Orca or a person); commands.py:55 reaches_sink (exit code only); relay.py:215 unknown.
Risk noted by worker: sweep (up to 110 s) + lock waits (10 s) can exceed Orca's 120 s precheck limit.
