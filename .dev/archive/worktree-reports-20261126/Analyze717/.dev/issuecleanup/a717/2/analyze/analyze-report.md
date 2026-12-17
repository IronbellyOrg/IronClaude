# /sc:analyze report: src/superclaude/cli/issue_watch (architecture, quick)

Command: `/sc:analyze src/superclaude/cli/issue_watch --focus architecture --depth quick --unattended --report-dir .dev/issuecleanup/a717/2/analyze`
Codegraph: index_state=fresh, checked_at=2026-11-24T21:02:23Z; degraded: none
Scope: the watcher package (15 modules, 6965 lines) as it is on `master` at f2894fc44, read-only. Question asked by the brief: what exists on master for W4 (throttle backoff), W5 (lock and restart live tests) and W6 (shadow-run acceptance scan).

## Architecture map (verified by Read and Grep)

| Concern | Where | What it does today |
|---|---|---|
| Throttle wait | `github.py:469-524` (`RATE_LIMIT_MAX_WAIT_S = 3600`, `rate_limit_wait`) | Header wait (`Retry-After` 1..3600 s, else `x-ratelimit-reset` within 3600 s), else now + 3600 s `rate_limit_clamped`. Constant; no growth. |
| Throttle write | `cycle.py:692-697` (`_rate_stop`), `cycle.py:782-791` (`_login_step`) | Stores `next_permitted_at`; per-issue and discovery reads always clamp to 3600 s; only the login read (G1, `--include`) can use a header. |
| Throttle gate | `cycle.py:769-780` (`_load`) | A cycle that starts before `next_permitted_at` stops `rate_limited` with no `gh` call. Nothing clears the value after a good cycle; only `reset --rate-limit` does (`record.py:723`, `cli.py:321-340`). |
| Store schema | `record.py:92-131`, `validate` at `record.py:213` | `StoreDoc` has an exact key set and `SCHEMA_VERSION = 1` (`record.py:31`); `MIGRATIONS` ships empty. A new counter field means a schema bump plus a migration. |
| Dispatcher wait | `dispatch.py:243-266`, `dispatch.py:478-483` | A second, account-level `account-rate-wait.json` copies the child's `next_permitted_at` for plain `rate_limited` only; `rate_limit_clamped` writes nothing there. |
| Lock | `record.py:382-417` (`flock` `LOCK_EX|LOCK_NB` on `state_dir/lock`), `cycle.py:724-729` | A held lock gives reason `lock_held`, exit 75 (`audit.py:54`), and a `cycle` audit line. |
| First-run check | `first_run.py:47`, `first_run.py:282-309` | Six automatic steps. Step `lock` holds the store lock in-process and requires exit 75 from a second cycle. Step `restart` reloads the store, runs a second dry run and compares `dispatch.json` byte for byte. It does not restart anything. |
| Reasons table | `audit.py:26-104` | 59 closed reasons with kind and exit; `cycle_crashed` (exit 1) is written by `once` to stderr only (`cli.py:125-136`). |
| Status | `cycle.py:1400-1473`, `cli.py:179-199` | Reads the store only; `audit` is accepted and unused (`cycle.py:1419`); exit 0 when healthy (last completed cycle at most `HEALTH_AGE_S = 900` s old), 1 when not (`cli.py:36`, `cli.py:199`), 6 only for an unreadable store (`cli.py:39`, `cli.py:195`). |
| Cron | `docs/designs/issue-watcher-zero-setup-coder-handoff.md:23` | `flock -n <lock> superclaude issue-watch run-all ... >> ~/.aidev/logs/issue-watch.log`; the dispatcher prints `<repo>: ran <reason> exit=<n>` lines (`cli.py:389-396`). |

## Findings (architecture, severity-rated)

| # | Severity | Finding | Evidence |
|---|---|---|---|
| A1 | Medium | The throttle wait is constant (3600 s) for every non-header case and has no memory of earlier throttles. Growth needs state that does not exist; the store schema is exact-key and versioned. | `github.py:524`, `cycle.py:695`, `record.py:120-131` |
| A2 | Medium | A past `next_permitted_at` is never cleared by a good cycle; "reset after one success" has no hook today. | `cycle.py:1233-1235` (the commit only sets `last_completed_cycle_at`; no `set_next_permitted(None)` call exists in `src/`), `record.py:723-730` |
| A3 | Low | The first-run `lock` step is an in-process simulation of W5's two-process test; the `restart` step does not restart the workspace, so it cannot detect a non-persistent `state_dir`. | `first_run.py:282-309` |
| A4 | Low | No code reads `audit.jsonl` for acceptance; the only check is a hand-run `grep` in the runbook. `slo_numbers` has no production caller. | `docs/designs/issue-watcher-setup.md:228`, `cycle.py:1497` (callers: tests only) |
| A5 | Info | The 3600 s clamp is the shipped, tested rule; design question Q3 asks the owner to accept it and no recorded answer was found (UNVERIFIED). | `docs/designs/issue-watcher.md:109`, `:873` |
| A6 | Info | The watcher is live on this host since 2026-11-23; the rollout tracker #450 was closed 2026-11-24 with the shadow, lock and restart tests replaced by `first_run`. | #450 closing comment |

## Recommendations

1. W4: needs a stated ceiling, a stored streak, a schema bump and a captured real throttle reply before constants are chosen; keep the header value as a floor. Do not start before the owner confirms Q3 is reopened.
2. W5: the owner's rows R18 and R28 (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:44`, `:54`) replaced the manual lock and restart tests with `first_run`, and live audit logs show `lock_held` and a state directory that outlived a host change; carry the persistence need in W14 and drop W5.
3. W6: a read-only scan script over `audit.jsonl` and the cron log is small and independent of the shadow-run gate that no longer exists.

Not run: tests, builds, live cycles, any GitHub write. UNVERIFIED: real GitHub throttle reply shapes (all 20 fixtures under `tests/issue_watch/fixtures/_assumed_shape/` are assumed), the live-host counts quoted in the findings (read-only, this host only), and whether the IronClaude config was enabled by a passing first run (its `first-run.txt` says `failed config: worktree_invalid`).
