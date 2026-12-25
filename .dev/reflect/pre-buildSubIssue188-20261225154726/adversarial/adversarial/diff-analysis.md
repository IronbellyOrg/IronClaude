# Diff Analysis: reviewer card comparison (plan review of sub-issue 1886)

## Metadata
- Generated: 2026-12-25T16:00:00Z
- Variants compared: 2
- Total differences found: 12
- Categories: structural (1), content (2), contradictions (3), unique (4), shared assumptions (2)

Variant 1 = `variant-1-original.md` (reviewer 1, persona analyzer, model class sonnet). Variant 2 = `variant-2-original.md` (reviewer 2, persona qa, model class haiku). Both review the plan `.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md` against the sub-issue `.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md`, the specification `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` and the design `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md`. Focus areas of this debate: correctness, coverage, deviation-classification. Taxonomy level of each point is in brackets (L1 surface, L2 structural, L3 state mechanics).

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 [L1] | Presentation of the verdict | No overall verdict word; a list that confirms or rejects each first-pass point, then one blocking finding in prose, then a "checked and found sound" list | Opens with "Verdict: FAIL", then a table with PASS or FAIL per assigned coverage row, then two findings | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|---|---|---|---|
| C-001 [L2] | The first-pass points on the pack-file format, the missing replacement step, the dependency on the coordinator and the cap applied in draw order | Rejects each as a defect, with a reason and a specification line (replacement belongs to part 6, specification lines 166 and 462; the pack file is inside the wording; the coordinator's run is allowed by section 5.9) | Silent on all four | Medium |
| C-002 [L2] | Two cases sharing one archive file when they share a tree id (plan line 89 against acceptance check 3 "three archives per selected case") | Silent | Says it is not a defect: every selected case still has three recorded snapshot roles | Low |

## Contradictions

| # | Point of conflict | Variant 1 position | Variant 2 position | Impact |
|---|---|---|---|---|
| X-001 [L3] | Grade of "no task reads or compares the starting list `.dev/issues/1670/worker-spec/snapshot-list.tsv`" (sub-issue line 26) | A real gap, not blocking (F2, MAJOR, blocking false): "a case found only by the live census would have no protecting ref, and nothing would report it"; the list holds 42 cases and the sub-issue calls it the "starting" list | Blocking (Missing) (F1): "prepare ignores the required starting snapshot list ... the initial case pool can silently differ from the specified input" | High |
| X-002 [L3] | Whether the three added eligibility conditions `complete`, `review2`, `ac_block` (plan line 40) are a defect against the selection rule (specification lines 175 to 181) | Not a defect: "Later parts need those inputs" | Blocking (Decision) (F2): a case meeting the stated rule but lacking its second review is removed before the draw, "changing the eligible count and selected cases" | High |
| X-003 [L3] | Whether the plan's proof that an archive is complete is adequate (plan lines 74 to 82, 131; specification line 232 "Each archive is proven complete") | Blocking, category data-loss (F1): reading one tree into the index and writing it back checks only folder objects, so a pack missing file contents still returns the right id; no test removes an object | Row INF-004 is PASS: "tasks specify all three snapshot roles, hashes, sizes and checks against files on disk" | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | F3: the census test asks only for one row and one non-row, so a reader that never sets `halts` or `ruling`, or picks the wrong accepted id, can pass (plan lines 45 to 46) | Medium |
| U-002 | 1 | F4: the ported ruling test matches the text `T<id>` anywhere in a Ruling line, so a ruling on T10 also excludes T1 (census script line 63) | Medium |
| U-003 | 1 | F5: no step or check that the specification files are added to the change; the plan only lists the files left out (plan lines 114 to 121) | Low |
| U-004 | 2 | The coverage matrix has no row of its own for the starting list requirement; the defect is filed under the frozen case list row | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| A-001 [L3] | Both cards treat a snapshot id that is on the starting list as protected | The 42-row list and the coordinator's 115 protecting refs still describe the same snapshot ids at the time `prepare` and `save` run; neither card asks for a check that an id is still an existing tree at `save` time beyond the plan's own type check | UNSTATED | Yes |
| A-002 [L3] | Both cards grade from reading alone ("I ran nothing", "No commands or tests were run") | A grade of blocking can rest on a claim about tool behaviour that nobody ran; in particular X-003 depends on what the write-back step checks | UNSTATED | Yes |
| (not promoted) | Both cards accept the mapping of the seven acceptance checks and seven failing-first tests | The first-pass mapping of checks to tasks is right | STATED | No |

## Summary
- Total structural differences: 1
- Total content differences: 2
- Total contradictions: 3
- Total unique contributions: 4
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: X-001, X-002, X-003
- Diff points that count for convergence: S-001, C-001, C-002, X-001, X-002, X-003, A-001, A-002 (8 points). Taxonomy coverage: L1 one point, L2 two points, L3 five points.
- Similarity check: the cards differ on every graded finding, far above the 10% line; the debate runs.
