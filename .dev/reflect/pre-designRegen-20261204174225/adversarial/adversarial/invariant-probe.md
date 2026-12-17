# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: a fresh general-purpose agent, not an advocate, read-only. Input: the consensus after Round 2, the Round 1 and Round 2 transcripts, diff-analysis.md, calibrations, PLAN, SPEC, CONTRACT, TESTS. The orchestrator re-read the cited lines for INV-001, INV-002, INV-003, INV-007 and INV-008: CONTRACT:305, :320, :414, :48, :116, :457; TESTS:4422-4431, :4473-4477, :4571-4573, :4589, :4591; PLAN:64, :67, :75, :120; SPEC:26, :440, :442.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Fixing A1 alone clears every Blocking finding, because QA-1 is only a weak test (Medium) | UNADDRESSED | HIGH | A1 and QA-1 have the same shape. The task body requires the words: PLAN:64 says O9 "names the line 446 clause" (A1), and PLAN:64 also gives the full exception "..., under the owner's standing order of 2026-12-04" (QA-1). In both cases no acceptance check or test pins those words: PLAN:68, :75 and :78 (A1); PLAN:67 and :120 (QA-1). A1 rests on SPEC:440 and :442; QA-1 rests on SPEC:26, which is in section 0, and section 0 wins (SPEC:11). Grading A1 Blocking and QA-1 Medium is therefore inconsistent. The full enumeration of section 0 and F1 to F12 against the plan finds every other item covered. |
| INV-002 | sufficiency_challenge | A1 might already be covered in substance by PLAN:64 plus PLAN:75 | ADDRESSED | LOW | It is not. PLAN:75 lets any O9 clauses serve as limits. O9 sits under "### Owner standing orders" (CONTRACT:305), outside `_duties()` (TESTS:4422-4425, which starts at "### Issue pipeline duties", CONTRACT:414), so no phrase test reaches it. The deletion test (TESTS:4612-4618) checks only the limits that are listed. |
| INV-003 | guard_conditions | Appending the person's-order words after the pinned Never string resolves A2 | UNADDRESSED | MEDIUM | The new entry (PLAN:64) has no scope limit. Read literally, it also forbids existing release paths: "After `worker_done`, the coordinator ... releases or reuses the worker" (CONTRACT:116), and WC-10's release on stall proofs or a recorded stop (CONTRACT:48). Following the text keeps terminals, so this is not Safety. The fix must either scope the entry (for example, to the terminals of an issue under the Post-merge finish duty) or name those paths too. |
| INV-004 | state_variables | No mark leaves a terminal stuck outside the paths the spec intends | ADDRESSED | LOW | A `handback-open` mark set by a stop line clears only on a later done closeout (PLAN:32, :39; SPEC:454), which the spec intends. SPEC:101 lets a later closeout replace `not-releasable` as well, but section 0 (SPEC:15) wins. Nothing is released twice (PLAN:35, :38). |
| INV-005 | state_variables | A3 is no more than Medium | ADDRESSED | LOW | A `retained` row keeps `terminal-pending` `waiting` forever. That costs a full Run read at every wake (PLAN:37), and the owner is never told (PLAN:51). Nothing is released or lost, so Medium is confirmed. |
| INV-006 | guard_conditions | The "no answer words" rule (PLAN:43) conflicts with required wording | ADDRESSED | LOW | The qualifier "as replies" makes the rule satisfiable alongside "keeps the terminal" (PLAN:36), "no hand-back pending" (PLAN:32) and `person-kept`. Task 2's `a "no" to cleanup` is in the other sub-bullet. Note. |
| INV-007 | count_divergence | The nine-row change and the plan's counts can all be met | ADDRESSED | LOW | `ORDER_LIMITS` grows by itself (TESTS:4571-4573). The key-phrase assert (TESTS:4589) runs before the limit assert (TESTS:4591), so a limit that contains the key phrase raises "O9 key phrase", not "O9 limit". That is A6's trap; Task 4's pytest acceptance catches it. Uniqueness across the whole contract forces a paraphrase of line 446, which is still possible. The counts 7 / 15 / 6 / 7 / 5 match. |
| INV-008 | interaction_effects | New phrases, `_PM_ORDER` entries and mutations break no existing test | ADDRESSED | LOW | `**Terminal settlement.**` does not match line 446's unbolded mention, and the Never bullet is outside the block. One hidden constraint the plan does not state: `_ownership()` (TESTS:4428-4431) covers the standing-orders section, and its scan (TESTS:4473-4477) fails if an O9 sentence contains both "Pipeline" and "push". Note. |
| INV-009 | collection_boundaries | The edges of the block and the row-count cases are handled | ADDRESSED | LOW | The block ends at "- **Run note.**" (CONTRACT:452), and zero rows, several rows and an incomplete read are all covered (PLAN:37). Two gaps: Task 2's "a no to cleanup never stops a release" is not among the five pinned phrases (PLAN:55); and Task 4 (tests) runs before Task 5 (design document), against SPEC:461. The order is a necessary deviation, because the count assert fails once O9 exists. Note. |

## Summary

- **Total findings**: 9
- **ADDRESSED**: 7
- **UNADDRESSED**: 2
  - HIGH: 1 (INV-001)
  - MEDIUM: 1 (INV-003)
  - LOW: 0

## Invariant gate

CONVERGENCE BLOCKED: 1 HIGH-severity UNADDRESSED invariant detected.
Blocking items: INV-001.
Depth is standard, so there is no Round 3 to settle the item in debate. Following the user's instruction ("settle the contested grades by evidence"), the orchestrator settles it in the scoring step below, and the return contract still lists it as unaddressed by the debate.

WARNING: 1 MEDIUM-severity UNADDRESSED invariant detected (INV-003). It does not block convergence; it widens the fix for A2.

## Orchestrator ruling on INV-001 (recorded in debate-transcript.md, Scoring Matrix, C-002)

QA-1 (with A5 merged in) is graded **Blocking (Missing)**. The debate's Round 2 grade was Medium, and this ruling overturns it. The reasons:

1. SPEC:26 is in section 0, which wins over every later section (SPEC:11). It lists "a test that the line 446 clause names the standing order" among the tests the plan must add. Both advocates agreed that this binds and that SPEC:442-445 is not a closed list of what can be Blocking.
2. The planned test of that name (PLAN:120) asserts only "except the terminal release of the Terminal settlement sub-bullet". That is the half of the clause that names the sub-bullet, not the half that names the standing order ("under the owner's standing order of 2026-12-04", PLAN:64). Task 3's acceptance (PLAN:67) checks the standing-order words only in the sub-bullet. `block.replace(phrase, "")` (TESTS:5346-5349) removes every copy at once. So no check of any kind fails when line 446 loses the words. The test exists in name only; the check it is required to make is absent in substance.
3. The reason the advocates gave for Medium, that "nothing behavioural rests on line 446 carrying the words", applies equally to A1. If O9 lost the words naming line 446, no behaviour would change either. The advocates kept A1 Blocking only because a binding spec item names a check the plan omits. QA-1 meets that same test, and its source (section 0) ranks at least as high as F1's (Revision 1).
4. Downgrading both to Medium would contradict SPEC:440 ("each becomes an acceptance criterion of the task that owns it") for F1, which every reviewer, calibrator and advocate held Blocking. Consistent grading is therefore both Blocking, not both Medium.

INV-003 is accepted. A2 stays Medium; its required change is widened in the merged output.
