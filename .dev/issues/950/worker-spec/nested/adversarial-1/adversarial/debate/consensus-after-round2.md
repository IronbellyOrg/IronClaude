# Emerging consensus after Round 2 (orchestrator summary, read from round2-A/B/C final tables)

All 24 diff points have a majority winner. Merged rules the three advocates converge on:

1. Layout: resolvers (identity, delivery, mode) with a false-positive / false-negative / action-on-doubt row each; an ordered exception table; one decision core where any `unknown` means allow. (A, B, C)
2. Identity: payload has no `agent_id`; `ORCA_TERMINAL_HANDLE` set and `CLAUDE_CODE_SESSION_ID` equals payload `session_id`; the latest preamble from real user-message events only (quotes and examples excluded) names a Task ID and Dispatch ID; `orca orchestration dispatch-show --task <id> --from <handle> --json` shows `assignee_handle` equal to the handle, status `dispatched`, matching dispatch and consistent generation. Any miss means allow. First-entry-only reading is rejected (A-002).
3. Delivery: Orca row first (terminal state or `capability_revoked_at` means settled or fenced); a transcript `worker_done` counts only with a matching successful result; a pending ask allows silently; a timed-out ask blocks once per correlated message ID with "resume this same ID"; unknown ID allows.
4. Exceptions: `stop_hook_active`, subagent (`agent_id`), mode `off`, identity unknown (coordinator and person sessions), settled, fenced, pending ask, S6 (interrupt text AND a later handoff file naming the same Task and Dispatch IDs), cap reached.
5. Loop control: 2 blocks per verified dispatch ID, held in a locked state file with reserve-before-emit and an event key; `stop_hook_active` true allows and is not counted; unreadable Orca row means no cap mutation.
6. Mode: `off` / `log` / `enforce`; default `log`; invalid or unreadable means `log`; the log records the mode source; only owner or maintainer flips it; a worker is forbidden by text to write it (not a security boundary). Open detail: whether file `off` beats an env `enforce`.
7. Budgets: hooks.json timeout 5 s; Orca call at most 3 s; 64 KiB stdout and 4 MiB scan caps; one nonblocking lock attempt; failure allows.
8. I/O: read named fields only; allow is empty stdout and exit 0; block is JSON with exit 0, never JSON plus exit 2; log has no transcript text, tokens or report contents.
9. Installer: add `worker-stop-guard.sh` to `_FRESHNESS_SCRIPTS` (`install_hooks.py:42`); add a `Stop` key to hooks.json; rewrite `tests/cli/test_install_hooks.py:999` (recheck `:217` and `:1184`); new `tests/hooks/test_worker_stop_guard.py`; no contract change; a future marker is a separate design.
10. Rollout: P1 log; P2 live Orca matrix (normal done, omitted done, ask timeout and resume, S6, coordinator, person, coexistence with the user Orca Stop hook, parallel Stop hooks); P3 owner flips to enforce after zero false would-blocks over an owner-set window.

Residual holes the advocates named: no verified verb maps a terminal handle to its current dispatch; transcript freshness at Stop time is unproven (no completeness watermark); mode-file authorship cannot be proven; the Orca Stop hook and ours run in parallel.
