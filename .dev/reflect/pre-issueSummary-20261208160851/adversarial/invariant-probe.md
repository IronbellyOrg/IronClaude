# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

The fault-finder was a separate read-only subagent. It received the Round 2 consensus: B1 to B3 BLOCKING, M1 to M4 MEDIUM and N1 to N4 NOTE. It re-read every cited line and re-ran the plan's grep. It found no consensus finding wrong on the facts.

The orchestrator then checked INV-001 itself, read-only:
- `tests/paid/harness.py:90-91`: the coordinator brief says "Loop forever".
- `tests/paid/harness.py:773-782`: teardown, which removes the C5 automation and the scratch worktree.
- `tests/paid/test_terminal_asks_real.py:66-78`: the module fixture, whose `finally` calls teardown.
- `tests/paid/test_terminal_asks_real.py:412-432`: C3 alone takes 90 s plus three 300 s scans.
- The plan has no word about running the paid command in the background, about a time limit, or about a check for leftovers afterwards (grep of the plan for `background` and `timeout`: no hit).

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | The paid run at plan:33 runs to its end and its teardown always runs | UNADDRESSED | HIGH | The run lasts well over an hour: C3 at `test_terminal_asks_real.py:415-430`, and C1, C2 and C4 delivery waits of up to 600 s plus grace. A foreground executor shell call is capped at 600 s. A killed pytest does not run the fixture `finally` (`:77-78`) or teardown (`harness.py:773-782`). That leaves the "Loop forever" coordinator (`harness.py:91`), the real C5 automation and the scratch worktree running. Teardown also swallows errors (`:781-782`). No card raised this. |
| INV-002 | sufficiency_challenge | Fixing B3 gives Task 4 the captures it needs | UNADDRESSED | MEDIUM | A C4 assertion FAIL before `:508` or `:544` (at `:504`, `:522`, `:524`, `:525`, `:527`, `:529` or `:537`) removes the at-ask or at-end files for good, because a FAIL is not rerun (plan:23, plan:46). The gate is then "deferred" (design:367, design:376). The design states this outcome itself, so it does not break the plan. It is context for M3. |
| INV-003 | guard_conditions | Attempt 2 exists whenever a case halts | UNADDRESSED | MEDIUM | plan:46 reruns only after a `tests/paid` fix. A halt caused by model behaviour (for example "no transcript for session c4-worker", `:486-488`) has no rerun route. B3's fix assumes attempt 2 happens. |
| INV-004 | guard_conditions | A failed-case limit of 7 or more keeps a FAIL from becoming a halt | ADDRESSED | LOW | `budget.py:201-204`; only C6 could reach the limit, and C6 is last. A non-assertion error such as a KeyError is counted neither as a FAIL nor as a halt (`:94-99`). |
| INV-005 | count_divergence | The case JSON totals give the cost per attempt and in total | UNADDRESSED | MEDIUM | A failed case skips the end-of-case budget check (`:90`). Teardown does no final check (`harness.py:773-782`), and `int()` on the carried call count rejects a decimal value. This extends M2. |
| INV-006 | guard_conditions | The stops come only from Opus, an unknown cost or a real harness error | UNADDRESSED | LOW | A transcript with no assistant record has no cost and stops the run (`budget.py:148-150`, `:174-177`). C5 reads any newer automation transcript (`harness.py:576-583`). |
| INV-007 | collection_boundaries | If `titles/at-ask-*` exists, the V1 title evidence exists | UNADDRESSED | MEDIUM | `worker-list` is always written (`harness.py:675-677`). `worker-show` is written only for rows whose dispatch id matches (`:679-689`). |
| INV-008 | collection_boundaries | Every one of the seven rows can point to an existing `C<n>.json` | UNADDRESSED | LOW | A skipped case writes no file (`:84-85` runs before the `try`/`finally` at `:87-101`). C6 has two delivery times (`:662`). |
| INV-009 | state_variables | The sweep captures can be read without the title files | UNADDRESSED | LOW | Sweep rows carry no title and no Run. The report folders keep fixed names and are overwritten (`harness.py:702`). `result.json` keeps the JSON output (`:710-713`). |
| INV-010 | interaction_effects | B1's "rely on the pin tests" fix covers every deleted helper | UNADDRESSED | LOW | The pin tests read only `test_terminal_asks_real` (`test_harness.py:1784-1786`, `:2119-2120`). Nothing pins `timing.py`. |
| INV-011 | interaction_effects | Task 1's criteria fail only through B2 | UNADDRESSED | LOW | plan:38 ("no transcript names Opus") cannot be met on a legitimate Opus stop, which Task 2 records. This is the same pattern as B2. |

## Summary

- **Total findings**: 11
- **ADDRESSED**: 1
- **UNADDRESSED**: 10
  - HIGH: 1 (INV-001)
  - MEDIUM: 4 (INV-002, INV-003, INV-005, INV-007)
  - LOW: 5 (INV-006, INV-008, INV-009, INV-010, INV-011)

## Gate result

CONVERGENCE BLOCKED: 1 HIGH-severity UNADDRESSED invariant detected.
Blocking items: INV-001.
The debate reached 18 of 18 points, but this invariant must be resolved before convergence can be declared. Depth is standard, so there is no Round 3 to settle it. It is therefore carried into the return contract as `unaddressed_invariants` and flagged for review. It is listed in the merged verdict as an item the debate did not settle, not as a card finding that survived. The fault-finder proposed BLOCKING (the plan would act outside its scope). That grade has not been tested by the advocates.

WARNING: 4 MEDIUM-severity UNADDRESSED invariants detected (INV-002, INV-003, INV-005, INV-007). They do not block convergence. The merge attaches INV-003 to B3, INV-005 to M2, INV-002 to M3 and INV-007 to B3/M3 as context, and INV-011 to B2. None of them changes a grade.

The fault-finder's dissent on B2: it judged B2 only weakly blocking ("strictly MEDIUM unless the review loop forces a forbidden rerun"). All three advocates graded B2 BLOCKING, on the scope rule (plan:23, design:464) and because Task 2 would read a missing `run-1.log` (plan:46). The consensus grade stands, and the dissent is recorded in the merge.
