# Refactoring Plan

## Overview
- Base: Variant 1 (sonnet:architect). Incorporated: V2 (haiku:analyzer), V3 (sonnet:backend). Debate outcome: files plus run identity first, per-repo SQLite behind the `Store` Protocol later, behind a dated decision gate.
- Planned changes: 12. Rejected: 6. Overall risk: Medium.

## Planned Changes

| # | Title | Source | Target in base | Approach | Rationale (debate evidence) | Risk |
|---|---|---|---|---|---|---|
| 1 | Make the merged document phase-ordered: Phase 1 = identity on files, Phase 2 = SQLite per repo | Round 2 (all three advocates; A-002 REJECT 2, QUALIFY-leaning-REJECT 1) | V1 section 7 | restructure | V1, V2 and V3 all conceded files plus ids fix M-01, M-02, M-04 | Medium |
| 2 | Run identity before storage: id minted by the watcher at `pending`, written to a sidecar `runs/<N>/run.json` in the state dir | V2 section 7 phase 1; INV-002, INV-003 | V1 section 2 (`runs`) and 7 | insert | `Entry` key set is exact (`record.py` 170, 225) so no new field in `dispatch.json`; id is not the approval event id (`mark_claimed` overwrites it, `reset_entry` deletes it) | Low |
| 3 | Instruction identity = `(run_id, stage, kind, plan_hash, auth_rev)`; marker created in the state dir with O_EXCL; states reserved, sent, acked, uncertain | V2 R2, V3 R2; INV-001, INV-005, INV-008 | V1 section 5 | replace | Run-id-only key blocks a corrected plan (INV-001) | Medium |
| 4 | `recovery_hold` and `generation`; never infer not-sent from a missing row | V2 section 8 | V1 section 8 | insert | Round 1: all three REJECT A-005 (GitHub plus export cannot rebuild approvals or send receipts) | Low |
| 5 | Intent record before a GitHub write and confirm after; no actor assumption; an ambiguous Status move needs renewed authorization | V3 `github_writes`, V2 section 4; X-004, INV-007 | V1 sections 2 and 3 | replace | Agreed 3/3 in Round 1 on X-004 | Medium |
| 6 | Coordinator exclusion by its own lock file plus an epoch checked by every coordinator verb; the watcher `lock` untouched | V3 C-006, V2 C-006; INV-010 | V1 section 8 (advisory lease) | replace | Advisory lease conceded by V1 (Round 2) | Low |
| 7 | Agents report by a closed file written to a temp name then renamed; optional `report` verb later; per-run token noted as convenience, not security | V3 section 3, V2 section 3; INV-011 | V1 section 3 | modify | Round 1 C-002 merge 3/3; V3 conceded token is not a boundary | Low |
| 8 | Fail-closed id check replaces the `ledger_run_checks` flag; rollback = revert the release; the mtime code is deleted in the same release | V2 Round 1 critique of V1; V1 R2 | V1 section 7 | replace | V1 conceded | Low |
| 9 | Notification: poll at wake; state "no faster than a wake" instead of "5 minutes" | V1 C-005, INV-009 | V1 section 4 | modify | WC-16 is a cap, not a cadence | Low |
| 10 | Decision gate for SQLite: V3's flip conditions with an owner and a trigger (dashboard issue 718 needs a cursor feed; first torn read; two coordinators; cross-run audit queries) | V3 R2; INV-004 | new section 9 | insert | The only HIGH invariant accepted rather than closed | Medium |
| 11 | If built: per-repo SQLite WAL, one writer module behind `Store`, first slice `runs` plus append-only `actions` with the key of change 3, epoch column, state `reserved/uncertain/confirmed`, change cursor; central file dropped; atomic-write and watcher flock kept | V3 R2 "if built", V1 section 1 and 6 | V1 sections 1, 2, 6 | modify | C-001 3/3 per repo; X-002, X-003 3/3 | Medium |
| 12 | Backups and integrity: `quick_check` at coordinator start, `VACUUM INTO` before migration and on a schedule, repos allow-list refusing any slug but the origin fork | V3 section 8 and 2 | V1 section 8 | insert | C-008 merge 3/3; CLAUDE.md fork rule | Low |

## Changes NOT Being Made

| Diff point | Non-base approach | Why rejected |
|---|---|---|
| C-001 | V3: one central file per OS user | Blast radius across repos; one coordinator per project; V3 conceded in Round 1 |
| C-005 / X-001 | V2: a 5 s coordinator poll | No basis in WC-16; all three agreed |
| C-007 | V2: `dispatch(entry_json)` blob as authoritative | No CHECKs; keeps whole-document replacement; V2 conceded in Round 2 |
| X-002 | V3: replace the watcher flock with SQLite locks | Cycle spans network calls up to 240 s; keep proven flock |
| X-003 | V3: drop atomic-write for state | Still needed for exports and sidecar files |
| C-004 (V3 form) | Any non-pending differing Status is a person's move | Wrong after a crash between GitHub write and confirm (X-004) |

## Risk Summary
Medium overall: change 1 reorders the whole proposal; change 10 leaves a timing risk (INV-004). Rollback of every change: revert the release (change 8); a sidecar file layout is additive.

## Review Status
Auto-approved (non-interactive).
