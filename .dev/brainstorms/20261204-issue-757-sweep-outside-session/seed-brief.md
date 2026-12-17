---
topic: "Run the coordinator sweep outside the session and wake it only on change @.dev/issues/757/issue-summary.md"
domain: architecture
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-12-04T05:40:00+00:00
---

# Seed Brief: coordinator-sweep-outside-session (redo, 2026-12-04)

Mode: attended command, `--interactive` not set, so the Socratic answers below are taken from the issue, its comments, the 2026-11-24 brainstorm and risk tests (background only, partly stale), and the code at origin/integration 55fb2a574. No person answered. Full record: `socratic-dialogue.md`.

## Problem Statement

The standing coordinator session runs a recurring in-session prompt (10 minutes in the issue body, 11 in the 2026-12-03 comment) that runs the sweep and prints "Nothing has changed..." even when nothing did. Each empty tick costs a whole model turn (measured: 126 to 203 output tokens but 330k to 470k tokens re-read from cache). WC-16 still says "Phase 1 adds this duty, not a scheduler", with one exception, the ask safety net. The need is a model-free job outside the session that compares each observation with the last saved state and wakes the coordinator only on a real change or a first-time outstanding decision. On 2026-12-03 the owner widened it: deploy the merged ask net, add merged-PR and claim-without-worktree checks to the outside job, put a timeout on every `orca terminal` read, drop the implement-finished watcher.

## Known Context

- The ask net (`superclaude asks`) now exists: one Orca automation with a model-free precheck, but the wake is sent by the paid sonnet agent the precheck gates, and each tick runs a full `superclaude sweep run` (14 to 20 s, 54 read-only Orca calls, writes a report).
- The sweep package has three writing functions (not one), 12 allowed Orca templates (not 10), project scoping (WC-19), and `latest.json` with one hour of history.
- One Orca Run per project is now the rule (issue 755 closed), so Run-rebinding logic from the old design shrinks.
- Live tests (2026-11-24, not re-run): cron sends need `--from <coordinator handle>`; a wait without `status` in `--types` misses the wake; a headless sweep works; the sweep's 50-`worker-show` budget leaves about a third of a large Run unscanned.
- Unreconciled cadence: 5-min cron/15-min health (issue body) vs 25-min watcher, 3-min busy wait, 45-min idle wait, 55-min health (comment 2026-11-24, owner "all approved").
- Contract and tests changed heavily; line numbers in the issue are all stale. Cite headings and phrases.
- Not found: any `coord-watch` code, merged-PR probe, claim-without-worktree probe.

## Constraints

- No model in the loop for the outside job; read-only in effect apart from its own state and report files.
- WC-10 and WC-16 stay authoritative: only Orca stall proofs make a worker stalled; the sweep recommends nothing; a missing heartbeat is absence.
- Compatible with the coordinator's `orca orchestration check --wait` and its re-arm (out of scope to remove).
- Installed primitives never name `src/superclaude/...` paths; WORKER-CONTRACT.md is a synced core file (`make verify-sync`); `.claude/` is never staged.
- The launch level forbids commits, pushes, PRs, and live Orca actions from this session; the design must name every live check as a later, owner-gated step.
- A spec only: no `/sc:implement`, no code in this stage.

## Success Criteria

- Two unchanged consecutive ticks: no wake, no coordinator-facing output, no model turn, no new report file.
- A real change (new waiting decision, class change, new worker result, merged PR, claim without worktree) produces exactly one wake per distinct change, delivered at least once.
- Writes of the outside job are confined to its own state and `.dev/sweeps/`; test pinned.
- WC-16, "Liveness supervision" and `docs/designs/orchestrator-mode.md` describe one consistent division of duty.
- The spec states, as decisions with a recommendation each: scheduler, state source, wake sender, scope, cadence.

## Enrichment Context

Codebase facts (tier fallback_1: native Read/Grep/Bash; the augment search and codegraph were not called, and Orca CLI reads are blocked for this session by the launch-level guard): `enrichment/codebase-context.md`. Research (deep, tier primary, `/sc:research` run through an agent): `enrichment/research-deep.md`.

Research findings that bear on the design (CONFIRMED unless marked):

- Compute level-triggered, notify edge-triggered: rebuild the whole snapshot each tick, wake only when a fingerprint of stable fields differs from the last DELIVERED one or a decision id is new. The "stable fields only" fingerprint rule is the researcher's synthesis (UNVERIFIED as a published rule); the 2026-11-24 risk test T2 is the local evidence.
- Alertmanager moves its "last notified" state only after a successful send (at-least-once, duplicates over losses); Nagios/Icinga damp flapping with N agreeing checks and two thresholds; Prometheus `keep_firing_for` holds an alert through data gaps. "Could not read" must be its own outcome, never "no change".
- Cron: `flock -n -E <code>`, `timeout -k`, literal PATH, external dead-man's switch (heartbeat after each completed tick, including unchanged ones). Cron does not catch up missed ticks, so recompute from current state each tick.
- Orca (public docs): `automations create --precheck` runs a shell command first, exit 0 runs the agent, ANY other exit/error/timeout SKIPS the run (fail-closed for waking, the opposite of the ask net's fail-open precheck). An automation always starts or reuses an agent session (`--prompt` and `--provider` required); it does not message an already-running standing session. A send needs a sender identity (`--from`, `ORCA_TERMINAL_HANDLE`, or the worktree's active terminal); a send from a headless process is UNVERIFIED in docs (proven locally for cron plus `--from`, 2026-11-24). A plain `orchestration check` run from a script CONSUMES the agent's mail, so a watcher must never call it. A send receipt means stored, not read.
- Cost: prompt cache lives 5 minutes (refreshed on use); a cold wake costs about 12.5 times a warm turn (researcher arithmetic). A session woken every 6 to 60 minutes pays the cold price each time. `/loop`, `CronCreate`, `ScheduleWakeup` and `Monitor` are session-bound, expire after 30 days and do not catch up.
- Prior art for "no-model precheck gates a paid run": Orca `--precheck`, Claude Code `Monitor`; a design issue elsewhere adds a forced periodic run and a pending-actions override so a stuck gate cannot hide a problem.

Protocol note: the skill file gives deep = 350K tokens per proposal; `refs/agent-spec-builder.md` gives 35K. The skill figure would stop every deep run (3 proposals = about 1.05M > 650K), so the ref figure is used (about 126K for 3 proposals, no downgrade). CONTRADICTION: ~/.claude/skills/sc-brainstorm-protocol/SKILL.md vs ~/.claude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md.

## Open Questions

- Q1 Extend the ask net (its precheck becomes the one model-free job) or add a system-cron `coord-watch`; or hybrid (cron checker, Orca automation only as the watcher of the watcher)?
- Q2 State to compare: own `state.json`, or `latest.json` plus its history, or the ask ledger pattern?
- Q3 Who sends the wake and as which sender (needs `--from`; an Orca automation precheck has UNVERIFIED sender identity)?
- Q4 Scope: sweep-change wake only, or the whole 2026-12-03 addition (merged-PR, claim-without-worktree, terminal-read timeout, drop implement-finished watcher) in this issue?
- Q5 Which cadence and health limit hold, and does an idle coordinator still pay a model turn on every wait timeout (it does, unless the idle wait is long)?
- Q6 How is a sweep with unscanned sources (budget cut) kept from producing false "no change"?
- Q7 One sweep per tick shared by the ask net and the watcher, or two?
