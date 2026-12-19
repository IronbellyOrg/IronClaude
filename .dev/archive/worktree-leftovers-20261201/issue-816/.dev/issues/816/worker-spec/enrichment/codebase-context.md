# Codebase context for issue 816 (W8 and the audit-log reader)

Tier: primary (Augment code search on `integration`, plus direct reads of this worktree at HEAD 2ca358630). Not run as a nested `/sc:analyze`; no nested directory exists.

## Verified facts (this worktree, src/superclaude/cli/issue_watch/)

- `cli.py:179-197` `status_command`: builds `cycle.status_report(FileStore(state_dir), audit.AuditLog(state_dir), now)`; prints JSON or text; `sys.exit(0 if report["healthy"] else _EXIT_UNHEALTHY)`. `_EXIT_UNHEALTHY = 1` (cli.py:36), `_EXIT_STORE = 6` (cli.py:39).
- `cycle.py:1562-1660` `status_report(store, audit, now, *, which, prompts)`: docstring says "`audit` is accepted for the fixed signature and not read" and "Reads `dispatch.json` and the `DISABLED` mtime and nothing else: no lock, no write, no probe, no `gh`". Returns `healthy` (age is not None and age <= `HEALTH_AGE_S`), `last_completed_cycle_age_seconds`, `disabled_since`, `next_permitted_at`, `counts`, `day_cap_used`, `stale`, `retry`.
- Tests already call `status_report(store, None, NOW)`: the `audit` argument may be None. A reader must accept None.
- `cycle.py:493-504` `resolve_exit`: precedence 2, 6, 7, 5, 3, 4; 75 only when it is the sole condition; else 0. So one cycle line carries ONE exit, the highest-precedence condition. A cycle with both a 3 and a 7 condition logs 7.
- `audit.py:26-110` `REASON_TABLE` (65 names, pinned by `tests/issue_watch/test_audit.py` `test_reasons_pin_65_names`). Cycle-kind reasons by exit: 2 (config_invalid, approvers_invalid, platform_unsupported, worktree_invalid, origin_mismatch, orca_not_found, account_id_mismatch); 6 (store_invalid, store_missing, lock_missing, lock_invalid, state_dir_unwritable); 3 (login_invalid, gh_auth_failed, gh_timeout, gh_non_json, project_read_failed); 4 (truncated, discovery_duplicate); 5 (rate_limited, rate_limit_clamped); 75 (lock_held); 1 (cycle_crashed); 0 (disabled, disabled_mid_cycle, not_enabled, cycle_complete). Entry-kind reasons with exit 7: prompt_invalid, revalidation_transient, spawn_error, launch_unknown.
- `audit.py:300-327` `cycle_line(...)` writes the `exit` key and a `reason` key; `kind` is `cycle`. Other kinds: decision, skip, entry, warning, note. `audit.py:~397-412` `stderr_fallback` writes a cycle-shaped JSON line to stderr only (crash, exit 2 before state_dir known, exit 6 state_dir_unwritable): those cycles are NOT in `audit.jsonl`.
- `audit.py:114-115,149-164` rotation: `ROTATE_BYTES = 5 MiB`, `_ROTATIONS = 4`; at the start of a cycle with the lock held, `.3`→`.4`, `.2`→`.3`, `.1`→`.2`, current→`.1`. The exit-75 path appends and never rotates. A reader that needs 3 cycle lines may have to read `.1`.
- `docs/designs/issue-watcher.md:121` states `status` "None; no file's mtime changes (FR-021)" and exit codes 0, 1, 2, 6. §10.2 (line ~733) says it "reads nothing else". W8 amends both.
- `cycle.py:1477` `SloNumbers`, `cycle.py:~1497` `slo_numbers(lines, doc, now)` takes an iterable of audit lines, oldest first: its input shape is what a shared reader should yield.

## Consequences for the design

1. The reader is a new pure function over a path list: yield parsed dict lines oldest first, tolerate torn, non-JSON and unknown lines, bound bytes read (tail only), and open files read-only so `status` stays lock-free and write-free (FR-021).
2. Because a cycle line carries one exit by precedence, "three cycles ending in 3, 4, 5, 6 or 7" is a property of consecutive cycle-kind lines only; other kinds must be ignored, not counted.
3. Cycles that never reach `audit.jsonl` (stderr fallback; exit 6 state_dir_unwritable; exit 2 before state_dir) are invisible to the audit-log rule. Exit 6 from an unreadable store is already covered by `status` exit 6 itself. This is a documented blind spot, not a bug to fix here.
4. Exit 1 (cycle_crashed), 2, 75 and 0 need an explicit rule. Exit 75 is a skipped overlap (lock held), not a result; exit 0 is good; exit 1 and 2 are bad in a different sense (crash, config) and are outside the issue's named set.
5. `status` already has exit 1 for unhealthy and 6 for store; a new alert exit must not collide with 2 (config) or 6 (store). The least change is to reuse exit 1 and add an `alert` field and reason to `--json`.
6. The `status` JSON schema (design 10.2) is a contract; adding fields is additive, but the text in 10.2 and the exit-code table at line 121 must change in the same PR.
