<!-- Lite issue body (a handoff or backlog task with one or a few small decisions). Copy to a temporary file, fill every placeholder (REQUIRED unless it says OPTIONAL) and keep every heading. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess. Priority, the plan and Done when are never N/A. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions: use Lite for simple, low-scope work (the factors and the tier table are in ~/.claude/ISSUE-TIERS.md). -->

**TL;DR.** Issue 950 (closed 2026-12-11) left one piece undone: the worker Stop hook only logs and never blocks, so a worker that ends its turn without `worker_done` or an `ask` is still caught only by the coordinator. The owner decided on 2026-12-11 to build the dormant block path now (default stays `log`), with a 24-hour trial period before the switch to `enforce`.

**Priority.** Medium: planned feature with a working workaround (the coordinator's screen watch and sweep catch a silent worker).

| Decision (OPTIONAL) | Options (reply code) | Agent's pick (authority) |
|---|---|---|
| D1: When does the block path get built? | `D1-a` build it now, shipped dormant (it can only fire when the owner sets mode `enforce`; default stays `log`), plus a `would_block` field in the log so a log window shows what blocking would have done; `D1-b` wait until the log has enough rows, then decide; `D1-c` leave it | `D1-a` (Owner answer 2026-12-11: build now) |
| D2: Who flips to `enforce`? | `D2-a` the owner or a named maintainer, after a window the owner sets; `D2-b` never automatically | `D2-a` (carried from the 950 design, section 11, answer 1; Owner answer 2026-12-01; Owner answer 2026-12-11: the trial period is 24 hours) |

## What was tried
- VERIFIED: Issue 950 shipped the log-only hook with one-source identity (PRs 965, 981, 1131). The hook `src/superclaude/hooks/scripts/worker-stop-guard.sh` is registered for Stop, prints nothing in any mode, and always exits 0. `enforce` is only parsed and logged; `tests/hooks/test_worker_stop_guard.py::test_enforce_mode_never_blocks` pins this.
- VERIFIED (live probe 2026-12-08, one throwaway worker per case, hook installed in log mode): the hook subprocess reaches `orca` (17 of 17 rows `orca_exit` 0). A worker that stops while its row is `dispatched` is logged identity `yes` with task and dispatch ids. After `worker_done`, or after `worker-abandon`, the row is `completed` or `failed` and the hook reads `row_not_open` and allows. Full notes: `.dev/issues/950/probe-results-agent.md` in worktree `/home/coder/workspaces/worktrees/IronClaude/issue-950-wp` (uncommitted).
- VERIFIED (log on the coordinator host, 2026-12-10 20:47Z to 2026-12-11 18:15Z, newest three files only): 1339 rows, all `orca_exit` 0, median 667 ms, 95th percentile 789 ms, max 2020 ms; 1336 `no_row`, 2 `row_not_open`, 1 `open_dispatch` (task_e6f1657edcd3, a real worker stop at 00:42:25Z).
- VERIFIED: the log never records a would-block marker; `signals.settled`, `fenced`, `pending_ask` and `interrupt` are always `unknown`.
- UNVERIFIED: whether Orca sets `completed` at `worker_done` or at the coordinator's ack; whether a Stop can reach a still-open row that is already fenced; transcript completeness at Stop time (the design left it GATED).

## Relevant files and links
- Closed issue: https://github.com/IronbellyOrg/IronClaude/issues/950 (closing note says no tracking issue exists for blocking). Re-check: `gh issue view 950 --repo IronbellyOrg/IronClaude --json state,closedAt`.
- Hook: `/home/coder/workspaces/worktrees/IronClaude/issue-950-wp/src/superclaude/hooks/scripts/worker-stop-guard.sh`; tests `tests/hooks/test_worker_stop_guard.py`, `test_worker_stop_guard_identity.py`, `test_worker_stop_guard_registration.py`.
- Design: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/950/worker-design/design-report.md` (K1 to K11, E1 to E8, B1 and B2, cap of 2 blocks per dispatch, section 11 decisions). Re-check: `ls` that path.
- Contract: `src/superclaude/core/WORKER-CONTRACT.md` WC-14 and rows S6, S13.
- Host install on the coordinator machine: `~/.claude/hooks/worker-stop-guard.sh` plus one Stop entry; backup `~/.claude/settings.json.bak.20261208T185517Z`. Re-check: `jq '.hooks.Stop|length' ~/.claude/settings.json`.
- Branch `ironbelly/issue-950-wp` is 77 commits behind `origin/integration` (checked 2026-12-11): rebase before any change. Re-check: `git rev-list --count HEAD..origin/integration`.

## Done when
- [ ] With mode `enforce`, an identified active worker whose row is open and that stops without `worker_done` or a pending `ask` is blocked once with a short coordinator-directed instruction, at most 2 blocks per dispatch; proof: new tests in `tests/hooks/test_worker_stop_guard*.py` pass with `uv run pytest tests/hooks tests/cli -q`.
- [ ] Person sessions, coordinators, subagents, settled or fenced workers, `stop_hook_active`, and any Orca error, timeout or missing CLI are allowed in `enforce`; proof: one test per case.
- [ ] Mode `log` (the default) prints nothing and logs a `would_block` field; the kill switch (file `off` beats env `enforce`) is re-tested with the block path live; proof: the mode tests.
- [ ] `make lint`, `make sync-dev` and `make verify-sync` pass; PR opened with `/sc:pr-submit --monitor 3` against IronbellyOrg/IronClaude, base `integration`; not merged by the author.
- [ ] The enforce flip itself is NOT part of this issue; it waits for a 24-hour log trial period after this ships, then the owner or a named maintainer flips it (D2).

## Pick-up note
- Do not set `enforce`, create a mode file, or install anything under `~/.claude` without the owner's typed go in chat.
- Rebase onto `origin/integration` first (never force push). Build against the CURRENT hook; the 2026-12-03 narrowing removed transcript reading, so the allow rules use Orca rows only: settled and fenced both read as a non-open row, and the S6 handoff is detected by `stat` of the dispatch's handoff file, not by transcript.
- The plan has more than 3 tasks, so run `/sc:workflow` then `/sc:reflect` before `/sc:implement`.
- Stage the evidence notes under `.dev/issues/950/` with the change; never stage anything under `.claude/` except `.claude/settings.json`.

<!-- issue-template: lite -->


## Planner notes (added by the worker, not part of the posted issue)

- Current hook, on `origin/integration` at 07f379055: `/home/coder/workspaces/worktrees/IronClaude/issue-950-wp/src/superclaude/hooks/scripts/worker-stop-guard.sh` (version 2). Identity comes only from `orca orchestration worker-list` (open status `dispatched`). It prints nothing, always exits 0, logs `decision: "allow"`.
- Tests today: `tests/hooks/test_worker_stop_guard.py`, `test_worker_stop_guard_identity.py`, `test_worker_stop_guard_registration.py`; `test_enforce_mode_never_blocks` must be rewritten (enforce now blocks).
- Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/issues/950/probe-results-agent.md`, `next-steps-agent.md` (draft plan, steps 2 to 5), and the design report `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/950/worker-design/design-report.md` (cap of 2 per dispatch, reserve before print, reason templates in section 4.6).
- Constraints from the owner's 2026-12-03 narrowing: no transcript reading; Orca rows and `stat` only; anything uncertain allows.
- Block rule: identity yes AND mode enforce AND no allow rule matched. Allow rules: `stop_hook_active`, `agent_id`, mode off, no handle, row not open (settled or fenced), cap of 2 reached, S6 handoff file newer than the dispatch start (found by `stat` only). A pending `ask` cannot be seen without the transcript: say so in the plan and keep the cap of 2 as the bound.
- Log field `would_block` (true or false) in every row where identity is yes; also logged in `log` mode, where nothing is printed.
- Blocks are counted per dispatch id with an atomic file create under `~/.claude/state/worker-stop/`; no rename, no lock; a failed reservation allows.
- Not in scope: the enforce flip, the StopFailure retry hook, the cap_reached row writer, installing anything under `~/.claude`.
- Branch is `ironbelly/issue-950-wp` (kept; the PR head is that branch).
