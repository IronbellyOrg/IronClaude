# Refactoring Plan (second review)

## Overview
- Base: variant 3 (`variant-3-original.md`). Incorporated: variant 2 (Change 3), variant 1 (Changes 4 to 6), fault-finder probe (Changes 7 and 8), debate positions (Change 2).
- Output: `merged-verdict.md` with the merged finding list, one grade per finding, coverage verdict, counts and unaddressed invariants. Grades follow the review grading rule (what changes if the text is corrected), not reviewer labels.

## Planned Changes
| # | Change | Source | Rationale | Risk |
|---|---|---|---|---|
| 1 | Keep R3-1 as M2-1 Blocking (Missing): Task 9 cannot finish inside a run (no pull request carries the change before the push; the fallback has no task, owner or check). Merge R1-1 and INV-001, INV-002, INV-003, INV-004 into it as one finding with the V3 and V1 fix text | V3 R3-1, V1 R1-1, probe | 3 of 3 advocates in Round 2 graded C-001 Blocking (70, 68, 75); the probe's INV-004 (HIGH) shows the proposed prose fallback still lacks a check | Low |
| 2 | Drop R3-2 and R1-6 as separate Mediums; keep one Note for the M-16 residue and the "Tasks 6 to 9 did not start" wording | V3 R3-2, R3-7, V1 R1-6 | 3 of 3 advocates in Round 2: Note (source.md:53 asks only that a blocked run not look finished) | Low |
| 3 | Add V2 QA-1 as M2-2 Blocking (Decision): "exactly one line naming a pull request" (plan:141) cannot pass because record line 93 already names pull request 1027 | V2 QA-1 | 3 of 3 advocates (Round 2 confidence 80, 85, 85); verified at the file | Low |
| 4 | Add V1 R1-3 as Medium (record line cites at live-test lines 52, 94, 95; sections now at runbook lines 838, 857, 884; plan:117 checks line cites only in the architecture file) | V1 R1-3 | unique; verified by V2 and V3 advocates | Low |
| 5 | Add V1 R1-4 as Medium consumer-unknown (`"enabled": false` does not hold when a failed first-run report exists; dispatch.py:435-443) | V1 R1-4 | unique; verified by V1; the probe marks it ADDRESSED in the consensus fix | Low |
| 6 | Add V2 QA-2 and V1 R1-5 as one Medium (plan:106 rationale false: the gate test returns at once while the gate is False) | V2 QA-2, V1 R1-5 | Round 2: Medium 3 of 3 (the check stands; plan:104 carries the real comparison); QA-2's Blocking grade not kept | Low |
| 7 | Keep V3 R3-3 (dry run after cron install, runbook :917, :922) and R3-4 merged with V1 R1-2 (option (b) scope versus Task 2's dispatch.py check) as Medium | V3 R3-3, R3-4, V1 R1-2 | verified | Low |
| 8 | Carry INV-004 (HIGH, UNADDRESSED) as an unaddressed invariant and list INV-005, INV-006 and V1 R1-7, V3 R3-5, R3-6, V2 QA-3 as Notes | probe, cards | convergence BLOCKED_BY_INVARIANTS; no Round 3 at standard depth | Low |

## Changes NOT Being Made
| Diff point | Non-base approach | Rationale |
|---|---|---|
| C-003 grade | QA-2 Blocking (Decision) | the check itself stands; Medium 3 of 3 |
| C-007 | V3 R3-2 Medium | Note 3 of 3 |
| "Pushes nothing" demand | V3 R3-2 | no source text; plan:23 "reports partial" meets source.md:53 |

## Risk Summary
One review document is edited; the three original cards stay in `reviewer-cards/`.

## Review Status
Auto-approved (no `--interactive`).
