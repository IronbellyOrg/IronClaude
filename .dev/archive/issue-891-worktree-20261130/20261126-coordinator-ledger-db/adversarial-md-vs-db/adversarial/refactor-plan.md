# Refactoring Plan

## Overview
- Base: Variant 2 (sonnet:architect, SQLite ledger per repo state dir). Incorporated: Variant 1 (files, with the review fixes). Debate outcome: Phase 0 = files plus a JSONL ledger now; Phase 1 = SQLite per repo behind named triggers; the advance-marker comment is an owner decision.
- Planned changes: 12. Rejected: 5. Overall risk: Medium.

## Planned Changes

| # | Title | Source | Target in base | Approach | Rationale (debate evidence) | Risk |
|---|---|---|---|---|---|---|
| 1 | Re-order the migration: Phase 0 files plus JSONL ledger, Phase 1 SQLite behind triggers; drop the five-phase dual-write plan from "build now" | Both advocates, Round 2; A section 8 | B section 7 | restructure | Round 2: both ended at "A plus JSONL now, B behind a trigger" (convergence 20/21 = 95.2%, weakened by INV-001 and INV-004 findings) | Medium |
| 2 | Phase 0 file rules: run id sidecar `runs/<N>/run.json`, `run:` line in closed files with fail-closed check, O_EXCL instruction files keyed `(run_id, stage, kind, plan_hash, auth_rev)` in the state dir, intent files before GitHub writes, `coordinator.lock` plus epoch, consume by rename, agents write temp name then rename | A rules 1, 2, 6; U-001 | B sections 2 and 3 | insert | A and B agreed C-002 and C-003; `Entry` has an exact key set so no `dispatch.json` field | Low |
| 3 | One writer per file: the watcher alone writes `dispatch.json`; coordinator verbs write only their own files under their own lock and read `dispatch.json` without a lock | INV-001 | B section 3 | insert | `FileStore.lock` is non-blocking and held up to 240 s (`record.py` 403-405, `cycle.py` 725-727) | Low |
| 4 | Specify the JSONL ledger: `ledger.jsonl` in the state dir, one line `{seq, ts, run_id, issue, kind, actor, key, payload}`, shaped as a future `events` or `actions` row; append with `O_APPEND` plus fsync under its own flock; never `write_prepared_bytes`; tail repair (truncate a torn last line before appending); gapless `seq`, no rotation; a seed snapshot line for existing entries; consumers read only fsynced lines | A R2, B R2, INV-003, 007, 008 | new B section 2.1 | insert | `write_prepared_bytes` is tmp plus `os.replace` (inode swap breaks a flock); `AuditLog` rotates so cannot back a cursor | Medium |
| 5 | Define "drive": the coordinator is the producer of `status_observed` lines (its own live Project read at each wake); a ledger row only prompts an evaluation and never authorizes; delivery is `next --after <seq>` at a wake; no push to a Claude session | INV-004; WORKER-CONTRACT "never act on a Status move alone" | B section 4 and 5 | modify | The watcher skips claimed and pending entries before any Project read (`cycle.py` 981-982) | Medium |
| 6 | Four named triggers for Phase 1: (T1) a crash-injection test or live run shows `dispatch.json` and the ledger disagreeing beyond what the T-8 sweep repairs; (T2) issue 718 or a second coordinator needs a consistent multi-fact read; (T3) lock contention stalls a coordinator verb; (T4) a person's move misread as the coordinator's, or a lost state dir seen in practice. The crash-injection test is written first | A R2 triggers 1, 2; B R2 triggers 3, 4 | new B section 7.2 | insert | Both advocates accepted these | Low |
| 7 | Advance-marker comment becomes an owner decision with its cost listed (a timeline entry per move, may notify, a second non-atomic GitHub write, no advance marker exists today: the watcher reads only `CLAIM_MARKER`); default is fail-closed renewed authorization | A R2 vs B R2; C-004 | B section 5 | modify | The only point left unresolved in Round 2 | Medium |
| 8 | Correct wording: "at-least-once delivery, at-most-once automatic send, `uncertain` never resent" replaces "exactly-once effect" | X-003, both advocates | B section 4 | replace | Both conceded | Low |
| 9 | Correct the precedent claim: no SQLite use in `issue_watch` or `issue_pipeline`; `src/superclaude/cli/review/telemetry.py` imports `sqlite3`; state the real value of Phase 1 at 6 launches a day (queries, CHECKs, an ordered cursor, atomic multi-fact change; not throughput) | X-004; A R1 | B section 9 | modify | Orchestrator grep confirmed `telemetry.py` lines 11 and 385 | Low |
| 10 | Scope limit and assumptions for the owner: the first ledger covers issues the watcher or coordinator touches (trigger-labelled or claimed); "every tracked issue" needs a Project scan; same OS user and HOME for watcher and coordinator (untraced); levels worktree, full and full submit start their own agent | INV-005, INV-009 | B sections 9 and 10 | insert | Fault-finder findings | Medium |
| 11 | Phase 1 first slice kept from B but trimmed: `runs`, `actions` (unique key, epoch, state `reserved/sent/acked/uncertain/confirmed`), a change cursor; replay of `ledger.jsonl` as the import; backups, `quick_check`, `Ledger` Protocol with `FakeLedger` and a contract suite on both stores | B sections 2, 6, 8 | B sections 2 and 7 | modify | B's own smallest slice equals A's rules 1 and 6 plus a cursor | Medium |
| 12 | Keep `audit.jsonl` as the diagnostics log (not the ledger); move `launch-prompts.json` into the ledger lines; one source for the day cap (`dispatch.json`) | INV-006, INV-007 | B section 6 | modify | Two append logs with different keys would diverge | Low |

## Changes NOT Being Made

| Diff point | Non-base approach | Why rejected |
|---|---|---|
| C-008, C-009 (as "build SQLite now") | B's five-phase dual-write migration as the first release | Both advocates ended at files first; volume is 6 a day |
| C-004 (A default) | A's advance-marker comment as the default witness | No advance marker exists, costs a timeline entry per move; left to the owner |
| X-001 (A wording) | "Zero new moving parts" | A's own section 3 adds six file kinds; reworded to "no new engine" |
| Phase 0 plain files without a ledger | A without `ledger.jsonl` | A conceded it covers none of "record every action" |
| JSONL log as an audit.jsonl extension | Reuse `AuditLog` for the ledger | It rotates `.1` to `.4`, so it cannot back a gapless cursor |

## Risk Summary
Medium overall: change 1 re-orders the base; changes 4 and 5 are new specification. Rollback of Phase 0: revert the release (run id check fail-closed, `dispatch.json` unchanged); Phase 1 rollback: stop reading the database, the JSONL ledger is still the source until the database is trusted.

## Review Status
Auto-approved (non-interactive).
