# T1 reflection card (UC-1, orchestrator inline) for the regenerated plan

Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-075553/source.md
Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-075553/TASK-WF-issueSummary-20261203-075553.md
Prior review: .dev/reflect/pre-issueSummary-20261203072554/merged-review-card.md (6 blocking M1-M6, 5 medium M7-M11, 1 note M12) on the plan that this one replaces.

## Coverage

- Labelled ids: 0 (coverage_pct null). Inferred rows: 21, all quote-pinned (artifacts/coverage-matrix.json). Containment match 19 of 21 (coverage_pct_union 0.9048).
- The matcher is crude. Real mapping: finding 1 and the first-line rule -> Task 1; exact sleep match (INF-017, matcher said Task 1) -> Task 2; sleep sizing and the delivered_at check -> Task 3; budget window -> Task 4; relay line -> Tasks 5, 6; admission ceilings (INF-014, matcher none) -> Task 7; owner decision (INF-018, matcher none) -> Constraints and Task 5; paid run, PASS or FAIL, cleanup, rerun, evidence folder -> Task 8; Invalid value -> Task 7.
- Step 1B.2b: inferred 21 > parsed 0 -> coverage_degraded: parsed-sparse; Tier-1 stop forbidden, route to Tier 2.
- S_scope 8, S_domains 2, S_dev_density 0.095 (2 of 21 unmapped by the matcher).

## Prior blockers (leads for the reviewers, status as the orchestrator reads the new plan)

- M1 (arrival time): Task 3 now judges by `delivered_at` plus the arrival at or after the result. Looks resolved.
- M2 (sleep sizing): Task 3 sets BUSY_SLEEP_S = 540 and a 600000 ms timeout in the prompt. Pass rate with the 120 s margin is not recomputed by the orchestrator; open lead.
- M3 (marker first line): Task 1 compares first lines, cut before the fold. Looks resolved.
- M4 (admission ceilings): Task 7 overrides caps, ceilings and the failed-case limit. Looks resolved.
- M5 (cleanup name): Task 8 uses the recorded id or `ironclaude-ask-net-c5-*`. Looks resolved.
- M6 (OPEN BLOCKER): Task 8 requires PASS or FAIL for C1 to C6 and raises the failed-case limit through Task 7. Looks resolved.

## Leads for new defects

- L1: Task 3 carries sizing, judging, helper, test changes and four unit tests in one task; it may be too large to review alone.
- L2: Task 3's margin condition (`delivered_at` + 120 s before the sleep's result) with a 540 s sleep: whether it is satisfiable for the typical worker lag is unchecked.
- L3: Task 7 reads the environment at call time through a helper; whether `tests/paid/budget.py` and `tests/paid/harness.py` call sites (lines 146, 148, 153, 158, 165) can all use it without breaking existing budget tests is unchecked.
- L4: Task 8 sets `IRONCLAUDE_PAID_EVIDENCE` to an absolute path "taken at run time from the folder that holds this plan file"; after the package moves to done/ that still works, but the instruction does not say how the executor learns the plan path.

## Risks

- Task 8 spends real money and runs live sessions; approved by the owner (next-steps.md) and made effective by Task 7.
- Task 1 changes product code with one production caller (src/superclaude/cli/sweep/probes.py:898).
