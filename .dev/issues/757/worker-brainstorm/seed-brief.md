---
topic: "Issue #757: run the coordinator sweep outside the coordinator session and wake the session only on change, so the channel stops filling with 'nothing has changed' reports. Read @.dev/issues/757/issue-body.md"
domain: architecture
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-11-24T11:40:00+00:00
---

# Seed Brief: coordinator-sweep-outside-session

Unattended run: no person answered the Socratic questions. Each answer below is taken from the issue body, WORKER-CONTRACT.md, the sweep package and the issue-watch dispatcher, and is marked as such.

## Problem Statement

The standing coordinator keeps a recurring in-session cron prompt that fires every 10 minutes. Each firing runs a model turn that sweeps and prints "Nothing has changed..." into the channel, which costs tokens and fills the channel for zero information. WC-16 (src/superclaude/core/WORKER-CONTRACT.md:290) makes the coordinator run `/sc:sweep` in-session on every wake or wait timeout, at most once per 5 minutes, and says "Phase 1 adds this duty, not a scheduler". The need: a model-free scheduled task that observes, compares with the last state, and wakes the coordinator only on a real change or the first appearance of an outstanding decision.

## Known Context

- Sweep: `superclaude sweep run` (src/superclaude/cli/sweep/commands.py:242-288) collects (probes.collect), classifies (classify_all), renders and calls `_publish` (153-208), the single writer, then prints one JSON object (report.py:613 `to_json`). It publishes a new report file on EVERY run, under `<root>/.dev/sweeps/` (`_check_output`, commands.py:99-123).
- The sweep reads Orca only through the allowlist `ALLOWED_ORCA` (probes.py:49-60: run-current, worker-list, worker-show, task-list, worktree ps/list/current) with the binary `orca-ide`, never bare `orca`. `orchestration send` is not allowed there, so the wake call cannot live inside the sweep package without breaking its read-only contract (tests/sweep/test_readonly.py pins the argv).
- Run binding: with no `--run`, the sweep uses `orchestration run-current`, which needs a terminal bound to a Run (probes.py `bind_run`; exit 2 on no binding). A cron job has no bound terminal, so the Run id must be passed explicitly (`--run run_<12 hex>`).
- Liveness supervision (WORKER-CONTRACT.md:96-111): the coordinator waits with `orca orchestration check --wait --types status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat --timeout-ms 300000`; a `status` message that is not an ack or completion is "logged"; the in-session "sweep" (worker-list, `worktree ps --agent-wait`, one stat per contract) updates heartbeat records and cannot move out of the session without the coordinator's own records.
- Wake channels that exist: `orca orchestration send --to run:<id> --type status ...` (help text: "a sender in no Run must use run:<id>"; group sends exclude the owning coordinator, "send to run:<id> to raise something with yours"); `orca terminal send --terminal <handle> --text ... --enter [--wait-submit s]` (types into a live agent terminal; WC-16 A3 at WORKER-CONTRACT.md:136 allows it only when a probe shows an idle empty prompt). `SendMessage` is a model tool and cannot be called from cron.
- Cron pattern: issue-watch dispatcher: one cron entry, absolute paths, `fcntl.flock(LOCK_EX|LOCK_NB)` loop lock (dispatch.py:154-171) plus `flock -n` in the entry so an overlapping tick is skipped (note at dispatch.py:449-451). `CronCreate` (session-only, expires in 30 days, model-run) is merely allowlisted in orca_worktree.py:890.
- Out of scope per the issue: sweep read model, in-session re-arm of the Orca wait, issue-watch's cron loop.

## Constraints

- No model in the loop for the scheduled task; read-only in effect except its own state file and report output.
- WC-10/WC-16 stay authoritative: only Orca stall proofs make a worker stalled; the sweep recommends nothing; a missing heartbeat is absence, not death.
- Compatible with the coordinator's 300000 ms wait and its re-arm.
- The sweep package keeps exactly one writing function (`_publish`); the new code must not add a second write path to that package.
- Installed primitives never name `src/superclaude/...` paths (CLAUDE.md rule); WORKER-CONTRACT.md is a synced core file (`make verify-sync`).
- Tests go beside tests/sweep/; gates `uv run pytest tests/sweep/`, `make test`, `make lint`, `make verify-sync`.

## Success Criteria

- Two consecutive unchanged ticks: no wake, no coordinator-facing output, no new report file, no model tokens.
- A change (new outstanding decision, class transition, new contract, observer degraded or recovered) produces exactly one wake per distinct change.
- Writes confined to the watcher's state file and `.dev/sweeps/` output; test pinned.
- WC-16 and "Liveness supervision" describe the new division of duty.

## Enrichment Context

Codebase facts (fallback_1 tier, native Read/Grep) are in `.dev/issues/757/worker-brainstorm/enrichment/codebase-context.md`. Research enrichment was skipped: the topic names no external framework (research-light not triggered; research-deep is not run under `--unattended`). Protocol note: SKILL.md gives deep=350K tokens per proposal and refs/agent-spec-builder.md gives 35K; the SKILL figure would STOP every deep run (2 proposals = 700K > 650K), so the ref figure is used (estimate about 115K for 3 proposals, no downgrade). CONTRADICTION: ~/.claude/skills/sc-brainstorm-protocol/SKILL.md vs ~/.claude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md.

## Open Questions

- Q1 Where does the comparison run: a new `superclaude sweep watch` command that imports the sweep collectors in-process (no report per tick), or a wrapper that shells out to `superclaude sweep run` (a report file per tick)?
- Q2 What is in the fingerprint, given `observed_at`, `age_seconds` and free-text `evidence` change every tick?
- Q3 Which wake channel: Orca mailbox `status` to `run:<id>` only, or also `terminal send` for an idle coordinator?
- Q4 Does a wake from a sender in no Run reach the Run mailbox and wake the `--wait`? UNVERIFIED.
- Q5 What does the coordinator do with an out-of-band `status`: WC-16 wording.
- Q6 How is a lost wake recovered (at-least-once vs at-most-once)?
- Q7 Time-based liveness (no heartbeat for window W) is not a state change; who owns it?
- Q8 Wait-timeout turns still cost a model turn every 5 minutes; is that in scope?
