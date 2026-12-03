# Invariant Probe Results (second review)

## Round 2.5: Fault-Finder Analysis

Fault-finder: sonnet-class read-only reviewer profile, independent of both advocates. ADDRESSED or UNADDRESSED means: handled by the emerging consensus after Round 2.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | interaction_effects | Moving the "not configured" criterion out of Task 11 and into Task 12 or 13 is free, and the V-8 hold can stay on all of Task 13. The text "not configured" is only a Task 13 outcome and Task 13's criteria never test "sweep data unavailable" or "not configured"; moving the criterion there ships the fallback text only in the held pull request; splitting the hold (join held, group and fallbacks free) changes what Tasks 14, 15, 17, 18 can ship and none has a gate that says so | UNADDRESSED | HIGH | plan lines 194, 196, 199; `source.md:188,249` |
| INV-002 | sufficiency_challenge | Fixing the six Blocking findings makes the plan safe to hand to `/sc:implement`. Task 7's "reader over the same bytes" has no plumbing: `_filter_blocks_status` returns only a bool (`probes.py:1101-1124`), `_worktree_state(path, status, packages)` never receives the config bytes (`probes.py:1026-1063`), its only call site is `probes.py:1144-1153`, and a filter-blocked worktree is built with status None, so it has no branch and no origin. The plan names neither the signature change nor that case | UNADDRESSED | HIGH | plan line 105; `probes.py:1026-1063,1101-1124,1144-1153` |
| INV-003 | interaction_effects | Removing Task 16's re-run of Task 17's tests loses nothing. Task 16 adds the watcher-state line and Task 17 does not depend on Task 16; a plain deletion leaves the 80-column height budget unchecked; keep a re-run of the existing `tests/observe/test_height_budget.py` | UNADDRESSED | MEDIUM | plan lines 237, 248 |
| INV-004 | state_variables | Task 13's test "exactly the previous inspector lines plus the sweep group" stays true: Tasks 15 and 16 add entries for every row, so it fails once they land | UNADDRESSED | MEDIUM | plan lines 202, 224, 237 |
| INV-005 | guard_conditions | Task 10's reader handles every version-1 file on disk: Task 6 writes files before Task 8 adds `detail`, and Q3 = no omits `dimensions`; no criterion covers a valid file whose rows lack `detail`, `dimensions`, `policy` or `safe_to_close`, nor says whether such a row counts in `bad_rows` | UNADDRESSED | MEDIUM | plan lines 26, 91, 119, 152-157 |
| INV-006 | collection_boundaries | Reading the newest file is bounded: Task 10 bounds the bytes read, not the number of `scandir` entries, and the sweep never deletes files and now leaves two per run (`source.md:253`) | UNADDRESSED | MEDIUM | plan lines 149, 165 |
| INV-007 | count_divergence | Task 4's inputs are as described: plan line 67 puts `make_rows` in `tests/observe/test_fixtures.py`, but it is defined in `tests/observe/conftest.py:179` and test_fixtures.py only calls it (lines 289, 293) | UNADDRESSED | LOW | plan line 67; `tests/observe/conftest.py:179` |
| INV-008 | state_variables | A skipped read (same `st_mtime_ns` and size) is always safe: the plan does not say what happens when the file is deleted, replaced by a different newest file, or when the previous result was a failed read | UNADDRESSED | MEDIUM | plan lines 165, 169 |
| INV-009 | sufficiency_challenge | Tasks 1 to 5 and Task 9 are sound as written (checked against the code: `observer.md:43,47`, `orchestrator-mode.md:24` the only "own worktree" bullet, `ALLOWED_GIT` four entries, `SECTIONS` 13 entries at `report.py:740-754`; `.dev/sweeps/` gitignored at `.gitignore:256`; question text already written to the report at `report.py:381`) | ADDRESSED | LOW | as listed |

## Summary

- **Total findings**: 9
- **ADDRESSED**: 1 (INV-009)
- **UNADDRESSED**: 8
  - HIGH: 2 (INV-001, INV-002)
  - MEDIUM: 5 (INV-003, INV-004, INV-005, INV-006, INV-008)
  - LOW: 1 (INV-007)

## Gate result

CONVERGENCE BLOCKED: 2 HIGH-severity UNADDRESSED invariants (INV-001, INV-002). Standard depth has no Round 3, so they were not debated. The orchestrator graded them: INV-001 is guidance for the fix of findings M-03 and M-06 (the "not configured" check and the V-8 hold are fixed together), carried as Medium; INV-002 is carried as Medium (a plan that names no function signature is not wrong; the missing piece is the filter-blocked case and its test). Both stay listed in `unaddressed_invariants`.
