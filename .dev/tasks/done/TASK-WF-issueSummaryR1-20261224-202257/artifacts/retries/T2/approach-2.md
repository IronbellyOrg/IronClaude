Implementer claims (attempt 2).
Built: Budget.reserve_s and reserved(); SweepContext.reserve_exempt; COORD- Runs kept and read order in commands._build_context; in probes._orca_reads a held() check before the first worker-list, each page, each task-list, and in _show_call for non-running workers; running workers' shows first; outcome_liveness and worker_running moved to models.py.
Why: the smallest change that keeps time for the worktree and transcript reads without a new sweep class.
Added beyond the plan: state.truncated on a reserve skip, so a session of a skipped Run is not taken to have no Orca origin.
AC1: tests/sweep/test_read_order.py. AC2: reserve_s defaults to 0. AC3: _build_context signature unchanged.
The A2 fix added held_row() and an `any(s.unscanned == over for s in buf)` branch whose comment names only the later-page case.
