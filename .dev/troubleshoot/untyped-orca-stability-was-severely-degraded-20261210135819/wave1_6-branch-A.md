# Wave 1.6 Branch A (log-call inspection), returned by troubleshoot-analyst, persisted on receipt

degraded: false. Query target: src/superclaude/cli/asks/ (plus the sweep it calls).

Summary of the returned inventory (27 hits; full JSON returned to the parent):
- No Python `logging` anywhere in src/superclaude/cli/asks/.
- `--check` path prints nothing: src/superclaude/cli/asks/commands.py:54-55 `sys.exit(relay.check(...))`.
- All four exit-0 branches of check() are silent: relay.py:208 discards the `_scan` reason (`payload, complete, _ = ...`); relay.py:209 (`payload is None`); relay.py:214 (`pending or not complete`); relay.py:215-216 (caught exceptions return 0).
- run_sweep builds rich reasons (relay.py:50-59) that check() then discards.
- coverage_unknown() returns True silently on an unreadable report or malformed sources (relay.py:76-77, 83-84).
- Surviving side channels: run ledger last_scan_at (relay.py:211-212, complete scans only); `.dev/sweeps/latest.json` with the `ask_coverage` block (sweep/commands.py:604); asks.json ledger (store.py).
- Escape case: an exception outside the caught list exits 1 with a traceback (the opposite of the symptom).

Breakdown: logger_call 2 (state files) | print 7 | exception_handler 18 | error_reporter_init 0. Richness: rich 6 | minimal 9 | silent 10 (others n/a).
