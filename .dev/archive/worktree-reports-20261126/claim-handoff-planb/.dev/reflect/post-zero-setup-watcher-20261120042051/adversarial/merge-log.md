# Merge Log

Base: variant-3-original.md. Plan: refactor-plan.md. Output: merged-verdict.md.

## Applied changes
| # | Plan change | Status | Where in merged-verdict.md | Source |
|---|---|---|---|---|
| 1 | Runbook stale stays blocking; add 90 percent agreement and the evidence list | applied | Deviation 2 (agreement noted; evidence list setup.md:77, :94, :176, :182, :574, :721; issue-watcher.md:138; cycle.py:251-254); T26 row | Base, Variants 1, 2, 3 |
| 2 | New blocking host-config finding, first; Regression | applied | Deviation 1 (first); T26 row; T16 row note; Deviation 6 risk text | Variant 3 U-003, advocate 3, check-config run |
| 3 | Signal-killed child becomes a Regression (Medium-High, L3) | applied | Deviation 3; T23 row | Variant 2 D2 / U-001, advocates 1-3 |
| 4 | Cap finding merged into one Medium drift (owner question) | applied | Deviation 4; T23 row | Variant 2 D1, Variant 3 Deviation 2, X-007 |
| 5 | Fractional-second `since` kept as Medium (narrow) | applied | Deviation 5; T23 row | Variant 2 D3 / U-002 |
| 6 | Spec-judgment test gap downgraded to Note | applied | Deviation 7; T11 row | Variant 2 D4 / X-004 |
| 7 | Notes kept: V1 X-003, X-005, X-006; V3 stale header, untracked files, reuse, advisory gaps | applied | Deviations 8, 9, 10 (V1); 11, 12, 13 (V3); Notes (advisory 1-5, closed-gate wording) | Variants 1 and 3 |

## Rejected inputs (plan "Changes NOT Being Made")
| Input | Status | Handling |
|---|---|---|
| V1 "No regressions found" | skipped (as planned) | Not carried over; recorded under Changes of verdict |
| V2 "FAIL, four regressions, three HIGH" severity for D1 and D3 | skipped (as planned) | D1 became Deviation 4 (drift, Medium); D3 became Deviation 5 (Medium, narrow); D2 kept as Deviation 3 |
| V1/V3 "met [INFERRED]" rows | applied as "unverified" | T4, T6, T15, T22 marked unverified, not met |

## Verdict changes vs base card
T23 (partially, class widened to add a regression and two Medium drifts), T26 (partially kept, second blocking cause), T11 (met, Note added), T9 (met, Note added), T28 (met, Note added). Reasons are in the section "Changes of verdict from the base card".

## Post-merge validation
- Heading hierarchy: one H1, then H2 sections (Per-task verdicts, Changes of verdict from the base card, Deviations, Grounding gaps, Notes); no skipped levels. Pass.
- Internal references: every "Deviation N" named in task rows and notes resolves to numbered deviations 1-13 (T4a to 6, T9 to 8, T10 to 12, T11 to 7, T23 to 3, 4, 5, T25 to 10, T26 to 1 and 2, T28 to 9, Notes to 2). Pass.
- Citations: each path:line is copied from a card, an advocate statement or the plan. Where card 2 used full absolute paths, the short forms from the advocate statements were used for the same locations; the absolute path for requirements.md is given once in Deviation 9. Nothing was invented. The host-config run result (exit 2, `config_invalid`) comes from the plan and base-selection.md.
- Contradictions: the base card's "Task 16 stays valid" caveat is now resolved by Deviation 1 (stated in T16 and Deviation 6); the base "Not checked: whether the host's live config still loads" line was replaced by the Grounding gaps entry. No other contradiction found.
- Judgment calls: the plan's "Medium-High" for Deviation 3 is recorded as Medium with the plan wording in brackets, since the severity scale is blocking, medium, note. Deviation 7 (V2 D4) is classed drift (Note) after the downgrade from Regression. No overall PASS/FAIL line was added because the plan gives none.
