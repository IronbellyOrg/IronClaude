# /sc:analyze report: src/superclaude/cli/issue_watch (architecture, quick)

Command: `/sc:analyze src/superclaude/cli/issue_watch --focus architecture --depth quick --unattended --report-dir .dev/issuecleanup/a717/1/analyze`
Master checked: f2894fc44f6e68a7dd6a78c75f59683cb0b5acb9 (worktree `ironbelly/Analyze717`, clean).
Codegraph: index_state=fresh, checked_at=2026-11-24T21:01:32Z; degraded: none (one status call; the checks below were done with Grep and Read)

## Layout (6,965 lines, 15 files)

| File | Lines | Role |
|---|---|---|
| cycle.py | 1544 | One poll cycle: config, login, discover, candidates, claim, status JSON (`cycle.py:1425-1475`) |
| github.py | 1158 | `gh` reads, rate-limit wait (`github.py:469-524`), call budget |
| record.py | 865 | Dispatch store (`dispatch.json`), day cap (`record.py:443`, `:699`) |
| dispatch.py | 522 | `run-all` sweep over Orca repos, 270 s loop cap (`dispatch.py:54`) |
| launch.py | 416 | Builds the claim prompt and the Orca launch |
| audit.py | 406 | Audit log and the closed reasons table (`audit.py:51-68`) |
| predicates.py | 360 | Approval checks (`predicates.py:220-272`) |
| cli.py, first_run.py, generate.py, repo_init.py, repos.py, runner.py, defaults.py | 2,150 | Commands, zero-setup first run, config generation |

## Architecture findings relevant to issues 809, 810 and 811

1. **No wake channel, no plan check, no hold state.** `grep` over `src` and `docs` for `plan_requests`, `held_incomplete`, `plan_stuck`, `would_baseline`, `sc:coordinator` finds nothing. The watcher only claims (`launch.py:36-43`, stage per Status) and never writes a message for the coordinator. PR 686 (the code that had these) is CLOSED unmerged.
2. **Approvals made before the store existed are already refused.** `predicates.py:268-269` returns `approval_before_init` when `approval.created_at <= store_created_at`; the reason is in the audit table (`audit.py:68`) and tested (`tests/issue_watch/test_predicates.py:253-263`). This is the master form of the "switch-on baseline".
3. **Poll cadence is not in this code.** No `interval` setting exists in `issue_watch/*.py`. The cadence is the Coder-template cron line `*/5 * * * *` (`docs/designs/issue-watcher-zero-setup-coder-handoff.md:23`). The code is sized for it: `LOOP_CAP_S = 270` (`dispatch.py:54`); a sweep can run 270 s plus a 255 s child (`dispatch.py:467-469`) and `flock -n` then skips a tick.
4. **Rate-limit wait is stored once per store,** `next_permitted_at` (`cycle.py:778-791`, `cycle.py:1468`), from the header or a 3600 s clamp (`github.py:511-524`).

Severity: none of these is a defect on master; they are the gaps the three issues ask about.
