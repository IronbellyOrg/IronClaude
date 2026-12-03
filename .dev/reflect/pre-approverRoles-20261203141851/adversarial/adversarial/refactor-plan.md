# Refactoring Plan: Merge into Base (Variant 3, reviewer-3)

## Overview

- Base: Variant 3 (reviewer-3, refactorer, C 0.83)
- Incorporating strengths from: Variant 2 (QA-01, QA-02), Variant 1 (N-02, N-03, N-04, N-05, N-06, N-07)
- Planned changes: 9
- Risk level: Low (merge of review findings; no plan or source edit)
- Output: `../merged-verdict.yaml` (YAML consolidated review, not a Markdown variant)

## Planned Changes

### Change 1: Add QA-01 as BLOCKING (Decision) (from Variant 2)
- Source: variant-2 QA-01. Target: findings list. Rationale: debate D-003, plan:219, :234, :242, first_run.py:245; an acceptance check that cannot pass when Task 11 completes. Grade taken from the card text, not its table. Risk: Low.

### Change 2: Keep B1 as BLOCKING (Decision) (base)
- Debate D-002: plan:23 vs plan:246; first_run.py:225, :240; refs/qa.md:52, :61, :311. Add Task 10 audit lines (plan:200) as supporting evidence. Risk: Low.

### Change 3: Add N-04 as Medium (from Variant 1)
- P/cli.py:587-592 vs plan:146. Risk: Low.

### Change 4: Merge N-02 (Variant 1) with N4 (base), grade Medium
- plan:221-223, :242. Grade per debate D-010 (an unnamed value the builder must choose plus a false "injectable" claim). Risk: Low.

### Change 5: Narrow M1 to the missing floor (base, PARTLY)
- Drop the "duplicates `Deadline` / use monotonic" part: source:453 (F-07) requires an injected `now` callable. Keep the 5 s floor gap (cycle.py:42, :450; conftest.py:1137-1143). Medium.

### Change 6: Regrade M3 to Note (base)
- Plan follows source:449 exactly; recommend recording it as an accepted gap.

### Change 7: Add N-03 (Note), N-05 (Note), N-06 (Note) from Variant 1; alias N-07 with base N3

### Change 8: Add QA-02 as a Note outside the plan grade (from Variant 2)

### Change 9: Record the five first-review blockers as fixed, with the cards that said so (all three)

## Changes NOT Being Made (with rationale)

| Item | Variant | Reason |
|---|---|---|
| N-01 (verbs should add the `gh.user` id to `launch_ids`) | V1 | Rejected: merged-requirements.md:182 defines the verb launch set as `owner_account_id` (plus the verb's own account only when equal to it), says a maintainer running a verb is not the launch account, and accepts that the verb answer may differ from the cycle's (FR-024). The plan follows it (plan:146, :166); the proposed fix would contradict FR-005. |
| N8 (T1 card cites `Deadline` at wrong lines) | V3 | Rejected as a plan finding: it concerns another review card. |
| V1 verdict PASS | V1 | Overturned by B1 and QA-01. |
| V1 "M2 no defect" | V1 | Contradicted by cycle.py:1402-1405 and :1260-1268. |

## Risk Summary

Low. The merge only consolidates findings; nothing in the plan, the source or the cards is edited.

## Review Status

Auto-approved (non-interactive).
