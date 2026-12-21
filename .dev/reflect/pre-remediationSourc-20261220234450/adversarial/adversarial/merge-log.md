# Merge Log

- Base: Variant 1 (`variant-1-original.md`)
- Plan: `refactor-plan.md` (9 planned changes, 4 not made)
- Output: `../merged-output.md`
- Merge date: 2026-12-21

Provenance tag key: `[base]` kept from Variant 1; `[v2]` from Variant 2; `[debate]` from round 1 or 2; `[probe]` from the invariant probe; `[base+probe]` base finding extended by the probe.

## Change 1: scope contradiction with the full repair (M1)

- Status: applied
- Before: base F1 (MAJOR, blocking) said move Task 4's pins to `test_pr_open_check.py` / `test_static_grep.py` and either add Task 2's file to Files or drop the test.
- After: M1 (Blocking). Repair: do not widen Files; create `test_pr_open_check.py` in Task 4 (Task 7 appends; its "Create" wording changes); move Task 2's HALT_REASONS test to `test_pre_pr_checks.py`; add `Depends on: Task 1` to Task 2; rewrite Task 2's acceptance text to name that file. Adds the reason the first repair was incomplete (INV-001, INV-002, INV-007).
- Provenance: [base+probe] v1.F1, v2.F2, INV-001, INV-002, INV-007
- Validation: pass. All 14 citations are line ranges that appear in the sources and were re-checked on disk (source.md 19, 20, 22, 32; plan 41, 46, 66, 68, 104; `conflicts.py:151`; `test_conflicts_core.py:1305`; `test_pre_pr_checks.py:18`).

## Change 2: lint and type check graded Medium (M2)

- Status: applied
- Before: base F4 (MAJOR, not blocking); Variant 2 F1 blocking.
- After: M2 (Medium) with the one-line repair (a `make lint` line in one task's acceptance, for example Task 7) and the note that the worker brief's regression gate covers it only at level full-submit.
- Provenance: [base+debate+v2] v1.F4, v2.F1, C-002, X-001
- Validation: pass. `worker-brief.txt:13` and `:37` re-read on disk. Task 7 as the example comes from the round 2 advocate 1 text; the plan said "one task".

## Change 3: REQ-id traceability kept as Medium (M3)

- Status: applied
- Before: base F3 (MAJOR, not blocking).
- After: M3 (Medium) with the plan's repair (REQ-1153001 in Tasks 3 and 4, REQ-1153002 in Tasks 6 and 7, both in the Goal line).
- Provenance: [base+debate] v1.F3, C-003
- Validation: pass. Plan lines 96-97 re-read on disk.

## Change 4: fence first word and fence shape (M4)

- Status: applied
- Before: base F2 (MAJOR, not blocking) said the fence line must read `git ls-remote origin ...`.
- After: M4 (Medium) keeps that repair and adds the fence shape: exactly two plain command lines, no comment lines, none mentioning push, after line 176 and before line 185.
- Provenance: [base+probe] v1.F2, C-004, INV-005
- Validation: pass. Lines 176 and 185 are quoted in prose only (they come from the plan text and INV-005) and are not listed as citations because no full path for them appears in the sources.

## Change 5: whole-line keys and `test_worker_contract.py` in Task 5 (M5)

- Status: applied
- Before: not in the base.
- After: M5 (Medium), new. Task 5's acceptance must run `tests/skills/test_worker_contract.py`; Tasks 3 and 4 key every new write-verb line.
- Provenance: [probe] INV-003
- Validation: pass. `tests/skills/test_worker_contract.py` lines 3234, 3299 and 5229 re-read on disk. The probe cites 3234-3245 and 3299-3306; those exact ranges are used. The path `tests/skills/test_worker_contract.py` comes from the plan text and Change 5.

## Change 6: re-drive coverage (M6)

- Status: applied
- Before: not in the base.
- After: M6 (Medium), new. Step 10(d) or the re-drive rows must say a re-drive of kind merge, sync or ci runs the open check before its push; Task 7's consumer assertions cover it.
- Provenance: [probe] INV-008
- Validation: pass. `conflict-mechanical.md:270-272` and `SKILL.md:327` re-read on disk, with full repo paths resolved by Glob.

## Change 7: Python None versus the string "None" and the line-156 delta list (M7)

- Status: applied
- Before: not in the base.
- After: M7 (Medium), new. Task 1 must say Python None; the line-156 rewrite lists the open check as the fourth delta.
- Provenance: [probe] INV-006
- Validation: pass. `fsm.py:635` and `:656` and `conflict-mechanical.md:156` re-read on disk; plan line 35 re-read.

## Change 8: reflect coverage matrix rows (M8)

- Status: applied
- Before: not in the base (Variant 2 F3, MINOR).
- After: M8 (Note). Matrix rows for `source.md:48-50` and `:57` are absent; the plan carries both (plan lines 23 and 114-116). The repair is about the matrix, not the plan.
- Provenance: [v2] v2.F3, C-006
- Validation: pass. Matrix path resolved by Glob; source and plan lines re-read.

## Change 9a: fake gh prints the whole view.json (M9)

- Status: applied
- Before: base F5 (MINOR).
- After: M9 (Note). Same claim; repair worded as a Task 6 rewording. Adds the existing-driver citation `test_merge_guard_scenarios.py:127-130` from the advocate rounds.
- Provenance: [base] v1.F5, C-005
- Validation: pass. `test_set_draft_state.py:41-46` and `test_merge_guard_scenarios.py:127-130` re-read on disk.

## Change 9b: Task 3 "or" placement wording (M10)

- Status: applied
- Before: not a base finding; the plan names "Tier 1 card finding 3".
- After: M10 (Note). Task 3's text places the bullet before "the Wave 6 merge guard bullet or the Wave 6b bullet"; repair names one spot (after line 338, before the merge guard bullet).
- Provenance: [debate] tier1.F3 (the Tier 1 card is not among the source files; the wording was taken from plan line 54, which was read on disk)
- Validation: pass with a caveat. The claim rests on plan line 54, not on the Tier 1 card text, which was not available to this merge.

## Post-Merge Validation

### Structural integrity

- Sections in the required order: provenance header comments, Verdict, What I checked, Merged findings, Not adopted, Merged findings block. Pass.
- Verdict is one line (FAIL, one blocking finding, plus one sentence). Pass.
- Findings M1..M10 appear in order, each starting with its bold grade. Grade counts: 1 Blocking (M1), 6 Medium (M2 to M7), 3 Note (M8 to M10). Pass.
- The YAML block parses (checked with a YAML loader), holds 10 items, has no `---` and no tabs, and every claim is at most 246 characters. Categories are all in the allowed list. Pass.
- No em dashes or en dashes in the output. Pass.

### Internal references

- Finding ids M1..M10 are the same in the prose and the YAML block. Pass.
- Every citation path and line range appears in a source file (a variant finding, an advocate statement or the invariant probe) and was also re-read on disk. Repo-relative paths only. The paths that appeared only as bare file names in the sources (`fsm.py`, `conflicts.py`, `conflict-mechanical.md`, `SKILL.md`, `test_worker_contract.py`, `worker-brief.txt`) were resolved to repo paths by Glob or from the plan text before use. Pass.
- No new line numbers were invented. Lines 176 and 185 (M4) and line 338 (M10) appear in prose only, copied from the plan text, INV-005 and the base card.

### Contradiction re-scan

- The verdict says one blocking finding; only M1 is graded Blocking. Pass.
- M2 is Medium in the prose and in the YAML; the "Not adopted" list rejects the blocking grade. Pass.
- M1's repair (do not widen Files) agrees with the "Not adopted" line about widening Files. Pass.
- M4 requires `git` in the fence; M6 and M7 do not touch the fence. No conflict between repairs. Pass.
- M1 moves Task 4's pins into `test_pr_open_check.py` created in Task 4, and M6 asks Task 7 to cover re-drives in that same file; both are consistent with "Task 7 appends". Pass.

## Summary

- Planned changes: 9 (Change 9 has two parts, 9a and 9b, giving 10 merged findings)
- Applied: 9
- Failed: 0
- Skipped: 0
- Merged findings by grade: Blocking 1, Medium 6, Note 3
