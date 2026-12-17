
## Dropped citations

The evidence validator re-Read all 185 citations of `adversarial/merged-output.md` and dropped 3. They were removed or corrected in the card (dropped, not downgraded). None sits in a graded Deviations row, so `finding_counts` is unchanged.

- Checked-and-found-sound, Task 6: `cli.py:795-808` is inside `stage_status_command`, not `claim_status_command` (which is at 877-902). The range was removed; the claim stands on `cli.py:885-901`.
- Follow-up INV-011: citation `R2V2:30` did not support "the 500-name bound is under-specified" (that line is about sorting). Removed.
- Follow-up INV-017: "about 40 sibling worktrees" was not supported. The validator's Glob found 24 worktree directories holding `result.md` for issues 611, 895 and 898 (21 hold all three). The card now says "many sibling worktrees (24 directories, 21 holding all three)".
- Offset citations kept with corrections: `CONS:30` is `CONS:26` (fixed in the card); `SPEC:132` is `SPEC:133`, `plan:34` is `plan:30`, `plan:75` is `plan:90` for one quote (claims hold, left as written).
- The 39 inferred requirement rows were verified mechanically (script `artifacts/cover.py`: each verbatim quote must be a substring of a spec line; INF-040 failed and never entered the matrix).

## Recommendations

### Recommendation R-001: repair Task 4 (B1)
- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md` (Task 4 body and acceptance criteria)
- **Change:** add closed stage and level validation, map bad values to `level-unknown`, add the three test cases (see B1).
- **Verifier:** re-run `/sc:reflect --mode pre` on the repaired plan; B1 must come back resolved.
- **Linked deviation(s):** B1
- **Priority:** P0

### Recommendation R-002: repair Task 5's read-only test (B2)
- **File:** same plan, Task 5 acceptance criteria
- **Change:** replace the read-only test bullet by the B2 fix text.
- **Verifier:** re-review; B2 resolved.
- **Linked deviation(s):** B2
- **Priority:** P0

### Recommendation R-003: repair Task 8's acceptance check (B3)
- **File:** same plan, Task 8 acceptance criteria
- **Change:** narrow the check as in B3.
- **Verifier:** re-review; B3 resolved.
- **Linked deviation(s):** B3
- **Priority:** P0

### Recommendation R-004: leave the Medium and Note findings to the executor or a later plan revision
- **File:** n/a
- **Change:** none now; M1 to M6 and N1, N2 are recorded in the merged card for `/sc:implement` to pick up.
- **Verifier:** the Task 3, 4, 5, 6 and 7 acceptance bullets when they run.
- **Linked deviation(s):** M1 to M6, N1, N2
- **Priority:** P2

## Inferred-claim audit

- `citations_inferred: 1` (M5, tagged `[INFERRED]` in the card)
- Inferred-fraction: 1 / 185 = 0.01
