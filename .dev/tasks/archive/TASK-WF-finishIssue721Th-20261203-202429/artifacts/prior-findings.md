# Reflection report: plan TASK-WF-finishIssue721Th-20261203-192733 (UC-1, pre-execution, second review)

Verdict: FAIL. Tier 2. Status: partial. 11 findings after the merge: 1 Blocking, 6 Medium, 4 Note. Full findings, with grade reasons, plan lines, the exact corrections and the verified citations: `adversarial/merged-findings.md`. This is the second review of the task: the first review (`.dev/reflect/pre-TASK-WF-finishIssue721Th-20261203-174553-20261203174826/REPORT.md`) found 7 Blocking findings, so the plan was regenerated; this report reviews the regenerated plan.

Plan: `.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-192733/TASK-WF-finishIssue721Th-20261203-192733.md`. Spec: `source.md` in the same folder (the original request plus a "Revision 1" section that lists the first review's findings).

## First review's seven blocking findings

Six are fixed (revision items M1, M2, M3, M5, M6, M7). Revision item M4 (the before-and-after table must reproduce the lookup) is not fixed: see M1 below. The Medium findings of the first review are not repeated, but Task 8 needs the phase-2 apply tests in its list again (M4 below).

## Blocking finding

- M1: Task 9 (PLAN:135, 139) decides the new word `simple` or `medium` from the class p50. The lookup decides it from the worker breakdown `Total:` (`estimate_lookup.py:1484-1488`); the class p50 only replaces the `Effort estimate:` hours in phase 3 (`:1475-1481`). Past claims have no breakdown, so the plan must say the recorded hours stand in for `Total:` (an approximation) and the test fixture must put the recorded hours and the class p50 on opposite sides of the band. All three reviewers raised it; the exact replacement wording, parts (a) to (f), is in `merged-findings.md`.

## Medium and Note findings (one line each)

M2 Task 9's call chain does not run on the table file as loaded (`parse_table`/`check_table`, the arguments of `_headline`, loading `per_claim.py` by path). M3 Task 9's acceptance count uses `per_claim.py generate`, which rewrites a tracked evidence file. M4 Task 8's test list omits `tests/skills/test_issue_estimate_apply.py`. M5 Task 5 removes two texts that `test_issue_estimate_claim_wiring.py` pins and Task 6 does not name the edit. M6 Task 6's keep-list misses two phrases that `test_estimator_status.py` pins. M7 Tasks 3 and 4 do not say whether non-public records set the band. Notes: M8 refusal state of Task 3, M9 where the rescan runs inside `rebuild()`, M10 two stale sentences, M11 `./artifacts/` read as the repository root.

## Coverage

Parsed ids 0; inferred requirement rows 18; the containment rule matched 11 of 18 (0.6111); by reading, all 18 land in the plan (the unmatched rows are instruction sentences of the Revision section, see `t1-card.md`). `coverage_degraded: parsed-sparse` forced Tier 2.

## How the run went (read before trusting the verdict)

- Tier 1 card calibrated at C = 0.64; reviewer cards at 0.86 (sonnet), 0.79 (haiku slot), 0.86 (opus). Calibrator diversity is degraded (no class left over).
- The adversarial step used plain advocate agents and ran at depth quick under the protocol's circuit breaker (second review, run over two hours): Round 2 rebuttals and the Round 2.5 invariant probe did NOT run. Convergence 95.0% (19 of 20) therefore rests on Round 1 only, and the scoring passes were run by one agent. `fallback_mode` is true.
- Reviewer 2 (haiku slot) again described itself as a model other than the pinned one ("OpenAI GPT"): identity mismatch suspected. Executor class unresolved; vendor diversity single.
- Evidence validator: 79 citations checked, 0 dropped, 0 wrong lines, 14 skipped. A zero-drop pass is flagged (`zero_drop_flag: true`), not read as clean.
- Input drift guard: 27 input files re-hashed, 0 changed.

## Next

The routing rule on 1 Blocking, 0 HIGH-label, 6 Medium gives the surgical route (a regenerate already ran, which only matters for a regenerate result). Repair M1 only, on a copy.
