# Merge Log

## Metadata

- Base variant: Variant 1 (sonnet:architect), `/home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/brainstorms/20261126-coordinator-ledger-db/adversarial/adversarial/variant-1-sonnet-architect.md`
- Incorporated: Variant 2 (haiku:analyzer), Variant 3 (sonnet:backend)
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/brainstorms/20261126-coordinator-ledger-db/adversarial/adversarial/refactor-plan.md` (12 planned changes, 6 rejected approaches not applied)
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/brainstorms/20261126-coordinator-ledger-db/adversarial/merged-ledger-design.md`
- Merge date: 2026-11-26
- Executor: merge-executor
- Fact check: `record.py` lines 170, 225, 247, 318, 654 and 706 were confirmed by grep (`_ENTRY_KEYS`, `_STORE_KEYS`, empty `MIGRATIONS`, `Store`, `mark_claimed`, `reset_entry`); WC-16 sweep cap and "one coordinator per project" confirmed in `WORKER-CONTRACT.md`.

## Changes Applied

| # | Title | Status | Section(s) | Provenance tag |
|---|---|---|---|---|
| 1 | Phase-ordered document | applied | 1, 7, 9, 10 | Base (original, modified) |
| 2 | Run identity before storage (sidecar `runs/<N>/run.json`) | applied | 2.1, 7.1 | Variant 2, Section 7 phase 1 |
| 3 | Instruction identity and O_EXCL marker | applied | 2.1, 5 | Variant 2, Sections 5 and 8 |
| 4 | `recovery_hold` and `generation` | applied | 2.1, 8 | Variant 2, Section 8 |
| 5 | Intent record, ambiguity rule | applied | 2.1, 3, 4, 8 | Variant 2 Section 4; Variant 3 `github_writes` |
| 6 | `coordinator.lock` plus epoch | applied | 2.1, 8 | Variant 3 `coord_lease` |
| 7 | Closed-file reports via temp name then rename | applied | 3 | Variant 3, Section 3 |
| 8 | Fail-closed id check, no flag | applied | 7.2 | Base (original, modified) |
| 9 | Notification wording | applied | 4 | Base (original, modified) |
| 10 | Decision gate for SQLite | applied (placement adjusted, see below) | 7.3, 9, 11 | Variant 3, Round 2 flip conditions |
| 11 | If built: per-repo SQLite, first slice | applied | 1, 2.2, 7.4 | Variant 3, Round 2 "if built" |
| 12 | Backups, integrity, allow-list | applied | 1, 8 | Variant 3, Sections 2 and 8 |

Before and after, per change:

1. **Before:** V1 section 7 had five phases starting with `SqliteStore` dual-write. **After:** Phase 1 = run identity, O_EXCL markers, consume-by-rename, intent records and epoch on files; Phase 2 = SQLite WAL per repo behind `Store`, only after the gate (7.1 to 7.4). Sections 1, 9, 10 reworded to match.
2. **Before:** `run.json` in the worktree, id from the `runs` autoincrement. **After:** a random id minted by the watcher at `pending`, stored in `runs/<N>/run.json` in the state dir; `Entry` and `dispatch.json` unchanged (record.py 170, 225, 247); not the approval event id (lines 654, 706).
3. **Before:** `instructions UNIQUE(run_id, command)`. **After:** key `(run_id, stage, kind, plan_hash, auth_rev)`, a file created with O_EXCL in the state dir; states reserved, sent, acked, uncertain; an uncertain attempt has a named owner and is reported at each wake.
4. **Before:** rebuild marked open runs `aborted`. **After:** every recovered run enters `recovery_hold` under a new `generation`; "not sent" is never inferred from a missing row.
5. **Before:** `status_observations` with `coordinator_write` rows. **After:** an intent record before the GitHub write and `confirmed` after; an unexplained Status move is ambiguous and needs renewed authorization; marker comment stays.
6. **Before:** advisory `coordinator_lease` row. **After:** `coordinator.lock` lifetime flock plus `epoch`, checked by every coordinator verb (`fenced` on mismatch); watcher `lock` untouched.
7. **Before:** agent writes `result.md` directly. **After:** temp name then rename; ingest by id match; optional `report` verb later; token a convenience, not security.
8. **Before:** `ledger_run_checks: off` flag reinstated mtime. **After:** fail-closed check, mtime code deleted in the same release, rollback is reverting the release.
9. **Before:** "up to the wake interval (5 minutes worst case)". **After:** "no faster than a wake"; WC-16 described as a cap.
10. **Before:** none. **After:** flip-condition table with trigger, evidence and a recommendation that the owner sets a review date; INV-004 recorded as accepted in sections 9 and 11. **Placement note:** the plan said "new section 9". Section 9 is the base's Risks section and the base's 10 numbered sections were to be kept, so the gate is subsection 7.3 (next to the Phase 2 precondition) and is cross-referenced from sections 1, 9 and 11. No content was dropped.
11. **Before:** V1 sections 1, 2 and 6 described the full SQLite schema as phase 1. **After:** per-repo only (central file dropped); first slice = `runs` plus append-only `actions` with the change 3 key, `epoch` column, states reserved/uncertain/confirmed, change cursor `action_seq`; atomic-write and watcher flock kept.
12. **Before:** nightly `VACUUM INTO`, `integrity_check` at open. **After:** `quick_check` at coordinator start, `VACUUM INTO` before migration and on a schedule, repo slug allow-list refusing anything but `IronbellyOrg/IronClaude`.

Additional content, not a plan change: section 11 "Open decisions for the owner" (requested in the task); table of INV-004 and INV-012 in section 9 taken from `invariant-probe.md`.

## Post-Merge Validation

**Structural**
- Heading hierarchy: one H1, eleven H2 (the base's 10 sections in order, then section 11), H3 only under sections 2 and 7 (2.1, 2.2, 7.1 to 7.4). No skipped levels. PASS.
- Frontmatter has title, status (`partial`), convergence, base variant and sources. PASS.
- Provenance: every H2 section has at least one `<!-- Source: ... -->` comment (20 comments in total) and a header comment block with base and merge date 2026-11-26. PASS.
- Length: about 2,400 words of body text (2,986 by a raw count that includes frontmatter, comments and table pipes). Target 2,000 to 2,800. PASS on body text.

**Internal references resolved**
- "gate in section 7.3" (intro, section 1, 9, 11), "see 7.4" (2.2), "section 8" (section 6): all resolve to existing headings. PASS. Dangling references: 0.

**Contradiction re-scan**
- Phase 1 files only, Phase 2 SQLite after gate: consistent across sections 1, 2, 7, 9, 10.
- Markers: created with O_EXCL, state updated by atomic write (2.1, 5) does not conflict.
- Watcher flock kept versus new coordinator lock: separate files, stated in 1, 6, 8.
- `log.jsonl` is history only and not read as authority (2.1); section 3 uses it only for rejected files. Consistent.
- New contradictions introduced: 0.

**Failures:** none. One note: plan change 10 placement differs from "new section 9" (see above), a judgment made to keep the base's numbering, not a failure.

## Summary

| Planned | Applied | Failed | Skipped |
|---|---|---|---|
| 12 | 12 | 0 | 0 |
