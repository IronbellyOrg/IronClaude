# Wave 1.6 Branch A (log-call inspection), returned by troubleshoot-analyst, persisted by parent

branch: A  degraded: false  query_target: classify.py (policy_of, _freeze_codes, _rule_waiting_signal) and callers report.py, contract.py, coord_watch/observation.py; whole sweep package searched.

No logger_call, print, loguru, structlog or error-reporter hits anywhere in src/superclaude/cli/sweep, including classify.py, report.py and contract.py. policy_of, _freeze_codes, _stop_codes and _rule_waiting_signal contain no try/except, logging or print: pure functions.

| file:line | call_type | richness | distance_to_symptom | captured_bytes |
|---|---|---|---|---|
| src/superclaude/cli/sweep/commands.py:679 | exception_handler (click.echo to stderr) | minimal | far (fires only when classification raises; symptom is a wrong return value) | null |
| src/superclaude/cli/sweep/commands.py:602 | exception_handler (re-raise StageError) | minimal | far | null |
| src/superclaude/cli/sweep/commands.py:676 | exception_handler (click.echo to stderr) | minimal | far | null |
| src/superclaude/cli/sweep/module.py:307 | exception_handler (`except Exception: scan = fp = quiet = None`) | silent | near (wraps to_json and fingerprint, which serialise rows[].policy); cannot change the value | null |
| src/superclaude/cli/sweep/module.py:54 | exception_handler (command wrapper) | minimal | far; bodies at module.py:61, 71, 134, 232 unread | null |

Worker notes: about 90 other try/except blocks in commands.py, ledger.py, probes.py, scope.py, ask_format.py handle file, subprocess and YAML failures; none is on the path from a contract STOP code to policy_of. observability_gap: nothing records which STOP code made a row frozen; the only trace is the evidence string at classify.py:307-310 on the waiting_signal path, and the policy label carries no reason.

Evidence read by the worker: classify.py:102-112, 184-190, 293-315, 528-540; module.py:290-308; commands.py:595-604, 665-681. Grep-only: report.py:652, 1028; observation.py:86, 158, 329.
