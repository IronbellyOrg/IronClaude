```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: null
citations_total: null
citations_dropped: null
citations_inferred: 0
coverage_degraded: parsed-sparse
```

# Reflect report (pre-execution), third plan for issue 1103: STOPPED AFTER THE REVIEWER CARDS

Plan: `.dev/tasks/to-do/TASK-WF-planTheImplement-20261203-054843/TASK-WF-planTheImplement-20261203-054843.md`

This run is partial on purpose. Both reviewer cards say FAIL and agree on one blocking defect, and the workflow rule allows a plan to be regenerated only once per run, so the route is escalate whatever a merge would add. I therefore skipped the blind scoring, the adversarial merge and the citation validator. The finding counts below are read straight from the two cards (reviewer 1: haiku class analyzer; reviewer 2: opus class QA); no citation was re-validated by the evidence validator in this run, so treat `file:line` values as the reviewers' claims. The cards are in `reviewer-cards/`; the raw card text is in the reviewers' replies saved below.

## Blocking findings
- N1 (both cards): Task 11 says `tests/sweep/test_cli_contract.py:333-368` passes unchanged, but under Task 7 the unknown `--run` Runs get the synthetic reason `not tied to this project`, while the test expects `orca call failed (exit 1)` (line 359) and `None` (line 363). `test_window_reaches_the_classification` (`test_cli_contract.py:543-557`) also changes (the new unscanned row adds "Run not confirmed" and keeps an older transcript visible). Fix: Task 11 allows those two reason assertions to change to the synthetic reason (or ties RUN2 with a worker inside W), and Task 4 moves `test_window_reaches_the_classification` to a bound Run.
- N2 (card 2 only): `_stock_captured` (`test_probes_allowlist.py:364-379`) serves `captured-worker-list.json` rows whose `worktreeId` paths are under `/home/user/...`. After Task 7 they are not admitted, so `test_full_sweep_records_only_template_argv` (`:650-662`) and `test_a_middle_worker_show_failure_leaves_the_sweep_going` (`:1043-1066`) fail. Fix: Task 4 rewrites the captured ids in `_stock_captured` onto W (loaded JSON only) and names both tests.

## Medium findings
- N3 (card 2): any own `--run` Run with no worker inside the project marks every unjoined transcript "Run not confirmed" (`classify.py:783-784`); say so in the Task 15 paragraph.
- A1 / N4 (both cards): the foreign show path is replaced only in the guard, after `_read_contracts` has placed relative contracts against it (`probes.py:1196-1199`, `:1610`); replace it where `_run_rows` builds the observation and keep the guard as a backstop.
- N5 (card 2): the doc sentence says a `--run` Run's ready Tasks show when it is the bound Run, but a `--run` Run is never bound; say "ready Tasks of a `--run` Run are not shown".
- N6 (card 2): test `test_cli_contract.py:886-909` has no worker; moving it to a bound Run must not add one (it would break totals `(2, 1, 3)`).
- N7 (card 2): `test_invariance_when_foreign_objects_are_deleted` must state that the pathless and hidden-ready objects are Alpha's, or exclude those counts.

## Notes
N8 no shared bound-Run helper exists (`env.orca.respond(RUN_CURRENT, RUN)` is used inline); N9 say how `_rows` gets W (autouse fixture); N10 say "one worker row per Run" in the ledger-input `_world`.

Counts: blocking 2, medium 5, note 3.
