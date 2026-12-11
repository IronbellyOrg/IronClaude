# Wave 1.6 Branch A (log-call inspection), returned by troubleshoot-analyst, persisted on receipt

degraded: false. Query target: relay.check/run_sweep/coverage_unknown/_scan; asks/commands.py; sweep probes/report/models/classify/commands.

Summary (26 hits; prior audit re-verified):
- No per-row reason for "coverage unknown" is recorded anywhere: probes.py:947 collapses readable/cut/no-reply into one flag; models.py:244, :281 store only the flag; report.py:907-909 and :406 keep only row ids; tail_complete is never emitted.
- check() is silent on every exit-0 branch: commands.py:55; relay.py:208 (reason discarded), :209-210, :214, :215-216; coverage_unknown() silent at relay.py:70, :76-77.
- The report's reason line misstates the rule: report.py:412 "Ask coverage unknown (tail cut, no assistant record in it)", same wording models.py:242, report.py:24, :902; code tests for a human reply (probes.py:934-936, :947; sweep/asks.py:329 has_human_reply).
- Surviving sinks: unscanned sources with reasons (probes.py:956-992, :2278-2290; report sources[].unscanned at report.py:943); per-run report and JSON plus latest.json under .dev/sweeps/ (sweep/commands.py:591-612); run ledger last_scan_at only on complete scans (relay.py:211); ask ledger receives only coverage_complete bool (store.py:89).
- Which arm caused a past exit 0 can be told only from that minute's sweep JSON plus the ask ledger.

Breakdown: logger_call 7 | print 5 | exception_handler 14 | error_reporter_init 0. Richness: rich 7 | minimal 9 | silent 10.
