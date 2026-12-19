# Review card: reviewer 1 of 3 (returned by reflect-reviewer, persisted by the orchestrator)

persona: analyzer
model_class: sonnet
model: sonnet alias (ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b[1m])
self-reported confidence: 0.8
method: read the brief, plan, spec, branch-landed.sh in full, the test helpers and fixtures, a settle.sh grep and a design doc grep; nothing run; git behaviour in the Task 2 and Task 3 walk-throughs traced by hand [INFERRED]

## Findings

| # | file:line | finding | grade | evidence |
|---|---|---|---|---|
| 1 | Plan Task 2 (fifth test, commits=100); branch-landed.sh:189-198 | The fifth test cannot pass after Task 5. The plan expects match=unchecked from "the lost-file setup with commits=100". That setup is a squash whose subject is `squash (#N)`, not `pr N commit 1`. In the fixed script `rebase_pairs` walks i = 0, 1, ... in order; the pair at i=0 (merge vs head) is unequal, so it returns 1 and the result stays `differs`. It never reaches the unreadable `~k` call that would return 2. Today's script gives `unchecked` only because the first-try difference is followed by `same_sets 100`, whose three-dot read fails. Reaching the failing call needs a setup where the first K pairs are identical (for example a rebase merge with an unmoved base and a recorded count past the root); the plan does not describe that. This test is also the only guard for the spec's "identity call fails gives unchecked" line (source.md:30). | Blocking (Decision): the acceptance check "after Task 5 the same command passes" and the unchecked-path guard rest on this test; affected action: running the Task 2 and Task 5 acceptance command | branch-landed.sh:189-198; plan Task 2 fifth test and acceptance lines 50 and 54; plan Task 5 lines 86-87; test_closeout_protocol.py:626-637 (squash subject `squash (#{number})`) and :621 (PR subject `pr N commit i`) |
| 2 | Plan Task 2 (fourth test) and Task 1; test_closeout_protocol.py:626-649 | The fourth test needs a squash commit with a chosen subject and an explicit GIT_AUTHOR_DATE; the plan says to set it "in the helper call", but the `squash` helper has no message or date parameter and Task 1 adds only `drop`. The helper's commit message is hard-coded; `Scratch.git()` takes its environment from `self.env()` with no per-call override; PR commits take their author time from the real clock. A required fixture extension (`msg` and `author_date`) is missing from Task 1. | Medium: an implementer must invent the helper API; test 4 is the load-bearing check that the identity check uses the author time | test_closeout_protocol.py:626-637, :546-557, :503-537; plan Task 1 lines 30-33 |
| 3 | Plan Task 5 acceptance, line 89 | "The tests of Tasks 2, 3 (if Task 6 is done) and 4 pass with the command from Task 2" contradicts the ordering and the command: Task 3 comes before Task 6 and its test depends on Task 6, and the Task 2 `-k` filter does not select the Task 3 test | Note: wording only | plan lines 56-64, 89, 53 |
| 4 | Plan Task 2 (rebase and squash expectations) | R1 and R2: `%at` and `%s` equality is only implied for GitHub's rebase merge; failure direction is `differs` (escalates, writes nothing). In the tests, cherry-pick keeps author time and subject and the PR commits have distinct subjects, so a shared author second cannot cause a false match | Note: R1 is not a plan defect and R2 is not a hazard | test_closeout_protocol.py:621, :651-655 |
| 5 | Plan Task 8 | Design doc lines 279 (union text) and 296 (rebase row) confirmed; lines 282, 284 and 332 sit in long lines the grep did not show. The acceptance grep has no concrete pattern, so it cannot reliably fail | Note: weak acceptance check | sc-closeout.md:279, 296 |

## Brief cross-checks and candidate risks

- Task 4 call count 8: confirmed (first try 1, identity 3 commits 6, `same_sets 3` 1; the existing test pins `1 + 3` at test_closeout_protocol.py:876) [INFERRED from reading].
- Task 2 test 5 "passes today": confirmed for today's script; fails after the fix (finding 1).
- Task 6: settle.sh:360 and :387 carry the same text; reopen_guard at 376, called at 829; MARK_AT read only at 387 plus the writes in scan_marker. Confirmed.
- Task 6 test 3 plumbing: `comment(..., at=...)`, CLOSED_EVENT, REOPENED_EVENT (09:30:00Z) and make_world exist; the test at 2265 is strictly earlier so it keeps passing with `>` or `==`.
- R3 refuted: old.txt is in the base commit (:584-588); in the lost-file setup the base moves old.txt and the PR changes it too, so the merge conflicts; `git checkout HEAD -- old.txt` resolves unmerged paths, so the helper approach works.
- Task 2 PR numbers: `pr_branch` is used with 41 to 51 only (:827-955); one more use at :3721 reuses 41 in a different test.

## Coverage slice verdicts

- INF-001 (Task 5): confirmed covered. INF-002 (Task 2, also Task 5): covered for the helper; unclear for test coverage of the identity-call-failure path (finding 1). INF-003 (Task 5): covered in the design; the `return 2` path has no workable test (finding 1). INF-004 (Task 6), INF-005 and INF-006 (Constraint 4), INF-007 (Constraint 2), INF-011 (Task 2 test 3), INF-014 (Task 4): confirmed covered. INF-015 (Task 2 test 4): unclear, covered in intent but the fixture needs a subject and date parameter that no task adds (finding 2). INF-016 (Task 2 test 5): refuted gap, the planned test ends in `differs`, not `unchecked`.

## Best-practice grade

3 out of 5.

## Verdict

FAIL. Finding 1 is Blocking (Decision): the fifth test's expected result and the "after Task 5 passes" acceptance check cannot hold as written.
