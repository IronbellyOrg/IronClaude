# Wave 1.6 Branch A: log-call inspection (returned by troubleshoot-analyst, persisted by parent on receipt)

degraded: false. captured_bytes: null for all (no byte counts supplied).

Answer (as returned): nothing records how much of the 90 s budget (src/superclaude/cli/sweep/probes.py:186) went to each Run or call kind. Surviving timings: collect start/end only (probes.py:2054, written at report.py:968-971) and the module start/finish to the second (src/superclaude/cli/engine/worker.py:314). No Python logging, no error reporter; worker stdout/stderr discarded.

Key hits (as returned):
- probes.py:291 budget_reason "unscanned: time budget reached (90 s)": names the total, not elapsed or which call ran out.
- probes.py:458-459 and 470-475: a call never started (under 1 s left) and a call that ran and hit its cut timeout both become the same "time budget reached (90 s)" text; the original "timeout after N s" (probes.py:367-368) is replaced.
- probes.py:1567-1570: a ledger Run whose workers are all outside the project still costs a worker-list call and page calls (probes.py:1558), its rows are discarded (buf, :1552), and nothing records it was read or how long it took; failure recorded once as "orca worker-list (ledger Run)" (:1527-1538).
- probes.py:1752, 1810, 1817-1821: worker-show rows, 5 parallel threads, no timing or start order; which dispatches hit the cut can change per tick.
- probes.py:1282-1293: git status rows, GitCallFailed text replaced by "worktree not readable".
- probes.py:2397, 1056, 2416: transcripts skipped after the budget, partial backward reads, 32 MiB scan cap; no size or time recorded.
- src/superclaude/cli/sweep/module.py:307: fingerprint/quiet failure silently publishes; module.py:180-182 publish.json keeps only the hash; sources[].name and sources[].unscanned feed the fingerprint (src/superclaude/cli/sweep/contract.py:55-56, 64).
- src/superclaude/cli/sweep/commands.py:581: ledger Runs filtered here leave no trace; the ledger source line is only in the .md report.
- src/superclaude/cli/engine/worker.py:174: exception class and stage not kept.
- src/superclaude/cli/coord_watch/observation.py:241 and coord_watch/module.py:98: run_mismatch detail and Run count never stored; only scope.runs in latest.json shows 14.

3-W's (as returned): When: no per-call or per-Run timestamps. Where: sources[] say which reads were skipped, not which earlier reads used the budget. Why: two failure kinds collapse into one message; the fingerprint's changed field is not recorded, and budget-cut rows feed the fingerprint.
