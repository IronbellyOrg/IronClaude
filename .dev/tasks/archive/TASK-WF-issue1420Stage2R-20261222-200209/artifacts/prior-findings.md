```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.86
citations_total: 50
citations_revalidated: 50
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This reviews the regenerated stage 2 plan for issue 1420 (split the Python 3.10 CI test job into a planner, parallel shard jobs and a gate job that keeps the old check name) against its source. The first plan failed its review with 6 blocking findings and was regenerated; this is the first review of the regenerated plan. Two reviewers on different model classes read the plan and the real code, their findings were debated, merged with an independent edge-case probe, and every cited line was re-read.
What each answer does: No answer needed from a person. The repair step takes the 4 blocking findings (F1 to F4) first and re-reviews, then the 4 medium findings (F5 to F8) once.
Risks: Carrying out the plan unchanged would fail at its own checks: Task 7's required test run breaks six existing assertions, Task 11's acceptance sentence cannot be satisfied, and the hand-over cannot run the S-04, S-05 and S-06 trials as described. F3 and F4 come from an edge-case probe rather than from either reviewer card, and the probe was run in isolation, not against built code.

## Verdict

FAIL (merged, calibrated confidence 0.86). Blocking 4, medium 4, note 6. Tier 2 ran: analyzer on the haiku class, qa on the opus class, blind calibration, adversarial merge with base variant V2 (0.9530 against 0.8379), debate convergence 19 of 19 points.

## Coverage

REQ-1420001 to REQ-1420004 (source.md:71-74) all match tasks by exact id: REQ-1420001 Tasks 8, 10, 13; REQ-1420002 Tasks 1, 13; REQ-1420003 Tasks 5, 7, 9, 13; REQ-1420004 Tasks 11, 13. Parsed coverage 1.0. The union figure over parsed and inferred rows is 0.6364 (14 of 22 rows), but the containment match overstates the gap: by hand the 8 unmatched inferred rows are met by other tasks or by the Constraints section.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-002 | "using tests/ci_support/drafts/reading-a-test.yml.draft, tests/ci_support/lanes.yaml and a recorded timing profile" | .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/source.md:5 | none by ratio; met by Tasks 2, 4, 8 |
| INF-006 | "The job names \"Test on Python 3.10\" and \"Test Summary\" are pinned by tests and the staging checks and must not change." | .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/source.md:23 | matched (Task 10, Constraints) |
| INF-007 | "Wiring the graph breaks a test that today pins it as not wired." | .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/source.md:23 | none by ratio; met by Task 10 |
| INF-010 | "One file cannot be split across shards, and the slowest file (`tests/hooks/test_launch_level_guard.py`, about 544 s, four speed tests about 402 s of it) sets a floor." | .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/source.md:23 | none by ratio; met by Task 3 |
| INF-011 | "A known flaky test (`tests/skills/test_api_error_recovery_run.py`, real CLI under parallel load) may fail a shard." | .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/source.md:23 | none by ratio; met by the Constraints |
| INF-013 | "So splitting the one job into several side-by-side jobs counts toward the fivefold target, and the main tool is the split graph." | .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/source.md:22 | none by ratio; met by the Constraints and Tasks 4 to 8 |
| INF-017 | "S-01 and S-02 wait for a remainder set from the first profile" | .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/source.md:58 | none by ratio; met by Task 11 |

The other eleven inferred rows (INF-001, INF-003, INF-004, INF-005, INF-008, INF-009, INF-012, INF-014, INF-015, INF-016, INF-018) are in artifacts/coverage-matrix.json; each is either matched to a task or met by a task body or the Constraints section.

## Findings

### Blocking

- **F1.** Task 7 changes `check_compare` to return `(problems, notes)` and does not migrate the existing `_compare` helper, whose six assertions read a list. Evidence: .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/TASK-WF-issue1420Stage2R-20261222-192102.md:123 and tests/ci_support/test_selection_check.py:539-606 (`_compare` passes the result through at line 546; assertions starting at lines 559, 567, 578, 587, 591, 602). Found by both reviewers.
- **F2.** Task 11's acceptance sentence "no file appears in two manifests, and the serial hook file appears in none" cannot be satisfied: S-03 and S-04 deliberately share `tests/hooks/test_launch_level_guard.py`, and "the serial hook file" names two different files (the guard file in Task 11, `tests/cli/test_verify_sync_hooks.py` in the lane table). Evidence: plan lines 191 and 197, tests/ci_support/trials/S-03.txt:2-5, tests/ci_support/trials/S-04.txt:2, scripts/ci_selection.py:1074-1135, tests/ci_support/lanes.yaml:13-14, tests/ci_support/test_trial_manifests.py:9-10.
- **F3.** The S-04 candidate (stable ids, then a prune) cannot pass `trials --verify` with its saved manifest, because verification rejects every listed id the candidate renames or removes, and Task 13 defines no old-to-new map. Evidence: plan line 224, scripts/ci_selection.py:1159-1175 and .dev/brainstorms/20261222-060229-ci-py310-speedup/design-spec.md:135. From the invariant probe; an isolated probe confirmed the rejection.
- **F4.** The trial workflow passes manifest paths straight to pytest and never consults the lane table or ledger, so S-05 and S-06 (which change which lane runs a test) cannot be measured by it. Evidence: plan line 224, .github/workflows/ci-trial.yml:67-80 and .dev/brainstorms/20261222-060229-ci-py310-speedup/design-spec.md:136-137. From the invariant probe.

### Medium

- **F5.** Whole-file expected entries pass a test lost by accident inside an edited file as an `expected:` note, one per id; only a reader matching each note guards it. Evidence: plan line 224, .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/source.md:83 and plan Constraints line 26.
- **F6.** Two documentation statements go stale and Task 12 names neither: docs/developer-guide/branch-protection.md:138 ("today six" job names) and docs/developer-guide/test-suite-and-ci.md:101 ("repeats the install steps of the `test` job"). Evidence: plan line 208.
- **F7.** Task 7's `--expected` file splits each entry at its first ` # `, which a legal parameter id can contain. Evidence: plan line 123. From the invariant probe.
- **F8.** With an empty remaining inventory (every file moved), `partition` raises before `shard_assignment` can return its promised empty sets. Evidence: plan line 95 and scripts/ci_selection.py:362-365. From the invariant probe.

### Notes

- **F9.** The hand-over has no explicit escalation sentence for a result that changed through later integration changes. Evidence: plan lines 26, 123 and 224 (a changed outcome is never covered by an expected entry; step five has no escalation sentence) and scripts/ci_selection.py:881-891. A first-draft citation of plan line 20 was dropped by the validator: it does not speak of changed results.
- **F10.** `partition` with no `--shards` would print "(capped from None)" in unchanged code; Task 6's text prevents it but its test compares only the hash. Evidence: plan line 110 and scripts/ci_selection.py:409-418.
- **F11.** "The run whose job time is the median" is undefined for an even number of kept runs. Evidence: plan line 39 and scripts/ci_selection.py:1329-1330.
- **F12.** Task 5 describes two places where the shard assignment is built. Evidence: plan line 95 and scripts/ci_selection.py:930-938.
- **F13.** Task 13's `Depends on` line omits Tasks 5 and 7. Evidence: plan lines 121 and 222.
- **F14.** Task 12 checks lint with `uv run ruff`, while CI runs `scripts/ruff.sh` with the version in `.ruff-version`. Evidence: plan line 213, .github/workflows/test.yml:138-144 and scripts/ruff.sh:16-23.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 0` = 0.00

## Recommendations

### Recommendation R-001: Migrate the compare tests in Task 7 (F1)

- **File:** .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/TASK-WF-issue1420Stage2R-20261222-192102.md (Task 7)
- **Change:** Say `_compare` (test_selection_check.py:539-546) unpacks `(problems, notes)` and returns only the problems, the six existing assertions stay unchanged, and the notes are checked in the new tests.
- **Verifier:** `uv run pytest tests/ci_support/test_selection_check.py -q` passes.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Make Task 11's acceptance sentence satisfiable (F2)

- **File:** .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/TASK-WF-issue1420Stage2R-20261222-192102.md (Task 11)
- **Change:** Scope the first clause to the S-01 and S-02 remainder sets, require `trials` to report no overlap of selected tests, name the guard file by its path, and name `tests/cli/test_verify_sync_hooks.py` as the serial-only file no manifest names.
- **Verifier:** Re-read Task 11; `uv run python scripts/ci_selection.py trials` prints `trials: ok`.
- **Linked deviation(s):** F2
- **Priority:** P0

### Recommendation R-003: Define the S-04 old-to-new map in the hand-over (F3)

- **File:** .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/TASK-WF-issue1420Stage2R-20261222-192102.md (Task 13 step six)
- **Change:** For S-04 and any strategy that renames or removes ids, keep the baseline manifest verified on the baseline commit, carry a reviewed old-to-new and removal map on the candidate branch, run the mapped manifest in the candidate arm and record the map with the results.
- **Verifier:** Re-read Task 13 step six for the map and the two verified manifests.
- **Linked deviation(s):** F3
- **Priority:** P0

### Recommendation R-004: Exercise real lane selection for S-05 and S-06 (F4)

- **File:** .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/TASK-WF-issue1420Stage2R-20261222-192102.md (Task 13 step six)
- **Change:** For S-05 and S-06 the candidate branch exercises the changed lane selection (the real lanes through `make ci-lane` or the lane workflow) and records the collected sets and outcomes of the source and destination lanes, not only the manifest trial.
- **Verifier:** Re-read Task 13 step six for both strategies.
- **Linked deviation(s):** F4
- **Priority:** P0

### Recommendation R-005: Match each expected note to a deleted line (F5)

- **File:** .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/TASK-WF-issue1420Stage2R-20261222-192102.md (Task 13 step five)
- **Change:** Keep the name-only input and add a printed list of removed and added test-defining lines of the edited test files to the evidence; do not use `--diff-filter=AD`.
- **Verifier:** Re-read Task 13 step five for the printed list.
- **Linked deviation(s):** F5
- **Priority:** P1

### Recommendation R-006: Name the two stale documentation statements (F6)

- **File:** .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/TASK-WF-issue1420Stage2R-20261222-192102.md (Task 12)
- **Change:** Update docs/developer-guide/branch-protection.md:138 and docs/developer-guide/test-suite-and-ci.md:101 and add both to the acceptance search.
- **Verifier:** Grep of both pages finds no "today six" and no "install steps of the `test` job".
- **Linked deviation(s):** F6
- **Priority:** P1

### Recommendation R-007: Make the `--expected` format unambiguous (F7)

- **File:** .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/TASK-WF-issue1420Stage2R-20261222-192102.md (Task 7)
- **Change:** Use a tab between id and reason (or no reason) and add a round-trip test with ` # ` inside a parameter.
- **Verifier:** `uv run pytest tests/ci_support/test_selection_check.py -q` includes the round-trip test.
- **Linked deviation(s):** F7
- **Priority:** P1

### Recommendation R-008: Guard the empty remaining inventory (F8)

- **File:** .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/TASK-WF-issue1420Stage2R-20261222-192102.md (Task 5)
- **Change:** Guard the empty remaining set in `shard_bins` and `shard_assignment`, keep the partition command's own error, and test a shard table whose whole inventory was moved.
- **Verifier:** `uv run pytest tests/ci_support/test_selection_check.py -q` includes that test.
- **Linked deviation(s):** F8
- **Priority:** P1

### Recommendation R-009: Tidy the notes (F9 to F14)

- **File:** .dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-192102/TASK-WF-issue1420Stage2R-20261222-192102.md (Tasks 1, 5, 6, 12, 13)
- **Change:** Add the escalation sentence for a changed result, a no-option partition output test, an odd-count or lower-middle rule for the median run, one description of the assignment, Tasks 5 and 7 in Task 13's `Depends on`, and `scripts/ruff.sh` in Task 12. Notes are recorded only; the repair step does not touch them.
- **Verifier:** Re-read the named tasks.
- **Linked deviation(s):** F9, F10, F11, F12, F13, F14
- **Priority:** P2
