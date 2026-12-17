# Diff Analysis: reviewer-card Comparison (Step 1)

## Metadata

- Generated: 2026-12-03 (orchestrator, sc:reflect Wave 4)
- Variants compared: 2 (variant-1 = Reviewer 1, analyzer, haiku class, Tasks 1 to 9; variant-2 = Reviewer 2, qa, opus class, Tasks 10 to 17 plus dependency order and gates)
- Artifact under review by both: `.dev/tasks/to-do/TASK-WF-designSpec-20261203-120201/TASK-WF-designSpec-20261203-120201.md` against `source.md`
- Total differences found: 17 (structural 1, content 11, contradictions 2, unique contributions 8, shared assumptions 3; unique contributions overlap the content rows)
- Note on the saved variants: the orchestrator saved each reply as a card. Variant 1's reply also carried a table that labelled its four findings "Drift / MEDIUM" next to "Blocking" in its text; the saved card keeps only the reviewer's Blocking grades (the reviewer's own text), so the saved card has no MEDIUM label.
- Coverage-by-design: the two variants review disjoint slices, so most differences are "only one variant covers this", not opposite claims. The debate therefore tests whether each finding is true and whether its grade is right.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Grade vocabulary and layout (L1) | Four findings, all graded Blocking, each with the test that makes it Blocking (Missing, Missing, Decision, Missing); no Medium or Note findings | Sixteen findings: six Blocking, seven Medium, three Note; Medium findings do not say why they are not Blocking | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Severity |
|---|-------|-----------|-----------|----------|
| C-001 | Q3 gate (may the four dimensions become JSON keys) | R1-1: Task 8 inherits only the data-source gate; Q3 needs its own recorded answer (Blocking, Missing) | R2-F6 (second half): Task 8 says Q3 is in the first DECISION NEEDED line but it is not; Q3 must be added or gated separately (Blocking, Decision) | High |
| C-002 | File age, skew label, stale label on a good read, "no age limit set" note (L3, state) | not covered | R2-F1 and R2-F3: no task owns age from `collected.end`, `SKEW_TOLERANCE_S`, or the over-limit stale label and note (both Blocking, Missing) | High |
| C-003 | Verbatim row facts policy and `safe_to_close.reason` (FR-18) | not covered | R2-F2: Task 13 omits them and the design's `SweepRowFacts` has no field for them (Blocking, Missing) | High |
| C-004 | Shape validation of the sweep file (L3, validation rule) | not covered | R2-F4: Task 10 checks `schema_version` only; design also requires `observed_at`, `collected`, `scope`, `rows` with right types (Blocking, Missing) | Medium |
| C-005 | Task order | not covered | R2-F5: Task 12 exports the lifecycle word but does not depend on Task 13 (Blocking, Decision); R2-F8: Task 16 does not depend on Tasks 14 and 15 (Medium); R2-F9: Task 17 does not list Tasks 4 and 5 (Medium) | Medium |
| C-006 | Branch name extraction (L3, boundary cases) | R1-2: `StatusParse.branch_header` is the whole header (name, `...upstream`, `[ahead N]`); Task 7 carries it as the branch, so the issue-number pattern would not match (Blocking, Missing) | not covered | High |
| C-007 | Null semantics for a row with no worktree | R1-3: "null `detail` fields" conflicts with dimension strings, summary and source tags that exist without a worktree (Blocking, Decision) | not covered | Medium |
| C-008 | Reader compatibility test | R1-4: design V-15 asks to feed new JSON to every reader; the plan only says existing tests pass, and names `tests/sweep/test_asks.py`, which tests transcript extraction (Blocking, Missing) | not covered | Medium |
| C-009 | Who decides staleness | not covered | R2-F11: the collector's own contract says it decides nothing about staleness; Task 11 puts expiry and labelling in the collector (Medium) | Medium |
| C-010 | Owner answers quoted by the plan ("1) A", "2) B", "3) B and c") are recorded in no readable file | "Not checked" note only | R2-F7: Task 14's gate rests on "2) B"; Q7 appears in no task (Medium) | Medium |
| C-011 | Gate on the stale label (Q4) | Says the runner decision does not unnecessarily block Tasks 1 to 5 | R2-F6 (first half): Tasks 11, 13, 16 are not gated on Q4 although they build and test the with-limit path (Blocking, Decision) | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Grade of the same Q3 gap | Blocking, test "Missing" | Blocking, test "Decision" | Low |
| X-002 | Whether the gate wording across the plan is sound | "Gate consistency: Tasks 6 to 9 consistently inherit the data-source gate" (sound apart from R1-1) | Gates for Tasks 11, 13, 14, 16 are incomplete (R2-F6, R2-F7, R2-F13: some tasks wait on a decision they do not need) | Medium |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | 1 | Branch header extraction defect (R1-2), with parser line evidence | High |
| U-002 | 1 | No-worktree null rule conflicts with required strings (R1-3) | Medium |
| U-003 | 1 | Reader-compatibility test missing and the cited test is the wrong one (R1-4) | Medium |
| U-004 | 2 | Missing age, skew, stale-on-good-read and note rules (R2-F1, R2-F3) | High |
| U-005 | 2 | FR-18 verbatim facts missing from Task 13 and the design reader type (R2-F2) | High |
| U-006 | 2 | Shape validation of the file (R2-F4) | Medium |
| U-007 | 2 | Dependency and ordering defects (R2-F5, F8, F9) | Medium |
| U-008 | 2 | Collector versus view staleness ownership (R2-F11) | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The design `source.md` is correct enough to be the contract the plan is graded against | Both variants grade the plan by what the design says; R2-F2 shows the design contradicts itself (reader type versus FR-18 line) | A plan can be faithful to a wrong design | UNSTATED, partly CONTRADICTED |
| A-002 | The owner answers the plan quotes exist as recorded decisions | Both variants take the plan's DECISION NEEDED structure as given and mark the owner comments unverified only in a closing note | A gate built on an unrecorded answer is a gate that can be passed by mistake | UNSTATED |
| A-003 | An executor honours declared `Depends on` lines and numeric order, and nothing else | Variant 2 grades missing dependencies as defects; variant 1 does not look at order | Decides whether C-005 findings matter | UNSTATED |

## Summary

- Total structural differences: 1
- Total content differences: 11
- Total contradictions: 2
- Total unique contributions: 8
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0; A-001 is partly contradicted by R2-F2)
- Highest-severity items: C-001, C-002, C-003, C-006
- Similarity check: the variants share one finding (C-001) out of 17 differences, far above the 10% difference threshold, so the debate runs.
