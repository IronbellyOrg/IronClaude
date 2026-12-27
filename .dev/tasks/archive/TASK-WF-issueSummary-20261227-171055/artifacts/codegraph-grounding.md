## Run state
index_state: fresh (0 changed files), checked 2026-12-27T17:00Z
worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1774
access: MCP
note: status reports pending references from an interrupted index run, so caller lookups were done with Grep and Read (graph:absent for edges).

## Resolved symbols
lock_trust_findings, conflict_action (pr_submit/conflicts.py); _dest_under_pr_monitor (contract_setup/lockgate.py); _ensure_lock_destination, _ensure_report_destination, write_report (contract_setup/writer.py); _stale_blockers (contract_setup/diagnosis.py); _expected_result (contract_setup/candidate.py); classify_checks (ci.py); parse_args, run_validation_gates, pr_target_ok, origin_ok, is_cross_cutting (fsm.py); resume, detect_crash_window (recovery.py); RunLog (run_log.py); route (severity_router.py).

## Dependents
run_validation_gates: conflicts.py. _stale_blockers: diagnosis.py. _ensure_lock_destination: writer.py write_lock. origin_ok, pr_target_ok: skill prose and tests. detect_crash_window: skill ref conflict-mechanical.md, tests. recovery.resume: no caller found. expected_classifier_result: cli/reflect/commands.py.

## Pre-check
Named source files and symbols were read while planning.
