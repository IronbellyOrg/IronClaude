
## Combined Scoring

The authoritative component and combined scores are in the validated block above. Margin analysis only:

**Margin**: 3.44 percentage points between the two combined scores (below the 5% threshold)
**Tiebreaker applied**: Yes, level 1 (debate performance). From the Step 2 scoring matrix in `debate-transcript.md`: variant-2-original won 6 diff points (S-003, C-002, C-003, C-008, X-002, X-003), variant-1-original won 3 (S-002, C-001, C-006); 6 neither, 2 unresolved. The point counts are not within 5% of each other, so level 1 decides and levels 2 and 3 are not used. Both candidates pass the invariant floor (5/5 each).

## Selected Base: variant-2-original (reviewer-2 card, haiku:qa)

### Selection Rationale

The two cards are close (combined scores within 5%), so the debate decides: variant-2-original won twice as many debate points. Its decisive wins are the `GitFake` default-argument defect (C-003, X-003), which the variant-1 card had called fine and its own advocate conceded, and the correct non-blocking grade for the Task 5 batching claim (C-002, X-002). Its structure (separate blocking and non-blocking sections, a per-requirement table and a per-task audit) also holds more of what the merged card needs. Its weaknesses are real and are fixed in the merge, not inherited: two of its three blocking grades did not survive the debate (bounded reading, sync verification), it missed the Task 4 positive-control defect, and it lacks the plain-words opening.

### Strengths to Preserve from Base

1. F1 (`GitFake` `limit=probes.OUTPUT_LIMIT` with a method-local import raises `NameError` at conftest load) as a blocking finding with its citations.
2. F4 (Task 5 batching sentence false) with its non-blocking grade and its note that Tasks 3 and 4 pin batching.
3. The independent per-requirement assessment table and the per-task acceptance-check audit, with the four rows the debate corrected (INF-001, INF-007, INF-008, INF-010).
4. The review-limits statement (nothing run, runtime unmeasured).

### Strengths to Incorporate from Non-Base Variants

1. From variant-1-original, Findings F1 and the Task 4 bullet of What I checked: the Task 4 second-test positive-control defect (blocking), narrowed per the debate (drop "the helper cannot add the extra tracked path").
2. From variant-1-original, Findings F2: the exact mechanism showing the old code passes Task 5 (`probes.py:1389-1399`), merged into base F4, plus its distinct citations.
3. From variant-1-original, Findings F3: the Task 4 old-code failure is the `ls-files` reply, not `check-attr` (MINOR).
4. From variant-1-original, In plain words and What I checked: the plain-words opening and the line-cited positive checks of Tasks 1, 2, 3 and 5, narrowed so they no longer say the `GitFake` change "is enough".
