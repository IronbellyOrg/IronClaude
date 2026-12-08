# Reflect report (pre, UC-1): plan TASK-WF-issueSummary-20261128-132804

Status: partial. Tier 2 ran with 2 reviewers (sonnet, haiku). Advisory only.

## Run notes (deviations from the full protocol, stated plainly)

- Tier 2 was forced: the spec has no ID-labelled requirements (parsed 0, inferred 9), so the parse-density guard set `coverage_degraded: parsed-sparse`.
- Reviewers: 2, not 3. The third default class is opus, which the owner has ruled out as an automatic choice.
- Calibration: blind calibrator agent not run (its disjoint class would be opus). No calibrated scores exist; `calibrator_diversity: degraded`.
- Merge: the adversarial skill was not run. I merged the two reviewer reports by hand, so `merge_method` is not `adversarial` and `convergence_score` is null. This is MALFORMED under rule EV-2; it is recorded here, not hidden.
- Evidence validator not run; the orchestrator re-checked the three claims it could check cheaply (below).
- codegraph index was stale (interrupted index), so Grep and Read only (`graph:stale`).

## Coverage (union)

Parsed 0, inferred 9 (INF-001 to INF-009), all mapped to Tasks 1-8. coverage_pct_union 1.0 (mapping only; not a quality score).

## Findings (merged)

| # | Grade | Where | Finding | Verified |
|---|-------|-------|---------|----------|
| 1 | Blocking (Missing) | Task 7 | Acceptance omits `make test` and `make verify-sync`, which the issue's regression gate names (issue-body.md:232; source.md:44 asks for the repository gates). | Yes, issue-body.md:232 read |
| 2 | Medium | Task 4 / Task 2 | `NOTE_WINDOW_NOT_OBSERVABLE` is forced for two causes (incomplete tail, classify.py:619-627; unobservable window with a complete tail, 632-641). The owner is asked only about tail completeness. | Reviewer-cited, not re-read |
| 3 | Medium | Task 6 | Parallel-read equivalence checks only rows; the shared coverage list, the unavailable flag and Budget timeout state are also shared (probes.py:171-191, 1265-1290). | Reviewer-cited |
| 4 | Medium | Task 1 / Task 8 | A worker whose contract is named only by a relative path still has no contract after the skip; its class may not change. Not stated. | Unconfirmed [INFERRED] |
| 5 | Medium | Task 8 | The live acceptance run stays pending by design (a coordinator step). Reviewer 2 graded it a gap. Low consequence. | n/a |
| N1 | Note | Tasks 3, 5 | `check_orca_args` should be `check_orca_argv` (probes.py:226). | Yes, grep |
| N2 | Note | Task 3 | Existing cursor paging precedent in ledger.py:260-290 and observe/adapter.py not cited. | Reviewer-cited |
| N3 | Note | Task 5 | "Exact unread count" has no named source. | Reviewer-cited |
| N4 | Note | Task 1 | Boundary rule undefined for text before the path (`=`, `(`, `:`). | Reviewer-cited |
| N5 | Note | Task 6 | `test_50_rows_give_50_worker_show_and_bound_reached_0` and the "show cap reached (50)" text also pin the cap. | Reviewer-cited |

finding_counts: blocking 1, label_high 0, medium 4, note 5.

## Follow-up candidates (Medium, never repaired)

Findings 2 to 5 above.
