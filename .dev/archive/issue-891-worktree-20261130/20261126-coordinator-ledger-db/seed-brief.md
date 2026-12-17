---
topic: "A future centralized or localized ledger kept in a database (Postgres, SQLite or another option) that records every tracked GitHub issue, its Project Status, each pipeline run and stage, and every coordinator action, and whose status changes drive the coordinators to push their workers forward (for example to decide when /sc:implement is sent to a worktree agent). Propose concrete designs: where the database lives (one per workspace, per repo, or central), schema, who writes and who reads, how status changes reach coordinators (polling, notifications, triggers), how it fits the existing watcher and coordinator, and a migration path."
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-11-26T21:25:00Z
assumptions:
  - "Non-interactive: Socratic questions were answered from repo facts and the stated defaults, not by the owner."
  - "Models limited to sonnet,haiku (owner rule: no Opus)."
  - "No research enrichment (offline design; SQLite/Postgres facts are well known)."
---

# Seed Brief: coordinator-ledger-db

## Problem Statement

Issue-pipeline state lives in files: the watcher's `dispatch.json` (one JSON document per state dir, flock lock, atomic write, 0600) and closed `.md` files a launched agent leaves in its worktree under `.dev/issues/<N>/` (`result.md`, planned `stage.md`, planned `continue.md`). The coordinator learns of them through the `/sc:sweep` report at each wake and writes GitHub (Project Status, result comments) through `superclaude issue-pipeline` verbs (`complete`, planned `advance`, `claim-status`). Three plan reviews found recurring defects that all come from "state spread over files in several checkouts with no single owner of truth": stale files finishing or walking back a re-armed run, a continuation file written in one checkout and read in another, resend loops (nothing records that an instruction was sent), no record of the Status the coordinator last wrote, fragile file-time comparisons, and the watcher being unable to tell a person's Status move from the coordinator's own without a marker comment. The question: should a database ledger replace or sit beside these files, which engine and placement, and how do status changes push `/sc:implement` to a worktree agent.

## Known Context

- `dispatch.json`: schema_version 1; entries keyed by issue with states pending/launched/unknown/failed/abandoned/claimed; `consumed_log` for a 24 h day cap (6); `considered` map; `next_permitted_at`; state machine T-1..T-13 in `record.py` (pure functions on a `StoreDoc`); `FileStore` offers load/save/lock/disabled; a `Store` Protocol is the test seam (CrashingStore wraps it). Network filesystems are refused for state_dir (`NETWORK_FS_TYPES`), default `~/.local/state/superclaude/issue-watch`.
- The watcher cycle (`cycle.py`) holds the lock for the whole cycle (max 240 s deadline), reads GitHub through an injected `Runner`, writes the store once at the end plus one durable `pending` save before launch; audit log is JSON lines.
- Single writer to GitHub: the coordinator (CLAUDE.md rule). Fork repo is IronbellyOrg/IronClaude; upstream never touched.
- Several worktrees and Coder workspaces share one machine; a coordinator can be down or restarted; person-started sessions exist; watcher "pending" is made durable before launch, "launched" has a 60 min lease.
- Review findings (REPORT.md 2nd/3rd): sc:implement gate needs live Status == Implement, approval, assignment, labels, and proof a stale file belongs to the current run; M-01 stale continue.md releases the worktree guard; M-02 result.md newer than stage.md instead of run note; M-04 resend at every idle wake; M-05 Plan run waits before it writes result.md; M-06 restore of whole document discards the rate-limit cooldown.

## Constraints

- Only the coordinator writes GitHub; the watcher reads GitHub and launches agents; agents must not write Project fields.
- Python via `uv run`; tests use fake runners; lock + atomic write discipline stays (or an equal guarantee).
- A coordinator may be down; the ledger must survive restarts and be rebuildable from GitHub + dispatch.json when lost.
- No network filesystem for the store; 0600 permissions; one machine, many worktrees, possibly several OS users in Coder workspaces.
- Scope: design proposals only; no repo edits outside `.dev/brainstorms/20261126-coordinator-ledger-db/`.

## Success Criteria

- Each proposal names the engine, placement, schema (tables and key columns), writers, readers, notification path, fit with watcher/coordinator, migration path, and failure modes.
- The merged design states which events drive `sc:implement`, and removes or explains each file-approach pain point above.
- A minimum viable first step is identified.

## Open Questions

- Whether run identity (run_id) can be minted at claim time and carried into worktree files, so stale files are rejected by id rather than by mtime.
- Whether agents in worktrees may write to the ledger directly, or only drop closed files that a single ingestor imports.
- Whether more than one coordinator per machine needs one shared DB or one DB per repo state dir.
