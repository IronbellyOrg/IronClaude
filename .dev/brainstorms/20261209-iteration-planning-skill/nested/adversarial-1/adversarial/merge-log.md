Status: complete

# Merge Log

## Metadata

- Base: Variant A (V1, opus:architect, `variant-1-opus-architect.md`), selected in `base-selection.md` (combined score 0.9330; tiebreaker on debate performance, 71 points to 41)
- Executors: three `merge-executor` agents (opus), one per section range of the base: worker 1 base lines 1 to 170 (front matter, sections 1 to 4), worker 2 lines 171 to 424 (sections 5 to 9), worker 3 lines 425 to 680 (sections 10 to 13). Each applied the plan to a copy of its range (`merge/part-1.md`, `part-2.md`, `part-3.md`); the parts were joined into `merged-output.md`
- Plan applied: `refactor-plan.md` (82 changes, auto-approved, non-interactive)
- Changes applied: 82 of 82 (change parts logged: 326, of which applied 269, adjusted 57, skipped 0)
- Per-worker logs: `merge/log-1.md`, `merge/log-2.md`, `merge/log-3.md` (one row per change part: status, place, provenance tag, note)
- Status: success after fixes (see Post-Merge Validation)
- Timestamp: 2026-12-10, merge 10:52 to 11:23 Central; fixes 11:35 to 11:46 Central

## Changes Applied

All 82 planned changes were applied. The per-change rows (change number, part, status, place in the merged text, provenance tag, note) are in the three worker logs named above; they are kept as the record and are not repeated here, because a second copy would drift. Provenance tags (`<!-- Source: ... -->`) are in the merged text itself: 90 tag lines, each on its own line after a blank line and never inside a table.

"Adjusted" (57 change parts) means the worker applied the nearest faithful edit and logged why: most are consistency rules the plan required in a passage that no change named (sub-section numbers, check ids `MAP-n` and `HND-n`, error code names, the single run-folder list), plus two parts where two changes said the same thing.

## Post-Merge Validation

| Check | Result | Evidence |
|---|---|---|
| Structural integrity (heading hierarchy, sections 1 to 13 in order, no skipped level) | PASS | `merge/validate.py` on the final file |
| Internal references (every "section N" that is not a citation of an outside source resolves) | PASS | `merge/validate.py` |
| No reference to the plan inside the spec text ("Change N") | PASS after cleanup | 25 lines carried one; removed from the text (provenance comments keep them); pre-cleanup copy `merge/merged-before-cleanup.md` |
| No em or en dash | PASS | `merge/validate.py`, and a character count of 0 |
| Error codes: 12.3 lists exactly the 35 codes of the plan's rule 4, each once, and no other code appears anywhere | PASS | `merge/validate.py` |
| `MAP-1` to `MAP-24`, `HND-1` to `HND-15`, gates `G1` to `G14` present; no `G15` | PASS | `merge/validate.py` |
| Names the plan removed are not in use | PASS | five mentions left, each a statement that the name is gone |
| Contradiction re-scan by an independent reader | 3 blocking, 13 medium, 10 notes found; blocking and medium all fixed | `merge/rescan.md`, `merge/fix-log.md` |
| The nine HIGH invariants of the probe (INV-001, 002, 003, 004, 009, 010, 027, 028, 030) | all nine addressed in the merged text | `merge/rescan.md`, section "Invariant check" (26 of 27 rows addressed, 1 partly: INV-034, fixed by R-015) |
| Re-scan repeated after the fixes | NOT DONE | the fixes were checked by the script above and by the orchestrator reading three of them (R-001 cap unit, R-002 MAP-12, R-003 G11); the independent review of the design in phase 4 is the next independent read |

New contradictions introduced by the merge: 3 blocking (R-001 review cap unit, R-002 MAP-12 at wave 7 reading rows that exist at wave 10, R-003 closed issue at wave 11), all fixed. Left open on purpose: seven notes (R-019 to R-024 and R-026, one-line items that need a design decision rather than a correction; recorded in `merge/fix-log.md` and carried into the design as follow-up candidates).

## Summary

- Planned 82, applied 82, failed 0, skipped 0 (change level)
- Re-scan findings: 16 blocking or medium, all applied (15 applied, 1 adjusted); 10 notes (3 applied or adjusted, 7 not applied)
- Merged output: `merged-output.md`, 1,132 lines, about 212 KB
- Return status: success
