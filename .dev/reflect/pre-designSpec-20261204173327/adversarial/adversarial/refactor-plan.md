# Refactoring Plan

## Overview

- Base variant: Variant 1 (`variant-1-original.md`, card 1, analyzer lens)
- Incorporated: Variant 2 (`variant-2-original.md`, card 2), the invariant probe (`invariant-probe.md`) and the Round 2 agreed repairs (`round2-advocate-1.md`, `round2-advocate-2.md`)
- Output: one merged reviewer card, `merged-output.md`, in the same shape as a reviewer card (Verdict, Findings, Checked and clean, a last self-report line)
- Planned changes: 8 (listed below); changes not made: 4
- Overall risk: Low (the merge only restates verified findings)
- Grading rule for the merged findings (by consequence): Blocking only when correcting the text changes a named decision, required behaviour, acceptance check or quoted number the plan rests on, or a required step is missing, or following it loses data or breaks a safety boundary; Medium is a real defect nothing named rests on; Note is form only.

## Planned Changes

| # | Change | Source | Target in base | Integration | Risk |
|---|---|---|---|---|---|
| PC-1 | Keep R1-1 as the Blocking finding about Task 11 (call it B-1), merge QA-01's evidence lines into it, drop QA-01's `[INFERRED, not executed]` tag only for the mechanism the judge and Advocate 1 verified by Reading, and widen the repair per INV-002 (the rebuild moves to right after Task 6; Tasks 5, 6 and 13 and the Constraints line must be rewritten to match) | R1-1, QA-01, INV-002, round2 repairs | Findings row R1-1 | replace | Low |
| PC-2 | Add QA-02 as Blocking B-2 (Task 3 pre-change check), widened per Advocate 1 (two T-21 cases also pass before the change) and with the repair both advocates accepted (fail-before list: T-20 and the T-21 cases 5.079722, 6.736667, 4.285, 2.005; pass-both list: T-22 and the T-21 cases 6 and 4.5) | QA-02, round1-advocate-1, round2 | new Findings row | insert | Low |
| PC-3 | Add INV-001 as Blocking B-3 (Task 1 says its new tests fail before the change; T-02, T-03, T-05 and T-06 already pass, T-09 fails only for a missing name); repair: state per test whether it fails before, and for what reason | INV-001 | new Findings row | insert | Low |
| PC-4 | Keep R1-2 as Medium M-1 (`./artifacts/` after "run from the repository root"), with the repair: write the package path explicitly | R1-2, both advocates | Findings row R1-2 | keep | Low |
| PC-5 | Keep R1-3, R1-4, R1-5 as Notes N-1 to N-3 | R1-3, R1-4, R1-5 | Findings rows | keep | Low |
| PC-6 | Add QA-03 as Note N-4 and the Task 6 grep that cannot fail (INV-006 note) as Note N-5 | QA-03, INV-006 | new Findings rows | insert | Low |
| PC-7 | Replace the base verdict line: FAIL with three Blocking findings, one Medium, five Notes | all | Verdict | replace | Low |
| PC-8 | Replace the unresolvable reference "T1 card F2" in R1-1 with the finding it meant (Task 6 leaves the shipped-table tests red until Task 13) | base weakness (clarity) | R1-1 text | replace | Low |

## Base weaknesses and where the better variant is

- Base missed the Task 3 flaw: Variant 2 (QA-02), widened by Advocate 1.
- Base missed the Task 1 flaw: only the probe (INV-001).
- Base used an unresolved reference ("T1 card F2"): fixed by PC-8.
- Base's coverage of FR and T ids is not shown (its "Check" section was cut off): Variant 2's trace of all 28 test ids is cited in "Checked and clean".

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base approach stands |
|---|---|---|
| C-001 | QA-01's two fix options only | the base lists three; Advocate 2 accepted the "regenerate right after Task 6" option, which the merge makes the primary repair |
| C-008 | Variant 2's verdict wording ("two acceptance checks") | superseded by the three-finding verdict of PC-7 |
| QA-02 grade | the calibrator noted QA-02 could be argued down to Medium | kept Blocking: both advocates and the rule agree (a pre-change acceptance check that no correct test can meet is an acceptance check the plan rests on) |
| QA-03 grade | Variant 2 left it a Note | kept a Note: the five ids have owners (Tasks 2, 3, 7, 9, 10), so nothing is missing from the plan |

## Risk Summary

All changes restate findings already verified by a calibrator, an advocate or the probe; rollback is to use `variant-1-original.md` unchanged.

## Review Status

Auto-approved (non-interactive run).
