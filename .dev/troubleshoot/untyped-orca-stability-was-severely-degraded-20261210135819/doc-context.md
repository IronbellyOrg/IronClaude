# Documentation Context Card

**Generated**: 2026-12-10T14:02Z
**Wave**: 1.5
**Scope**: (none); components src/superclaude/cli/asks/, src/superclaude/core/WORKER-CONTRACT.md

## Release context

- **Release**: issue-watcher-zero-setup (backlog only; no 7.0.0 release folder exists)
- **Artifacts**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md, /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/releases/backlog/issue-watcher-zero-setup/design-comparison-655.md
- **Summary**: No current/complete release artifact covers the ask safety net or Orca load. The backlog artifact records that every passing Orca-automation precheck starts a new agent session, and that whether a failing precheck stops the start was never tested.
- **Confidence**: 0.4

## Architectural docs consulted

- `src/superclaude/core/WORKER-CONTRACT.md` — verdict: `current` — ask-net runs every 5 minutes; precheck exits 0 on unrelayed ask, unknown coverage or scan failure; no session or resource budget.
- `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm-decision.md` — verdict: `current` — issue 980 decision: */5 fresh-session Sonnet automation with fail-open precheck.
- `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/merged-requirements.md` — verdict: `current` — line 236 expects the paid agent to start only when there is something to relay; lines 240-243 make the precheck fail open.
- `.dev/brainstorms/20261204-issue-757-sweep-outside-session/design-spec.md` — verdict: `unknown` — proposal that leaves the precheck unchanged.

> CAUTION: .dev/brainstorms/20261204-issue-757-sweep-outside-session/design-spec.md is unknown per the Section 2 currency check; treat its claims as advisory, not authoritative.

## Restrictions / decisions that constrain the fix

- `src/superclaude/core/WORKER-CONTRACT.md:153` (ask-net mechanism) — "Polling of every open worker session for asks is a recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes ..."
- `src/superclaude/core/WORKER-CONTRACT.md:155` (creation) — "... creates it, and only after the owner's go in chat."
- `src/superclaude/core/WORKER-CONTRACT.md:157` (precheck) — "**The precheck never reads a failure as nothing to relay.** ..."
- `src/superclaude/core/WORKER-CONTRACT.md:158` (lapse) — "... the coordinator reports the lapse to the person and, with the owner's go, runs `install-net`."
- `src/superclaude/cli/asks/net.py:81` — "existing job that is disabled is reported (``enabled`` false), never switched on here."
- `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/merged-requirements.md:259` — stopping or deleting the job must leave visible last-success and expiry evidence.

## Re-frame signals

- The every-5-minutes fresh Claude session is partly documented behaviour (WORKER-CONTRACT.md:153, :157), but the requirement it was built from expected a session only when there is something to relay (merged-requirements.md:236); 100 of 100 prechecks passing means the gate is not gating. A fix must keep the fail-open safety rule or get an owner decision to change it.
- Disabling or removing the automation is an owner decision: creation needs the owner's go, and no rule says who may disable it.
- Nothing in the docs covers the host-memory (balloon) side; that part rests on runtime evidence only.
