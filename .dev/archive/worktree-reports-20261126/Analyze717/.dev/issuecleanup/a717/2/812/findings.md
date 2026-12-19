# Findings for issue 812: Issue watcher W4, exponential backoff with a ceiling for GitHub throttling

Read on 2026-11-24 against master at f2894fc44 (worktree `Analyze717`). Read-only: no GitHub write, no code change. Sources: issues 812, 717 (body, its "Review of the three issues together", its "Backlog review, 2026-11-24" comment), 450, 774, 777; the plan files under `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`; the `/sc:analyze` report `/home/coder/workspaces/worktrees/IronClaude/Analyze717/.dev/issuecleanup/a717/2/analyze/analyze-report.md`.

## Relevancy

The need is real in principle and unproven in practice.

What master does today (all verified by Read):
- `src/superclaude/cli/issue_watch/github.py:469` sets `RATE_LIMIT_MAX_WAIT_S = 3600`. `rate_limit_wait` (`github.py:511-524`) returns `Retry-After` (1 to 3600 s), else the `x-ratelimit-reset` time if within 3600 s, else now + 3600 s with reason `rate_limit_clamped`. The wait never grows and never depends on an earlier throttle.
- Only the login read (G1, the one `gh` call that carries `--include` headers) can use a header. Every other throttled read, including discovery and the per-issue reads, always takes the 3600 s clamp: `cycle.py:692-697` (`_rate_stop`), `cycle.py:782-791` (`_login_step`), and design note C22 at `docs/designs/issue-watcher.md:109` and `:609`.
- The stored time is `next_permitted_at` in `dispatch.json` (`record.py:97`, `record.py:728-730`). A cycle that starts before it stops `rate_limited` with no `gh` call (`cycle.py:778-780`). Nothing clears it after a good cycle: the commit step only sets `last_completed_cycle_at` (`cycle.py:1233-1235`), and the only clear is the manual `reset --rate-limit` (`record.py:723-725`, `cli.py:321-340`). So "reset after one success" has no hook today; a past value is harmless because the check is `now < wait`.
- The dispatcher keeps a second, account-wide wait file (`dispatch.py:243-266`, used at `dispatch.py:374-377`) and writes it for plain `rate_limited` only (`dispatch.py:478-483`), not for the clamp.
- Tests pin the clamp: `tests/issue_watch/test_cycle.py:1970-1976` (header 3601, 86400, 0, "soon" and none all give 3600 `rate_limit_clamped`), `:2002-2015`, `:3758-3768`; `tests/issue_watch/test_github.py:606` and `:615`.

Is the need still real? The item's reason is that a fixed one-hour wait is too long for a short throttle. Evidence on this host (read-only, `~/.local/state/superclaude/issue-watch/*/audit.jsonl`): 4459 cycle lines, 0 lines containing `rate_limit`. At one cycle per minute (cron line `* * * * *` in `crontab -l`) and 2 to 15 `gh` calls per cycle, the watcher is far below GitHub's primary limit, so no throttle was recorded in about 23 hours of live running (first line 2026-11-23T21:56Z, last read 2026-11-24T21:05Z). GitHub's own guidance (https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api, fetched 2026-11-24): wait `retry-after` seconds if present; wait until `x-ratelimit-reset` if the remaining count is 0; otherwise wait at least one minute, and for persistent secondary throttling make the delays exponentially increasing up to a retry cap. That matches W4's no-header case, and shows the real gain: start near 60 s and grow, instead of idling an hour for a throttle that may last a minute.

No PR touched this. `gh pr list --state all --search "backoff OR rate limit watcher OR lock_held"` found only #686 (closed, unmerged) and #243 (unrelated). PR #707 (2ea524514) and #759 (f75cf81e3) did not change the wait rule; #759 is a failed-first-run retry (`dispatch.py:440-445`), not W4, as the #717 backlog review also says.

Not verifiable: the real shape of a GitHub throttle reply. All 20 fixtures in `tests/issue_watch/fixtures/_assumed_shape/` are assumed shapes (UNVERIFIED against real replies; #450's closing comment confirms none were replaced).

## Value

Gives: a shorter first wait after a short throttle, so approved issues are picked up minutes, not an hour, later; and a bounded, documented ceiling. Depends on it: nothing; W9 (#817, conditional reads) lowers the chance of throttling but does not need W4.

Without it: behaviour stays as shipped and tested. The cost is only paid when a throttle happens; none is recorded in 4459 live cycles. A throttle with a header already waits the header time (login read only). Risk of building it wrongly: a growing wait can hide a real fault for hours, and any change touches the store schema (below).

## Contradictions

- Design question Q3 (`docs/designs/issue-watcher.md:873`): "accept the 3600 s clamp for per-issue rate limits (C22)". The clamp is the shipped, tested behaviour. W4 asks to replace it, so W4 reopens an owner question. Whether the owner answered Q3 is not recorded in any document I read (UNVERIFIED); the item itself says "655 does not state the ceiling".
- The plan files are silent: `grep -n -i "backoff|exponential|C22|3600|clamp"` over `SPEC.md`, `DECISIONS.md`, `spec/FOLLOW-UPS.md` and every `debates/*/VERDICT.md` returned nothing. No plan decision supports or forbids W4.
- Architecture: `StoreDoc` has an exact key set (`record.py:120-131`) and `SCHEMA_VERSION = 1` with an empty `MIGRATIONS` table (`record.py:31`, `:247`). A stored streak counter is a schema change (a new key, a version bump and a migration); the alternative is a side file like the dispatcher's `account-rate-wait.json`. Either must keep the rule that a migration never writes on load (test `test_ac22_file_store_migrates_in_memory_and_never_writes__nfr011`, `tests/issue_watch/test_record.py:528`), and the key-set tests in that file need updating. This is a cost, not a prohibition.
- Owner baseline PR #729 (2026-11-23) adopts none of issue 655's architecture as is; W4 is a 655 feature tracked as "uncovered", so adding it is allowed but not required.
- `WORKER-CONTRACT.md` and `HOW-WE-WORK.md` say nothing about watcher throttling. None found there.

## Conflicts with other open issues

- #817 (W9, conditional reads): related, not a duplicate. Both wait for real captured GitHub replies and a call-budget measurement; build neither first. The #717 review (point 5) says so.
- #811 (W3, configurable poll interval): overlap in effect. A shorter interval raises throttle risk; a longer one lowers it. Decide W3 first or together.
- #819 (W11, retry of an unknown launch): related; a throttled launch read must not be confused with `launch_unknown`.
- #823 (W15) and #774: docs that state the 3600 s rule would change (`docs/designs/issue-watcher-setup.md:336`, `:396-397`).
- #717: umbrella. Its comment of 2026-11-24 says "W4/W9 still need captured throttle/call-budget evidence".
- #761 and #777: no conflict.

## Recommended priority

P3 (Low): no throttle in 4459 live cycles, the shipped clamp is safe and tested, and the item itself waits on captured replies.

## Recommended complexity and size

Medium, M. It spans `github.py`, `cycle.py`, `record.py` (schema key or side file, migration), `dispatch.py` (account wait for the clamp case), the existing tests that pin 3600 s (listed under Relevancy), two design docs and the runbook, plus a new test for the geometric growth and the reset. The ceiling and the first step are not stated by 655 (UNVERIFIED), so one owner decision comes first.

## Suggested action

Keep open with changes: (1) restate it as "no-header case only": keep the header value as the floor, start at 60 s as GitHub advises, double per consecutive throttle up to the 3600 s ceiling that is already in the code, and clear the streak after one good cycle; (2) say plainly that it reopens design question Q3 and needs the owner's answer; (3) mark it blocked by a captured real throttle reply (no live capture exists) and by W3 (#811) for the interval; (4) record that a stored streak means a schema bump. Until then it stays P3 and unstarted.
