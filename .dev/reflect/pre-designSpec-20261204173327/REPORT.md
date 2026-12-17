```yaml
contract_version: 1.9.0
status: partial                     # evidence validator dropped 1 citation
mode: pre
tier_reached: 2
confidence_calibrated: 0.79         # blind calibration of the two reviewer cards (0.79, 0.79); Tier 1 card 0.68
citations_total: 54
citations_revalidated: 54
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: sampled     # recorded as full re-read in practice (all 54 re-read by the validator)
coverage_degraded: null
```

# Reflect report (UC-1, pre-execution): plan for issue 1183 against its design

- Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/TASK-WF-designSpec-20261204-172756.md` (15 tasks, 6 phases). Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/source.md`.
- Verdict: **FAIL**. Three Blocking findings, one Medium, five Notes. Nothing is missing from the plan (all 8 components, 17 active requirements and 28 test ids have owning tasks); the three Blocking findings are acceptance checks no correct implementation can meet.
- Tier 2 ran (rule 4: three or more domains; Tier 1 calibrated 0.68). Reviewers: opus-alias analyzer and haiku-alias qa; calibrator and judge: sonnet alias (also the executor's class, so the three-way partition is degraded). Merge by `sc-adversarial-protocol`; full record in `adversarial/adversarial/` (`merged-output.md`, `debate-transcript.md`, `invariant-probe.md`, `base-selection.md`, `merge-log.md`).
- Nothing was executed: the failing checks were established by reading source, not by running tests.

## Findings (merged card: `adversarial/adversarial/merged-output.md`)

| id | grade | task | summary | repair |
|---|---|---|---|---|
| B-1 | Blocking (Decision) | Task 11 | Its acceptance (record tests pass) cannot be met between Task 6 (edits `refs/estimate.md`) and Task 13 (regenerates the table): the shipped-files test refuses the stale table, `thin` stays None (`estimate_lookup.py:971-976`, `:1410-1412`) | Run the table regeneration right after Task 6, make Tasks 7 to 12 depend on it, and rewrite Task 5's second bullet, Task 6's last bullet, Task 13's dependency and the Constraints line |
| B-2 | Blocking (Decision) | Task 3 | Says T-20 to T-22 fail before the change; T-22 (exact total kept) and T-21 cases 6 and 4.5 already pass | List fail-before (T-20, T-21 cases 5.079722, 6.736667, 4.285, 2.005) and pass-both (T-22, T-21 cases 6 and 4.5) separately |
| B-3 | Blocking (Decision) | Task 1 | Says its new tests fail before the change because the route is not raised; T-02, T-03, T-05, T-06 already pass, T-09 fails only for the missing function | State per test whether and why it fails before the change |
| M-1 | Medium | Tasks 13, 15 | `./artifacts/` after "run from the repository root" is the project-root folder, not the package's | Write the package artifacts path explicitly |
| N-1..N-5 | Note | Tasks 4, 11, 9, coverage evidence, 6 | wrapped-docstring substring check; T-24 rationale wording; Task 9 line 148 should be 146; reviewer coverage list omitted five test ids (owners exist); Task 6 old-wording grep already prints 0 | see merged card |

Follow-up candidates (Medium): M-1.

## Grounding gaps and dropped citations

- Dropped by the evidence validator: `tests/skills/test_issue_estimate_record.py:492` in B-1 (card 2's line; the claim holds at 493-494). Off by one; the other citations survive.
- Grounding gaps: none written. Open items: INV-001 (B-3) was found after the debate rounds and was not debated; INV-002 was only partly debated; the harness cut off both reviewer cards, Round 1 of advocate 1 and Round 1 of advocate 2, and the cut text was not recovered (messaging agents is blocked by the launch-level guard).

## Inferred requirements (Pass 2)

20 quote-pinned rows (`artifacts/pass2-quotes.txt`; matching in `artifacts/coverage-run.txt`). 15 matched a task by the containment rule; 5 did not (INF-001, INF-011, INF-015, INF-017, INF-019). The calibrator and advocates judged four of those five to be misses of the keyword rule (Tasks 1, 13, 6, 8 to 10 carry them); INF-015 (the 16-row acceptance matrix as checklist) is referenced by no task (Note-level). `coverage_pct` 1.0 (23 of 23 parsed ids), `coverage_pct_union` 0.8837. The independent validator did not re-read these quotes against `source.md` lines separately; the script verified each quote verbatim.

## Recommendation

Repair the plan on a copy (Wave 4R of `/sc:workflow`): fix B-1, B-2, B-3 and M-1. Re-review the result.
