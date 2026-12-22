---
topic: "Sweep Engine stage 2: change watcher, quiet ticks, cron cutover and contract text @.dev/issues/1347/issue-summary.md"
domain: architecture
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-12-21T18:40:00Z
---

# Seed Brief: sweep-engine-stage-2

Source facts: `.dev/issues/1347/issue-summary.md`, `.dev/issues/1347/accuracy-check.md` (checked against origin/integration a6b379db9), `.dev/issues/1347/recommend.md`. The dialogue ran without a person (no `--interactive`); answers come from those files, not from the owner. The owner's three open decisions are NOT answered here.

## Problem Statement

The coordinator (the standing Claude session that runs this project's workers) wakes on an in-chat timer every 10 minutes and spends model tokens and chat space on every wake, even when nothing changed. Issue 1347 moves that checking into a cron job that uses no model (the Sweep Engine, `superclaude engine tick`) and wakes the coordinator only on a real change. Most code is merged (quiet tick rule, `coord_watch` watcher, one allowlisted wake send, contract wording, chain map rows). What hurts today: the watcher has never seeded or sent a wake on the host, the host crontab holds only the stage-one line against an empty root, the in-chat prompt still fires, and the 2026-12-21 field report asks for more than the issue's four boxes.

## Known Context

- Built: quiet tick (`tests/engine/test_quiet_tick.py`, 12 tests; publishes at least every 1800 s); watcher `src/superclaude/cli/coord_watch/` (199 test functions, reason token `not_seeded` on every host tick since 2026-12-15); one send template `--from coord-watch` plus two read-only lookups (`policy.py:31-68`); contract wording WC-16 and "Liveness supervision" (PR 1358, pinned by `tests/skills/test_worker_contract.py:2213-2232`); chain map rows point at #1347.
- Wake-send live check X-006 met 2026-12-14 23:53Z. The unrun X-006 (ask send, `--from ask-relay`) belongs to issue 1399. LC3 met 2026-12-15; LC4, LC8 not run; LC9 (does the line survive a restart) open.
- PR 1563 added `engine tick --workspace <folder>` so one tick scans every project; the Coder-template change that installs that line is a separate pull request in another repository, not done. The crontab line is managed and rewritten at each boot.
- Since issue 989 the watcher deliberately mutes decision changes (`changes.py:19-23`); `superclaude asks outstanding --if-changed` is the change-only decision display.
- No inbox source, no open-pull-request source and no merged-PR source exists in the sweep or watcher code. `engine status` calls a module unhealthy when its last complete scan is older than 600 s; there is no separate liveness file, and whether a quiet tick refreshes the stamp is unchecked.
- No sentence says a woken coordinator with no change prints nothing.
- The engine guide contradicts itself on X-006 (`sweep-engine.md:9` vs `:170`, `:187`).

## Constraints

- The task is read-only except one wake message (allowlist of exactly one send). No model call in a tick.
- Live host steps (cron install, wake send, `--module sweep` lift, retiring the in-chat prompt) each need the owner's typed go; this worker makes no commit, push, PR, cron line or wake.
- Retiring the in-chat prompt (LC8) must come only after the watcher has sent and a coordinator has handled one real wake (LC4); otherwise the coordinator has no wake at all.
- New sources widen what the watcher reads from GitHub and Orca and need new allowlist entries.
- Guide text and runbook rows must agree (X-006 contradiction).

## Success Criteria

- REQ-1347001: X-006 result recorded, engine cron line installed, in-chat prompt retired (`crontab -l` shows the line, `superclaude engine status` healthy).
- REQ-1347002: watcher and single wake exist; quiet tick writes no report and spends no tokens (`uv run pytest tests/engine -q` passes with new tests, plus a recorded live run).
- REQ-1347003: contract wording for WC-16 and "Liveness supervision" lands in the same pull request as the cron cutover (`uv run pytest tests/skills/test_worker_contract.py -q`).
- REQ-1347004: chain map rows citing 757 point at this issue (already met).

## Enrichment Context

Full artifact: `.dev/brainstorms/20261221-183837-sweep-engine-stage-2/enrichment/codebase-context.md` (codebase, quality_tier primary). Research skipped (`--no-research`).

- `not_seeded` means the scan the watcher read was never complete (`observation.py:338` `complete = not unread and not gap`; `changes.py` `_seed` seeds only a complete observation; `pending.py` returns `NOT_SEEDED` while the state file is missing). The first version of this brief guessed an empty or unscoped root. CORRECTED during the debate (all three variants and the diff analysis, X-002): the recorded cause on 2026-12-15 was 14 old finished workers' rows counted as unread on the real checkout (runbook `sweep-engine-runbook.md:25-26`), and an empty root would end `run_mismatch`, not `not_seeded`. The coordinator later reported the same cause (owner-answers.md). Host state is still UNVERIFIED by this run.
- A successful engine run sets `last_complete_scan_at` (`engine/state.py:253-266`), and `engine status` reads it with a 600 s limit. A quiet tick rewrites only `latest.json` (`sweep/module.py:212`), so a liveness file may already be covered by the stamp; the open point is whether a quiet tick ends as `success`.
- No pull-request, inbox or merged-PR source exists; adding one means new reads in `sweep/` plus allowlist entries in `coord_watch/policy.py`.

## Open Questions

- OWNER DECISION (a): does the 2026-12-21 field report widen this issue (watch open questions, inbox, open pull requests; a liveness file; a written no-change print rule; about 8 more hours)? The design must hold both branches open.
- OWNER DECISION (b): does the owner give the `go wake` to lift `--module sweep` for stage two? Only workable once the Coder template carries the workspace line.
- OWNER DECISION (c): does the owner retire the in-chat recurring prompt (LC8) after LC4?
- Why does the watcher stay `not_seeded`, and is the cause fixed by PR 1563 (workspace scan) or does it need a seed step of its own?
- REQ-1347003 says contract wording lands in the same PR as the cutover, but it landed in PR 1358 earlier: restate the criterion, or re-land a wording touch in the cutover PR?
- Does a quiet tick refresh the stamp `engine status` reads, so a liveness file is redundant?
- Owner additions of 2026-12-03 (merged-PR check, claim-without-worktree check, terminal-read timeouts FU-9, dropping the implement-finished watcher): in or out?
