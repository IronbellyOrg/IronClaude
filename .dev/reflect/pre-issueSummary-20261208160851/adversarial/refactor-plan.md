# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (`reviewer-1-card.md`, sonnet analyzer)
- Incorporating strengths from: Variant 2 (`reviewer-2-card.md`), Variant 3 (`reviewer-3-card.md`), plus Round 2.5 invariant probe items as context only
- Planned changes: 14
- Risk level: Low overall. Most changes add text or change a grade. Changes 4 and 5 change grades that the debate settled.
- Output: `.dev/reflect/pre-issueSummary-20261208160851/merged-reviewer-verdict.md` (one merged verdict: surviving findings with a final grade, merged coverage verdicts, best-practice grade, overall verdict)
- Grading rule for every finding: blocking only if correcting it changes a named decision, a required deliverable is missing, or running the plan would lose data or act outside scope; otherwise medium (real defect, nothing named rests on it) or note (wording or form only).

## Planned Changes

### Change 1: Merged verdict header and overall verdict (from Variant 2 and Variant 3)
- **Source**: Variant 2 header ("Verdict FAIL"), Variant 3 header ("Verdict FAIL on two blocking findings")
- **Target**: Base, header (restructure into a merged header)
- **Rationale**: C-007 won by Variant 3 (85%). The base states no explicit verdict (Completeness-4 NOT MET).
- **Integration point**: Top of the file. State merge method adversarial, the source cards, the calibrated confidences (0.80 / 0.82 / 0.77, calibrator diversity degraded for reviewer 3), and "Verdict: FAIL, 3 blocking findings (MF-1, MF-2, MF-3)".
- **Risk**: Low

### Change 2: MF-1 free-gate grep, BLOCKING (base F1 plus Variant 3 F1 and Variant 2 F1)
- **Source**: Base F1; Variant 3 F1 (`tests/skills/test_confirmation_channels.py:125,240`, `test_harness.py:2097`, "list the expected hits"); Variant 2 F1 ("check definitions and calls")
- **Target**: Base F1 (append)
- **Rationale**: C-001 won by Variant 3 (90%); A-002 ACCEPT (unanimous). The plan's grep (`plan:31`) was re-run and its hits confirmed.
- **Integration point**: Keep the base claim. Write out the full hit list:
  - `test_terminal_asks_real.py:152`
  - `test_harness.py:1606, 1686, 1769, 1770, 1786, 1962, 2003, 2097, 2120`
  - `test_confirmation_channels.py:125` (`relay_counts`) and `:240` (`relay_count`)
  - binary `__pycache__` matches

  Give three fix options, best first:
  1. A definitions-and-calls check over `tests/paid/*.py`.
  2. List the expected hits.
  3. Rely on the pin tests, adding the INV-010 caveat that they do not cover `timing.py`.

  Warn that an executor must not "fix" `:152`, because that is a live key Task 3 reads.

  Source ids: R1-F1, R2-F1, R3-F1. Cite `plan:31`, `plan:36`.
- **Risk**: Low

### Change 3: MF-2 unconditional Task 1 evidence, BLOCKING (base F2 plus Variant 2 F2, Variant 3 F2, INV-011)
- **Source**: Base F2; Variant 2 F2 (the free-gate-stop branch, Task 2 reading a missing `run-1.log`); Variant 3 F2 (all four capture paths are C4-only; passing would need a forbidden rerun, `plan:23`, design-spec:464); INV-011 (`plan:38` cannot be met on an Opus stop)
- **Target**: Base F2 (append; merged as Variant 3's Round 2 proposed)
- **Rationale**: C-002 won by Variant 2 with merged content (80%). All three advocates graded it blocking. The fault-finder dissented ("only weakly blocking"); record that dissent.
- **Integration point**: State why it fails:
  - `plan:37` requires `run-1.log`, `relay-messages.txt`, `titles/at-ask-*`, `titles/at-end-*` and both sweep results, with no condition.
  - Those files are written at `test_terminal_asks_real.py:164, 508-510, 544`, after the assertions at `:504` and `:522-537`.
  - A free-gate stop (`plan:36`) leaves no `run-1.log` for Task 2 (`plan:46`) or for Task 3's seven rows (`plan:62`).

  Fix: make `plan:37` and `plan:38` conditional ("present, or their absence recorded with the outcome that prevented them"), and add "if halted at the free gate, Tasks 2-5 record not reached".

  Source ids: R1-F2, R2-F2, R3-F2.
- **Risk**: Low

### Change 4: MF-3 attempt-2 captures, raised to BLOCKING (base F4 plus Variant 2 F3, Variant 3 F4, INV-003)
- **Source**: Base F4 (was MAJOR, not blocking); Variant 2 F3 (blocking, Missing); Variant 3 F4; the Round 2 evidence (`test_terminal_asks_real.py:84-85, 92`, a new Run id at `harness.py:368-375, 671-672, 707-708`)
- **Target**: Base F4 (replace the grade, append the evidence)
- **Rationale**: C-003 and X-001 won by Variant 2 (88%), unanimous after Round 2. "Deferred" closes U3 (design-spec:367, 376); this is the single rerun (`plan:20`); Task 4 reads only the top-level folders (`plan:70`).
- **Integration point**: Change the grade to BLOCKING (Decision). Add these points:
  - A halt in C0-C3 skips C4, so C4's only captures land in `attempt-2/` under a new Run id.
  - `plan:70` never names which Run id to check.
  - INV-003 caveat: attempt 2 happens only after a `tests/paid` fix.

  Fix: read the attempt that ran C4, and name its Run id (taken from `sweeps/run/result.json`'s command).

  Source ids: R1-F4, R2-F3, R3-F4.
- **Risk**: Medium. This modifies a base grade, but the base's own advocate conceded it.

### Change 5: MF-4 Task 3 unsaved values, lowered to MEDIUM (base F3 plus Variant 3 F5)
- **Source**: Base F3 (was blocking, Missing); Variant 3 F5; the Round 1 and Round 2 evidence (transcripts copied at `harness.py:766-771`; `asks.json` in a pytest temp folder at `test_terminal_asks_real.py:72,111`, which may be rotated away)
- **Target**: Base F3 (replace the grade, append the evidence)
- **Rationale**: C-004 and X-002 won by Variant 3 on the grade (92-95%). The base advocate conceded. `plan:62-64` do not require these values, and V2/V3 are UNVERIFIED items under design-spec:481-482, not gates.
- **Integration point**: Set the grade to MEDIUM. Keep the base's list of missing values: ledger `delivery`/`receipt`, the V2 push `type` (only `push_seconds` is saved, at `:523`), and V3. Note that the push message and the transport ids can be recovered from the copied transcripts.

  Fix: copy `asks.json` into `./artifacts/paid-run/` straight after each attempt, or let Task 3 write "not recorded".

  Source ids: R1-F3, R3-F5.
- **Risk**: Medium. This modifies a base grade, but it is conceded.

### Change 6: MF-5 cost per attempt (base F5 plus INV-005 context)
- **Source**: Base F5; INV-005
- **Target**: Base F5 (append one sentence)
- **Rationale**: U-001 (Medium), uncontested; MEDIUM from all three advocates.
- **Integration point**: Add that a failed case skips the end-of-case budget check (`test_terminal_asks_real.py:90`) and that teardown does no final check, so the totals undercount. Source id: R1-F5.
- **Risk**: Low

### Change 7: MF-6 gate outcome set (base F6 plus design inconsistency, INV-002 context)
- **Source**: Base F6; the Round 1 evidence (design-spec:367 against :376); INV-002
- **Target**: Base F6 (append)
- **Rationale**: U-002, MEDIUM from all three advocates.
- **Integration point**: Note that design-spec 367 and 376 differ on what a complete capture with no actionable row means. Note also that a C4 assertion FAIL deterministically gives "deferred" (INV-002); that is the design's own rule, so it stays MEDIUM. Source id: R1-F6.
- **Risk**: Low

### Change 8: MF-7 design 8.5 one-rerun approver, MEDIUM (from Variant 3 F3)
- **Source**: Variant 3 F3; the Variant 3 Round 2 analysis
- **Target**: Base, a new finding after F6 (insert)
- **Rationale**: U-006 (High value). MEDIUM from all three advocates. Attempt 2 stays inside the one-rerun limit (`plan:20, 46`) and inside scope (`source.md:11, 15`; `plan:21, 50`). Only the approver and the merge route for a `tests/paid` fix are missing.
- **Integration point**: New finding MF-7, citing design-spec:499 and `plan:46, 50`. Source id: R3-F3.
- **Risk**: Low

### Change 9: MF-8 sweep side writes, NOTE (base F7 plus Variant 3 F6)
- **Source**: Base F7; Variant 3 F6 (`.gitignore:256`)
- **Target**: Base F7 (append)
- **Rationale**: C-008 won by Variant 3 (90%).
- **Integration point**: Add that `.dev/sweeps/` is gitignored (`.gitignore:256`) and that attempt 2 overwrites the same report folders (INV-009; `result.json` keeps the JSON). Source ids: R1-F7, R3-F6.
- **Risk**: Low

### Change 10: MF-9 collect-only count, NOTE (from Variant 3 F7)
- **Source**: Variant 3 F7
- **Target**: Base, new note
- **Rationale**: U-007, NOTE from all three advocates.
- **Integration point**: Cite `plan:31, 36`. Source id: R3-F7.
- **Risk**: Low

### Change 11: MF-10 Task 2 helper callers, NOTE (from Variant 3 F8)
- **Source**: Variant 3 F8
- **Target**: Base, new note
- **Rationale**: U-008, NOTE from all three advocates.
- **Integration point**: Cite `plan:51`. Source id: R3-F8.
- **Risk**: Low

### Change 12: MF-11 INF-007 preservation coverage, NOTE (from Variant 2 coverage)
- **Source**: Variant 2 coverage verdicts
- **Target**: Base, new note
- **Rationale**: U-005. Variant 2's advocate conceded it is weak, because `uv run pytest tests/paid -q` (`plan:51`) runs the pin tests.
- **Integration point**: Cite `source.md:29` and `plan:51`. Source id: R2-COV-INF-007.
- **Risk**: Low

### Change 13: Merged coverage verdicts and best-practice grade
- **Source**: The base coverage section (INF-001..004); Variant 2 (INF-001, 005..008); Variant 3 (INF-002, 004, 008)
- **Target**: Base "Coverage verdicts" (restructure into a table with one row per INF group)
- **Rationale**: C-005 won by Variant 2 (75%); X-003 won by Variant 3 (INF-002 is partial).
- **Integration point**: One row each, in this form: INF id | merged verdict | sources | resting findings.
  - INF-001: constraint-only.
  - INF-002: partial (MF-1 stops the only paid run before any spend; MF-2, MF-3).
  - INF-003: mapped, resting on Task 3 (MF-4) and MF-2.
  - INF-004: mapped.
  - INF-005: mapped.
  - INF-006: mapped.
  - INF-007: partial (NOTE MF-11).
  - INF-008: mapped.

  Union coverage: 5 mapped, 2 partial, 1 constraint-only. Best-practice grade 3/5: all three cards gave 3, and the debate found no reason to change it.
- **Risk**: Low

### Change 14: Section for the item the debate did not settle (INV-001)
- **Source**: The invariant probe, INV-001 (not from any card)
- **Target**: Base, a new section after the findings
- **Rationale**: The invariant gate blocked convergence on one HIGH UNADDRESSED item. It is not a card finding and was not debated, so it is reported separately and not graded as a surviving finding.
- **Integration point**: Describe the run length against a foreground shell limit, the teardown skipped when pytest is killed (`test_terminal_asks_real.py:77-78`, `harness.py:773-782`), and the "Loop forever" coordinator (`harness.py:91`). Give the fault-finder's proposed grade, blocking (acts outside scope), marked as not tested by the advocates and flagged for review. A suggested fix is a plan line saying to run the paid command in the background, wait for it to finish, and check after the run that no `ironclaude-ask-net-c5-*` automation, scratch worktree or paid coordinator terminal remains.
- **Risk**: Low. The section adds text and changes no grade.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-002 | Variant 2's Drift/Authorized taxonomy labels | That taxonomy is for UC-2 (post-execution); Variant 2's advocate conceded the label is the wrong form |
| S-002 | Variant 3's dual scale ("MAJOR, Medium") | It conflicts with itself (IC metric); the merged output uses only the final grade |
| C-004 | Variant 3 F5's citation `harness.py:325` | It is the ledger path, not where the row is read; the read sites are `test_terminal_asks_real.py:111,129` |
| C-001 | Variant 3's "relay_counts" wording for `:240` | `:240` holds `relay_count`; corrected in Change 2 |
| INV-002 | Raising MF-6 toward blocking (fault-finder) | "Deferred" on a failed capture is the design's own rule (design-spec:367); nothing in the plan changes it; it stays MEDIUM |
| INV-004, INV-006, INV-008, INV-010 | New findings | LOW items from the probe; mentioned only where they qualify a merged finding |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 4 | Medium | The grade of MF-3 disagrees with the base card | Revert to base F4 grade (debate evidence documented) |
| 5 | Medium | The grade of MF-4 disagrees with the base card | Revert to base F3 grade |
| 1-3, 6-14 | Low | Additive text | Remove the added text |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-08T16:45:00Z
