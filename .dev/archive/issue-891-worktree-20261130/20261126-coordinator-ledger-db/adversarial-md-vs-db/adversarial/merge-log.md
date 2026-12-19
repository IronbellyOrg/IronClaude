# Merge Log

## Metadata

- Date: 2026-11-26
- Base: Variant 2 (SQLite ledger), `adversarial/variant-2-original.md`
- Other variant: Variant 1 (files), `adversarial/variant-1-original.md`
- Plan: `adversarial/refactor-plan.md` (12 planned changes, 5 rejected, overall risk Medium)
- Evidence read: diff-analysis.md, debate-transcript.md, base-selection.md, invariant-probe.md
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/brainstorms/20261126-coordinator-ledger-db/adversarial-md-vs-db/merged-ledger-decision.md`
- Status of merged artifact: partial (INV-004 part c and INV-005 accepted)
- Executor: merge-executor. No repo files edited.

## Changes Applied

| # | Title | Result | Before (base) | After (merged) | Provenance tag |
|---|---|---|---|---|---|
| 1 | Re-order migration: Phase 0 files plus JSONL, Phase 1 SQLite behind triggers | Applied | Five-phase shadow and dual-write plan, SQLite first | Section 7 split into 7.1 Phase 0 (crash test first, no data migration, revert rollback) and 7.2 Phase 1; Verdict leads with the phased recommendation | Base (original, modified); Variant 1 Section 8, merged per Change #1 |
| 2 | Phase 0 file rules | Applied | Sections 2 and 3 had no file rules | 2.1 file layout table: `runs/<N>/run.json`, `run:` line with fail-closed check, `O_EXCL` instruction files keyed `(run_id, stage, kind, plan_hash, auth_rev)`, intent files, `coordinator.lock` plus epoch, consume by rename, temp-then-rename | Variant 1 Section 3 rules 1, 2, 6, merged per Change #2 |
| 3 | One writer per file | Applied | Section 3 had a watcher flock only | Section 3: watcher alone writes `dispatch.json`; coordinator writes its own files under its own lock and reads `dispatch.json` unlocked; cites `record.py` 403-405 and `cycle.py` 725-727 | Variant 1, merged per Change #3 (INV-001) |
| 4 | Specify the JSONL ledger | Applied | No ledger line | 2.1 line `{seq, ts, run_id, issue, kind, actor, key, payload}`, `O_APPEND` plus fsync under own flock, never `write_prepared_bytes`, tail repair, gapless `seq`, no rotation, seed line, fsynced-lines-only consumers | Variant 1, merged per Change #4 (INV-003, 007, 008) |
| 5 | Define "drive" | Applied | Section 4 and 5 treated ledger rows as the feed | Coordinator produces `status_observed` from its live read; row only prompts evaluation; delivery by `next --after <seq>` at a wake; no push; cites `cycle.py` 981-982 | Base (original, modified) |
| 6 | Four named triggers | Applied | None | 7.2 table T1 to T4; crash-injection test written first (7.1) | Variant 1 R2 and Variant 2 R2, merged per Change #6 |
| 7 | Advance marker as owner decision | Applied | Section 5 used `github_writes` only; Variant 1 rule 4 used marker as default | Section 5 default is fail-closed renewed authorization; cost list (timeline entry, may notify (unverified), second non-atomic write, no marker exists today); Open decision 1 | Base (original, modified) |
| 8 | Correct wording | Applied | "at-least-once delivery, exactly-once effect" | "at-least-once delivery, at-most-once automatic send, `uncertain` never resent" | Base (original, modified) |
| 9 | Correct precedent claim | Applied | "No SQLite precedent exists in `issue_watch` or `issue_pipeline`" | Same, plus `review/telemetry.py` imports `sqlite3` (lines 11 and 385); Phase 1 value stated as queries, CHECKs, ordered cursor, atomic multi-fact change, not throughput | Base (original, modified) |
| 10 | Scope limit and assumptions | Applied | Assumptions without scope or user | Section 9 scope limit (watcher/coordinator-touched issues; Project scan needed; `cycle.py` 826-830); section 10 same OS user and HOME; section 5 levels worktree, full, full submit start their own agent | Base (original, modified) |
| 11 | Trim the Phase 1 first slice | Applied | Seven tables plus `considered`, `consumed_log`, `issues` | 2.2 first slice `meta`, `runs`, `actions`, `events`; JSONL replay as import; backups, `quick_check`, `Ledger` Protocol, `FakeLedger`, contract suite; other tables deferred | Base (original, modified) |
| 12 | Keep `audit.jsonl` as diagnostics | Applied | `launch-prompts.json` and `dry-run.json` become rows | `audit.jsonl` stays diagnostics; `launch-prompts.json` moves into ledger lines; day cap single source `dispatch.json`; `dry-run.json` deferred to Phase 1 | Base (original, modified) |

Rejected items (plan "Changes NOT Being Made") were honored: no "build SQLite now"; no advance marker as default; "zero new moving parts" not carried (section 1 says "no new engine" and names the six file kinds); no plain-files-without-ledger; no `AuditLog` reuse.

## Post-Merge Validation

### Heading hierarchy

Pass. One H1; H2 for Verdict, sections 1 to 10 and Open decisions for the owner; H3 only under section 2 (2.1, 2.2) and section 7 (7.1, 7.2). No skipped levels.

### Internal references

Pass. References to "section 5" (Verdict), "2.2" (section 7.2) and "Open decisions" (section 5) resolve. Every section carries a provenance comment; header comment holds base and date.

### Contradiction re-scan

New contradictions introduced: 0. Checked pairs: Phase 0 file engine vs. SQLite engine (scoped by phase in section 1); "ledger is source until database trusted" (7.2) vs. "`dispatch.json` single source of the day cap" (3; different facts); unlocked coordinator read of `dispatch.json` (3) vs. one writer per file (3); the fail-closed default (5) vs. open decision 1.

### Notes

- Length: about 3250 words by `wc -w`, including frontmatter, comments and tables; slightly above the 3000 target. No content trimmed because the plan required all sections.
- Verdict has 6 bullets (within 12 lines).
- Unverified items carried as unverified: whether marker comments notify subscribers; marker rate cost.
- Facts not re-read by the orchestrator (fault-finder citations) were not used beyond those in the inputs; `record.py`, `cycle.py` and `telemetry.py` line citations are copied from the input files, not re-read by this executor.

## Summary

| Planned | Applied | Failed | Skipped |
|---|---|---|---|
| 12 | 12 | 0 | 0 |

Validation failures: none.
