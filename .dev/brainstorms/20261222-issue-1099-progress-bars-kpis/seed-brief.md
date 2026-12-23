---
topic: "Issue 1099: worktree and project progress bars and compact KPIs, first in the terminal dashboard, from a versioned source-agnostic progress contract; brainstorm the screen placement and UI, the KPIs, and how progress is stored and updated (including the central PostgreSQL option), without report entries or the work report skill"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-22T20:22:00Z
---

# Seed Brief: issue-1099-progress-bars-kpis

Dialogue mode: non-interactive (no `--interactive`); the questions of the standard `architecture` bank were answered from `.dev/issues/1099/issue-summary.md` and the issue text, not from a person. Anything not settled there is listed under Open Questions.

## Problem Statement

The terminal dashboard (the observer under `src/superclaude/cli/observe/`, issue 409) shows sessions but not how far each worktree has got. Issue 1099 asks for a progress bar per active worktree, a roll-up bar for the local project, and a few short written numbers (KPIs). The progress data must follow a versioned, declarative, source-agnostic contract so that other dashboards can read it, and must not depend on report entries or the work report skill. The issue says to choose no storage strategy in advance: file per task, a status record polled at intervals, or a central PostgreSQL database are to be compared in the brainstorm.

## Known Context

- Spec stage: show "stage 1 of 3" plus the spec's own sub-stage progress. Once a tasklist exists: completed tasks over total tasks (REQ-1099002).
- Implementation: progress is updated at the end of each task and made available to the dashboard at intervals, or by a better method found here (REQ-1099003).
- Local-project bar: count of active worktrees plus known open and completed items across them (REQ-1099004).
- Brainstorm scope: UI/UX and placement, compact KPIs, storage and update strategy, centralization including PostgreSQL (REQ-1099005).
- Contract: versioned, declarative, source-agnostic, no report entries, no work report skill (REQ-1099006).
- The ledger `<package>/progress.md` has lines `T<id>: start` and `T<id>: complete|blocked verdict=...`; it has no total task count, so "completed over total" needs the tasklist too and the two can disagree after a plan edit.
- The sweep already reads a package's `progress.md` (`src/superclaude/cli/sweep/probes.py`) and its JSON v1 report lists `worktrees[]` with package state but no task counts.
- The observer snapshot already has a versioned JSON Schema (`schemaVersion` 1, additive-only) that sets the house style for a contract.
- The spec stage has no machine-readable sub-stage source today.
- The example package named in the issue was removed on 2026-12-17, so tests need fresh fixtures.
- Related issues: 409 and 706 (closed), 716 (open), 718, 795, 720 (closed, not planned).

## Constraints

- No storage strategy is chosen in advance; the brainstorm must compare the options.
- A central database or any new running service is the owner's decision, not the agent's. The brainstorm records it as an owner decision and does not plan it as settled.
- Progress data must not depend on report entries or the work report skill.
- Any change to how `/sc:implement` writes at the end of each task touches a protocol other work depends on; keep existing ledger behavior unchanged.
- Protocol files exist twice (`src/superclaude/` and the `plugins/superclaude/` mirror); changes go to `src/` first.
- Cost is not a concern; scope and safety rules stay.

## Success Criteria

- Each of REQ-1099001 to REQ-1099006 has a stated design answer or an explicit owner decision.
- Storage and update options are compared on freshness, new services to run, failure modes and fit with the existing sweep and ledger.
- The recommended path says whether it needs a central database or new service (owner gate) or uses only files and records that already exist.
- The contract has a version field, a source-agnostic shape and a stated compatibility rule.
- Screen placement within the existing observer layout and the compact KPI list are concrete enough to design from.

## Enrichment Context

Full file: `enrichment/codebase-context.md` (codebase, quality_tier primary). Research enrichment skipped: the topic names no outside framework and PostgreSQL is an option to compare, not a library to learn (quality_tier skipped).

- The observer's `build_view` has no progress field and no per-worktree row; `snapshot.schema.json` is `schemaVersion` 1, `additionalProperties: false`.
- The sweep probe at `src/superclaude/cli/sweep/probes.py:904` already opens each package's `progress.md` but only reads whether it has a final line; `PackageRecord` has no counts.
- Ledger lines record every task start and end; totals live in the plan file.
- The package has no PostgreSQL code; the only database use is `sqlite3` in `src/superclaude/cli/review/telemetry.py`.

## Open Questions

- Which sources count as "known open and completed items" across worktrees (ledger tasks only, or also issues and pull requests)?
- How is "stage 1 of 3" defined for the spec stage, and where do its sub-stage counts come from (nothing machine-readable exists today)?
- Does the end-of-task write belong in the ledger protocol, or can a reader derive counts from the ledger and tasklist without a new write?
- Should the contract be produced by the sweep (existing job) or by a new producer?
- Is a central PostgreSQL database wanted at all, given it adds a service to run? (Owner decision.)
