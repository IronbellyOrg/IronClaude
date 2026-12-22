# Round 1 tally (per-point tracking)

Source: `round1-advocate-1.md`, `round1-advocate-2.md`. A point is AGREED when both advocates name the same winner or stance (2 of 2). Grades are tracked beside the stance; a grade difference on an agreed stance is listed under "Open grades".

| Point | Level | Advocate 1 | Advocate 2 | Status |
|-------|-------|------------|------------|--------|
| S-001 | L1 | TIE | TIE | AGREED: TIE |
| S-002 | L2 | V1 | V1 | AGREED: V1 |
| C-001 | L1 | V1 (no defect: gate-required) | V1 (Note, keep the label) | AGREED: V1 |
| C-002 | L2 | V1 (drop) | V1 (Note) | AGREED: V1 |
| C-003 | L1 | V1 (Note) | V1 (Note) | AGREED: V1 |
| C-004 | L2 | V1 (drop) | V1 (drop) | AGREED: V1 |
| C-005 | L2 | V1 (drop) | V1 (drop) | AGREED: V1 |
| X-001 | L3 | V1 (Note) | TIE (Medium) | UNRESOLVED (grade Note against Medium) |
| X-002 | L3 | V1 (Note) | V1 (Note at most) | AGREED: V1 |
| U-001 | L3 | INCLUDE Medium | INCLUDE Medium | AGREED |
| U-002 | L2 | INCLUDE Medium | INCLUDE Medium | AGREED |
| U-003 | L3 | INCLUDE Note | INCLUDE Note | AGREED |
| U-004 | L3 | DROP | INCLUDE Note | UNRESOLVED |
| U-005 | L3 | DROP | DROP | AGREED |
| A-001 | L2 | QUALIFY | QUALIFY | AGREED: QUALIFY (grade open, see below) |
| A-002 | L3 | ACCEPT | ACCEPT | AGREED |
| A-003 | L3 | ACCEPT | ACCEPT | AGREED |

Agreed: 15 of 17 = 88.2 percent. Threshold 0.80. Taxonomy coverage: L1 (S-001, C-001, C-003), L2 (S-002, C-002, C-004, C-005, U-002, A-001) and L3 (X-001, X-002, U-001, U-003, U-004, U-005, A-002, A-003) all covered.

## Open grades on agreed or shared items (Round 2 must settle)

- AG-1 (Task 4 drops the pruned document): both advocates keep Blocking (Decision); the calibrator of card 2 leaned Medium.
- AG-2 (final gate absent): advocate 1 Medium, advocate 2 Blocking (Missing) "with the cure as a run line, not a new task".
- X-001: Note against Medium.

## Facts both advocates established that change the Tier 1 and card findings

1. `quality-gates.md` (schema-min) requires every `REQ-` id of the criteria block on a `Covers:` line in a task body; the template bars a verification-only task. So Task 8's `Covers: REQ-821002, REQ-821003` is required (the Tier 1 F-04 and both cards' Covers findings are not defects, orchestrator checked `quality-gates.md` and `00_mdtm_template_simple_task.md:18`), and the Tier 1 recommendation "add a Task 9 that runs the gates" is not allowed by the plan format.
2. No in-flight cap exists in `src/superclaude/cli/issue_watch/`; `dispatch.py:236` belongs to `_opened_this_sweep`.
3. `FailingStore` is defined at `tests/issue_watch/conftest.py:194` (card 2 cited `test_cycle.py:5930`); `tests/issue_watch/test_record.py:704-714` already patches `atomic.write_prepared_bytes`.
4. Task 8's acceptance lines (plan `:134-136`) do not test the one-line issue rule or the banned words; the body (`:131`) states them.
5. The mixed-store size is not tight (both advocates estimated 0.82 to 0.97 MB after the trim, 1.14 to 1.29 MB before it).
