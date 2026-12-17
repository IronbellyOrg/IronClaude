# Diff Analysis: design comparison, files (A) versus SQLite ledger (B)

## Metadata
- Generated: 2026-11-26T22:30:00Z
- Variants compared: 2 (V1 = variant-a-md-files.md, "A"; V2 = variant-b-sqlite-ledger.md, "B")
- Total differences found: 27
- Categories: structural (2), content (12), contradictions (4), unique (6), shared assumptions (6 surfaced, 3 promoted)
- Convergence denominator: S 2 + C 12 + X 4 + A 3 = 21 diff points

## Structural Differences

| # | Area | A (V1) | B (V2) | Severity |
|---|---|---|---|---|
| S-001 | Document model | Argument-shaped: Summary, components table, rules, flow, Benefits, Costs, Risks, Migration, Ops burden, What it does not solve | Specification-shaped: Engine, Schema, Writers, Notification, Events, Fit, Migration, Failure modes, Costs, Assumptions | Low |
| S-002 | Schema section | None (facts-by-file table instead) | Table-by-table schema with CHECKs, unique keys, triggers, indexes | Medium |

## Content Differences

| # | Topic | A: files | B: SQLite per repo | Severity |
|---|---|---|---|---|
| C-001 | Where the truth lives | Three places: `dispatch.json`, per-issue `run.json` and run notes in the state dir, closed files in worktrees | One `ledger.db`; closed files only ingested | High |
| C-002 | Run identity | New random id minted at `pending`, sidecar `runs/<N>/run.json`, `run:` line in closed files, fail-closed id check | `runs.run_id` ULID minted at `pending`, same id check, `generation` after rebuild | Low |
| C-003 | Resend guard | `O_CREAT\|O_EXCL` file named by `(run_id, stage, kind, plan_hash, auth_rev)` in the state dir | `UNIQUE(run_id, stage, kind, plan_hash, auth_rev)` on `actions` | Medium |
| C-004 | Person's Status move vs the coordinator's | Run note (last Status and time) plus an advance marker comment posted to GitHub (the review fix) plus intent files | `github_writes` intent then `verified_at`; no marker comment; ambiguous moves need renewed authorization | High |
| C-005 | How a change reaches the coordinator | Sweep report lists files at each wake; coordinator scans `runs/*` | `issue-ledger next --after <cursor>` over `actions` and `events` at each wake; optional `--wait` | Medium |
| C-006 | Crash safety of multi-fact changes | Write order (run file, then entry), T-8 sweep of orphans, `uncertain` marker | One `BEGIN IMMEDIATE` transaction per change | High |
| C-007 | Queries and history | None beyond `log.jsonl`; a scan of every run directory | SQL queries, append-only `events`, `status --json` read-only | Medium |
| C-008 | Migration | No data migration, `dispatch.json` untouched; one release; rollback = revert | 5 phases, shadow write, dual write, `dispatch.json` export for one release, `store_backend` flag | High |
| C-009 | Operational burden | One directory more; nothing to install, back up or upgrade | Migration framework, backup (`VACUUM INTO`), `quick_check`, a new failure class (corrupt or locked DB) | High |
| C-010 | Coordinator exclusion | `coordinator.lock` lifetime flock plus an epoch in the file | Same lock plus `meta.epoch` checked on every verb | Low |
| C-011 | Lost state recovery | Run note rebuilt from the live Status (one missed person move) and `recovery_hold`; files themselves survive | Backup restore, else rebuild from GitHub plus last export under a new generation and `recovery_hold` | Medium |
| C-012 | `/sc:implement` gate | Live Status Implement, approval, assignment, labels, `continue.md` carries current run id, marker free, idle-prompt probe | Live read Status Implement, open run with matching ids, plan-hash approval `acked`, labels, plan stage closed, insert `actions` row | Low |

## Contradictions

| # | Point of Conflict | A position | B position | Impact |
|---|---|---|---|---|
| X-001 | Is A "zero new moving parts" | Section 5: "Zero new moving parts: no engine, no daemon, no schema migration tool" | Section 3 of A itself adds `run.json`, instruction markers, intent files, run notes, `log.jsonl`, `coordinator.lock` with epoch; section 6 of A admits "one more adds to the pile of small stores each with its own format and tests" | High. The file design is a hand-built store; its cost is understated |
| X-002 | Can files give an atomic multi-fact change | A rule 5 and 8: write order plus T-8 sweep is enough | B section 8 and A section 10 itself: "Atomic 'state change plus action recorded' across `dispatch.json` and a run note: they are two files" is listed as not solved | Medium |
| X-003 | "Exactly-once effect" | A: reserve, send, mark; `uncertain` never resent | B section 4: "at-least-once delivery, exactly-once effect" while B section 9 says GitHub and the ledger stay non-atomic, so a send is still at most once or uncertain | Medium |
| X-004 | Value of the database at the present volume | A: at 6 launches per day it buys "convenience" | B section 9 admits the same, yet proposes ~1200 lines, two stores for four phases and a backup tool | High |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | A | No data migration and revert-the-release rollback; `dispatch.json` stays at schema 1 | High |
| U-002 | A | Advance marker comment reuses the existing `marker_comments` predicates, so the watcher can tell the coordinator's own Status move without the timeline actor | Medium |
| U-003 | A | Files are readable with `cat` by any person or agent; works with the coordinator down and with no tool installed | Medium |
| U-004 | B | Ordered change cursor (`action_seq`) and append-only `events`: a feed for a future dashboard (issue 718) | High |
| U-005 | B | CHECK constraints mirroring `validate()`, per-row undo of a candidate's re-arm (M-06), contract test run on both stores | Medium |
| U-006 | B | Consistent multi-fact snapshot ("Plan stage, unsent continuation, current approval") and cross-run audit queries | High |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status |
|---|---|---|---|---|---|
| A-001 | Scale stays at about 6 launches a day and a handful of processes | Both quote the 6-per-day cap | UNSTATED as a precondition of the verdict (the dashboard, a second coordinator and more repos would change it) | The whole files-versus-DB trade turns on it | Promoted |
| A-002 | The state dir is on a local filesystem with working `rename`, `O_EXCL`, flock and (for B) WAL shared memory | Both inherit the `NETWORK_FS_TYPES` refusal | STATED for the state dir, UNSTATED for where agents put temp files | Cross-checkout markers and the ledger break on NFS | Promoted |
| A-003 | A Claude coordinator cannot be pushed to; every notification is a poll at a wake, no faster than WC-16's once-per-5-minutes cap | Both | STATED | Latency is equal for both variants, so it does not separate them | Not promoted |
| A-004 | GitHub writes and local records are never atomic, so a crash can leave an uncertain send | Both | STATED | Neither variant removes it; both handle it with `uncertain` | Not promoted |
| A-005 | The three plan reviews' defects (F-02, F-05, M-01, M-02, M-04) are the whole problem to solve | Both | UNSTATED | A new need (dashboard feed, audit) would change the choice | Promoted |
| A-006 | Agents are not trusted with a shared database handle and write closed files in both variants | Both | STATED | Removes the "agent writes to DB" option from the comparison | Not promoted |

## Summary
- Total structural differences: 2
- Total content differences: 12
- Total contradictions: 4
- Total unique contributions: 6
- Total shared assumptions surfaced: 6 (UNSTATED: 3, STATED: 3, CONTRADICTED: 0); promoted 3 (A-001, A-002, A-005; numbering kept)
- Highest-severity items: C-001, C-004, C-006, C-008, C-009, X-001, X-004
- Convergence denominator: S 2 + C 12 + X 4 + A 3 promoted = 21
