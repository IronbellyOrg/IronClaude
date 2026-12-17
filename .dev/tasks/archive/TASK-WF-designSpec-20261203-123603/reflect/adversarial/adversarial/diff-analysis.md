# Diff Analysis: reviewer-card Comparison, second review (Step 1)

## Metadata

- Variants: variant-1 = Reviewer 1 (analyzer, haiku class, Constraints and Tasks 1 to 9); variant-2 = Reviewer 2 (qa, opus class, Tasks 10 to 18, order and gates). Cards are in `../../reviewer-cards/`; copies are `variant-1-original.md` and `variant-2-original.md` here.
- Artifact under review: the regenerated plan `TASK-WF-designSpec-20261203-123603.md` against `source.md`; the first review's merged findings are at `.dev/tasks/archive/TASK-WF-designSpec-20261203-120201/reflect/adversarial/merged-output.md`.
- Both cards state the status of the prior blocking findings in their slices: all nine prior Blocking findings are `resolved` (M-01, M-06, M-07, M-08 by variant 1; M-02, M-03, M-04, M-05, M-09 by variant 2), and variant 2 reports M-12 (a Medium finding) as still open.
- Total differences found: 17 (structural 1, content 12, contradictions 1, unique contributions 12 (overlap), shared assumptions 3)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Grade vocabulary (L1) | Grades R1-01 "Blocking (Decision)" but names the test "broken-plan check", which is not one of the three tests Decision, Missing, Safety | Grades N3 and N4 "Blocking (Decision)" with the parenthetical "a check the plan states cannot pass as written" and "forward references" | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Severity |
|---|-------|-----------|-----------|----------|
| C-001 | Pairing of the JSON file name with the report name (Task 6, L3 state) | R1-01: suffix-only `_publish` cannot guarantee the pair after a failed JSON publish and a same-second second run; Blocking (Decision) | not covered | High |
| C-002 | Where the ask-relay line is drawn (Task 15) | not covered | N1: `_meta` draws nothing; the header lines are written into the plain-text record; Blocking (Decision) | High |
| C-003 | Which decision gates the ask-relay line | not covered | N2: the design ties it to item 7 (Q6), Task 15 gates it on Q5 and Q7; Blocking (Decision) | Medium |
| C-004 | Task 11 criterion "not configured" | not covered | N3: cannot pass as written (view text arrives in Tasks 12 and 13; the repository has `.dev/sweeps`); Blocking (Decision) | Medium |
| C-005 | Forward references in acceptance criteria | not covered | N4: Task 14 names Task 15's line, Task 16 names Task 17's tests; Blocking (Decision) | Medium |
| C-006 | The note "no age limit set" after a failed read (design 5.8 row 6) | not covered | N5: missing from the criteria at plan lines 183 and 254; Blocking (Decision) | Medium |
| C-007 | A skewed read as last good (L3 state) | not covered | N6: no rule; Medium | Medium |
| C-008 | "current scope root" undefined in the observer | not covered | N7: Medium | Medium |
| C-009 | Boundary grep drops "other than the file reader" | not covered | N8: Medium | Low |
| C-010 | Task 18 dependency over-reaches (waits for Q5, Q7, V-8) | not covered | N9: Medium | Low |
| C-011 | Path when V-8 fails | not covered | N10: Medium | Medium |
| C-012 | Notes and the fixture-mode advisory | not covered | N11 (no `observed_at` test), N12 (Task 16 deliberate-wait statement), advisory (fixture mode reads the real sweep folder) | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Whether the plan's use of Task 6's design-inherited wording is a defect | R1-01: the suffix-only wording is a defect even though inherited from the design | "Checked and found correct" lists Task 11 and the sweep side only for the observer; no statement on Task 6 | Low |

## Unique Contributions

All twelve rows C-001 to C-012 are single-variant (C-001 variant 1; C-002 to C-012 variant 2). Value: C-001 High (new pairing defect), C-002 High (rule broken inside its own sentence), others Medium or Low.

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The first review's merged findings are the right baseline for "resolved" | Both cards judge priors against `merged-output.md`; two of its citations were corrected by the validator | A prior finding that was itself wrong would be reported resolved | UNSTATED |
| A-002 | The owner answers the plan quotes are unverified but acceptable as text | Both cards treat the quoted answers as unverified | A gate built on an unrecorded answer can be passed by mistake | UNSTATED (stated in the plan's Constraints) |
| A-003 | A behaviour the plan inherits from the design wording is the plan's defect | Variant 1's R1-01 says yes; variant 2 treats design-contradicting text as the plan's defect (N2, N10) | Decides whether inherited ambiguities count against the plan | UNSTATED |

## Summary

- Total structural differences: 1; content differences: 12; contradictions: 1; unique contributions: 12; shared assumptions: 3 (UNSTATED: 3).
- Highest-severity items: C-001, C-002.
- Similarity check: variants share no new finding; they agree on the status of all prior findings. 17 differences far above the 10% band: the debate runs.
