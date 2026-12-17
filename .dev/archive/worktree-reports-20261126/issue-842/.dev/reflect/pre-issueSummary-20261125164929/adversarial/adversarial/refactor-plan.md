# Refactoring Plan

## Overview
- Base variant: Variant 1 (analyzer card, sonnet class), combined score 0.8385 against 0.7598 (base-selection.md)
- Incorporated from: Variant 2 (qa card, haiku class), and the Round 2.5 invariant probe (invariant-probe.md)
- Changes planned: 5; changes not made: 3
- Overall risk: Low (additive to a findings table; one verdict change)
- Orchestrator note: the plan was drafted inline by the orchestrator (no separate analytical reviewer).

## Planned Changes

### Change #1: Add QA-1 as a merged finding M-1, graded Medium
- Source: Variant 2, row QA-1 (variant-2-original.md:10); grading evidence INV-006 (invariant-probe.md)
- Target: base `## Deviations` table, new row after F-4
- Approach: insert
- Rationale: both advocates conceded C-005 (85% / 95%), so the observation is real: plan:33 and plan:44 under-check the one-file scope. The grade is changed from Blocking (Decision) to Medium because the fault-finder found, and the orchestrator verified in `~/.claude/skills/sc-implement-protocol/refs/qa.md:16-17, 52, 61`, that the executor's own review compares the diff to the plan's `## Constraints` and treats a violation of "Create only `.dev/ll-obs/C.txt`" (plan:19) as a blocking `quoted-constraint-breach`. The scope outcome therefore does not rest on the two bullets alone, so correcting them changes no named decision. The reviewer label stays HIGH (it is information, not the grade).
- Risk: Medium. The re-grade reverses the Variant 2 verdict; recorded in the card with the evidence.

### Change #2: Fold the remedy details of INV-001 to INV-004 into M-1
- Source: invariant-probe.md INV-001 (status line for a new untracked directory), INV-002 (branch diff, not staged set), INV-003 (allow only the package folder), INV-004 (name the baseline)
- Target: M-1 text
- Approach: append
- Rationale: both advocates agreed the blanket remedy was baseline-blind. These four are the corrections. Cite plan lines only.
- Risk: Low

### Change #3: Add QA-2 as M-2, graded Note
- Source: Variant 2, QA-2 (variant-2-original.md:11); Advocate 2 Round 2 downgrade to Note
- Target: base table, new row
- Approach: insert
- Rationale: C-006 stayed split; the omission is real (source.md:17) but no behaviour or acceptance outcome changes. Drop the cite to reviewer-briefs/reviewer-2.md:7-14, which is an intermediate artifact, keep source.md:17 only.
- Risk: Low

### Change #4: Change the base verdict from PASS-on-no-findings wording to PASS with one Medium
- Source: Variant 1 `## Verdict` (variant-1-original.md:19) and the debate (X-001 resolved toward Variant 2 on the observation, with the grade changed by Change #1)
- Target: base `## Verdict`
- Approach: restructure
- Rationale: the base sentence "no step an executor could not follow" overstated plan:33 (Variant 1 conceded this in Round 2); it is replaced by "no blocking finding; one Medium (M-1) and five Notes". Verdict stays PASS because blocking count is 0.
- Risk: Medium

### Change #5: Correct two base weaknesses
- Source: scorer notes and Round 2 concessions
- Target: base card; lower self-confidence from 0.85 to 0.75 (Variant 1 conceded 0.85 was too high); remove the dangling reference to the T1 card's "R-2" (it is in neither compared card; it names a T1 card recommendation), and say "T1 card recommendation R-2" explicitly in F-4
- Approach: replace
- Risk: Low

## Changes NOT Being Made
- Variant 2's blanket "only the scratch file plus .dev/tasks bookkeeping may appear in status" remedy: rejected, baseline-blind (conceded by Advocate 2; INV-001, INV-002).
- Variant 2's Blocking (Decision) grade for QA-1: rejected for the reason in Change #1.
- Variant 2's shorter verdict text: base has the better structure (S-001, 65-85%).

## Risk Summary
| Change | Risk | Impact | Rollback |
|---|---|---|---|
| #1 | Medium | the re-grade flips FAIL to PASS in the final verdict | restore Variant 2's grade, note both in the report |
| #4 | Medium | verdict text | restore Variant 1's verdict sentence |
| #2, #3, #5 | Low | additive | delete the rows |

## Review Status
Auto-approved (non-interactive run).
