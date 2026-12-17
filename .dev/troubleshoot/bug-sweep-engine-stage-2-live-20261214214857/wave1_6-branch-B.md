# Wave 1.6 Branch B: log-config inspection (returned by troubleshoot-analyst, persisted by parent on receipt)

degraded: false.

Answer (as returned): a cron run cannot record per-Run or per-call-kind timing, or why a Run was chosen, without a code change. No logging library or log level is used in sweep, engine or coord_watch (grep for logging/getLogger/warnings.warn: nothing). Every budget and window value is a code constant; `engine tick` takes only `--root` and `--module` (src/superclaude/cli/engine/cli.py:39-69); the worker passes `params={}` (src/superclaude/cli/engine/worker.py:156) so the window is always 6h; worker stdout/stderr go to DEVNULL (worker.py:572-575) and module stdout to devnull (worker.py:162-163).

Kept: one JSON line per tick with status, reason_code, duration_s (worker.py:305-321); report JSON with collected.start/end (whole collect, src/superclaude/cli/sweep/report.py:154-158, 968-971), sources[] names carrying call kind and Run (`orca worker-list <run>`) and unscanned reasons, no per-source elapsed time; scope.runs without a bound-vs-ledger marker (report.py:972-976).

Lost: the "Run ids from the Run ledger built ..." line only goes to the .md report (ledger.py:637-646, report.py:297); quiet ticks write no .md (src/superclaude/cli/sweep/module.py:309-312); .md pairs trimmed after 3600 s (src/superclaude/cli/sweep/commands.py:48); ledger Runs dropped by the scope filter (commands.py:581-585) or the untrusted-not-tied rule (src/superclaude/cli/sweep/probes.py:1567-1570) leave no record.

Retention: report pairs 3600 s; latest.json never trimmed; engine state.json overwritten each attempt (src/superclaude/cli/engine/state.py:204-215); publish.json overwritten, write failure swallowed (module.py:173-185); cron log append-only.

Scope/time controls: ORCA_AGENT_SESSION_ID / ORCA_TERMINAL_HANDLE switch from ledger to bind_run (commands.py:569); SUPERCLAUDE_RUN_LEDGER picks the ledger file (ledger.py:378-384); Budget 90 s / 10 s per call fixed (probes.py:186-187); module timeout 100 s (module.py:387); tick killed at 240 + 5 s (worker.py:54-59); worker runs `python -I`.

No-code-change capture route (UNVERIFIED, invocation-site only): point ORCA_CLI_COMMAND on the cron line at a timing wrapper outside the checkout that logs start time, argv, duration and exit code for each call and then execs the real orca-ide with stdout, stderr and exit code unchanged (worker keeps ORCA_CLI_COMMAND outside --root, worker.py:413-419; probes.py:300-302, 360-366). Same for git via a PATH entry outside the checkout (worker.py:408-412, probes.py:417-418).

Reachability verdicts (as returned): sweep/module.py:121, 128, 226 filtered_out; engine/worker.py:162 filtered_out; engine/worker.py:316 reaches_sink; engine/cli.py:60 reaches_sink; sweep/report.py:297 unknown; sweep/report.py:968, 979 reaches_sink; engine/state.py:175 reaches_sink.
